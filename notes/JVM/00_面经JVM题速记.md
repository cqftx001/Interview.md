# 面经里的 JVM 题速记（只复习考过的）

- 对应知识点：`index/topics.md` JVM 分类全部 5 个知识点，另加 Java基础 #10「JDK 版本新特性 / JDK、JRE、JVM」和其他类「JVM 了解吗」
- 频率：JVM 分类合计 98（原题场次 1，网页 2，面灵 95）；加上 JDK 版本 5、泛问 1，本篇共覆盖 104 次出现、46 条原始问法
- 最后更新：2026-12-18
- 适用版本：JDK 21（HotSpot）、Spring Boot 3.3 为主（StreamHub 的 `pom.xml` 是 `java.version=21`、`spring-boot-starter-parent 4.2.1`；Polaris 是 Python，不涉及 JVM）

> 用法：不读 JVM 章节，只背这一篇。每道题下面是 30 秒能说完的答案；想展开再点对应的详细笔记（`GC.md`、`OOM与线上排查.md`、`运行时数据区与对象.md`）。
>
> 说明：除了 `EXP-001-Q21` 是原题，其余都是网页或面灵的**改写题**，不是面试官原话。"篇数"是面灵统计的出现篇数。

---

## 0. 先看这张表：合并同义问法后，真正高频的就 3 道

同一个问题在腾讯、百度、字节题单里被写成了不同的问法。按意思合并后（篇数直接相加，不同公司的题单之间不重复；同一公司内部个别篇可能重复）：

| 排名 | 合并后的问题 | 篇数 | 合并了哪些问法 | 在本篇 |
|---:|---|---:|---|---|
| 1 | 怎么判断对象是垃圾 + 有哪些回收算法（分代） | 24 | TX-Q077(10)、BD-Q064(5)、QB-046(4)、BYTE-Q093(3)、BD-Q065(2) | 1.1、1.2 |
| 2 | 线上 Full GC 频繁 / OOM 怎么排查，用什么命令 | 23 | TX-Q080(8)、BD-Q067(5)、BYTE-Q097(3)、TX-Q081(3)、BYTE-Q099(2)、BD-Q068(2) | 2.2、2.3、2.4 |
| 3 | 运行时数据区怎么划分，哪些线程共享 | 17 | TX-Q074(8)、QB-054+U07(6)、BD-Q069(3) | 3.1 |
| 4 | 有哪些收集器，CMS vs G1，G1 过程 | 6 | BYTE-Q092(4)、BD-Q066(2) | 1.3 |
| 5 | 内存泄漏 vs OOM，有 GC 为何还泄漏 | 5 | BYTE-Q096+U08(4)、TX-Q078(1) | 2.1 |
| 6 | JDK 8 → 17/21 新特性、为什么选 JDK 17/21 | 4 | EXP-006-Q11(原题)、BYTE-Q045(1)、TX-Q054(2) | 6.1、6.2 |
| 7 | GC 10 ms 系统卡 10 s | 2 | BYTE-Q098 | 2.5 |
| 7 | 对象创建过程 | 2 | BYTE-Q091(2)，BD-Q071(1) 问法相近 | 3.2 |

其余都只出现 1 次。**时间紧就只背前 5 行，能覆盖 75 次出现。**

---

## 1. GC（合计 34）
<a id="jvm-gc"></a><!-- topic: jvm-gc -->

### 1.1 Java 的垃圾回收是怎么实现的？怎么判断对象是垃圾？为什么不用引用计数？
来源：`ML-TX-Q077`（腾讯 10 篇）、`QB-BYTE-046`（字节 4 篇）、`ML-BYTE-Q093`（字节 3 篇）、`ML-BD-Q065`（百度 2 篇）、`EXP-001-Q21`（原题）

**30 秒版：** HotSpot 用可达性分析：从 GC Roots（线程栈里的局部变量、类静态变量、常量池引用、JNI 引用、被 synchronized 锁住的对象）出发沿引用往下找，找不到的就是垃圾。不用引用计数，是因为它解决不了循环引用：A、B 互相引用但都没人用了，计数也不为 0。找到垃圾后按分代回收：新生代用复制，老年代用标记-清除或标记-整理。

→ 详见 `GC.md` 第 1 题

### 1.2 有哪些垃圾回收算法？为什么要分代？
来源：`ML-BD-Q064`（百度 5 篇）、`QB-BYTE-046`（字节 4 篇，问"算法的取舍"）

