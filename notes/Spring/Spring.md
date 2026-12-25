# 六、Spring

> 来源：`4_八股_按面经高频.md`（2026-12 版）第「六、Spring」节，原样拆出；2026-12-25 起 🔗 行的项目举例已换成 StreamHub / Polaris，其余未改。
> 题号（如 N1、M11）沿用原文件，简历技能栏→题号的对照见 [notes/README.md](../README.md)。

**S1. 循环依赖与三级缓存**　`QB-BYTE-047 · 81.4`
<details><summary>答案</summary>
一级 `singletonObjects`（完整 Bean）、二级 `earlySingletonObjects`（提前暴露的半成品）、三级 `singletonFactories`（ObjectFactory，**需要时生成代理**）。A 实例化后把工厂放三级 → 注入 B → B 需要 A，从三级拿到（必要时是代理）→ B 完成 → A 完成。**构造器注入**的循环依赖解决不了；Spring Boot 2.6 起默认禁止循环依赖。
</details>

**S2. IoC、Bean 生命周期**　`EXP-001-Q22/Q23`
<details><summary>答案</summary>

**IoC**：对象的创建和依赖关系交给容器管，代码只声明需要什么；**DI** 是实现方式。好处是解耦、方便替换和测试。推荐构造器注入：依赖不可变，缺了启动就报错。

**生命周期**：实例化 → 属性填充 → Aware 回调 → `BeanPostProcessor` 前置 → `@PostConstruct` / InitializingBean / init-method → **后置处理（AOP 代理在这里生成）** → 使用 → `@PreDestroy` / destroy。

🔗 StreamHub 发消息藏在 `streamhub-common` 的 `EventPublisher` 接口后面，业务模块只依赖接口，默认实现 `KafkaEventPublisher` 由自动配置用 `@ConditionalOnMissingBean` 注册，别处定义了同类型 Bean 就让路。全项目都是构造器注入，`@PostConstruct` 用在布隆过滤器启动时从库里灌数据（`VideoBloom.populate`），`@PreDestroy` 用在关线程池和取消 Pub/Sub 订阅（`VideoCache.close`、`RecallPools.close`）。
</details>

**S3. 自动配置原理**　`QB-BYTE-056 · 72.5`
<details><summary>答案</summary>`@SpringBootApplication` 含 `@EnableAutoConfiguration` → 读 `META-INF/spring/…AutoConfiguration.imports` → 按 **`@ConditionalOnClass / OnMissingBean / OnProperty`** 等条件决定是否生效。🔗 StreamHub 自己写了自动配置：`streamhub-common` 的 `META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports` 列了两个类。`CommonWebAutoConfiguration` 加 `@ConditionalOnWebApplication(SERVLET)`，只在 Web 应用里注册请求 ID 过滤器和全局异常处理；`KafkaMessagingAutoConfiguration` 加 `@AutoConfiguration(before = KafkaAutoConfiguration.class)` 和 `@ConditionalOnClass(KafkaTemplate.class)`，里面 `EventPublisher`、死信错误处理器都是 `@ConditionalOnMissingBean`，建 topic 用 `@ConditionalOnProperty(streamhub.kafka.declare-topics=true)`。依赖 common 的 api、worker、transcoder 不用写任何配置就有这些 Bean。</details>

**S4. @Transactional 失效、传播行为**（项目高频，面经没单列但你一定会被问）
<details><summary>答案</summary>

- 失效：**自调用**（不走代理）、非 public、异常被吞、抛受检异常（默认只回滚 RuntimeException）、多线程。
- 传播：REQUIRED（默认）、**REQUIRES_NEW**（挂起外层，新事务）、**MANDATORY**（必须已在事务中）、NESTED（保存点）。
- 🔗 StreamHub 的真实用法：
  - 事务提交后才发 Kafka：上传完成后 `UploadDispatcher` 用 `@TransactionalEventListener(AFTER_COMMIT)` 发 `video.uploaded`，避免消息先到、数据还查不到；发失败不管，定时任务按 `next_dispatch_at` 扫出来重发。
  - Outbox：`UserEventOutbox.enqueue` 标了 `Propagation.MANDATORY`，必须在关注 / 取关的事务里调用，事件行和业务行一起提交；提交后 `UserEventDispatcher` 的 `AFTER_COMMIT` 监听器才唤醒发送线程。
  - 提交前：新视频在 `BEFORE_COMMIT` 加进布隆过滤器（`VideoBloom.register`），保证刚发布的视频不会被布隆挡掉；事务回滚只会多一个无害的误判。
  - 刷新令牌发现被重放时要报错，但吊销会话必须提交。没用 `noRollbackFor`，而是用 `TransactionTemplate`：事务里吊销并返回“被重放”的结果，事务提交后再在外面抛异常（`AuthServiceImpl.refresh`）。Redis 那边轮换失败时用 `status.setRollbackOnly()` 回滚。
