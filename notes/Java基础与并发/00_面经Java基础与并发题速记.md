# 面经里的 Java 基础与并发题速记（合计 ≥ 3 次的知识点全覆盖）

- 对应知识点：`index/topics.md` Java基础（13 个）和并发（14 个）分类里合计 ≥ 3 次的全部知识点，清单见 [00_知识点清单.md](00_知识点清单.md)。其中"JDK 版本新特性"已在 `notes/JVM/00_面经JVM题速记.md` 第 6 节，这里不重复
- 写法：每个知识点下，把面经里的不同问法按意思合并成几道题，每道题给 30 秒版。来源 ID 可以在 `index/topics-detail.md` 里查原文
- 最后更新：2026-12-20
- 适用版本：JDK 21（两个项目都是 JDK 21 + Spring Boot 3.3，没用虚拟线程）。HashMap / ConcurrentHashMap 的常量按 JDK 源码（`java.util.HashMap`、`java.util.concurrent.ConcurrentHashMap`）

> 用法：先看第 0 节的表。2026-12-17 自测里偏弱的是 DCL、ThreadLocal、AQS、wait/LongAdder，这几节写得更细，优先背。更细的推导看同目录的 `Java基础与并发.md`（J1–J13）。
>
> 说明：`EXP` 开头的是原题；`WEB-BYTE`、`ML-*`、`QB-BYTE` 是网页改写题，不是面试官原话。

---

## 0. 先看这张表

| # | 知识点 | 分类 | 合计 | 本篇 |
|---:|---|---|---:|---|
| 1 | HashMap 底层 | Java基础 | 38 | 1 |
| 2 | 线程池 | 并发 | 36 | 14 |
| 3 | ConcurrentHashMap | Java基础 | 25 | 2 |
| 4 | 并发安全综合（count++、转账审查） | 并发 | 20 | 15 |
| 5 | CAS | 并发 | 18 | 16 |
| 6 | synchronized 与 ReentrantLock | 并发 | 17 | 17 |
| 7 | volatile / JMM | 并发 | 14 | 18 |
| 8 | 语言对比 | Java基础 | 13 | 3 |
| 9 | ThreadLocal | 并发 | 13 | 19 |
| 10 | 虚拟线程 | 并发 | 11 | 20 |
| 11 | Java 锁分类 | 并发 | 11 | 21 |
| 12 | 常用集合 | Java基础 | 10 | 4 |
| 13 | 面向对象 | Java基础 | 10 | 5 |
| 14 | String / StringBuilder / StringBuffer | Java基础 | 9 | 6 |
| 15 | 反射 / 泛型 | Java基础 | 7 | 7 |
| 16 | AQS | 并发 | 7 | 22 |
| 17 | CompletableFuture | 并发 | 7 | 23 |
| 18 | 设计模式 | Java基础 | 6 | 8 |
| 19 | 本地缓存 Guava / Caffeine | Java基础 | 6 | 9 |
| 20 | 并发度控制（信号量等） | 并发 | 6 | 24 |
| 21 | 动态代理 | Java基础 | 5 | 10 |
| 22 | 线程安全单例（DCL） | 并发 | 5 | 25 |
| 23 | 值传递 | Java基础 | 4 | 11 |
| 24 | 请求合并 singleflight | 并发 | 4 | 26 |
| 25 | 基本类型与包装类 | Java基础 | 3 | 12 |
| 26 | 创建线程的方式 | 并发 | 3 | 27 |
| 27 | JDK 版本 | Java基础 | 5 | 见 JVM 速记第 6 节 |

---

# 一、Java 基础

<a id="jb-hashmap"></a><!-- topic: jb-hashmap -->
## 1. HashMap 底层（合计 38）

### 1.1 HashMap 底层结构？put 和 get 的流程？
来源：`EXP-001-Q13`、`EXP-006-Q15`（字节原题）、`ML-BD-Q043`（5 篇）、`ML-TX-Q062`、`QB-BYTE-052`（7 篇）

**30 秒版：** JDK 8 起是"数组 + 链表 + 红黑树"。put：先算 hash，`(h = key.hashCode()) ^ (h >>> 16)`，把高 16 位混进低位，让分布更均匀；再用 `(n - 1) & hash` 算下标。桶为空直接放；不为空就遍历，key 相等（hash 相等且 `equals`）就覆盖，否则尾插到链表；链表长度到 8 且数组长度 ≥ 64 时转红黑树。插入后 size 超过 `容量 × 负载因子`（默认 16 × 0.75 = 12）就扩容。get：同样算下标，比较桶里第一个节点，不是就按链表或红黑树查找。数组是懒加载的，第一次 put 才分配。

### 1.2 为什么用红黑树？为什么阈值是 8？退化阈值是多少？为什么不用别的树？
来源：`EXP-001-Q14`、`EXP-006-Q16`、`EXP-006-Q17`（字节原题）、`ML-BYTE-Q054`（3 篇）

**30 秒版：** 链表太长时查找退化成 O(n)，红黑树能保证 O(log n)，防止大量 hash 冲突（包括恶意构造的冲突）拖垮性能。阈值 8 是按泊松分布算的：负载因子 0.75 时，一个桶里有 8 个元素的概率约千万分之一，正常情况下几乎不会树化，红黑树节点占空间是普通节点的两倍左右，只在极端情况下才值得。红黑树节点数降到 6 退化回链表，8 和 6 之间留空档避免反复转换。数组长度小于 64 时优先扩容而不是树化，因为这时冲突多半是数组太小。不用 AVL 是因为它平衡更严格，插入删除旋转更多；红黑树是查找和修改的折中。

### 1.3 怎么扩容？为什么容量是 2 的幂？
来源：`ML-BYTE-Q056`、`ML-TX-Q063`（3 篇）、`WEB-BYTE-072-Q01`

**30 秒版：** 扩容成原来的 2 倍，把旧节点迁到新数组。容量是 2 的幂有两个好处：一是 `(n - 1) & hash` 等价于取模，位运算更快；二是迁移简单，每个节点要么留在原下标，要么移到"原下标 + 旧容量"，只要看 `hash & oldCap` 那一位是 0 还是 1，不用重新算 hash，链表也能按原顺序拆成两条。构造时传的容量会被向上取成 2 的幂。

### 1.4 怎么处理哈希冲突？哈希冲突有哪些解决方法？
来源：`ML-BYTE-Q055`、`ML-BD-Q047`、`QB-BYTE-071`

**30 秒版：** HashMap 用拉链法：同一个桶里的元素串成链表，太长转红黑树。其他方法：开放地址法（线性探测、二次探测，ThreadLocalMap 用的就是线性探测）、再哈希法（换一个哈希函数）、建公共溢出区。再加上扰动函数和合适的负载因子，从源头减少冲突。

### 1.5 JDK 7 和 8 的 HashMap 有什么区别？为什么线程不安全？JDK 7 为什么会死循环？
来源：`ML-BYTE-Q062`、`ML-TX-Q062`、`ML-BD-Q045`（3 篇）

**30 秒版：** 区别：JDK 7 是数组 + 链表，头插法，扩容时重新算每个元素的 hash；JDK 8 加了红黑树，改成尾插法，扩容时按高位拆分。线程不安全表现：两个线程同时 put 到同一个空桶，一个会覆盖另一个，丢数据；`size++` 不是原子操作，计数不准；扩容时并发读写可能读到不完整的结构。JDK 7 的死循环：两个线程同时扩容，头插法会把链表顺序反转，交错执行后可能形成环形链表，之后 get 到这个桶就无限循环。JDK 8 改尾插后不会成环，但仍然不是线程安全的。替代：`ConcurrentHashMap`；`Collections.synchronizedMap` 和 `Hashtable` 也安全，但整张表一把锁，并发差。