**30 秒版：** 三种。标记-清除简单但有碎片；复制没有碎片、存活少时很快，但要空出一半（新生代用 Eden + 两个 Survivor，只空一个 Survivor）；标记-整理没碎片也不浪费空间，但移动对象要改引用，成本高。分代是因为大多数对象朝生夕死：新生代存活少，用复制，频繁快速地回收；老年代存活多，用标记-整理，少回收。对象在 Survivor 里每熬过一次 Minor GC 年龄加 1，到 15（JDK 21 默认 `MaxTenuringThreshold=15`，实测）晋升老年代。

→ 详见 `GC.md` 第 2 题

### 1.3 常见垃圾收集器？CMS 和 G1 的区别？G1 的工作过程？
来源：`ML-BYTE-Q092`（字节 4 篇）、`ML-BD-Q066`（百度 2 篇）

**30 秒版：** Serial / Parallel 是停下来整体回收，追求吞吐；CMS 首次让老年代标记和用户线程并发，用标记-清除有碎片，JDK 14 已删除；G1 是 JDK 9 起的默认收集器，把堆切成等大的 Region，按停顿目标（默认 200 ms）优先回收垃圾最多的 Region；ZGC 几乎所有阶段都并发，停顿极低。G1 过程：Young GC（STW 复制）→ 老年代占用到阈值后并发标记（初始标记、并发标记、最终标记、清理）→ Mixed GC 顺带回收部分老年代 Region → 跟不上时退化成 Full GC。

→ 详见 `GC.md` 第 3 题（含 CMS / G1 对比表）

### 1.4 并发标记时用户线程改了引用，怎么防止漏标？（SATB / 增量更新）
来源：`ML-BD-Q066`（百度 2 篇）

**30 秒版：** 三色标记里，漏标要同时满足两个条件：黑色对象新指向了白色对象，并且灰色对象到这个白色对象的引用全断了。CMS 用增量更新，记下黑色对象新增的引用，最后重扫；G1 用 SATB，记下被删掉的旧引用，按标记开始时的快照算存活，代价是多留一些浮动垃圾。

→ 详见 `GC.md` 常见追问第 1 条

### 1.5 ZGC 怎么让回收和应用线程并发执行？
来源：`ML-BYTE-Q094`（字节 1 篇）

**30 秒版：** ZGC 连移动对象都和用户线程并发。靠两样：染色指针把标记状态记在引用的几个位上；读屏障在用户线程每次加载引用时检查颜色，对象被移走了就顺手改成新地址。只剩扫描根这类很短的 STW，停顿基本不随堆大小增长。JDK 21 引入分代 ZGC（要加 `-XX:+ZGenerational`），JDK 23 起默认分代。

→ 详见 `GC.md` 第 4 题

### 1.6 STW 是什么？GC 一定要 STW 吗？
来源：`ML-BYTE-Q095`（字节 1 篇）

**30 秒版：** STW 是 GC 时暂停所有用户线程，因为枚举 GC Roots 等关键阶段引用关系不能变。现代收集器把大部分工作做成并发，只留很短的停顿：CMS、G1 做到标记并发，ZGC 连整理也并发。所以准确说法是：主流收集器都还有 STW，但可以压到很短。线程要先跑到安全点才能停。

→ 详见 `GC.md` 第 5 题

### 1.7 强、软、弱、虚引用分别什么时候回收？
来源：`ML-TX-Q079`（腾讯 1 篇）

**30 秒版：** 强引用只要可达就不回收；软引用内存不够时才回收，适合做缓存；弱引用下次 GC 就回收，`ThreadLocalMap` 的 key 就是弱引用；虚引用不影响回收，只用来在对象被回收后收到通知，`DirectByteBuffer` 靠它（Cleaner）释放堆外内存。

→ 详见 `GC.md` 第 6 题

---

## 2. OOM、内存泄漏、Full GC 频繁、线上排查（合计 33）
<a id="jvm-tuning"></a><!-- topic: jvm-tuning -->

> 排查题先说一句："我没有线上调优经验，下面是我的排查思路。"不要编经历。

### 2.1 内存泄漏和 OOM 的区别？有 GC 为什么还会泄漏？常见场景？
来源：`ML-BYTE-Q096` + `ML-BYTE-U08`（字节累计 4 篇）、`ML-TX-Q078`（腾讯 1 篇）

