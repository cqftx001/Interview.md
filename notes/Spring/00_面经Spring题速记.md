# 面经里的 Spring 题速记（合计 ≥ 3 次的知识点全覆盖）

- 对应知识点：`index/topics.md` Spring 分类里合计 ≥ 3 次的全部 8 个知识点，清单见 [00_知识点清单.md](00_知识点清单.md)
- 写法：每个知识点下，把面经里的不同问法按意思合并成几道题，每道题给 30 秒版。来源 ID 可以在 `index/topics-detail.md` 里查原文
- 最后更新：2026-12-21
- 适用版本：Spring Boot 3.3 / Spring Framework 6.1（两个项目都是 Spring Boot 3.3.13），MyBatis 3.5
- 同目录 [Spring.md](Spring.md) 是旧版题目，这里是按面经重新合并后的版本，两边冲突时以这里为准

> 说明：`EXP` 开头的是原题；`WEB-BYTE`、`ML-*`、`QB-BYTE` 是网页改写题，不是面试官原话。"篇数"是面灵统计的出现篇数。Spring 在面经里频率不高（最高 13），但简历写了 Spring Boot，项目追问时很容易顺带问到，第 7 节事务和项目关系最紧。

---

## 0. 先看这张表

| # | 知识点 | 合计 | 一句话抓手 |
|---:|---|---:|---|
| 1 | Spring Boot 自动配置、常用注解、设计模式 | 13 | `@EnableAutoConfiguration` 读 imports 文件，按 `@Conditional` 装配 |
| 2 | IoC / DI | 11 | 对象由容器创建和组装，代码只声明依赖 |
| 3 | Bean 生命周期 | 7 | 实例化 → 填充属性 → Aware → 前置处理 → 初始化 → 后置处理（AOP 代理）→ 销毁 |
| 4 | AOP 原理 | 6 | 动态代理：有接口可用 JDK，否则 CGLIB；Boot 默认 CGLIB |
| 5 | 循环依赖与三级缓存 | 6 | 提前暴露半成品；第三级缓存是为了 AOP 代理延迟创建 |
| 6 | MyBatis 集成 | 5 | `SqlSessionFactory` + Mapper 代理；`#{}` 预编译防注入 |
| 7 | @Transactional 原理与失效 | 5 | 代理拦截；自调用、异常被吞、非 public、多线程会失效 |
| 8 | Spring MVC 请求流程 | 3 | DispatcherServlet → HandlerMapping → HandlerAdapter → 返回值处理 |

---

<a id="sp-boot"></a><!-- topic: sp-boot -->
## 1. Spring Boot 自动配置、常用注解、设计模式（合计 13）

### 1.1 Spring Boot 自动配置的原理？启动类上有哪些注解？
来源：`QB-BYTE-056`（3 篇）、`ML-BYTE-U09`、`ML-TX-Q090`、`ML-BYTE-Q107`

**30 秒版：** 启动类上的 `@SpringBootApplication` 是三个注解的组合：`@SpringBootConfiguration`（就是 `@Configuration`）、`@ComponentScan`（扫描启动类所在包及子包）、`@EnableAutoConfiguration`。自动配置的核心是最后一个：它通过 `AutoConfigurationImportSelector` 读取所有 jar 里的 `META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports` 文件，拿到上百个自动配置类，每个类上都有条件注解，比如 `@ConditionalOnClass`（类路径有某个类才生效）、`@ConditionalOnMissingBean`（用户没自己定义才生效）、`@ConditionalOnProperty`。所以引入 `spring-boot-starter-data-redis`，类路径上有了 Redis 客户端，`RedisAutoConfiguration` 就生效，自动建好 `RedisTemplate`；自己定义了同类型的 Bean，自动配置就让路。配置值通过 `@ConfigurationProperties` 绑定 `application.yml`。Boot 2.x 用 `spring.factories`，3.0 起自动配置只认 imports 文件。

### 1.2 Spring 常用注解？`@Value` 怎么用？Spring 里用了哪些设计模式？
来源：`ML-BYTE-Q108`、`ML-BYTE-Q112`、`ML-BYTE-Q114`

