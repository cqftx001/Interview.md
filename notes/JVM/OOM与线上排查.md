# OOM、内存泄漏、Full GC 频繁、线上排查

- 对应知识点：`index/topics.md` JVM #2「OOM、内存泄漏、Full GC 频繁、线上排查」
- 频率：合计 33 / 原题场次 0（字节网页 1 + 面灵 13、腾讯 12、百度 7）。腾讯 `ML-TX-Q080` 一题 8 篇
- 最后更新：2026-12-17
- 适用版本：JDK 21（HotSpot）。下面的命令和默认值都在 OpenJDK 21.0.13 上跑过

> 这一类是**排查题**，面试官要听的是"先看什么、用什么命令、看到什么说明什么、怎么修"的完整步骤。光背概念答不出来。答之前先说一句"我没有线上调优经验，下面是我的排查思路"，比编一个经历安全得多。

---

## 面试题与回答

### 1. 内存泄漏和 OOM 有什么区别？有 GC 为什么还会内存泄漏？（字节 4 篇、腾讯 1 篇）

**30 秒版：** OOM 是结果：申请内存时不够了。内存泄漏是 OOM 的常见原因之一：对象已经没用了，但还被引用着，GC 认为它还活着所以不回收，越积越多。GC 只能回收"不可达"的对象，回收不了"可达但没用"的对象，所以有 GC 也会泄漏。OOM 的另一类原因是确实需要那么多内存，比如一次性查出几百万行数据，这种叫内存溢出，不是泄漏。

**常见泄漏场景：**
- 静态集合或单例里的 Map 只往里放、不删（最常见的就是"自己写的本地缓存没有淘汰策略"）
- `ThreadLocal` 在线程池里用完不 `remove()`：线程不会死，value 就一直挂在 `ThreadLocalMap` 上
- 注册了监听器或回调，用完没注销
- 连接、流没关（这类泄漏的大头往往是堆外内存或文件句柄）
- 动态生成类太多、类加载器没释放，元空间泄漏

### 2. 线上 OOM 了怎么定位和优化？（字节 2 篇）

**第一步：看是哪种 OOM，错误信息不同，查的方向完全不同。**

| 错误信息 | 含义 | 先查什么 |
|---|---|---|
| `Java heap space` | 堆满了 | 堆转储，看谁占得多 |
| `GC overhead limit exceeded` | 一直在 GC，但回收的很少（实测 `UseGCOverheadLimit = true` 默认开） | 同上，基本就是堆快满了 |
| `Metaspace` | 类元数据太多 | 是不是动态代理、脚本引擎在不停生成类 |
| `Direct buffer memory` | 堆外直接内存满了 | NIO / Netty 的 ByteBuffer，见第 5 题 |
| `unable to create native thread` | 建不了线程 | 线程数是不是失控（线程池没设上限）、系统 ulimit |
| `StackOverflowError`（不是 OOM，但常一起问） | 栈太深 | 见第 6 题 |

**第二步：拿证据。**
- **事先**就要配好：`-XX:+HeapDumpOnOutOfMemoryError -XX:HeapDumpPath=/某个目录`。实测 JDK 21 默认**是关的**（`HeapDumpOnOutOfMemoryError = false`），不配的话出事后什么都没留下。
- 进程还活着的话手动转储：`jcmd <pid> GC.heap_dump /tmp/heap.hprof`，或者 `jmap -dump:live,format=b,file=heap.hprof <pid>`。注意转储本身会造成停顿，要先把这台机器从负载均衡里摘掉。

**第三步：分析。** 用 MAT（Eclipse Memory Analyzer）打开 hprof：
- 看 **Dominator Tree / Leak Suspects**：谁占了最多的 retained heap（它被回收后能释放多少）。
- 对可疑对象看 **Path to GC Roots**：到底是谁一直引用着它。通常一路追上去，就是某个静态 Map 或者某个线程的 ThreadLocal。

**第四步：修。** 泄漏就修代码（加淘汰、加 remove、关资源）；确实需要那么多内存就分批处理、流式处理，或者加内存。**不要上来就加 `-Xmx`**，泄漏的话加多少都会满。

### 3. 线上 Full GC 频繁怎么排查？什么情况下会频繁 Full GC？（腾讯 8 篇、字节 3 篇、百度 2 篇）

**30 秒版：** 先用 `jstat` 和 GC 日志确认是不是真的频繁，看每次 Full GC 后老年代能降下来多少。降不下来就是有东西一直活着，大概率是泄漏，按上一题拿堆转储；降得下来但很快又涨满，就是对象晋升太快或者有大对象，要调新生代大小、找出大对象。