**30 秒版：** OOM 是结果，申请内存时不够了；泄漏是原因之一，对象没用了但还被引用着，GC 认为它可达所以不回收。GC 只回收不可达对象，回收不了"可达但没用"的，所以有 GC 也会泄漏。常见场景：静态 Map 只放不删、线程池里 `ThreadLocal` 用完不 `remove()`、监听器不注销、连接和流不关、动态生成类太多撑爆元空间。

→ 详见 `OOM与线上排查.md` 第 1 题

### 2.2 什么情况下会频繁 Full GC？线上 Full GC 频繁怎么排查？Full GC 很长怎么办？
来源：`ML-TX-Q080`（腾讯 8 篇）、`ML-BYTE-Q097`（字节 3 篇）、`ML-BD-Q068`（百度 2 篇）

**30 秒版：** 先用 `jstat -gcutil <pid> 1000` 和 GC 日志确认频率，重点看每次 Full GC 后老年代能不能降下来。降不下来，就是有东西一直活着，大概率泄漏，拿堆转储用 MAT 查；降得下来但很快涨满，是对象晋升太快或大对象太多，调大新生代、找出大对象改成分批。另外看日志里的 GC 原因：写着 `System.gc()` 就删掉显式调用，写着 Metadata 就查类加载。

→ 详见 `OOM与线上排查.md` 第 3 题（原因和修法对照表）

### 2.3 线上 OOM 怎么定位和优化？
来源：`ML-BYTE-Q099`（字节 2 篇）

**30 秒版：** 四步。第一步看是哪种 OOM：heap space、Metaspace、Direct buffer memory、unable to create native thread，方向完全不同。第二步拿证据：事先配 `-XX:+HeapDumpOnOutOfMemoryError`（JDK 21 默认是关的，实测），或者 `jcmd <pid> GC.heap_dump`，先把机器从负载均衡摘掉。第三步用 MAT 看 Dominator Tree，再看可疑对象到 GC Roots 的路径，找到是谁一直引用着它。第四步修代码；确实需要那么多内存才加内存，别一上来就调大 `-Xmx`。

→ 详见 `OOM与线上排查.md` 第 2 题

### 2.4 JVM/GC 问题怎么排查和调优？常用命令？有没有调优经验？
来源：`ML-BD-Q067`（百度 5 篇）、`ML-TX-Q081`（腾讯 3 篇）

**30 秒版：** 命令按问题分：`jps` 找进程；`jstat -gcutil` 看 GC；`jstack` 或 `jcmd Thread.print` 看线程卡在哪；`jmap -histo` 按类看对象；`jcmd GC.heap_dump` 转储；开 NMT 后 `jcmd VM.native_memory` 看堆外；`jcmd JFR.start` 低开销采样。调优经验没有就直说，然后讲做法：先定目标（延迟还是吞吐）、开 GC 日志、压测看停顿分布和 Full GC 次数，每次只改一个参数对比。

→ 详见 `OOM与线上排查.md` 第 7 题、常见追问"有没有调优经验"

### 2.5 GC 只停了 10 ms，系统却卡了 10 s，怎么排查？
来源：`ML-BYTE-Q098`（字节 2 篇）

**30 秒版：** 不要只看 GC 停顿。三个方向：一是等安全点太久，有线程在跑长循环迟迟到不了安全点，这段不算在 GC 时间里，用 `-Xlog:safepoint` 看；二是机器问题，swap、容器 CPU 被限流、磁盘 IO 卡住，GC 日志里 real 远大于 user+sys 就是在等 CPU 或 IO；三是根本不是 GC，是锁竞争、连接池耗尽或下游慢，多抓几次 `jstack` 看线程卡在哪。

→ 详见 `OOM与线上排查.md` 第 4 题

### 2.6 堆外内存持续增长怎么定位？
来源：`ML-BYTE-Q100`（字节 1 篇）

**30 秒版：** 现象是堆监控正常但进程 RSS 一直涨，最后被 OOM Kill。启动加 `-XX:NativeMemoryTracking=summary`，隔一段时间 `jcmd <pid> VM.native_memory summary` 对比哪类在涨；`DirectByteBuffer` 的用量看 JMX 的 direct 缓冲池；Netty 开泄漏检测。NMT 里看不出来的，多半是 JNI 或第三方 native 库自己 malloc 的，用 `pmap` 加 async-profiler 追。

