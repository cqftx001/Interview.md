# GC：对象存活判定、回收算法、收集器

- 对应知识点：`index/topics.md` JVM #1「GC：对象存活判定、回收算法、收集器（G1/CMS/ZGC）、STW」
- 频率：合计 34 / 原题场次 1（字节面灵 13、腾讯 11、百度 9）。腾讯 `ML-TX-Q077` 一题就有 10 篇
- 最后更新：2026-12-17
- 适用版本：JDK 21（HotSpot）。默认参数在 OpenJDK 21.0.13 上用 `-XX:+PrintFlagsFinal` 实测

---

## 面试题与回答

### 1. Java 的垃圾回收是怎么实现的？怎么判断对象是垃圾？为什么不用引用计数？

**30 秒版：** HotSpot 用**可达性分析**：从一组 GC Roots 出发沿引用往下找，找不到的对象就是垃圾。不用引用计数是因为它解决不了循环引用：A 引用 B、B 引用 A，两个都没人用了，计数却都不为 0。找到垃圾以后，按分代用不同的算法回收：新生代用复制，老年代用标记-清除或标记-整理。

**GC Roots 有哪些：**
- 各线程栈帧里的局部变量和参数
- 类的静态变量
- 常量池里的引用（比如字符串常量）
- JNI 引用（native 代码持有的对象）
- 被 `synchronized` 锁住的对象
- JVM 内部引用（Class 对象、常驻异常对象、系统类加载器等）

### 2. 有哪些回收算法？各自的取舍

| 算法 | 做法 | 优点 | 缺点 | 用在 |
|---|---|---|---|---|
| 标记-清除 | 标记存活对象，清掉其余的 | 简单、不移动对象 | 产生内存碎片，大对象可能放不下 | 老 CMS 的老年代 |
| 复制 | 把存活对象复制到另一块空区域，原区域整块清空 | 没有碎片，存活少的时候非常快 | 要浪费一部分空间当"另一块" | 新生代（Eden + 两个 Survivor） |
| 标记-整理 | 标记后把存活对象往一端挪，再清掉边界外的 | 没有碎片、不浪费空间 | 移动对象成本高，要更新所有引用 | 老年代 |

**分代：** 大多数对象朝生夕死，所以把堆分成新生代和老年代。新生代分 Eden 和两个 Survivor，对象在 Eden 分配；Minor GC 时把存活的复制到一个 Survivor，每熬过一次年龄加 1，到阈值后晋升老年代。实测 JDK 21 默认 `MaxTenuringThreshold = 15`（对象头里年龄只有 4 位，最大就是 15）。大对象和 Survivor 放不下的对象会直接进老年代。

### 3. 常见垃圾收集器有哪些？CMS 和 G1 有什么区别？G1 的工作过程？（字节 4 篇、百度 2 篇）

**30 秒版：** 按时代分：Serial / Parallel 是"停下来整体回收"，追求吞吐；CMS 第一次让老年代标记和用户线程并发，但已经在 JDK 14 删除；G1 是 JDK 9 起服务器的默认收集器，把堆切成很多 Region，按"可预期停顿时间"挑最值得回收的 Region；ZGC 追求极低停顿，几乎所有阶段都和用户线程并发。

**G1 关键点：**
- 堆被切成大小相等的 Region（实测本机 `G1HeapRegionSize = 2 MB`，由 JVM 按堆大小自动定）。每个 Region 动态扮演 Eden、Survivor、Old 或 Humongous（存放超过半个 Region 的大对象）。
- 停顿目标 `MaxGCPauseMillis` 默认 200 ms（实测）。G1 会在每次回收时估算回收哪些 Region 能在目标内拿到最多空间，所以叫 Garbage-First。
- 过程：
  1. **Young GC**：STW，回收所有 Eden 和 Survivor Region，复制存活对象。
  2. **并发标记**：老年代占用超过阈值（`InitiatingHeapOccupancyPercent` 默认 45，实测；运行中 G1 还会自适应调整这个阈值，起始版本待核实）时启动，依次是初始标记（借 Young GC 的停顿）→ 并发标记 → 最终标记（STW）→ 清理。
  3. **Mixed GC**：在回收年轻代的同时，挑一部分垃圾最多的老年代 Region 一起回收。
  4. 如果回收速度跟不上分配速度，会退化成 **Full GC**，这时就很慢了，线上要避免。

**CMS 和 G1 对比：**

| | CMS | G1 |
|---|---|---|
| 管哪里 | 只管老年代（要配 ParNew 回收新生代） | 整个堆 |
| 内存布局 | 连续的新生代和老年代 | Region |
| 算法 | 标记-清除，有碎片 | 整体是标记-整理，Region 之间是复制，碎片少 |
| 停顿 | 不可预测 | 可以设停顿目标 |
| 并发标记漏标的处理 | 增量更新 | SATB（开始时快照） |
| 现状 | JDK 14 删除（JEP 363） | JDK 9 起成为服务器默认（JEP 248） |

### 4. ZGC 怎么做到回收和应用线程并发执行？（字节 1 篇）

