# 六、Spring

> 来源：`4_八股_按面经高频.md`（2026-12 版）第「六、Spring」节，原样拆出，未改内容。
> 题号（如 N1、M11）沿用原文件，简历技能栏→题号的对照见 [notes/README.md](../README.md)。

**S1. 循环依赖与三级缓存**　`QB-BYTE-047 · 81.4`
<details><summary>答案</summary>
一级 `singletonObjects`（完整 Bean）、二级 `earlySingletonObjects`（提前暴露的半成品）、三级 `singletonFactories`（ObjectFactory，**需要时生成代理**）。A 实例化后把工厂放三级 → 注入 B → B 需要 A，从三级拿到（必要时是代理）→ B 完成 → A 完成。**构造器注入**的循环依赖解决不了；Spring Boot 2.6 起默认禁止循环依赖。
</details>

**S2. IoC、Bean 生命周期**　`EXP-001-Q22/Q23`
<details><summary>答案</summary>

**IoC**：对象的创建和依赖关系交给容器管，代码只声明需要什么；**DI** 是实现方式。好处是解耦、方便替换和测试。推荐构造器注入：依赖不可变，缺了启动就报错。

**生命周期**：实例化 → 属性填充 → Aware 回调 → `BeanPostProcessor` 前置 → `@PostConstruct` / InitializingBean / init-method → **后置处理（AOP 代理在这里生成）** → 使用 → `@PreDestroy` / destroy。

🔗 VCA 的转写藏在 `SpeechToText` 接口后面，换供应商只改一个实现类；测试时注入假模型，不花钱也能跑。
</details>

**S3. 自动配置原理**　`QB-BYTE-056 · 72.5`
<details><summary>答案</summary>`@SpringBootApplication` 含 `@EnableAutoConfiguration` → 读 `META-INF/spring/…AutoConfiguration.imports` → 按 **`@ConditionalOnClass / OnMissingBean / OnProperty`** 等条件决定是否生效。🔗 HarborDesk 的 `NoticeQueueConfig` 用 `@ConditionalOnProperty(name="desk.mq")` 控制要不要连 RabbitMQ。</details>

**S4. @Transactional 失效、传播行为**（项目高频，面经没单列但你一定会被问）
<details><summary>答案</summary>

- 失效：**自调用**（不走代理）、非 public、异常被吞、抛受检异常（默认只回滚 RuntimeException）、多线程。
- 传播：REQUIRED（默认）、**REQUIRES_NEW**（挂起外层，新事务）、**MANDATORY**（必须已在事务中）、NESTED（保存点）。
- 🔗 HarborDesk 的三个真实用法：
  - 通知入库后用 `@TransactionalEventListener` 等**提交后**再发 MQ，避免消息先到、数据还查不到（[H04](../../Downloads/agents_个人信息/Agent与Java后端_双项目深挖手册.md#h04)）。
  - 模型调用放在事务外，拿到结果再用 `TransactionTemplate` 开短事务写库，不占着数据库连接等模型（[H09](../../Downloads/agents_个人信息/Agent与Java后端_双项目深挖手册.md#h09)）。
  - 刷新令牌发现被重放时要抛异常，但吊销会话必须提交，所以写了 `noRollbackFor`。
- 🔗 两个项目都只用默认的 REQUIRED。被问 REQUIRES_NEW 用在哪，答审计日志这类“主事务回滚也要留下”的记录，并说明项目里没用到。注意它会多占一个连接，连接池小的时候可能互相等死。
</details>

**S5. AOP 原理**　`ML-BYTE-Q115` `ML-BYTE-Q105`
<details><summary>答案</summary>

- 把日志、事务、权限这类横切逻辑从业务里抽出来。概念：切点（在哪）、通知（做什么、什么时候）、切面（两者合起来）。
- 实现是**动态代理**：JDK 代理要求有接口，反射调用；**CGLIB** 生成子类，`final` 类和方法代理不了。Spring Boot 默认用 CGLIB。
- 代理在 Bean 初始化后由 `BeanPostProcessor` 生成，容器里放的是代理对象。多个切面按 `@Order` 一层层包起来。
- **同类自调用失效**：`this.method()` 没经过代理。`@Transactional`、`@Async`、`@Cacheable` 都一样。解决：拆到另一个 Bean，或用编程式事务。
- 🔗 两个项目没有自己写切面，但一直在用它的效果。VCA 的 `@Async("modelPool")` 方法都放在单独的 Bean 里，由别的 Bean 调用，才会经过代理、真正异步执行。
</details>

**S6. MyBatis：`#{}` 与 `${}`、动态 SQL、缓存、执行过程**　`ML-BYTE-Q111`
<details><summary>答案</summary>

- `#{}` 是预编译占位符，**防 SQL 注入**；`${}` 是字符串拼接，只能用于表名、排序列这类不能用占位符的地方，而且值要来自白名单。
- 执行过程：Mapper 接口没有实现类，由 **JDK 动态代理**（MapperProxy）按“接口名 + 方法名”找到 MappedStatement，再经 SqlSession → Executor → StatementHandler → JDBC，最后由 ResultSetHandler 映射结果。
- 动态 SQL：`<if>`、`<where>`（自动去掉多余的 and）、`<set>`、`<foreach>`、`<choose>`、`<sql>` + `<include>`。
- **一级缓存**：SqlSession 级，默认开。和 Spring 一起用时，没有事务的情况下每次调用都是新的 SqlSession，等于没生效。**二级缓存**：namespace 级，多表关联和多实例下容易读到旧数据，一般不开。
- 插件：拦截 Executor、StatementHandler 等四类对象，PageHelper 就是这样实现分页的。
- 🔗 HarborDesk 业务模块用 MyBatis：历史查询按柜号、客户、日期和游标用 `<where>` + `<if>` 拼条件，批量导入用 `<foreach>`。一级缓存设成 `statement`，因为“先查一次，加锁后再查一次”必须看到最新值，不能拿缓存。
</details>

**S7. Spring Data JPA，和 MyBatis 怎么选**
<details><summary>答案</summary>

- JPA 是规范，Hibernate 是实现，Spring Data JPA 再封装一层：方法名自动生成查询，`save()` 按有没有 id 决定插入还是合并。
- 实体状态：新建、**托管**、游离、删除。托管状态改字段不用 `save`，提交时**脏检查**自动发 update。
- 一级缓存（持久化上下文）随事务存在，同一事务里查同一个 id 只发一次 SQL。
- **N+1 问题**：查 1 次列表，再逐条查关联。用 `join fetch` 或 `@EntityGraph`。
- `open-in-view` 默认开，会让数据库连接一直占到响应写完，建议关。🔗 两个项目都关了。
- 怎么选：单表增删改查、对象关系清楚用 JPA，开发快；要控制 SQL、复杂联表、行锁用 MyBatis。
- 🔗 HarborDesk 的核心是行锁、条件更新和游标分页，SQL 要自己掌控，所以业务用 MyBatis，登录模块保留 JPA。VCA 以任务状态的单表读写为主，用 JPA；向量检索 JPA 表达不了，用 JDBC 写原生 SQL（[V07](../../Downloads/agents_个人信息/Agent与Java后端_双项目深挖手册.md#v07)）。
</details>

---