→ 详见 `OOM与线上排查.md` 第 5 题

### 2.7 栈溢出的常见情况？
来源：`ML-BYTE-Q101`（字节 1 篇）

**30 秒版：** 递归没有终止条件或者太深；对象互相引用，`toString`、`equals`、`hashCode` 或 JSON 序列化来回调用，比如 JPA 双向关联实体直接交给 Jackson。修法是递归改迭代、序列化时断开一边（`@JsonIgnore` 或返回 DTO），调大 `-Xss` 只能治标。

→ 详见 `OOM与线上排查.md` 第 6 题

### 2.8 （网页改写）Kafka 可靠性和 JVM 故障排查分别要收集什么证据？
来源：`WEB-BYTE-180-Q02`（字节网页 1 篇）。这里只答 JVM 部分，Kafka 部分见 `notes/分布式/MQ作用与Kafka高性能.md`。

**30 秒版：** JVM 这边要四样：GC 日志（`-Xlog:gc*`，看频率、停顿、原因）、线程栈（`jstack` 隔几秒抓 3 次，看是不是一直卡在同一处）、堆转储（OOM 或泄漏时）、本地内存（NMT，堆外问题）。想要一段时间内的整体画像就开 JFR。

---

## 3. 运行时数据区 / 对象创建 / JNI（合计 24）
<a id="jvm-memory"></a><!-- topic: jvm-memory -->

### 3.1 JVM 运行时内存怎么划分？分别存什么？哪些线程共享、哪些独占？
来源：`ML-TX-Q074`（腾讯 8 篇）、`QB-BYTE-054` + `ML-BYTE-U07`（字节累计 6 篇）、`ML-BD-Q069`（百度 3 篇）

**30 秒版：** 线程独占三块：程序计数器（执行到哪条字节码，唯一不会 OOM 的区域）、虚拟机栈（每次方法调用一个栈帧，放局部变量表、操作数栈）、本地方法栈（给 native 方法用，HotSpot 和虚拟机栈合在一起）。线程共享两块：堆（几乎所有对象，JDK 7 起字符串常量池也在堆里）、方法区（类元数据和运行时常量池，JDK 8 起用元空间实现，放在本地内存）。另外还有不归 GC 管的直接内存。

→ 详见 `运行时数据区与对象.md` 第 1 题（含每块会报什么错）

### 3.2 `new User()` 时发生了什么？对象创建步骤和生命周期？
来源：`ML-BYTE-Q091`（字节 2 篇）、`ML-BD-Q071`（百度 1 篇，问"类加载流程"）

**30 秒版：** 五步。类加载检查，没加载就先走类加载（见 5.1）；在堆上分配内存，每个线程先在自己的 TLAB 里分配，不用加锁；把字段清零；设置对象头（Mark Word 存哈希、分代年龄、锁状态，加类型指针）；执行构造方法。生命周期接着讲：在 Eden 分配 → Minor GC 活下来进 Survivor → 年龄到了进老年代 → 不可达后被回收。补一句：逃逸分析后不逃出方法的对象可以被标量替换，不在堆上创建。

→ 详见 `运行时数据区与对象.md` 第 4 题

### 3.3 `class TreeNode { String name; int value; }` 一个对象占多少内存？
来源：`ML-TX-Q060`（腾讯 1 篇）

**30 秒版：** 64 位 JVM 默认开压缩指针时是 24 字节：对象头 12（Mark Word 8 + 类型指针 4）+ int 4 + String 引用 4 = 20，按 8 字节对齐到 24。name 指向的 String 对象另算。已用 JOL 在 JDK 21 上实测。

→ 详见 `运行时数据区与对象.md` 第 5 题

### 3.4 为什么区分虚拟机栈和本地方法栈？本地方法栈执行什么？Java 嵌入了 C/C++ 吗？
来源：`ML-TX-Q075`（腾讯 1 篇）

**30 秒版：** native 方法不执行字节码，用的是 C 的调用约定，栈帧格式不同，所以规范分成两块；HotSpot 实现时合成了一个。JDK 大量用 C/C++ 写，HotSpot 本身、`System.arraycopy`、底层 IO 都是，Java 通过 JNI 调用；JDK 22 起有正式的 FFM API（JEP 454）可以替代 JNI。

→ 详见 `运行时数据区与对象.md` 第 2 题