### 1.6 get 为什么是 O(1)？数组随机访问的过程？
来源：`ML-BYTE-Q060`

**30 秒版：** 算 hash 和下标是常数时间；数组在内存里连续，第 i 个元素地址 = 起始地址 + i × 元素大小，CPU 一次计算就能定位，不用遍历。只要冲突少，桶里只有一两个元素，整体就是 O(1)。最坏情况冲突严重时是 O(log n)（红黑树）。

### 1.7 手写 HashMap（put / get / remove / resize）
来源：`ML-BYTE-Q059`、`ML-TX-Q248`（腾讯 2 篇）

**30 秒版：** 写一个简化版就够：`Node<K,V>[] table`、`size`、`threshold`；`hash()` 做扰动；`put` 找桶 → 遍历链表覆盖或尾插 → `++size > threshold` 就 `resize()`；`resize` 新建 2 倍数组，逐个桶按 `hash & oldCap` 拆成高低两条链；`get` 和 `remove` 找到桶后遍历链表。注意 null key 放在下标 0，比较 key 时先比 hash 再用 `equals`。面试时说清楚"简化掉了红黑树"即可。

<a id="jb-chm"></a><!-- topic: jb-chm -->
## 2. ConcurrentHashMap（合计 25）

### 2.1 ConcurrentHashMap 怎么保证线程安全？加锁粒度是什么？JDK 7 到 8 怎么演进？
来源：`EXP-001-Q16`、`EXP-006-Q18`、`EXP-006-Q19`（字节原题）、`ML-BYTE-Q053`（5 篇）、`ML-TX-Q061`（4 篇）、`ML-BD-Q044`（5 篇）、`QB-BYTE-048`

**30 秒版：** JDK 7 是分段锁：整个表分成 16 个 Segment，每个 Segment 是一个带 ReentrantLock 的小哈希表，不同段可以并发写，并发度最多等于段数。JDK 8 去掉了 Segment，结构和 HashMap 一样是数组 + 链表 + 红黑树，锁粒度细到每个桶：桶为空时用 CAS 放入第一个节点，不加锁；桶不为空时用 `synchronized` 锁住桶的头节点再插入。读操作不加锁，节点的 `val` 和 `next` 都是 volatile，保证可见性。扩容时多个线程可以一起帮忙迁移，迁移完的桶放一个 `ForwardingNode` 标记，读到它就去新表查。另外它不允许 key 或 value 为 null，避免"get 返回 null 时分不清是没有还是值为 null"。

### 2.2 和 HashMap 的区别？HashMap 怎么变线程安全？
来源：`EXP-001-Q15`、`EXP-006-Q18`、`ML-BD-Q045`

**30 秒版：** HashMap 不安全、允许 null；ConcurrentHashMap 安全、不允许 null、复合操作要用它提供的原子方法（`putIfAbsent`、`computeIfAbsent`、`merge`），因为"先 get 再 put"即使每步安全，合起来也不是原子的。让 HashMap 安全：换成 ConcurrentHashMap（首选）、`Collections.synchronizedMap`、或者自己在外面加锁。

### 2.3 `size()` 精确吗？不同 JDK 下计数机制有什么差别？
来源：`ML-BYTE-Q061`、`WEB-BYTE-138-Q01`

**30 秒版：** 不保证精确，是一个估计值。JDK 8 用 `baseCount` 加一个 `CounterCell` 数组计数，思路和 `LongAdder` 一样：没有竞争时 CAS 改 `baseCount`；竞争时各线程分散到不同的 cell 上加，`size()` 时把 base 和所有 cell 加起来。加的过程中别的线程还在改，所以只是那一刻的近似值。JDK 7 是先不加锁统计几次，几次结果不一致再锁住所有段重新算。

<a id="jb-lang-compare"></a><!-- topic: jb-lang-compare -->
## 3. 语言对比（合计 13）

### 3.1 Java、Python、Go、C++ 对比？编译型和解释型区别？Java 跨平台原理？
来源：`ML-TX-Q220`（腾讯 6 篇）、`ML-BYTE-Q258`（4 篇）、`ML-BYTE-Q047`、`ML-TX-Q059`

**30 秒版：** 编译型（C++、Go）提前编译成目标平台的机器码，运行快，但换平台要重新编译；解释型（Python）边解释边执行，灵活但慢。Java 介于两者：先编译成字节码，由各平台的 JVM 执行，热点代码再由 JIT 编译成机器码，所以"一次编译到处运行"，性能接近编译型。对比几点：C++ 手动管理内存、性能最高；Java 有 GC、生态成熟，适合大型后端；Go 编译成单个二进制、协程轻量，适合云原生和高并发服务；Python 开发快、AI 生态好，但有 GIL，CPU 密集的多线程跑不满多核。

### 3.2 Python 和 Java 的内存管理有什么差异？
来源：`WEB-BYTE-147-Q01`

**30 秒版：** Python（CPython）主要靠引用计数，引用数归零立即回收，再用分代的循环垃圾回收器处理循环引用；Java 不用引用计数，靠可达性分析加分代回收，对象什么时候回收由 GC 决定。Python 对象都在堆上，小对象有专门的内存池；Java 有逃逸分析，部分对象可以不在堆上分配。

<a id="jb-collections"></a><!-- topic: jb-collections -->
## 4. 常用集合（合计 10）

### 4.1 Java 常用的集合有哪些？java.util 和 J.U.C 包分别有什么？
来源：`EXP-006-Q04`（字节原题）、`ML-BYTE-Q058`、`ML-TX-Q064`

**30 秒版：** 两大接口：`Collection`（List、Set、Queue）和 `Map`。List：ArrayList、LinkedList；Set：HashSet、LinkedHashSet、TreeSet；Queue/Deque：ArrayDeque、PriorityQueue、LinkedList；Map：HashMap、LinkedHashMap（可做 LRU）、TreeMap（红黑树，有序）。`java.util.concurrent` 里是并发版：ConcurrentHashMap、CopyOnWriteArrayList、ConcurrentLinkedQueue，以及阻塞队列 ArrayBlockingQueue、LinkedBlockingQueue（线程池用），还有锁、原子类、线程池、并发工具（CountDownLatch、Semaphore）。

### 4.2 ArrayList 和 LinkedList 区别？怎么选？
来源：`ML-BYTE-Q057`、`ML-BD-Q046`

**30 秒版：** ArrayList 是动态数组，随机访问 O(1)，尾部追加均摊 O(1)，中间插入删除要挪元素 O(n)，扩容是 1.5 倍；LinkedList 是双向链表，按下标访问要遍历 O(n)，已经拿到节点时插入删除 O(1)，但每个节点多两个指针，对 CPU 缓存不友好。实际绝大多数场景用 ArrayList，连"频繁头尾增删"也更推荐 ArrayDeque。

### 4.3 栈和队列用哪个类？为什么开发中不用 Stack？
来源：`EXP-006-Q09`、`EXP-006-Q10`（字节原题）

**30 秒版：** 都用 `ArrayDeque`：栈用 `push/pop/peek`，队列用 `offer/poll/peek`。不用 `Stack` 是因为它继承自 `Vector`，每个方法都加了 `synchronized`，单线程下白白付出锁的开销；而且继承了 Vector 的按下标插入等方法，破坏了栈"只能操作栈顶"的语义。多线程要用阻塞队列。