**怎么看：**
- `jstat -gcutil <pid> 1000`：每秒打印一次各区使用率（S0/S1/E/O/M）和 YGC/FGC 的次数、耗时。重点看 O（老年代）在 Full GC 之后能不能降下来。
- GC 日志：JDK 9 起用统一日志，`-Xlog:gc*:file=gc.log:time,uptime`。生产环境应该常开，开销很小。
- `jcmd <pid> GC.heap_info` 看堆的大致情况。

**常见原因和对应的修法：**

| 原因 | 现象 | 修法 |
|---|---|---|
| 内存泄漏 | Full GC 后老年代降不下来，且一次比一次高 | 堆转储找泄漏 |
| 新生代太小 / Survivor 放不下，对象过早晋升 | Young GC 很频繁，老年代涨得快，Full GC 后又能降下去 | 调大新生代，或者让 G1 自己调（G1 不建议手动设新生代大小，会让停顿目标失效） |
| 大对象太多（G1 里叫 Humongous） | 日志里有大量 humongous 分配 | 找出大数组或大集合，改成分批；必要时调大 Region |
| 代码里调了 `System.gc()` | 日志里 Full GC 的原因写着 System.gc() | 删掉；或者加 `-XX:+DisableExplicitGC`，但要小心依赖它回收堆外内存的场景 |
| 元空间满了 | 原因写着 Metadata GC Threshold | 查类加载，或者调大 `MetaspaceSize` |
| G1 回收跟不上分配 | 日志里有 to-space exhausted / evacuation failure | 降低分配速度、调大堆，或者提前开始并发标记（调小 IHOP） |

### 4. GC 只停了 10 ms，系统却卡了 10 s，怎么排查？（字节 2 篇）

这题考的是**不要只看 GC 停顿时间**。可能的原因：
1. **等安全点的时间很长**：GC 日志里的停顿只算到达安全点之后的部分。如果有线程在跑一个很长的计数循环（JIT 可能在循环里不放安全点检查），所有线程都要等它到安全点，这段等待不算在 GC 时间里。用 `-Xlog:safepoint` 看每次安全点的到达耗时。
2. **机器层面的问题**：发生了 swap（GC 要扫的内存被换到磁盘上了）；容器的 CPU 配额用完被限流（cgroup throttling）；磁盘 IO 卡住，连写 GC 日志都阻塞了。看 GC 日志里的 real 时间是否远大于 user+sys 时间，大很多就说明在等 CPU 或 IO。
3. **根本不是 GC 的问题**：锁竞争、连接池耗尽、下游服务慢。用 `jstack` 或 `jcmd <pid> Thread.print` 多抓几次线程栈，看大部分线程卡在哪里。

### 5. 堆外内存持续增长怎么定位？（字节 1 篇）

- 现象：堆监控一切正常，但进程 RSS 一直涨，最后被系统或容器 OOM Kill。
- 第一步：开 **NMT**（Native Memory Tracking）：启动参数加 `-XX:NativeMemoryTracking=summary`（默认 off，实测），然后 `jcmd <pid> VM.native_memory summary` 看各类本地内存（堆、类、线程、代码缓存、GC、Internal 等）。隔一段时间再看一次，对比哪一类在涨。
- `DirectByteBuffer` 的用量可以从 `BufferPoolMXBean`（JMX 里的 direct 缓冲池）读到；用 Netty 的话开它自带的泄漏检测。
- NMT 里看不出来涨的，多半是 JNI 或第三方 native 库自己 malloc 的内存，要用 `pmap` 看内存段，再用 async-profiler 之类的工具追 malloc 调用。

### 6. 栈溢出的常见情况？（字节 1 篇）

- 递归没有终止条件，或者递归层数太深（比如 DFS 遍历一棵很深的树）。
- **循环引用导致的无限递归**：两个对象互相引用，`toString()`、`equals()`、`hashCode()` 或者 JSON 序列化时来回调用。用 JPA 的话，双向关联的实体直接交给 Jackson 序列化就是典型例子。
- 修法：递归改迭代；序列化时断开一边（`@JsonIgnore`，或者返回 DTO 而不是实体）。`-Xss` 调大栈只能治标。

### 7. JVM 排查常用哪些命令？（腾讯 3 篇）