### 3.5 Native 方法（JNI）在 JVM 里怎么运行？
来源：`ML-BYTE-Q104`（字节 1 篇）

**30 秒版：** 声明为 `native` 的方法没有字节码，JVM 在第一次调用时按命名规则（或 `RegisterNatives` 注册的表）找到动态库里的 C 函数，调用时切到本地方法栈执行，参数和返回值通过 JNI 接口转换。native 代码持有的 Java 对象引用叫 JNI 引用，也算 GC Roots。native 里自己 malloc 的内存不归 GC 管，泄漏了只能靠 NMT 之外的工具查。

### 3.6 JDK 8 为什么把永久代换成元空间？解决了什么问题？
来源：`ML-TX-Q076`（腾讯 1 篇）

**30 秒版：** 永久代在堆里，大小要用 `MaxPermSize` 预先设死，类多的应用（大量动态代理、CGLIB、脚本引擎）容易 `PermGen space` OOM，又很难估准。元空间放到本地内存，默认上限只受机器内存限制。另一个动机是和没有永久代的 JRockit 合并（JEP 122）。字符串常量池和静态变量在堆里，不在元空间。

→ 详见 `运行时数据区与对象.md` 第 3 题

### 3.7 堆外内存是什么？Java 程序是怎么跑在操作系统上的？
来源：`ML-BD-Q070`（百度 1 篇）

**30 秒版：** JVM 就是一个普通进程，堆、元空间、线程栈、JIT 代码缓存、直接内存都是向操作系统申请的虚拟内存。堆外内存是不归 GC 管的那部分，最常见的是 `DirectByteBuffer`，好处是 IO 时少一次拷贝，坏处是泄漏不容易发现。所以进程 RSS 经常明显大于 `-Xmx`，容器里只按 `-Xmx` 设上限容易被 OOM Kill。

→ 详见 `运行时数据区与对象.md` 第 6 题

---

## 4. JIT / GraalVM 原生镜像 / AOT（合计 4，只有字节问过）
<a id="jvm-jit"></a><!-- topic: jvm-jit -->

> 这一节没有单独的详细笔记，答案写全一点。JIT 相关默认值在 OpenJDK 21.0.13 上用 `-XX:+PrintFlagsFinal` 实测。

### 4.1 JIT 和分层编译怎么平衡启动速度和运行性能？
来源：`ML-BYTE-Q102`（字节 1 篇）

**30 秒版：** 刚启动时代码先由解释器执行，启动快但跑得慢；方法被调用得多了（热点代码），JIT 把它编译成本地机器码。分层编译（JDK 8 起默认开，实测 `TieredCompilation=true`）把这件事分成几档：先用 C1 快速编译，同时收集运行数据（哪个分支常走、实际是什么类型）；更热以后用 C2 根据这些数据做激进优化，比如内联、逃逸分析。这样启动阶段很快就有 C1 代码可用，长期运行又能拿到 C2 的峰值性能。

**展开：**
- 档位：0 解释执行；1、2、3 是 C1（3 带完整采样）；4 是 C2。实测 `TieredStopAtLevel=4`。
- 门槛（实测默认值）：调用约 200 次进 3 档（`Tier3InvocationThreshold=200`），约 5000 次进 4 档（`Tier4InvocationThreshold=5000`）。实际判断还会算循环回边次数，不是单看调用次数。
- **去优化**：C2 的优化建立在假设上（比如"这里只出现过一种类型"）。假设被打破，JVM 会丢掉这段编译代码退回解释执行，以后再重新编译。
- 代码缓存：编译出的机器码放在 Code Cache，本机默认上限 240 MB（`ReservedCodeCacheSize=251658240`，实测，按机器自动调整）。满了 JIT 会停，性能突然下降。
- 预热问题：刚发布的实例还在解释执行，接了全量流量会慢一阵。常见做法是先灰度、少量流量预热。

### 4.2 GraalVM 原生镜像相比 JVM 有什么优势？适合什么场景？
来源：`ML-BYTE-Q103`（字节 1 篇）

**30 秒版：** 原生镜像在构建时就从 `main` 出发做静态分析，把用到的代码提前编译成一个可执行文件（AOT）。好处是启动极快、内存占用小、没有 JIT 预热，适合 Serverless、命令行工具、需要快速扩容的小服务。代价是"封闭世界"：反射、动态代理、资源文件要提前声明，类路径构建后不能变；构建很慢；长期运行的服务峰值吞吐一般不如 JIT（JIT 能根据运行数据优化）。