### 4.4 线程安全的集合有哪些？必须用 List 又要线程安全怎么办？
来源：`ML-BYTE-Q063`、`ML-BD-Q048`

**30 秒版：** 老的 `Vector`、`Hashtable`（方法全加锁，不推荐）；`Collections.synchronizedList(...)` 包装（遍历时还要手动加锁）；J.U.C 里的 `CopyOnWriteArrayList`，写时复制整个数组，读不加锁，适合读多写少（如监听器列表），写多时开销大；Map 用 ConcurrentHashMap，队列用 ConcurrentLinkedQueue 或阻塞队列。

<a id="jb-oop"></a><!-- topic: jb-oop -->
## 5. 面向对象（合计 10）

### 5.1 面向对象三大特性？多态的作用和实现？
来源：`EXP-001-Q11`、`ML-TX-Q053`（3 篇）、`QB-BYTE-055`

**30 秒版：** 封装：把数据和操作放在一个类里，对外只暴露必要的方法（private 字段 + 方法），隐藏实现、保护数据。继承：子类复用父类的字段和方法，表达"是一种"的关系。多态：同一个方法调用，运行时根据对象的实际类型执行不同的实现，比如 `List list = new ArrayList<>()`，`list.add` 调的是 ArrayList 的实现。作用是面向接口编程，新增实现时不用改调用方。实现靠方法重写 + 父类引用指向子类对象，JVM 用虚方法表在运行时找到实际要调的方法。

### 5.2 接口和抽象类的区别？能不能 new？抽象方法能用 static 修饰吗？
来源：`ML-BYTE-Q043`（3 篇）、`ML-TX-Q051`（3 篇）

**30 秒版：** 抽象类表达"是什么"，可以有构造器、普通字段、普通方法，单继承；接口表达"能做什么"，字段默认 `public static final`，方法默认抽象，JDK 8 起可以有 default 和 static 方法，JDK 9 起可以有 private 方法，一个类可以实现多个接口。两者都不能直接 new（可以 new 匿名内部类）。抽象方法不能是 static：static 方法属于类、不能被重写，而抽象方法就是要子类重写的，两者矛盾；同理也不能是 private 或 final。选择：有共同的状态和部分实现用抽象类，定义能力契约用接口。

### 5.3 重载和重写的区别？
来源：`QB-BYTE-058`

**30 秒版：** 重载是同一个类里方法名相同、参数列表不同（个数、类型、顺序），和返回值无关，编译期根据参数决定调用哪个。重写是子类重新实现父类的方法，方法名和参数都相同，返回值可以是子类型，访问权限不能更小，不能抛出更宽的受检异常，运行期根据对象实际类型决定，是多态的基础。

<a id="jb-string"></a><!-- topic: jb-string -->
## 6. String / StringBuilder / StringBuffer（合计 9）

### 6.1 三者区别？循环拼接几万次用哪个？
来源：`EXP-001-Q09`、`EXP-001-Q10`、`ML-TX-Q052`（3 篇）、`QB-BYTE-049`、`WEB-BYTE-172-Q02`

**30 秒版：** String 不可变，每次"修改"都生成新对象，线程安全；StringBuilder 可变、不加锁、最快；StringBuffer 可变，方法都加了 `synchronized`，线程安全但慢。循环里拼接几万次用 StringBuilder，用 `+` 会每轮创建新对象。单个表达式里的 `a + b + c` 编译器会自动优化（JDK 9 起用 `invokedynamic` 的 `StringConcatFactory`），不用手动改。StringBuffer 的锁在单线程下 JIT 可能做锁消除，但多数场景直接用 StringBuilder。

### 6.2 String 为什么设计成不可变？字符串常量池？两个相同字面量指向同一块内存吗？能改 str1 的内容吗？
来源：`ML-TX-Q056`

**30 秒版：** 相同的字面量会放进字符串常量池（JDK 7 起在堆里），`String a = "abc"; String b = "abc";` 时 `a == b` 为 true，指向同一个对象；`new String("abc")` 会在堆上新建对象，`==` 为 false，`intern()` 可以取回池里的那个。不可变的原因：能安全地共享常量池、hash 值可以缓存（适合做 HashMap 的 key）、天然线程安全、作为参数（类名、URL、密码）时不会被篡改。不能改 str1 的内容，只能让 str1 指向一个新字符串（反射强改属于破坏封装，不算）。

### 6.3 字符串拼接有哪些方式？
来源：`ML-BD-Q049`

**30 秒版：** `+`（编译器优化）、`StringBuilder.append`、`String.concat`、`String.join` / `StringJoiner`（带分隔符）、`String.format`（可读但慢）、Stream 的 `Collectors.joining`。循环拼接用 StringBuilder，拼一组带分隔符的用 join。

<a id="jb-reflect-generic"></a><!-- topic: jb-reflect-generic -->
## 7. 反射 / 泛型（合计 7）

### 7.1 反射是什么？原理？能做什么？哪些框架用？
来源：`ML-TX-Q057`、`QB-BYTE-061`（4 篇）

**30 秒版：** 反射是在运行时拿到一个类的结构（字段、方法、构造器、注解）并操作它：`Class.forName` 加载类、`getDeclaredMethod` 拿方法、`invoke` 调用、`setAccessible(true)` 访问私有成员。原理是每个类加载后在 JVM 里有一个 `Class` 对象，记录了类的元数据，反射就是通过它访问。框架大量使用：Spring 按注解创建 Bean 和注入依赖、MyBatis 把结果集映射到对象、Jackson 序列化、JUnit 找测试方法、动态代理。缺点：比直接调用慢、绕过封装、编译期检查不到错误。

### 7.2 泛型原理（类型擦除）？和基本类型有什么约束？
来源：`ML-BYTE-Q049`、`WEB-BYTE-154-Q01`

**30 秒版：** Java 泛型只在编译期检查，编译后类型参数被擦掉，`List<String>` 和 `List<Integer>` 在运行时都是 `List`，元素按 `Object` 存，取出时编译器自动插入强转。所以：泛型参数不能是基本类型，要用 `List<Integer>`（有装箱开销）；运行时不能 `new T()`、不能 `instanceof List<String>`、不能创建泛型数组。需要运行时类型时要显式传 `Class<T>`，或者用 `TypeReference` 这种子类方式保留类型。

<a id="jb-designpattern"></a><!-- topic: jb-designpattern -->
## 8. 设计模式（合计 6）

### 8.1 了解哪些设计模式？在项目里实际解决过什么问题？
来源：`ML-TX-Q221`（腾讯 3 篇）、`QB-BYTE-060`（3 篇）

**30 秒版：** 常用的：单例（Spring Bean 默认单例）、工厂（`BeanFactory`）、代理（Spring AOP、事务）、模板方法（`JdbcTemplate`）、策略（按类型选不同处理器）、观察者（Spring 事件）、责任链（过滤器、拦截器）、建造者（复杂对象构造）。回答时挑一两个结合具体代码讲"解决了什么"：比如策略模式把多个 if-else 分支拆成不同实现类，新增类型时只加一个类、不改原有代码。

**接回项目：** 具体用了哪些要以代码为准。Spring 本身的单例、代理（`@Transactional`）在两个项目里都在用；自己写的部分要先查代码再说，不要编。

<a id="jb-local-cache"></a><!-- topic: jb-local-cache -->
## 9. 本地缓存 Guava / Caffeine（合计 6）