**30 秒版：** 注解按用途分：声明 Bean（`@Component`、`@Service`、`@Repository`、`@Controller` / `@RestController`、`@Configuration` + `@Bean`）；注入（`@Autowired`、`@Resource`、`@Qualifier`、`@Value("${key:默认值}")` 注入单个配置）；Web（`@RequestMapping`、`@GetMapping`、`@PathVariable`、`@RequestBody`）；事务和切面（`@Transactional`、`@Aspect`）；其他（`@Scheduled`、`@Async`、`@ConfigurationProperties`）。多个相关配置用 `@ConfigurationProperties` 绑定成一个对象，比一个个 `@Value` 好维护、能校验。设计模式：工厂（`BeanFactory`）、单例（默认作用域）、代理（AOP、事务）、模板方法（`JdbcTemplate`、`RestTemplate`、`TransactionTemplate`）、观察者（`ApplicationEvent` 事件机制）、适配器（`HandlerAdapter`）、策略（不同的 `Resource` 加载、事务管理器）。

### 1.3 Spring Boot 怎么加载外部依赖和配置？启动慢怎么优化？
来源：`ML-TX-Q091`、`ML-TX-Q088`

**30 秒版：** 依赖通过 starter 引入，starter 本身只是一组依赖 + 自动配置。外部配置的优先级（高到低，常用的几个）：命令行参数 → 环境变量 → `application-{profile}.yml` → `application.yml`。启动优化：缩小 `@ComponentScan` 范围、排除不需要的自动配置、延迟初始化（`spring.main.lazy-initialization=true`，代价是首次请求慢、问题晚暴露）、减少启动时的远程调用和数据库预热、用 AppCDS 或 Spring AOT + GraalVM 原生镜像（启动最快，但有反射限制）。

**接回项目：** HarborDesk 用了 4 个 `@ConfigurationProperties`（JWT、登录限流、会话、refresh Cookie），并在 record 的构造器里校验配置值，比如 TTL 必须为正、`SameSite=None` 必须配 `secure`（`auth/config/*Properties.java`）。两个项目都没用原生镜像。

<a id="sp-ioc"></a><!-- topic: sp-ioc -->
## 2. IoC / DI、三层架构协作（合计 11）

### 2.1 IoC 和 DI 是什么？有什么好处？
来源：`EXP-001-Q22`、`ML-BYTE-Q110`、`ML-BD-Q072`、`ML-TX-Q082`

**30 秒版：** IoC（控制反转）是把对象的创建和依赖关系的组装从业务代码交给容器；DI（依赖注入）是实现方式，容器在创建对象时把它依赖的对象注入进去。好处：解耦，Service 只依赖接口，不关心实现怎么创建；方便测试，可以注入 mock；对象默认单例，统一管理生命周期；AOP、事务这些横切功能能在容器创建 Bean 时织入。没有 IoC，每个类自己 `new` 依赖，换实现要改代码，还没法加代理。

### 2.2 注入方式有哪些？`@Autowired` 和 `@Resource` 有什么区别？为什么推荐构造器注入？
来源：`ML-TX-Q089`、`ML-BD-Q076`

**30 秒版：** 三种：构造器注入、setter 注入、字段注入。`@Autowired` 是 Spring 的，先按类型找，多个候选再按名字或 `@Qualifier`、`@Primary`；`@Resource` 是 Jakarta 标准的，先按名字找，找不到再按类型。推荐构造器注入：依赖可以是 `final`，对象一创建就是完整的；依赖一多构造器就很长，提醒你这个类职责太多；不依赖容器也能直接 `new` 出来测试；构造器之间的循环依赖启动时就会报错暴露出来。类只有一个构造器时可以不写 `@Autowired`。

### 2.3 Controller、Service、Mapper 三层怎么通过依赖注入协作？
来源：`WEB-BYTE-166-Q02`