**展开：**
- Spring 官方文档原话：静态分析从 `main` 入口在构建时进行；GraalVM 不知道代码里的动态元素，反射、资源、序列化、动态代理都要告诉它；没有懒加载，可执行文件里的东西启动时全部加载进内存。
- "峰值吞吐不如 JIT"是常见结论，具体差距随应用和 GraalVM 版本变化，待核实，面试说"一般"即可。

### 4.3 Spring Boot 3 的 AOT 编译和 GraalVM 是什么关系？
来源：`ML-BYTE-Q113`（字节 1 篇）

**30 秒版：** GraalVM 只能看到静态的代码，而 Spring 的很多东西是运行时动态决定的（扫描 `@Configuration`、按条件创建 Bean、生成代理）。Spring AOT 在构建时先把应用启动到"Bean 定义都确定了"这一步（不创建 Bean 实例），把结果生成成 Java 源码，同时生成 GraalVM 需要的反射、代理等提示文件。GraalVM 再拿这些去编译原生镜像。所以 Spring AOT 是给原生镜像铺路的那一步；它也可以单独在 JVM 上用（`-Dspring.aot.enabled=true`），能加快启动。

**展开：**
- 生成物：Java 源码、字节码（动态代理等）、`META-INF/native-image/{groupId}/{artifactId}/` 下的提示文件（reflect-config.json 等）。Maven 生成在 `target/spring-aot/main/sources`。Maven 用 `-Pnative` 打包。
- 限制：类路径构建时固定；Bean 在运行时不能变，所以 `@Profile` 有限制，`@ConditionalOnProperty` 和 `.enabled` 这类开关属性不支持。

### 4.4 （网页改写）虚拟线程和原生镜像应该怎么按工作负载评估收益？
来源：`WEB-BYTE-139-Q01`（字节网页 1 篇）

**30 秒版：** 两者解决的问题不同，要按负载类型判断。虚拟线程（JDK 21 正式，JEP 444）解决的是"大量请求在阻塞 IO 上等待、平台线程不够用"，适合 IO 密集、高并发的服务；CPU 密集型任务用了没收益。原生镜像解决的是启动和内存，适合短生命周期、频繁扩缩容的场景；长期运行、追求峰值吞吐的服务用 JIT 更好。评估方法都一样：用真实流量模型压测，对比吞吐、P99、内存和启动时间，不要凭感觉上。
- 虚拟线程的坑：JDK 21 里在 `synchronized` 块里阻塞会把虚拟线程"钉"在载体线程上（pinning），JDK 24 的 JEP 491 才解决；`ThreadLocal` 在海量虚拟线程下内存开销大。

---

## 5. 类加载与双亲委派（合计 3）
<a id="jvm-classload"></a><!-- topic: jvm-classload -->

> 这一节也没有单独的详细笔记。类加载器层级在 JDK 21 上实测。

### 5.1 类加载流程是怎样的？（`new User()` 时类是怎么加载的）
来源：`ML-BD-Q071`（百度 1 篇）

**30 秒版：** 加载 → 链接（验证、准备、解析）→ 初始化。加载是读 class 字节流，在方法区生成类的元数据、在堆里生成 Class 对象；验证检查字节码合法；准备给静态变量分配内存并设零值（`static final` 的编译期常量直接赋值）；解析把符号引用换成直接引用；初始化执行 `<clinit>`，也就是静态变量赋值和静态代码块。`new`、访问静态成员、反射、子类初始化、启动主类都会触发初始化。

### 5.2 类加载器怎么按双亲委派查找类？为什么这么设计？怎么打破？
来源：`QB-BYTE-053`（字节 1 篇）

**30 秒版：** 类加载器收到请求，先看自己加载过没有，没有就交给父加载器，父加载器找不到才自己找。JDK 9 起三层：启动类加载器（加载 `java.lang` 等核心类，Java 里拿到的是 null）→ 平台类加载器（替代了原来的扩展类加载器）→ 应用类加载器（加载 classpath）。好处是核心类只会被启动类加载器加载，自己写一个 `java.lang.String` 冒充不了，也不会重复加载。打破的例子：JDBC 用线程上下文类加载器让 JDK 里的代码加载应用里的驱动；Tomcat 每个 Web 应用一个类加载器，隔离不同版本的依赖。