### 9.1 Guava Cache 和 Caffeine 的淘汰策略？怎么按命中率评估？
来源：`ML-BYTE-Q052`、`WEB-BYTE-167-Q01`

**30 秒版：** Guava Cache 是分段的近似 LRU。Caffeine 用 W-TinyLFU：新数据先进一个小的 LRU 窗口，被挤出窗口时要和主区里将被淘汰的数据比较"历史访问频率"（用 Count-Min Sketch 近似统计，并定期衰减），频率高的留下。这样既能接住突发的新热点，又不会被一次性的大量扫描冲掉热数据，命中率一般比 LRU 高。Caffeine 是 Spring Boot 推荐的本地缓存。评估：开启 `recordStats()`，看命中率、加载耗时、淘汰次数，用真实流量或回放对比不同容量和策略。

### 9.2 实现一个支持过期时间的本地缓存；过期清理、淘汰、续期和删除冲突怎么处理？
来源：`ML-TX-Q157`（腾讯 3 篇）、`ML-BYTE-Q402`

**30 秒版：** `ConcurrentHashMap<K, Entry>`，Entry 里存值和过期时间。过期清理两种结合：读的时候检查过期就删（惰性）；后台定时任务扫一部分（定期），或者用 `DelayQueue` 按过期时间排队删除。容量满了按 LRU 淘汰：用 `LinkedHashMap(accessOrder=true)` 并重写 `removeEldestEntry`，多线程下要加锁。续期和删除冲突：删除时要确认删的是"那个版本"，用 `map.remove(key, expectedEntry)` 这种条件删除，或者给 Entry 加版本号，避免把刚续期或刚重新写入的值误删。

<a id="jb-proxy"></a><!-- topic: jb-proxy -->
## 10. 动态代理（合计 5）

### 10.1 JDK 动态代理和 CGLIB 的区别？实现和性能？Spring 用哪个？
来源：`ML-BYTE-Q042`（字节 4 篇）、`WEB-BYTE-157-Q01`

**30 秒版：** JDK 动态代理只能代理接口：运行时生成一个实现了同样接口的代理类，所有方法调用转给 `InvocationHandler.invoke`。CGLIB 通过生成目标类的子类来代理，不需要接口，但 final 类和 final / private 方法代理不了。性能上，早期 CGLIB 调用更快、生成更慢，JDK 8 以后两者差距不大，不是选型重点。Spring AOP：目标实现了接口时默认可用 JDK 代理，否则用 CGLIB；Spring Boot 2.0 起默认 `proxyTargetClass=true`，即默认用 CGLIB。这也是"同一个类里自调用 `@Transactional` 方法不生效"的原因：自调用走的是 `this`，没经过代理。

<a id="jb-pass"></a><!-- topic: jb-pass -->
## 11. 值传递（合计 4）

### 11.1 Java 是值传递还是引用传递？有没有"指针"？
来源：`EXP-001-Q12`、`EXP-005-Q03`（腾讯原题）、`ML-TX-Q055`

**30 秒版：** 只有值传递。基本类型传的是值的副本；对象传的是"引用的副本"，两个引用指向同一个对象，所以在方法里改对象的字段，外面能看到；但在方法里让参数指向一个新对象，外面的引用不受影响。引用传递指的是传变量本身（C++ 的 `&`），在方法里给参数赋值会改掉外面的变量，Java 没有这个。Java 的引用本质上就是受限的指针：不能做指针运算、不能指向任意地址，由 GC 管理。

<a id="jb-types"></a><!-- topic: jb-types -->
## 12. 基本类型与包装类（合计 3）

### 12.1 基本类型有哪些？和包装类有什么区别？`Integer 200 == 200` 结果是什么？
来源：`EXP-006-Q05`（字节原题）、`ML-BYTE-Q048`、`ML-TX-Q058`

**30 秒版：** 8 种：byte 1 字节、short 2、int 4、long 8、float 4、double 8、char 2（UTF-16）、boolean（JVM 规范没定大小，数组里通常按 1 字节）。包装类是对象，可以为 null、能放进集合和泛型，有装箱拆箱开销。`Integer a = 200, b = 200; a == b` 是 false，因为自动装箱调用 `Integer.valueOf`，只缓存 -128 到 127，超出范围每次新建对象，`==` 比的是地址；比较值要用 `equals`。另外包装类为 null 时自动拆箱会抛 NullPointerException。

---

# 二、并发

<a id="cc-threadpool"></a><!-- topic: cc-threadpool -->
## 14. 线程池（合计 36）

### 14.1 线程池的核心参数和任务提交流程？满了怎么办？
来源：`ML-TX-Q071`（5 篇）、`ML-BD-Q057`（4 篇）、`QB-BYTE-045`（6 篇）

**30 秒版：** `ThreadPoolExecutor` 七个参数：核心线程数、最大线程数、非核心线程空闲存活时间及单位、任务队列、线程工厂、拒绝策略。提交流程：线程数小于核心数就新建线程执行；否则放进队列；队列满了且线程数小于最大数，就新建非核心线程执行；都满了就走拒绝策略。注意顺序是"先排队、再扩线程"，所以用无界队列时最大线程数永远不会生效。

### 14.2 有哪些拒绝策略？交给提交方执行会带来什么？
来源：`ML-BYTE-Q076`、`ML-BD-Q058`、`WEB-BYTE-131-Q01`

**30 秒版：** 四种：`AbortPolicy`（默认，抛异常）、`CallerRunsPolicy`（让提交任务的线程自己执行）、`DiscardPolicy`（静默丢弃）、`DiscardOldestPolicy`（丢掉队列里最老的，再提交）。也可以自定义，比如记日志、落库或发 MQ 稍后重试。`CallerRunsPolicy` 起到背压作用：提交方忙着执行任务就没空继续提交，自然降速；但如果提交方是 Tomcat 的请求线程，请求处理会变慢，如果是 Netty 的 IO 线程会卡住整个事件循环，要小心。

### 14.3 参数怎么设？CPU 密集和 IO 密集为什么不同？IO 密集或调用慢下游时怎么调？
来源：`ML-BYTE-Q073`（5 篇）、`ML-BD-Q056`（5 篇）、`WEB-BYTE-118-Q01`

**30 秒版：** CPU 密集任务，线程多了只会增加切换，核心数设成 CPU 核数（+1）左右；IO 密集任务大部分时间在等，可以多开，经验公式是"核数 × (1 + 等待时间 / 计算时间)"。公式只是起点，最终要压测：逐步加线程数，看吞吐、P99 延迟、CPU 使用率，找到拐点。调慢下游时：线程数上限还要考虑下游能承受的并发和连接池大小；队列必须有界；调用设超时；最好把调这个下游的任务单独放一个池子，慢了也不拖累别的业务。

### 14.4 队列怎么选？无界队列有什么风险？
来源：`ML-BYTE-Q074`

**30 秒版：** `ArrayBlockingQueue` 有界数组；`LinkedBlockingQueue` 链表，不指定容量就是无界（`Integer.MAX_VALUE`）；`SynchronousQueue` 不存任务，直接交给线程，适合任务短、要尽快扩线程的场景；`PriorityBlockingQueue` 按优先级；`DelayQueue` 按延迟。无界队列的风险：下游一慢任务就无限堆积，延迟越来越高，最终 OOM，而且最大线程数失效。`Executors.newFixedThreadPool` 和 `newSingleThreadExecutor` 就是无界队列，`newCachedThreadPool` 最大线程数无界，阿里规范要求手动 new `ThreadPoolExecutor`。