| 命令 | 干什么 |
|---|---|
| `jps -l` | 列出 Java 进程和 pid |
| `jstat -gcutil <pid> 1000` | 每秒看一次 GC 和各区使用率 |
| `jstack <pid>` / `jcmd <pid> Thread.print` | 线程栈：死锁、线程卡在哪 |
| `jmap -histo:live <pid>` | 按类统计对象个数和大小（会触发 Full GC） |
| `jcmd <pid> GC.heap_dump <文件>` | 堆转储 |
| `jcmd <pid> VM.flags` / `jinfo -flags <pid>` | 看实际生效的 JVM 参数 |
| `jcmd <pid> VM.native_memory summary` | 本地内存（要先开 NMT） |
| `jcmd <pid> JFR.start duration=60s filename=rec.jfr` | 开飞行记录器，低开销地采样 CPU、分配、锁、GC，用 JMC 打开看 |

`jcmd` 是官方推荐的统一入口，大部分老命令的功能它都有。国内面试也常提阿里开源的 Arthas（`dashboard`、`thread`、`trace`、`watch`），提一句即可。

---

## 常见追问

### CPU 100% 怎么排查？（Linux 知识点合计 20，经常连着 JVM 一起问）
1. `top` 找到 CPU 最高的 Java 进程 pid。
2. `top -Hp <pid>` 找到这个进程里 CPU 最高的线程 id（十进制）。
3. `printf '%x\n' <线程id>` 转成十六进制。
4. `jstack <pid> | grep -A 30 <十六进制id>` 看这个线程在执行什么代码。
5. 如果发现是 GC 线程在占 CPU，就回到 Full GC 的排查流程。

### 容器里 JVM 的内存怎么设？
JDK 21 默认开启容器感知（`UseContainerSupport = true`，实测），默认最大堆是可用内存的 25%（`MaxRAMPercentage = 25`，实测）。容器里一般用 `-XX:MaxRAMPercentage` 按比例设，而不是写死 `-Xmx`。要给堆外、线程栈、元空间留出空间，否则 RSS 超过容器上限会被直接 OOM Kill，这时 JVM 里没有任何报错。

### 有没有调优经验？
没有就直说没有。然后讲你会怎么做：先定目标（延迟还是吞吐），开 GC 日志，压测，看停顿分布和 Full GC 次数，每次只改一个参数再对比。**不要编调优经历**，追问两层就会露馅。

---

## 接回我的项目

- **StreamHub 控制内存的方式是限制工作量**，不是调 JVM 参数，可以回答"怎么防止 OOM"：
  - 转码：FFmpeg 是外部进程，`Semaphore` 限制同时转几个，线程池队列有界（= 分区数），每次只拉 1 条消息；容器限 2 GB（`TranscodeListener`、`TranscoderConfiguration`、`docker-compose.yml`）。
  - 本地缓存有上限：详情 Caffeine 最多 2 万条、15 秒过期（`VideoCache`）。
  - 线程池都有界：推荐召回用 `SynchronousQueue`，详情刷新队列 256，满了就拒绝或降级，不会无限排队（`RecallPools`、`VideoCache`）。
  - 批量都分页：粉丝推送每批 500 人，对账每批 500 个视频，批量查详情每批 100 个。
- StreamHub 没有配置 `HeapDumpOnOutOfMemoryError`、GC 日志或 NMT。压测脚本只设了 `-Xms512m -Xmx1g`（`bench/common/services.sh`）；转码镜像是 `java -jar` 直接跑，没设堆，在容器里按默认的 `MaxRAMPercentage` 取上限。被问"线上出 OOM 你怎么办"时可以主动说：上线前第一件事就是把这几个参数加上。
- 没有真实的线上 OOM 经历，不要编。Polaris 是 Python，不涉及 JVM。

---

## 出处

- Oracle《Java SE 21 HotSpot GC Tuning Guide》：https://docs.oracle.com/en/java/javase/21/gctuning/
- 实测（OpenJDK 21.0.13）：
  - 默认值：`java -XX:+PrintFlagsFinal -version`，包括 HeapDumpOnOutOfMemoryError、UseGCOverheadLimit、NativeMemoryTracking、UseContainerSupport、MaxRAMPercentage、DisableExplicitGC
  - 命令：`-Xlog:gc*:file=...` 能输出统一格式的 GC 日志；`jcmd <pid> VM.native_memory summary`（开 NMT 后）和 `jstat -gcutil <pid>` 都能正常输出
- StreamHub（main 278965b）：`streamhub-transcoder` 的 `service/Ffmpeg.java`、`service/TranscodeListener.java`、`config/TranscoderConfiguration.java`、`Dockerfile`；`docker-compose.yml`（transcoder 的 `cpus: 2.0`、`mem_limit: 2g`）；`bench/common/services.sh`（`JAVA_OPTS`）
- 待核实：`-Xlog:safepoint` 在 JDK 21 下的具体输出字段；`DisableExplicitGC` 对 DirectByteBuffer 回收的影响