**30 秒版：** Controller 只管 HTTP：参数绑定和校验、调用 Service、转换返回值；Service 写业务规则和事务边界；Mapper / Repository 只管数据访问。上层通过构造器注入下层的接口，容器启动时按依赖顺序创建好。Mapper 是接口，MyBatis 在启动时为它生成代理实现注册成 Bean，所以 Service 能直接注入一个接口。

**接回项目：** HarborDesk 全部用构造器注入（比如 `NoticeDispatcher` 的构造器注入了 Mapper、`TransactionTemplate`、事件发布器等）。

<a id="sp-bean"></a><!-- topic: sp-bean -->
## 3. Bean 生命周期与扩展点（合计 7）

### 3.1 Spring Bean 的生命周期是怎样的？有哪些扩展点？
来源：`EXP-001-Q23`、`ML-BYTE-Q106`（3 篇）、`ML-BD-Q074`、`WEB-BYTE-176-Q02`

**30 秒版：** 容器启动先读配置生成 `BeanDefinition`，`BeanFactoryPostProcessor` 可以在这时修改定义（比如替换 `${}` 占位符）。然后每个单例 Bean：
1. 实例化：调用构造器。
2. 属性填充：注入依赖（`@Autowired` 由 `AutowiredAnnotationBeanPostProcessor` 处理）。
3. Aware 回调：`BeanNameAware`、`BeanFactoryAware`、`ApplicationContextAware`。
4. `BeanPostProcessor` 前置处理（`@PostConstruct` 在这一步执行）。
5. 初始化：`InitializingBean.afterPropertiesSet`，再执行自定义 `init-method`。
6. `BeanPostProcessor` 后置处理：AOP 代理在这里生成，容器里最终放的是代理对象。
7. 使用。
8. 销毁：`@PreDestroy` → `DisposableBean.destroy` → 自定义 `destroy-method`。

记忆：实例化 → 填属性 → Aware → 前置 → 初始化 → 后置（出代理）→ 销毁。

### 3.2 Bean 默认是单例吗？单例 Bean 线程安全吗？
来源：`ML-BD-Q074`

**30 秒版：** 默认作用域是 singleton，整个容器一个实例；还有 prototype（每次获取新建，容器不管销毁）、request、session。单例 Bean 本身不保证线程安全，它被所有请求线程共享。Service、Mapper 这种没有可变成员变量的（无状态）是安全的；如果有可变状态，就要用局部变量、`ThreadLocal`、并发容器或加锁。

<a id="sp-aop"></a><!-- topic: sp-aop -->
## 4. AOP 底层原理（合计 6）

### 4.1 AOP 是什么？底层原理？JDK 动态代理和 CGLIB 的区别？
来源：`ML-BYTE-Q115`、`ML-BD-Q073`、`ML-TX-Q082`

**30 秒版：** AOP 把日志、事务、权限、监控这类横切逻辑从业务代码里抽出来，写成切面，用切点表达式声明作用在哪些方法上。概念：切面（Aspect）、切点（Pointcut）、通知（Advice：前置、后置、返回、异常、环绕）、连接点。Spring AOP 是运行时动态代理：Bean 初始化后，`BeanPostProcessor` 判断它是否匹配某个切点，匹配就生成代理对象放进容器，调用时代理先执行通知链再调用目标方法。两种代理：JDK 动态代理基于接口，代理类实现同样的接口，用反射调用；CGLIB 生成目标类的子类，重写方法，所以 `final` 类和 `final` / `private` 方法代理不了。Spring 框架本身是有接口用 JDK、没接口用 CGLIB；Spring Boot 默认 `spring.aop.proxy-target-class=true`，统一用 CGLIB。AspectJ 是编译期或类加载期织入，功能更强，Spring AOP 只借用了它的注解和切点语法。

**接回项目：** 两个项目都没有自己写 `@Aspect`，用到的 AOP 是框架提供的：`@Transactional`、`@Async`、`@TransactionalEventListener`。不要说写过切面。

<a id="sp-circular"></a><!-- topic: sp-circular -->
## 5. 循环依赖与三级缓存（合计 6）