### 14.5 RPC 框架已经有线程池了，为什么还要业务线程池？线程池有哪些类别？
来源：`ML-BYTE-Q075`、`WEB-BYTE-076-Q02`、`ML-BD-Q059`

**30 秒版：** RPC 的线程池负责接收和处理请求，是所有接口共用的。业务里如果有慢操作（调外部接口、跑模型、处理文件）也在这个池子里执行，一个慢接口就能占满线程，导致所有接口都超时。业务线程池的作用是隔离（舱壁）：不同类型的任务用不同的池子，各自限流、各自监控，一个慢了不影响别的。按特点分：固定大小、可伸缩（cached）、单线程（保证顺序）、定时调度（`ScheduledThreadPoolExecutor`）、ForkJoinPool（分治、工作窃取）。

**接回项目：** StreamHub 推荐流就是舱壁：热门、关注、新作三路召回各用一个线程池（`RecallPools`，core = max，队列是 `SynchronousQueue`），一路变慢只占满自己的池，满了这一路直接返回空，名额让给热门池。压测里给关注池加 500 ms 延迟，有降级时 p50 43.2 ms，不降级 521.3 ms（见 `projects/StreamHub/数字测试与技术选型.md` 实验 2）。转码服务另外用 `Semaphore`（默认等于 CPU 核数）限 FFmpeg 并发（`TranscoderConfiguration`）。

### 14.6 线程池优化先采集哪些指标？线程池代码 CR 看什么？
来源：`WEB-BYTE-074-Q01`、`ML-BYTE-Q077`

**30 秒版：** 指标：活跃线程数、池大小、队列长度、已完成任务数、拒绝次数（`ThreadPoolExecutor` 都有 getter 可以暴露），再加任务的排队时间和执行时间分位数。排队时间长说明线程不够或任务太慢，执行时间长要看下游。CR 看：是否用了 `Executors` 的无界池；队列是否有界；有没有命名线程（方便排查）；拒绝策略是否合理；任务异常有没有被吞掉（`submit` 的异常要 `get` 才能拿到）；ThreadLocal 有没有清理；关闭时是否 `shutdown` 并等待。

<a id="cc-safety"></a><!-- topic: cc-safety -->
## 15. 并发安全综合（合计 20）

### 15.1 10 个线程各做 1 万次 count++，结果是多少？怎么保证正好 10 万？只加 volatile 行不行？
来源：`EXP-008-Q08`（字节原题）

**30 秒版：** 结果小于等于 10 万，通常明显小于，下限理论上可以很小。因为 `count++` 是"读 → 加 1 → 写"三步，不是原子的，两个线程读到同一个值各自加 1 写回，就丢了一次。只加 volatile 不行，volatile 只保证可见性，不保证复合操作的原子性。正确做法：`synchronized` 或 `ReentrantLock` 包住；用 `AtomicInteger.incrementAndGet()`（CAS）；高并发计数用 `LongAdder`（分散到多个 cell，最后求和，竞争小）；或者每个线程先在局部变量里累加，最后汇总一次。

### 15.2 什么是线程安全？Java 有哪些实现线程安全的手段？除了互斥锁还有什么办法？
来源：`ML-TX-Q066`（4 篇）、`ML-BYTE-Q078`（4 篇）、`WEB-BYTE-059-Q02`、`WEB-BYTE-152-Q02`

**30 秒版：** 多个线程同时访问一个对象，不需要额外同步也总能得到正确结果，就是线程安全。根本问题是共享的可变状态。手段按思路分：
1. 不共享：局部变量、ThreadLocal、每个线程一份。
2. 不可变：final 字段、不可变对象（String、record）。
3. 互斥：synchronized、ReentrantLock、读写锁。
4. 无锁：CAS 原子类、LongAdder。
5. 用线程安全的容器：ConcurrentHashMap、阻塞队列。
6. 把并发变成串行：所有修改交给一个线程或按 key 分区的单线程执行（actor 思路）。
设计时先确定哪些状态是共享的，再缩小同步边界：锁住的范围越小越好，但要把整个"检查 + 修改"包进去。

### 15.3 代码审查：转账 / 扣减代码有哪些并发和原子性问题？
来源：`ML-BYTE-Q079`（3 篇）、`WEB-BYTE-063-Q01`、`WEB-BYTE-116-Q01`

**30 秒版：** 常见问题：先查余额、再判断、再扣减，三步之间没有加锁或条件更新，并发时会扣成负数；用 `synchronized` 锁了，但服务是多实例部署，锁只在本 JVM 有效；两个账户互转时按不同顺序加锁导致死锁（要按账户 ID 排序加锁）；扣款和加款不在一个事务里；没有幂等，重试会重复转账；事务里调用了外部接口，持锁时间过长。改法：数据库层用 `UPDATE ... SET balance = balance - ? WHERE id = ? AND balance >= ?` 条件更新或 `FOR UPDATE`，加幂等单号，固定加锁顺序。

### 15.4 多线程操作任务队列怎么保证安全？线程间传参怎么处理共享对象？设计并发框架要考虑什么？
来源：`ML-BYTE-Q080`、`WEB-BYTE-158-Q02`、`ML-BYTE-Q083`

**30 秒版：** 任务队列用 `BlockingQueue`，生产者 `put`、消费者 `take`，自带加锁和等待。线程间传参：传不可变对象或者传副本；如果必须共享可变对象，要明确谁拥有它，交出去之后原线程就不再修改（通过队列交接天然有 happens-before）。并发编程本质解决三个问题：原子性、可见性、有序性；设计并发框架要考虑任务怎么分配、线程数怎么控制、失败怎么处理、怎么取消和关闭、怎么监控。

<a id="cc-cas"></a><!-- topic: cc-cas -->
## 16. CAS（合计 18）

### 16.1 CAS 原理、底层实现？有什么问题？ABA 怎么解决？
来源：`EXP-006-Q20`（字节原题）、`ML-BYTE-Q064`（5 篇）、`ML-TX-Q205`（3 篇）、`ML-BD-Q050`（5 篇）

**30 秒版：** CAS 是比较并交换：给出内存地址、期望的旧值、新值，只有当前值等于期望值时才更新，整个过程由一条 CPU 指令原子完成（x86 是带 lock 前缀的 `cmpxchg`）。Java 里 `AtomicInteger` 等原子类通过 `Unsafe` / `VarHandle` 调用它，失败就循环重试（自旋）。三个问题：
1. ABA：值从 A 改成 B 又改回 A，CAS 以为没变过。解决：加版本号，`AtomicStampedReference`。
2. 自旋开销：竞争激烈时一直失败重试，白耗 CPU。解决：竞争大的计数用 `LongAdder`，或者退回加锁。
3. 只能保证一个变量的原子性：多个变量要包成一个对象用 `AtomicReference`，或者加锁。

### 16.2 CAS 和加锁比，优缺点？一定更快吗？和乐观锁什么关系？
来源：`ML-BYTE-Q068`、`EXP-014-Q12`（字节原题）、`EXP-001-Q20`

**30 秒版：** CAS 不阻塞线程、没有上下文切换，竞争小时比加锁快很多；但竞争激烈时大量线程反复失败自旋，CPU 被浪费，反而可能比锁慢。锁在拿不到时让线程挂起，不占 CPU。乐观锁是一种思想：先不加锁，提交时检查有没有冲突；CAS 是 CPU 层面实现乐观锁的指令，数据库的版本号是数据库层面的乐观锁。

<a id="cc-sync"></a><!-- topic: cc-sync -->
## 17. synchronized 与 ReentrantLock（合计 17）