**回答：**
- ZGC 连"移动对象"这一步都和用户线程并发执行。难点在于对象被挪走以后，用户线程手里拿的还是旧地址。
- 它靠两样东西解决：
  - **染色指针**：把标记状态记在引用（指针）本身的几个位上，不用去改对象头。
  - **读屏障**：用户线程每次从堆里加载一个引用时，都先检查这个指针的颜色。如果对象已经被移走了，就顺手修正成新地址（"自愈"）。
- 结果是只剩很短的 STW 阶段（主要是扫描根），停顿时间基本不随堆大小增长。
- 版本：分代 ZGC 在 JDK 21 加入（JEP 439），需要 `-XX:+UseZGC -XX:+ZGenerational` 开启；JDK 23 起变成 ZGC 的默认模式（JEP 474）。实测 JDK 21 默认 `ZGenerational = false`。

### 5. STW 是什么？GC 一定要 STW 吗？（字节 1 篇）

**回答：** STW（Stop The World）是 GC 时暂停所有用户线程。必须停是因为枚举 GC Roots 和处理某些关键阶段时，引用关系不能变，否则会漏标或错标。现代收集器的思路是把大部分工作做成并发，只在根扫描、最终标记这类短阶段停一下：CMS 和 G1 做到了标记阶段并发，ZGC 连整理阶段都并发了。所以准确的说法是：**目前主流收集器都还有 STW，但时间可以压到很短**。

线程不是想停就停的，要先跑到**安全点**（比如方法调用、循环回边）才停下。这一点在排查"GC 很短但系统卡很久"的问题时很重要，见 [OOM 与线上排查](OOM与线上排查.md)。

### 6. 强、软、弱、虚引用分别什么时候被回收？（腾讯 1 篇）

| 引用 | 什么时候回收 | 典型用途 |
|---|---|---|
| 强引用 | 只要还可达就不回收 | 普通 `new` |
| 软引用 `SoftReference` | 内存不够时才回收 | 内存敏感的缓存 |
| 弱引用 `WeakReference` | 下一次 GC 就回收 | `WeakHashMap`、`ThreadLocalMap` 的 key |
| 虚引用 `PhantomReference` | 不影响回收，只用来在对象被回收后收到通知 | `DirectByteBuffer` 的堆外内存释放（Cleaner） |

`ThreadLocal` 的泄漏问题就跟这里有关，见 `4_八股` 的 J13。

---

## 常见追问

### 并发标记时用户线程改了引用，怎么防止漏标？
用三色标记来讲：白色是还没访问的，灰色是自己访问了但引用的对象还没扫完的，黑色是全部扫完的。漏标必须同时满足两个条件：黑色对象新指向了一个白色对象，并且所有灰色对象到这个白色对象的引用都断了。破坏其中任何一个条件就行：
- **增量更新**（CMS）：破坏第一个条件。记下黑色对象新增的引用，最后重新扫一遍。
- **SATB**（G1）：破坏第二个条件。记下被删掉的旧引用，按"标记开始那一刻的快照"来算存活。代价是会多留一些本该回收的浮动垃圾。

### 怎么选收集器？
- 默认的 G1 适合大多数服务端应用：堆从几 GB 到几十 GB，能接受一两百毫秒停顿。
- 堆很大、对延迟很敏感（P99 要求在毫秒级）时选 ZGC，代价是吞吐略低、更吃 CPU。
- 小堆、单核或者客户端用 Serial；离线批处理、只看吞吐用 Parallel。
- 实测 JDK 21 在这台机器上 `UseG1GC = true`。按官方文档，"服务器级机器"（至少 2 个处理器且至少 1792 MB 内存）默认 G1，否则默认 Serial。

### Minor GC、Major GC、Full GC 的区别？
Minor GC 只回收新生代；Full GC 回收整个堆和元空间；Major GC 这个说法不统一，有人指老年代回收，有人当成 Full GC 的同义词。面试时先说清自己指的是哪个。

---

## 接回我的项目

无，不硬套。两个项目都没有做过 GC 调优，也没有改过收集器参数，跑的都是 JDK 21 的默认 G1。被问到时就说用的是默认配置，再讲自己会怎么验证：打开 GC 日志，压测时看停顿分布。

---

## 出处

- Oracle《Java SE 21 HotSpot GC Tuning Guide · Ergonomics》（默认收集器选择、服务器级机器定义）：https://docs.oracle.com/en/java/javase/21/gctuning/ergonomics1.html
- JEP 248 Make G1 the Default Garbage Collector（JDK 9）：https://openjdk.org/jeps/248
- JEP 363 Remove the CMS Garbage Collector（JDK 14）：https://openjdk.org/jeps/363
- JEP 439 Generational ZGC（JDK 21）：https://openjdk.org/jeps/439
- JEP 474 ZGC: Generational Mode by Default（JDK 23）：https://openjdk.org/jeps/474
- 默认值：OpenJDK 21.0.13 `java -XX:+PrintFlagsFinal -version` 实测（MaxTenuringThreshold、G1HeapRegionSize、MaxGCPauseMillis、InitiatingHeapOccupancyPercent、UseG1GC、ZGenerational）
- 待核实：IHOP 自适应调整从哪个 JDK 版本开始（印象是 JDK 9）；ZGC 停顿时间的官方数字
