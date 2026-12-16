# 五、Java 基础与并发

> 来源：`4_八股_按面经高频.md`（2026-12 版）第「五、Java 基础与并发」节，原样拆出，未改内容。
> 题号（如 N1、M11）沿用原文件，简历技能栏→题号的对照见 [notes/README.md](../README.md)。

**J1. synchronized 原理与锁升级**　`QB-BYTE-044 · 82.3`　`EXP-001-Q20`
<details><summary>答案</summary>
同步块编译为 `monitorenter / monitorexit`，方法用 `ACC_SYNCHRONIZED` 标志；底层 **ObjectMonitor**（owner、EntryList、WaitSet）。锁状态记在**对象头 Mark Word**：无锁 → 偏向锁（JDK 15 起默认禁用）→ **轻量级锁**（CAS + 自旋）→ **重量级锁**（OS 互斥量，阻塞）。
</details>

**J2. 线程池执行流程、参数、拒绝策略**　`QB-BYTE-045 · 82.2`
<details><summary>答案</summary>

- 流程：线程数 < **core** → 新建线程；否则进**队列**；队列满且 < **max** → 建非核心线程；再满 → **拒绝策略**。
- 7 参数：corePoolSize、maximumPoolSize、keepAliveTime、unit、workQueue、threadFactory、handler。
- 拒绝：AbortPolicy（抛异常，默认）、CallerRunsPolicy（调用方执行，自然限流）、DiscardPolicy、DiscardOldestPolicy。
- 为什么不用 `Executors`：`newFixedThreadPool` 无界队列可能 OOM，`newCachedThreadPool` 线程数无上限。
- 核心数：CPU 密集 ≈ N+1，IO 密集 ≈ 2N 或按等待时间比估算。
- 🔗 **VCA 的过载保护就是这题**（[V12](../../Downloads/agents_个人信息/Agent与Java后端_双项目深挖手册.md#v12)）：两个 `ThreadPoolTaskExecutor`，剪辑池 6 线程 / 队列 10，分析池 4 / 20，core = max，`AbortPolicy` 抛异常后转成 429。原来用 Spring Boot 默认线程池：8 个线程、无界队列，分析会排在一堆剪辑后面。6 是实测选的：每个 FFmpeg 约占 235 MB，再加线程吞吐也不涨。
- 追问“为什么不用 CallerRunsPolicy”：那会让接收请求的 Web 线程去跑几分钟的剪辑，接口直接卡住。
</details>

**J3. ReentrantLock vs synchronized，公平锁**　`QB-BYTE-050`
<details><summary>答案</summary>
ReentrantLock 基于 **AQS**（state + CLH 双向队列）：可中断（`lockInterruptibly`）、可超时（`tryLock`）、可选公平、多个 Condition；必须手动 `unlock`（finally）。公平锁获取前检查队列里有没有人（`hasQueuedPredecessors`），非公平直接 CAS 抢，吞吐更高。
</details>

**J4. HashMap**　`QB-BYTE-052` `EXP-001-Q13/Q14` `EXP-006 CH-006-07`
<details><summary>答案</summary>

- 数组 + 链表 + **红黑树**（JDK 8）；hash = `h ^ (h >>> 16)`，下标 = `(n-1) & hash`，所以容量是 2 的幂。
- 链表长度 ≥ **8** 且数组长度 ≥ **64** 才树化，否则先扩容；≤ 6 退化。
- 负载因子 0.75，扩容 2 倍，元素要么原位、要么 **原位 + oldCap**（看 hash 的那一位）。
- 为什么红黑树不用 AVL：插删旋转少，查询也是 O(log n)。
</details>

**J5. HashMap 线程不安全 / ConcurrentHashMap**　`QB-BYTE-048 · 81.0`　`EXP-001-Q15/Q16`
<details><summary>答案</summary>
HashMap 并发：JDK 7 头插法扩容**死循环**，JDK 8 仍会**丢数据**、size 不准。ConcurrentHashMap JDK 8：**CAS** 放入空桶，非空桶 **synchronized 锁桶头节点**；`volatile` 修饰 table 和 Node.val；多线程协助扩容（ForwardingNode）；size 用 baseCount + CounterCell。JDK 7 是 Segment 分段锁。复合操作要用 `computeIfAbsent` / `merge`。
</details>

**J6. volatile**　`QB-BYTE-057 · 78.6`　`EXP-006 CH-006-06`
<details><summary>答案</summary>
保证**可见性**（写后立即刷回主存、其他线程缓存失效）和**有序性**（内存屏障禁止重排，DCL 单例必须加 volatile）；**不保证原子性**（`count++` 不安全，用 AtomicInteger / LongAdder）。happens-before：volatile 写先于后续读。
</details>

**J7. String / StringBuilder / StringBuffer、值传递、equals/hashCode**　`QB-BYTE-049` `EXP-001-Q09–Q12`
<details><summary>答案</summary>
String 不可变（final byte[]，可缓存 hash、线程安全、常量池）；StringBuilder 可变、非线程安全；StringBuffer 方法加 synchronized。Java **只有值传递**，对象传的是引用的副本。重写 equals 必须重写 hashCode。
</details>

**J8. CAS 与 ABA**　`EXP-014 CH-014-04`
<details><summary>答案</summary>CPU 指令 `cmpxchg`，比较并交换，失败自旋。问题：**ABA**（用 `AtomicStampedReference` 加版本号）、自旋开销、只能保证单个变量。🔗 数据库的版本号是同一思想，HarborDesk 更新查询状态就用 `where revision=?`；版本号只增不减，所以没有 ABA 问题。</details>

**J9. 创建线程的方式、wait vs sleep**　`QB-BYTE-059` `QB-BYTE-051`
<details><summary>答案</summary>继承 Thread、实现 Runnable、Callable + FutureTask、线程池、CompletableFuture、虚拟线程。wait 释放锁、需在 synchronized 内、靠 notify 唤醒；sleep 不释放锁。</details>

**J10. JVM 内存区域、GC、类加载**　`QB-BYTE-054` `QB-BYTE-046` `QB-BYTE-053` `EXP-001-Q21`
<details><summary>答案</summary>

- 线程私有：程序计数器、虚拟机栈、本地方法栈；共享：**堆**、**方法区（元空间）**。
- 可达性分析，GC Roots：栈中引用、静态变量、常量、JNI 引用。算法：标记清除（碎片）、复制（新生代）、标记整理（老年代）。分代：Eden + 2 个 Survivor，对象年龄到 15 晋升。收集器：**G1**（Region、可预测停顿，JDK 9+ 默认）、ZGC（低延迟）。
- 类加载：加载 → 验证 → 准备 → 解析 → 初始化；**双亲委派**（先交给父加载器，防止核心类被篡改）。
</details>

**J11. 面向对象、重载与重写、反射**　`QB-BYTE-055` `QB-BYTE-058` `QB-BYTE-061`
<details><summary>答案</summary>
封装、继承、多态（父类引用指向子类对象，运行时动态绑定）。重载：同名不同参，**编译期**决定；重写：子类覆盖，**运行期**决定。反射：运行时拿类的字段、方法、注解，Spring IoC、AOP、JPA、Jackson 都靠它。
</details>

**J12. AQS 原理**　`ML-BYTE-Q065`　`QB-BYTE-050`
<details><summary>答案</summary>

- 核心三样：`volatile int state` 表示资源，**CLH 变体的双向队列**排队，`LockSupport.park / unpark` 挂起和唤醒。
- 获取：`tryAcquire` 用 CAS 改 state；失败就包装成节点入队尾，前驱是头节点时再试一次，还不行就挂起。释放：`tryRelease` 改 state，唤醒后继节点。
- 模板方法：队列管理由 AQS 写好，子类只实现 `tryAcquire / tryRelease`（独占）或 `tryAcquireShared / tryReleaseShared`（共享）。
- 谁在用：**ReentrantLock**（state = 重入次数）、**Semaphore**（剩余许可）、**CountDownLatch**（剩余计数）、ReentrantReadWriteLock（高 16 位读、低 16 位写）、线程池的 Worker。
- 可重入：state > 0 时检查持有线程是不是自己，是就加 1；释放时减到 0 才真正放锁。
- 🔗 HarborDesk 的 1,000 轮并发对照测试用 **CountDownLatch** 让三个线程同时起跑，底层就是 AQS 的共享模式。
</details>

**J13. ThreadLocal 原理、内存泄漏、线程池里的坑**　`ML-BYTE-Q085` `ML-BYTE-Q086` `ML-BYTE-Q087`
<details><summary>答案</summary>

- 每个 **Thread** 对象里有一个 `ThreadLocalMap`，key 是 ThreadLocal（**弱引用**），value 是强引用。`get()` 就是去当前线程的 map 里取，所以天然隔离。
- 泄漏：key 被回收后变成 null，value 仍被线程引用；线程池的线程一直活着，value 就一直不释放。所以用完必须在 `finally` 里 `remove()`。
- 线程池更常见的问题是**脏数据**：线程复用，下一个任务读到上一个任务留下的值。
- 跨线程传递：`InheritableThreadLocal` 只在创建线程时复制一次，对线程池没用；要用任务包装（`TaskDecorator`）或 TransmittableThreadLocal。
- 🔗 Spring 到处在用：**事务**把数据库连接绑在 ThreadLocal 上，所以新线程不在原事务里；HarborDesk 的 JWT 过滤器把登录人放进 `SecurityContextHolder`，认证出错时清掉；摘要缓存用 `isActualTransactionActive()` 判断当前线程有没有事务，有就绕开缓存直接读库。
</details>

---