### 17.1 synchronized 底层原理？怎么获取和释放锁？锁升级过程？
来源：`ML-BYTE-Q069`、`ML-BD-Q053`（3 篇）、`QB-BYTE-044`（3 篇）、`EXP-001-Q20`

**30 秒版：** 每个对象都可以当锁，锁信息存在对象头的 Mark Word 里。同步代码块编译成 `monitorenter` / `monitorexit` 指令（异常路径也有一个 exit，保证释放），同步方法靠方法上的 `ACC_SYNCHRONIZED` 标志。重量级锁对应一个 ObjectMonitor，里面记着持有线程、重入次数、等待队列。锁升级：无锁 → 轻量级锁（线程在自己栈上放一份 Mark Word 副本，用 CAS 把对象头指向它，适合多个线程交替进入、没有真正竞争）→ 竞争时自旋一会儿，还拿不到就膨胀成重量级锁（线程阻塞，由操作系统调度）。锁只升级不降级。偏向锁（只有一个线程反复进入时连 CAS 都省掉）在 JDK 15 起默认关闭并被标记废弃，所以 JDK 21 下基本不用讲。

### 17.2 synchronized 和 ReentrantLock 区别？怎么选？公平和非公平怎么实现？
来源：`ML-BD-Q051`（3 篇）、`QB-BYTE-050`

**30 秒版：** 两者都可重入、都能保证可见性。synchronized 是关键字，JVM 实现，自动释放，写法简单，JVM 做了锁消除、锁粗化等优化。ReentrantLock 是 API，基于 AQS，要在 finally 里手动 `unlock`，但功能更多：可以 `tryLock` 超时等待、`lockInterruptibly` 响应中断、选择公平锁、配合多个 `Condition` 做精确唤醒。一般用 synchronized，需要这些高级功能时用 ReentrantLock。公平锁：新来的线程先看队列里有没有人在等，有就排队；非公平锁（默认）：新来的线程先直接 CAS 抢一次，抢不到再排队，吞吐更高但可能让排队的线程饿死。

### 17.3 volatile 和 synchronized 的区别和底层实现？
来源：`ML-TX-Q065`（腾讯 4 篇）

**30 秒版：** volatile 只保证可见性和有序性，不保证原子性，不会阻塞线程，只能修饰变量，底层是在读写前后插入内存屏障（x86 上写 volatile 带一条 lock 前缀指令，让写立即刷到主存并使其他核的缓存失效）。synchronized 三者都保证，会阻塞，可以修饰方法和代码块，底层是 monitor。volatile 适合一个线程写、多个线程读的状态标志；需要复合操作就用锁。

<a id="cc-volatile"></a><!-- topic: cc-volatile -->
## 18. volatile / JMM（合计 14）

### 18.1 volatile 的作用？什么是可见性？为什么加了它其他线程就能看到？
来源：`EXP-006-Q12`、`EXP-006-Q13`（字节原题）、`ML-BD-Q052`（3 篇）、`QB-BYTE-057`（3 篇）

**30 秒版：** 两个作用：可见性，一个线程写了 volatile 变量，其他线程马上能读到新值；有序性，禁止编译器和 CPU 把 volatile 读写前后的指令重排过去。不加时看不到，是因为每个线程可能把变量缓存在自己的 CPU 缓存或寄存器里，写也只写在自己的缓存里，别人读的是旧值；JIT 还可能把循环里的读提到循环外面。加了 volatile 后，写操作会立即刷回主存，并通过缓存一致性协议让其他核上的副本失效，读操作每次都从主存（或最新的缓存行）读。它不保证 `count++` 这类复合操作的原子性。

### 18.2 JMM 是什么？怎么保证可见性、有序性、原子性？happens-before 有哪些规则？
来源：`EXP-006-Q14`（字节原题）、`ML-BYTE-Q070`、`ML-TX-Q067`（3 篇）、`WEB-BYTE-181-Q01`

**30 秒版：** Java 内存模型是一套规范，定义了多线程下一个线程的写什么时候对另一个线程可见。抽象上每个线程有工作内存，共享变量在主内存，线程只能操作工作内存里的副本。三个性质：原子性靠 synchronized、锁、原子类；可见性靠 volatile、synchronized、final；有序性靠 volatile 和 synchronized。happens-before 是判断可见性的规则，A happens-before B 就保证 A 的结果对 B 可见。主要几条：同一线程里前面的操作先于后面的；解锁先于之后对同一把锁的加锁；volatile 写先于之后对它的读；`start()` 先于新线程里的所有操作；线程里所有操作先于别的线程 `join()` 返回；以及传递性。

<a id="cc-threadlocal"></a><!-- topic: cc-threadlocal -->
## 19. ThreadLocal（合计 13）

### 19.1 ThreadLocal 是什么？原理？怎么实现线程隔离？
来源：`ML-BYTE-Q087`、`ML-TX-Q072`、`ML-BD-Q060`（3 篇）

**30 秒版：** 给每个线程一份独立的变量副本，适合存当前请求的用户信息、TraceId、数据库连接这种"线程内共享、线程间隔离"的数据。原理：数据不是存在 ThreadLocal 里，而是存在每个 `Thread` 对象自己的 `threadLocals` 字段，类型是 `ThreadLocalMap`；key 是 ThreadLocal 对象，value 是值。`tl.get()` 实际是"取当前线程的 map，用 tl 作 key 查"。每个线程查的是自己的 map，所以天然隔离。ThreadLocalMap 用开放地址法（线性探测）解决冲突。

### 19.2 为什么会内存泄漏？线程池下为什么一定要清理？
来源：`ML-BD-Q060`、`ML-BYTE-Q086`（3 篇）、`WEB-BYTE-091-Q01`

**30 秒版：** ThreadLocalMap 的 Entry 对 key（ThreadLocal）是弱引用，对 value 是强引用。外面不再持有这个 ThreadLocal 后，key 会被 GC 回收变成 null，但 value 还被 Entry 强引用着，只要线程还活着就回收不了，这就是泄漏。线程池的线程是复用的、长期不死，泄漏会一直存在；更严重的是数据串号：上一个请求放进去的用户信息没清，下一个请求在同一个线程上读到了别人的数据。所以必须在 `finally` 里调 `remove()`。key 用弱引用是为了至少让 ThreadLocal 对象本身能被回收，ThreadLocalMap 在 get/set 时也会顺手清理 key 为 null 的条目，但不能依赖它。

### 19.3 主线程和线程池 / 子线程之间怎么传 TraceId？虚拟线程下 ThreadLocal 有什么问题？
来源：`ML-BYTE-Q085`（3 篇）、`WEB-BYTE-014-Q01`、`ML-BYTE-Q086`

**30 秒版：** 子线程拿不到父线程的 ThreadLocal。`InheritableThreadLocal` 在创建子线程时复制一份，但线程池里的线程是提前建好、复用的，复制只发生一次，后续任务拿到的是旧值。正确做法：提交任务时包装一下，在提交线程里取出 TraceId，在任务执行前设置、执行后 `remove`（Spring 的 `TaskDecorator`、阿里的 TransmittableThreadLocal、OpenTelemetry 的 `Context.wrap` 都是这个思路），日志框架的 MDC 也要这样传。虚拟线程问题：虚拟线程可以有几百万个，每个都存一份 ThreadLocal 会占大量内存，而且虚拟线程用完即弃，不适合用 ThreadLocal 做对象缓存；JDK 21 有预览版的 `ScopedValue` 作为替代。