### 5.1 Spring 怎么解决循环依赖？为什么要三级缓存，二级不行吗？
来源：`QB-BYTE-047`（3 篇）、`ML-BD-Q075`、`WEB-BYTE-173-Q01`、`WEB-BYTE-176-Q02`

**30 秒版：** 三级缓存都在 `DefaultSingletonBeanRegistry` 里：一级 `singletonObjects` 放完整的 Bean；二级 `earlySingletonObjects` 放提前暴露的半成品；三级 `singletonFactories` 放能生成早期引用的工厂（lambda）。过程：创建 A，实例化后先往三级缓存放一个工厂，然后填属性发现要 B；去创建 B，B 填属性要 A，依次查一、二、三级，在三级拿到 A 的工厂，调用它得到 A 的早期引用（需要 AOP 时这里就生成代理），放进二级缓存；B 创建完成，A 拿到 B 继续完成，最后放进一级缓存。为什么要第三级：如果 A 需要被代理，B 拿到的必须是代理而不是原始对象。只有二级缓存的话，就得在实例化后立刻给每个 Bean 创建代理，打破了"代理在初始化最后一步生成"的设计；用工厂延迟到真的发生循环依赖时才生成代理。

### 5.2 哪些循环依赖解决不了？Spring Boot 现在默认允许吗？
来源：`WEB-BYTE-173-Q01`、`QB-BYTE-047`

**30 秒版：** 解决不了的：构造器注入的循环依赖（实例化都完成不了，没有半成品可暴露），prototype 作用域的循环依赖。另外，Spring Boot 2.6 起默认禁止循环依赖（`spring.main.allow-circular-references=false`），启动直接报错，因为循环依赖通常说明设计有问题。解决办法：重新划分职责、抽出第三个类、用事件解耦；临时可以用 `@Lazy` 注入一个延迟代理。

**接回项目：** 两个项目都用构造器注入，按 Boot 3.3 的默认配置启动，说明没有循环依赖。

<a id="sp-mybatis"></a><!-- topic: sp-mybatis -->
## 6. MyBatis 与 Spring Boot 集成（合计 5）

### 6.1 MyBatis 怎么接入 Spring Boot？Mapper 接口为什么不用写实现？
来源：`WEB-BYTE-027-Q01`、`ML-BYTE-Q111`

**30 秒版：** 引入 `mybatis-spring-boot-starter`，自动配置会用容器里的 `DataSource` 建好 `SqlSessionFactory` 和线程安全的 `SqlSessionTemplate`，再扫描 `@Mapper` 接口（或 `@MapperScan` 指定的包）。每个 Mapper 接口注册成一个 `MapperFactoryBean`，它生成 JDK 动态代理：调用接口方法时，代理用"接口全名 + 方法名"找到对应的 SQL（XML 或注解），交给 `SqlSession` 执行，再把结果集映射成对象。事务方面，`SqlSessionTemplate` 会从 Spring 的事务同步管理器拿当前事务绑定的连接，所以 `@Transactional` 对 MyBatis 生效。`Environment` 是 MyBatis 里把数据源和事务工厂放在一起的配置对象，和 Spring 集成时由 starter 构建。

### 6.2 什么是 SQL 注入？MyBatis 的 `#{}` 和 `${}` 有什么区别？
来源：`ML-TX-Q083`

**30 秒版：** SQL 注入是用户输入被当成 SQL 的一部分执行，比如输入 `' OR '1'='1` 绕过登录。`#{}` 会生成 `?` 占位符，用 `PreparedStatement` 预编译后再绑定参数，参数永远只是值，不会改变 SQL 结构，能防注入。`${}` 是直接字符串拼接，有注入风险，只在必须拼 SQL 结构的地方用，比如动态表名、`ORDER BY` 列名，而且要用白名单校验。

### 6.3 MyBatis 的缓存机制？
来源：`ML-TX-Q092`