- 🔗 StreamHub 用到了 `REQUIRES_NEW`：注册成功后，`ProfileService.registered` 在 `AFTER_COMMIT` 阶段建用户资料和统计行。这时原事务已经提交，监听器里再写库必须开新事务，所以标了 `REQUIRES_NEW`。注意它会多占一个连接，连接池小的时候可能互相等死。
</details>

**S5. AOP 原理**　`ML-BYTE-Q115` `ML-BYTE-Q105`
<details><summary>答案</summary>

- 把日志、事务、权限这类横切逻辑从业务里抽出来。概念：切点（在哪）、通知（做什么、什么时候）、切面（两者合起来）。
- 实现是**动态代理**：JDK 代理要求有接口，反射调用；**CGLIB** 生成子类，`final` 类和方法代理不了。Spring Boot 默认用 CGLIB。
- 代理在 Bean 初始化后由 `BeanPostProcessor` 生成，容器里放的是代理对象。多个切面按 `@Order` 一层层包起来。
- **同类自调用失效**：`this.method()` 没经过代理。`@Transactional`、`@Async`、`@Cacheable` 都一样。解决：拆到另一个 Bean，或用编程式事务。
- 🔗 StreamHub 没有自己写切面，也没用 `@Async`，但一直在用代理的效果：`@Transactional`、`@TransactionalEventListener`。事务监听器都放在单独的 Bean 里（如 `UserEventDispatcher`、`UploadDispatcher`），由 Spring 事件触发，不存在自调用。需要在同一个类里开事务的地方用 `TransactionTemplate`（`AuthServiceImpl`、`UploadService`）。
</details>

**S6. MyBatis：`#{}` 与 `${}`、动态 SQL、缓存、执行过程**　`ML-BYTE-Q111`
<details><summary>答案</summary>

- `#{}` 是预编译占位符，**防 SQL 注入**；`${}` 是字符串拼接，只能用于表名、排序列这类不能用占位符的地方，而且值要来自白名单。
- 执行过程：Mapper 接口没有实现类，由 **JDK 动态代理**（MapperProxy）按“接口名 + 方法名”找到 MappedStatement，再经 SqlSession → Executor → StatementHandler → JDBC，最后由 ResultSetHandler 映射结果。
- 动态 SQL：`<if>`、`<where>`（自动去掉多余的 and）、`<set>`、`<foreach>`、`<choose>`、`<sql>` + `<include>`。
- **一级缓存**：SqlSession 级，默认开。和 Spring 一起用时，没有事务的情况下每次调用都是新的 SqlSession，等于没生效。**二级缓存**：namespace 级，多表关联和多实例下容易读到旧数据，一般不开。
- 插件：拦截 Executor、StatementHandler 等四类对象，PageHelper 就是这样实现分页的。
- 🔗 StreamHub 用 MyBatis-Plus 3.5.19：auth 模块三个 Mapper 继承 `BaseMapper`，简单的增删改查用它的方法，主键 `IdType.ASSIGN_ID` 雪花 id；其他模块都是注解手写 SQL，在 `<script>` 里用 `<foreach>` 批量插入 / `IN` 查询、`<if>` 拼游标条件（`LikeWriteMapper`、`LikeMapper.likedVideos`）。全部用 `#{}`，没有 `${}`，没有 XML，没开二级缓存，一级缓存作用域没改。
</details>

**S7. Spring Data JPA，和 MyBatis 怎么选**
<details><summary>答案</summary>

- JPA 是规范，Hibernate 是实现，Spring Data JPA 再封装一层：方法名自动生成查询，`save()` 按有没有 id 决定插入还是合并。
- 实体状态：新建、**托管**、游离、删除。托管状态改字段不用 `save`，提交时**脏检查**自动发 update。
- 一级缓存（持久化上下文）随事务存在，同一事务里查同一个 id 只发一次 SQL。
- **N+1 问题**：查 1 次列表，再逐条查关联。用 `join fetch` 或 `@EntityGraph`。
- `open-in-view` 默认开，会让数据库连接一直占到响应写完，建议关。🔗 StreamHub 没用 JPA，不涉及。
- 怎么选：单表增删改查、对象关系清楚用 JPA，开发快；要控制 SQL、复杂联表、行锁用 MyBatis。
- 🔗 StreamHub 的核心是行锁、条件更新、`ON DUPLICATE KEY UPDATE` 和游标分页，SQL 要自己掌控，所以全用 MyBatis-Plus，简单表用 `BaseMapper`，复杂的手写。Polaris 是 Python，用 SQLAlchemy 2 的 Core（`Table` + `select()`，`src/polaris/db.py`），也不用 ORM 实体，原因一样：要自己控制 `FOR UPDATE` 和事务边界。
</details>

---