<a id="cc-vthread"></a><!-- topic: cc-vthread -->
## 20. 虚拟线程（合计 11）

### 20.1 怎么理解虚拟线程？和平台线程、协程有什么区别？为什么开销小？适合什么场景？
来源：`EXP-005-Q09`（腾讯原题）、`ML-BYTE-Q089`（3 篇）、`ML-BD-Q061`（3 篇）、`WEB-BYTE-174-Q01`

**30 秒版：** 平台线程和操作系统线程一一对应，栈大、创建和切换要进内核，一台机器几千个就到头了。虚拟线程（JDK 21 正式）是 JVM 管理的轻量线程，很多个虚拟线程跑在少量平台线程（载体线程，默认是一个 ForkJoinPool）上。虚拟线程遇到阻塞 IO 时，JVM 把它的栈帧保存到堆里、让出载体线程去跑别的虚拟线程，IO 好了再挂回来，切换在用户态完成，所以能开几百万个。它本质上就是 Java 的有栈协程，但写法和普通线程完全一样，同步阻塞的代码不用改成异步回调。适合大量阻塞 IO 的高并发服务（每个请求一个线程、调数据库和远程接口）；不适合 CPU 密集任务，那种线程数本来就不该超过核数。

### 20.2 Pinning 是什么？阻塞调用怎么影响调度？
来源：`WEB-BYTE-144-Q02`

**30 秒版：** Pinning 是虚拟线程在阻塞时没法从载体线程上卸下来，把载体线程也一起占住。JDK 21 里两种情况会钉住：在 `synchronized` 块里阻塞，以及调用本地方法时阻塞。载体线程就那么几个，钉住多了吞吐会掉到跟普通线程池一样，甚至卡死。JDK 21 下的建议是把会阻塞的 `synchronized` 换成 `ReentrantLock`，可以用 `-Djdk.tracePinnedThreads` 排查。JDK 24（JEP 491）已经让 `synchronized` 不再钉住。另外文件 IO 等部分操作会临时给载体池补充线程。

### 20.3 虚拟线程和原生镜像怎么按工作负载评估收益？
来源：`WEB-BYTE-139-Q01`、`WEB-BYTE-077-Q01`

**30 秒版：** 虚拟线程看的是"并发连接多、大部分时间在等 IO"的服务，评估指标是同样硬件下的吞吐和延迟分位数，前提是连接池、下游限流也能跟上，否则只是把等待从线程池挪到了连接池。原生镜像（GraalVM）看的是启动速度和内存，适合 Serverless、命令行工具、扩缩容频繁的服务，代价是构建慢、峰值性能可能不如 JIT、反射要额外配置。两者解决的问题不同，按负载分别压测。

**接回项目：** StreamHub 是 JDK 21，api、worker、transcoder 三个服务都开了虚拟线程（`application.yml` 里 `spring.threads.virtual.enabled: true`），接口大部分时间在等 Redis、MySQL、Kafka。但没有做开和不开的对比压测，不能说带来了多少提升。要主动说的风险：worker 里有 `synchronized` 方法内部访问 Redis / MySQL（如 `LikeSlots`），JDK 21 下可能把载体线程钉住（pinning），这是读代码的判断，没验证。FFmpeg 是独立进程，靠 `Semaphore` 限并发，和虚拟线程无关。Polaris 是 Python asyncio，不涉及。

<a id="cc-locks"></a><!-- topic: cc-locks -->
## 21. Java 锁分类（合计 11）

### 21.1 Java 有哪些锁？本地锁怎么实现？乐观锁和悲观锁区别？公平和非公平？
来源：`ML-BYTE-Q066`（3 篇）、`ML-BYTE-Q067`（3 篇）、`ML-BYTE-Q071`、`ML-TX-Q070`、`ML-BD-Q053`

**30 秒版：** 按不同角度分：
- 悲观锁 / 乐观锁：synchronized、ReentrantLock 是悲观锁，先锁再改；原子类的 CAS、`StampedLock` 的乐观读是乐观锁，先改再检查冲突。
- 公平 / 非公平：是否按排队顺序获取，ReentrantLock 可选，synchronized 只能非公平。
- 可重入 / 不可重入：Java 自带的锁都可重入，同一线程可以重复获取。
- 独占 / 共享：ReentrantLock 独占；`ReentrantReadWriteLock` 的读锁共享、写锁独占；`Semaphore` 共享。
- 按状态：无锁、轻量级锁、重量级锁（synchronized 的升级过程）、自旋锁。

本地锁实现方式：synchronized、`ReentrantLock`、读写锁、`StampedLock`、原子类。本地锁只在一个 JVM 里有效，多实例部署要用数据库锁或分布式锁。

<a id="cc-aqs"></a><!-- topic: cc-aqs -->
## 22. AQS（合计 7）

### 22.1 AQS 是什么？怎么组织等待线程和同步状态？ReentrantLock 怎么基于它实现？
来源：`ML-BYTE-Q065`（4 篇）、`ML-BD-Q054`（2 篇）、`WEB-BYTE-052-Q01`

**30 秒版：** AQS（`AbstractQueuedSynchronizer`）是 J.U.C 里大部分锁和同步器的骨架。它就两样东西：一个 volatile 的 `int state` 表示同步状态，一个 FIFO 双向队列（CLH 变体）放等待的线程。子类只要实现"怎么获取、怎么释放"（`tryAcquire / tryRelease`，共享模式是 `tryAcquireShared / tryReleaseShared`），排队、阻塞、唤醒都由 AQS 完成。获取失败的线程被包成节点加到队尾，用 `LockSupport.park` 挂起；释放时唤醒队头后面的节点去重试。
ReentrantLock：`state = 0` 表示没人持有，加锁就是 CAS 把 0 改成 1 并记下持有线程；同一线程再次加锁就 `state + 1`（可重入），释放时减 1，减到 0 才真正释放并唤醒下一个。公平锁在 `tryAcquire` 里多一步 `hasQueuedPredecessors()`，队列里有人就不抢。其他实现：`CountDownLatch` 的 state 是计数，减到 0 放行所有等待者；`Semaphore` 的 state 是许可数；读写锁把 state 拆成高 16 位读计数、低 16 位写计数。

**追问：`Condition` 怎么实现？** 每个 Condition 有自己的条件队列。`await` 释放锁、进条件队列挂起；`signal` 把节点从条件队列移到 AQS 的同步队列，等拿到锁才真正返回。这就是比 synchronized 的 `wait/notify` 多出来的"多个等待队列、精确唤醒"。

<a id="cc-completable"></a><!-- topic: cc-completable -->
## 23. CompletableFuture（合计 7）

### 23.1 CompletableFuture 解决什么问题？怎么编排并行、依赖和失败？`get()` 会阻塞吗？
来源：`ML-BYTE-Q088`（3 篇）、`ML-BD-Q063`、`ML-BYTE-Q090`

**30 秒版：** `Future` 只能 `get()` 阻塞等结果，没法组合。CompletableFuture 可以注册回调、把多个异步任务串起来或并起来。常用：`supplyAsync` 发起；`thenApply / thenCompose` 串行依赖；`thenCombine` 合并两个结果；`allOf / anyOf` 等多个；`exceptionally / handle / whenComplete` 处理异常；JDK 9 起有 `orTimeout / completeOnTimeout` 设超时。原理是每个 future 维护一个回调栈，任务完成时依次触发后续阶段。`get()` 和 `join()` 都会阻塞当前线程，`join` 抛非受检异常。一定要传自己的线程池，默认用公共 ForkJoinPool，IO 任务会把它占满影响别人。异常传播：某一阶段抛异常，后面的 `thenApply` 都会跳过，直到遇到异常处理方法；异常会被包成 `CompletionException`。