**30 秒版：** 一级缓存在 `SqlSession` 级别，默认开启（作用域 `SESSION`）：同一个 SqlSession 里相同的查询第二次直接返回缓存，执行增删改或提交时清空。和 Spring 集成时，没有事务的话每次调用都是新的 SqlSession，一级缓存基本无效；在同一个事务里才会命中。二级缓存在 Mapper 命名空间级别，要手动开，多个 SqlSession 共享，但多表关联时容易读到旧数据，分布式部署下各实例不一致，实际项目一般不开，用 Redis 代替。

**接回项目：** HarborDesk 的业务模块（通知、导入、运输单）用 MyBatis，SQL 都用 `#{}`；鉴权模块用的是 Spring Data JPA，两套并存。一个能讲的细节：HarborDesk 把一级缓存作用域改成了 `STATEMENT`（`application.properties` 的 `mybatis.configuration.local-cache-scope=statement`），注释写的原因是默认的 `SESSION` 会在同一事务里重复返回之前的结果，看不到其他事务已经提交的修改；这对"加锁后重新读状态"的逻辑很重要。

<a id="sp-tx"></a><!-- topic: sp-tx -->
## 7. @Transactional 原理与失效场景（合计 5）

### 7.1 @Transactional 的原理？传播行为有哪些？
来源：`ML-BYTE-Q105`（3 篇）

**30 秒版：** 原理是 AOP：Spring 为带 `@Transactional` 的 Bean 生成代理，调用方法时由 `TransactionInterceptor` 拦截：根据注解属性向 `PlatformTransactionManager` 开启事务（从数据源拿连接、关闭自动提交，把连接绑定到当前线程的 `ThreadLocal`），执行目标方法，正常返回就提交，抛出需要回滚的异常就回滚。同一线程里的 Mapper 从 `ThreadLocal` 拿到同一个连接，所以在同一个事务里。传播行为常用三个：`REQUIRED`（默认，有就加入，没有就新建）、`REQUIRES_NEW`（挂起当前事务，新开一个独立事务，常用于记日志）、`NESTED`（在当前事务里建保存点，内层回滚不影响外层）。其他：`SUPPORTS`、`NOT_SUPPORTED`、`MANDATORY`、`NEVER`。

### 7.2 @Transactional 什么时候会失效？
来源：`ML-BYTE-Q105`、`ML-TX-Q084`

**30 秒版：** 本质都是"没经过代理"或"异常没被事务看到"：
1. 自调用：同一个类里 A 方法调用带注解的 B 方法，走的是 `this`，不经过代理。解决：拆到另一个 Bean、注入自己的代理、或用 `TransactionTemplate` 编程式事务。
2. 方法不能被代理：`private`、`final`、`static` 方法。Spring 6 起 `@EnableTransactionManagement` 对类代理也支持 `protected` 和包可见方法，`private` 仍然不行。
3. 异常被 `catch` 吞掉了，事务不知道出错。
4. 抛的是受检异常：默认只对 `RuntimeException` 和 `Error` 回滚，要回滚受检异常得写 `rollbackFor = Exception.class`。
5. 在新线程里执行：事务绑定在 `ThreadLocal` 上，子线程拿不到。
6. 类不是 Spring 管理的 Bean，或者数据库引擎不支持事务（MyISAM）。
7. 传播行为设成了 `NOT_SUPPORTED` 之类。

**接回项目：** HarborDesk 有几个可以讲的点：
- 编程式事务：`NoticeDispatcher` 用 `TransactionTemplate` 把"锁通知行 → 判断状态 → 标记发送中"放在一个短事务里，提交后才去调 SMTP，避免把慢的网络调用放进事务一直占着行锁；同时也绕开了自调用问题。
- 提交后再执行：`ShipmentSummaryCache` 用 `@TransactionalEventListener`（默认 `AFTER_COMMIT` 阶段）删缓存，保证事务提交后才删，这就是简历上的"提交后删缓存"；通知发布到 MQ 也用了 `@TransactionalEventListener`。
- 有意不回滚：`AuthServiceImpl.refresh` 用 `noRollbackFor = RefreshTokenReuseDetectedException.class` 等，检测到旧 refresh token 被重复使用时，要把整个会话作废并把这个修改提交，然后再把异常抛给调用方；默认回滚就会把作废操作也撤销。
- Video-Clip-Agent 的 `@Async` 方法放在单独的 Processor 类里（如 `VideoService.submit` 调 `VideoProcessor`），也是为了避开自调用不走代理的问题。