**展开：**
- 实测（OpenJDK 21.0.13）：应用类的加载器是 `ClassLoaders$AppClassLoader`，父亲是 `ClassLoaders$PlatformClassLoader`，再往上是 null（启动类加载器）；`String` 的加载器是 null；`java.sql.Connection` 的加载器是平台类加载器。这正好说明 JDBC 为什么要打破委派：`java.sql` 在平台类加载器里，看不到应用 classpath 上的驱动。
- 实现位置：`java.lang.ClassLoader#loadClass` 里先 `findLoadedClass`，再 `parent.loadClass`，都找不到才调 `findClass`。自定义类加载器一般重写 `findClass`，想打破委派才重写 `loadClass`。

### 5.3 Spring Boot 是怎么加载外部依赖的？（类加载器角度）
来源：`ML-TX-Q091`（腾讯 1 篇）

**30 秒版：** Spring Boot 打出来的 fat jar 里，依赖是一个个嵌套 jar，放在 `BOOT-INF/lib/`，标准的应用类加载器读不了 jar 里的 jar。所以 jar 的 `Main-Class` 不是你的启动类，而是 Spring Boot 的 `JarLauncher`：它先创建一个能读嵌套 jar 的类加载器，再用这个加载器去加载 `Start-Class`（你的启动类）并调用它的 `main`。

**展开：**
- 类名随版本变了：Spring Boot 3.2 起是 `org.springframework.boot.loader.launch.JarLauncher` 和 `LaunchedClassLoader`；3.1 及以前是 `org.springframework.boot.loader.JarLauncher` 和 `LaunchedURLClassLoader`。StreamHub 用 Boot 4.2.1，按版本应属于新的这套（4.x 的类名没有单独核对，待核实）。已对照 Maven Central 上 `spring-boot-loader` 3.1.12 和 3.2.0 的 jar 内容确认。
- 如果面试官问的是"依赖怎么被加载成 Bean"，那是自动配置的问题，见 `notes/Spring/`。

---

## 6. 相关：JDK 版本与 JDK / JRE / JVM（Java基础 #10，合计 5）
<a id="jb-jdk"></a><!-- topic: jb-jdk -->

### 6.1 常用 JDK 版本？JDK 8 和 17 的差异和主要更新？
来源：`EXP-006-Q11`（字节原题："团队使用哪个 JDK 版本？JDK 8 与 17 的差异及主要更新有哪些？"）、`ML-BYTE-Q045`（字节 1 篇）

**30 秒版：** 我用的是 JDK 21（LTS）。8 到 17 的主要变化按"写代码"和"运行时"两类说。写代码：`var`（10）、switch 表达式（14）、文本块（15）、record 和 `instanceof` 模式匹配（16）、sealed 类（17）。运行时：模块化（9）、默认收集器换成 G1（9）、ZGC 可用于生产（15）、CMS 删除（14）。到 21 又加了虚拟线程、switch 模式匹配、record 模式、有序集合 `SequencedCollection`、分代 ZGC。

- 版本号对应的 JEP：var JEP 286、switch 表达式 JEP 361、文本块 JEP 378、record JEP 395、instanceof 模式匹配 JEP 394、sealed JEP 409、ZGC 生产可用 JEP 377、虚拟线程 JEP 444、switch 模式匹配 JEP 441、record 模式 JEP 440、有序集合 JEP 431。

### 6.2 项目为什么选 JDK 17/21 和 Spring Boot 3？兼容性和商用考量？
来源：`ML-TX-Q054`（腾讯 2 篇）

**30 秒版：** Spring Boot 3 要求至少 JDK 17，新项目没有历史包袱，就直接用当时最新的 LTS，也就是 21。LTS 有长期的安全更新；用的是 OpenJDK 构建，没有商用授权问题。老项目停在 8 的主要原因是依赖不兼容（javax 改名 jakarta、模块化后反射访问受限），升级成本高。