### 23.2 部分任务失败时怎么汇总结果？Java 异步执行有哪些方式？
来源：`WEB-BYTE-113-Q01`、`ML-BYTE-Q090`

**30 秒版：** `allOf` 只要有一个失败，整体就异常完成，拿不到其他成功的结果。要"部分成功"，就给每个子任务单独 `handle` 或 `exceptionally`，把异常转成一个"失败结果"对象，再 `allOf` 等全部结束，逐个收集成功和失败，最后决定是整体失败、返回部分结果还是降级。异步方式：直接 new Thread、线程池 `submit`、CompletableFuture、Spring 的 `@Async`、消息队列、响应式（Reactor）。

<a id="cc-limit"></a><!-- topic: cc-limit -->
## 24. 并发度控制（合计 6）

### 24.1 信号量和线程池分别怎么限制并发？为什么用信号量控制整条任务链路的并发？
来源：`ML-BYTE-Q082`、`EXP-011-Q01`～`Q04`（字节原题，别人的项目）

**30 秒版：** 线程池通过线程数限制"同时执行的任务数"，同时提供了排队和线程复用。信号量只是一个许可计数器，`acquire` 拿到许可才能继续，用完 `release`，不管任务在哪个线程上跑，可以跨越多个阶段（比如一个任务要经过下载、调模型、写库三步，跑在不同的线程池里）。所以要控制"整条链路上同时在处理的任务数"时用信号量：在入口拿许可，在链路最后释放；只控制某一步，任务可能在别的环节无限堆积。

### 24.2 会话内串行、会话间并行怎么实现？
来源：`EXP-007-Q17`（字节原题，别人的项目）

**30 秒版：** 按会话 ID 把任务路由到固定的串行执行单元：比如准备 N 个单线程执行器，用 `hash(sessionId) % N` 选一个，同一会话的任务总在同一个线程里按顺序执行，不同会话分散在不同线程上并行；或者每个会话一个队列，用一个"正在执行"标记保证同一时刻只有一个任务在跑，跑完再从队列取下一个。多实例部署时要先按会话 ID 把请求路由到同一个实例，或者用分布式锁。

### 24.3 并发受限的异步调度器怎么确保失败也释放名额？怎么返回各任务完成状态？实现支持动态批处理的请求队列
来源：`WEB-BYTE-042-Q02`、`WEB-BYTE-130-Q01`、`ML-BYTE-Q323`

**30 秒版：** 释放名额一定写在 `finally` 里（`try { acquire 后执行 } finally { release }`），超时和取消也要走到 finally；用 CompletableFuture 时在 `whenComplete` 里释放。返回状态：每个任务对应一个 future，调度器返回 future 列表，调用方用 `allOf` 等待后逐个看成功、失败还是超时。动态批处理队列：请求放进队列，后台线程循环取，攒够 `maxBatch` 条或等了 `maxWait` 毫秒就一起处理（比如批量调模型），处理完按顺序把结果分别完成各自的 future。

<a id="cc-singleton"></a><!-- topic: cc-singleton -->
## 25. 线程安全的延迟单例（DCL）（合计 5）

### 25.1 手写线程安全的懒汉式单例；为什么要 volatile？
来源：`ML-BYTE-Q081`（2 篇）、`ML-BYTE-U06`、`WEB-BYTE-146-Q02`、`WEB-BYTE-155-Q01`

```java
public class Singleton {
    private static volatile Singleton instance;
    private Singleton() {}
    public static Singleton getInstance() {
        if (instance == null) {                 // 第一次检查：已创建就不加锁，提高性能
            synchronized (Singleton.class) {
                if (instance == null) {         // 第二次检查：防止两个线程都通过了第一次检查后重复创建
                    instance = new Singleton();
                }
            }
        }
        return instance;
    }
}
```

**30 秒版：** 两次检查：外层避免每次都加锁，内层防止重复创建。volatile 必须加：`instance = new Singleton()` 分三步，分配内存、执行构造器、把地址赋给 instance，后两步可能被重排。如果先赋值后构造，另一个线程在外层检查时看到 instance 不为 null，直接拿去用，用到的是还没初始化完的对象。volatile 禁止了这种重排。更简单的写法：静态内部类（`Holder.INSTANCE`，类加载时由 JVM 保证线程安全，且只有调用时才加载）或者枚举单例（还能防反射和反序列化破坏）。

<a id="cc-singleflight"></a><!-- topic: cc-singleflight -->
## 26. 请求合并 singleflight（合计 4）

### 26.1 手写 singleflight；热点请求怎么合并成一次回源？
来源：`ML-BYTE-Q120`（2 篇）、`WEB-BYTE-127-Q01`、`WEB-BYTE-007-Q02`

```java
public class SingleFlight<K, V> {
    private final ConcurrentHashMap<K, CompletableFuture<V>> inFlight = new ConcurrentHashMap<>();

    public V get(K key, Supplier<V> loader) {
        CompletableFuture<V> mine = new CompletableFuture<>();
        CompletableFuture<V> existing = inFlight.putIfAbsent(key, mine);
        if (existing != null) return existing.join();          // 已经有人在加载，等它的结果
        try {
            V v = loader.get();
            mine.complete(v);
            return v;
        } catch (Throwable e) {
            mine.completeExceptionally(e);                     // 等待者也拿到同一个异常
            throw e;
        } finally {
            inFlight.remove(key, mine);                        // 结束后移除，下次请求重新加载
        }
    }
}
```

**30 秒版：** 同一个 key 同一时刻只让第一个请求真正去加载，后来的请求等它的结果，加载完就把 key 从 map 里移除。按 key 合并，不同 key 互不影响。注意：等待要设超时，避免加载卡住把所有等待者都卡住；失败结果不要缓存；多实例之间合并要再加一层分布式锁。

<a id="cc-ways"></a><!-- topic: cc-ways -->
## 27. 并发编程方式 / 创建线程的方式（合计 3）

### 27.1 Java 有哪些并发编程方式？创建线程有哪些方式？线程的生命周期？
来源：`EXP-001-Q18`、`EXP-001-Q19`、`ML-TX-Q073`、`ML-BD-Q062`、`QB-BYTE-059`

**30 秒版：** 创建线程：继承 `Thread`、实现 `Runnable`、实现 `Callable`（有返回值，配合 `FutureTask`）、用线程池，本质上最终都是 `new Thread` 再 `start()`；JDK 21 还有 `Thread.ofVirtual()` 创建虚拟线程。实际开发用线程池。除了线程，并发方式还有：CompletableFuture 异步编排、ForkJoin 分治、并行流 `parallelStream`、响应式编程、消息队列把工作分给别的进程。生命周期 6 个状态：NEW → RUNNABLE（包括正在运行和等 CPU）→ BLOCKED（等 synchronized 的锁）/ WAITING（`wait()`、`join()`、`park()` 无限等）/ TIMED_WAITING（带超时的等）→ TERMINATED。`start()` 只能调一次，直接调 `run()` 不会新建线程。

**附：`sleep` 和 `wait` 的区别（腾讯问过 1 次）。** `sleep` 是 Thread 的静态方法，不释放锁，时间到自己醒；`wait` 是 Object 的方法，必须在 synchronized 里调用，会释放锁，要等 `notify` 或超时才醒，醒来后还要重新抢锁。