<a id="sp-mvc"></a><!-- topic: sp-mvc -->
## 8. Spring MVC 请求处理流程（合计 3）

### 8.1 Spring MVC / Spring Boot 中一个 HTTP 请求是怎么被处理的？
来源：`ML-BYTE-Q109`（2 篇）、`ML-TX-Q085`

**30 秒版：** 请求先到内嵌的 Tomcat，Tomcat 从线程池拿一个线程，经过 Filter 链（Spring Security 的过滤器就在这里做认证），进入 `DispatcherServlet`：
1. `HandlerMapping` 根据 URL 和方法找到对应的 Controller 方法，连同拦截器组成执行链。
2. 执行拦截器的 `preHandle`。
3. `HandlerAdapter` 调用 Controller 方法：参数解析器把路径变量、请求参数、JSON 请求体（`HttpMessageConverter`，Jackson）转成方法参数，做 `@Valid` 校验。
4. 方法返回后，返回值处理器把对象写成 JSON 响应（`@RestController`）；以前的页面应用则交给 `ViewResolver` 渲染视图。
5. 拦截器 `postHandle`、`afterCompletion`；出了异常交给 `@ControllerAdvice` 里的 `@ExceptionHandler` 统一处理。

Filter 是 Servlet 规范的，作用在 `DispatcherServlet` 外面；Interceptor 是 Spring MVC 的，能拿到具体的 Handler。

**接回项目：** HarborDesk 的 JWT 认证在 Spring Security 的过滤器里做（`JwtAuthenticationFilter`），未认证的请求由 `RestAuthenticationEntryPoint` 返回统一的 JSON 错误，响应里带 `requestId`。两个项目都没开虚拟线程，Tomcat 用的是默认平台线程池。

---

## 出处

- 自动配置 imports 文件和 `@Conditional`：Spring Boot 3.3 参考文档 Creating Your Own Auto-configuration 一节；Boot 3.0 迁移指南（自动配置不再从 `spring.factories` 读取）
- Spring Boot 默认用 CGLIB 代理（`spring.aop.proxy-target-class=true`）：Spring Boot `AopAutoConfiguration`
- 循环依赖默认禁止：Spring Boot 2.6 Release Notes（`spring.main.allow-circular-references`）
- 三级缓存：`spring-beans` 的 `DefaultSingletonBeanRegistry`（`singletonObjects`、`earlySingletonObjects`、`singletonFactories`）
- `@Transactional` 支持非 public 方法：`spring-tx` 6.1.x `ProxyTransactionManagementConfiguration` 第 62 行 `new AnnotationTransactionAttributeSource(false)`；构造器注释说明 `false` 表示也支持 protected / private，但 CGLIB 代理无法重写 private 方法，所以 private 仍不生效
- 默认回滚规则（只回滚 `RuntimeException` 和 `Error`）：Spring Framework 参考文档 Rolling Back a Declarative Transaction
- `@TransactionalEventListener` 默认阶段 `AFTER_COMMIT`：`TransactionalEventListener` Javadoc
- MyBatis 一级缓存 `localCacheScope`（`SESSION` / `STATEMENT`）：MyBatis 3 文档 Configuration → settings
- HarborDesk（main 561dbb1）：`resources/application.properties`（`local-cache-scope=statement` 及注释）、`notice/NoticeDispatcher.java`（`TransactionTemplate`、`@TransactionalEventListener`）、`shipment/ShipmentSummaryCache.java`、`auth/service/impl/AuthServiceImpl.java`（`noRollbackFor`）、`auth/config/*Properties.java`
- Video-Clip-Agent（main 61a2a6d）：`video/VideoService.java`（`submit` 调 `@Async` 的 `VideoProcessor`）
- 待核实：外部配置优先级只列了常用几项，完整顺序以 Spring Boot 文档 Externalized Configuration 为准