- 接回项目：StreamHub 是 JDK 21 + Spring Boot 4.2.1（Boot 4 要求至少 17）。**用了虚拟线程**：api、worker、transcoder 的 `application.yml` 都开了 `spring.threads.virtual.enabled=true`；读 FFmpeg 的 stderr 用 `Thread.startVirtualThread`（`Ffmpeg.run`）。还用了 record（配置类、事件、DTO）。没用原生镜像。
- 能主动说的坑：JDK 21 的虚拟线程在 `synchronized` 里阻塞会 pinning（JDK 24 的 JEP 491 才解决）。worker 里有两个 `synchronized` 的定时方法里面要查 Redis / MySQL（`LikeSlots.refresh`、`HeatWorker.scanCountChanges`），定时任务开了虚拟线程后会在这里 pin 住载体线程。它们是低频定时任务，影响应该很小，但没验证过。

### 6.3 JDK、JRE、JVM 的关系？
来源：`ML-BYTE-Q050`（字节 1 篇）

**30 秒版：** JVM 负责执行字节码；JRE = JVM + 核心类库，能运行 Java 程序；JDK = JRE + 开发工具（`javac`、`jcmd`、`jstack` 等），能开发和排查。JDK 9 模块化以后可以用 `jlink` 按需裁剪运行时，现在一般直接装 JDK 或用裁剪后的镜像。

---

## 7. 泛问：JVM 了解吗？
来源：`ML-BYTE-Q273`（字节 1 篇，原文写作"JEV"）

**30 秒版：** 用一张地图回答，然后把主动权交给面试官："JVM 我从四块了解：内存区域（堆、栈、元空间，哪些线程共享）、垃圾回收（可达性分析、分代、G1 和 ZGC）、类加载（双亲委派）、执行引擎（解释器加 JIT 分层编译）。线上排查方面知道 jstat、jstack、堆转储和 MAT 的用法。您想从哪块深入？"然后把对方引向你背得最熟的 GC 和内存区域。

---

## 接回我的项目

- **StreamHub 转码控制内存靠限制并发，不靠调 JVM**：FFmpeg 是外部进程，内存不在 JVM 堆里，用 `Semaphore` 限制同时运行的数量（默认 = CPU 核数），进程超时 10 分钟，容器限 2 核 / 2 GB。被问"怎么防 OOM"或"堆外内存"时用这个举例。细节见 `运行时数据区与对象.md`、`OOM与线上排查.md` 的"接回我的项目"。
- StreamHub 用 JDK 21 默认的 G1，没调过 GC 参数，没配堆转储和 GC 日志，没有线上 OOM 经历，没用原生镜像。用了虚拟线程（见 6.2）。这些都如实说。

---

## 出处

- 频率和原始问法：`index/topics.md`、`index/topics-detail.md` 的 `#jvm-gc`、`#jvm-tuning`、`#jvm-memory`、`#jvm-jit`、`#jvm-classload`、`#jb-jdk`、`#ot-misc-ml-byte-q273`
- 实测（OpenJDK 21.0.13）：`java -XX:+PrintFlagsFinal -version`（TieredCompilation、TieredStopAtLevel、Tier3InvocationThreshold、Tier4InvocationThreshold、ReservedCodeCacheSize）；一个打印 `getClassLoader()` 和 `getParent()` 链的小程序（类加载器层级）
- Spring Boot loader 类名：Maven Central `org.springframework.boot:spring-boot-loader` 3.1.12 与 3.2.0 的 jar 文件列表
- Spring 官方文档：
  - Introducing GraalVM Native Images：https://docs.spring.io/spring-boot/reference/packaging/native-image/introducing-graalvm-native-images.html
  - Ahead-of-Time Processing With the JVM（`-Dspring.aot.enabled=true`、限制）：https://docs.spring.io/spring-boot/reference/packaging/aot.html
- JEP：454 FFM API（JDK 22）https://openjdk.org/jeps/454 ；444 虚拟线程；491 虚拟线程 synchronized 不再 pinning（JDK 24）；122 移除永久代；其余 GC 相关 JEP 见 `GC.md`
- 项目：StreamHub（main 278965b）的 `pom.xml`（Java 21、Spring Boot 4.2.1）；`streamhub-api` / `streamhub-worker` / `streamhub-transcoder` 的 `application.yml`（`spring.threads.virtual.enabled: true`）；`streamhub-transcoder/.../Ffmpeg.java`（`Thread.startVirtualThread`）；`streamhub-worker/.../LikeSlots.java`、`HeatWorker.java`（`synchronized` 定时方法）
- 待核实：原生镜像与 JIT 峰值吞吐的具体差距；6.1 里各特性的 JEP 编号是凭记忆写的，背之前可以对一下 openjdk.org/jeps
