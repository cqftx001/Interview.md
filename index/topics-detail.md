# 知识点明细（topics-detail）

> 每个知识点合并了哪些原始问法。`EXP` 为原题原文；`WEB-BYTE`、`ML-BYTE`、`QB-BYTE`、`ML-TX`、`ML-BD` 为网页改写题（不是逐字原题，不能当真实追问）。原文在 `raw/面经.md` 和 `raw/面经_*.md`，可按 ID 搜索。
> 代表问法的英文是为面试练习写的对照翻译，不是原文。

## Java基础

<a id="jb-hashmap"></a>
### HashMap 底层：结构、冲突、扩容、树化、2 的幂

- 合计 38｜原题场次 2｜网页篇数 1｜面灵题次 35｜涉及公司：字节（原题1/网页1/面灵18）、腾讯（面灵8）、百度（面灵9）、未注明（原题1）
- 代表问法：HashMap 底层：结构、冲突、扩容、树化、2 的幂
- Interview Q (EN)：How does HashMap work internally — buckets, collisions, resizing, treeification?
- 原始问法：
  - `EXP-001-Q13`（未注明）HashMap 的底层数据结构是什么？
  - `EXP-001-Q14`（未注明）HashMap 为什么使用红黑树？为什么不用其他树？
  - `EXP-006-Q15`（字节）HashMap 的底层原理是什么？
  - `EXP-006-Q16`（字节）什么情况下使用链表、什么情况下使用红黑树？
  - `EXP-006-Q17`（字节）为什么阈值取 8 以上才转为红黑树？
  - `WEB-BYTE-072-Q01`（字节·改写）HashMap 容量保持二的幂，对寻址和扩容迁移有什么帮助？
  - `ML-BYTE-Q054`（字节·改写，3 篇，最近 2026-11）HashMap 为什么引入红黑树？树化与退化阈值
  - `ML-BYTE-Q055`（字节·改写，2 篇，最近 2026-11）HashMap 如何处理哈希冲突
  - `ML-BYTE-Q056`（字节·改写，2 篇，最近 2026-11）HashMap 扩容机制，为什么按 2 的幂扩容
  - `ML-BYTE-Q059`（字节·改写，1 篇，最近 2026-12）手写 HashMap
  - `ML-BYTE-Q060`（字节·改写，1 篇，最近 2026-09）HashMap get 为什么是 O(1)？数组随机访问的过程
  - `ML-BYTE-Q062`（字节·改写，1 篇，最近 2026-08）JDK7 与 JDK8 的 HashMap 实现区别
  - `ML-TX-Q062`（腾讯·改写，3 篇，最近 2026-12）HashMap 底层结构与哈希冲突处理；JDK 7 为什么会并发死循环，是否线程安全
  - `ML-TX-Q063`（腾讯·改写，3 篇，最近 2026-05）HashMap 扩容机制，什么情况下扩容
  - `ML-TX-Q248`（腾讯·改写，2 篇，最近 2026-06）手写 HashMap（put/get/remove/resize）
  - `ML-BD-Q043`（百度·改写，5 篇，最近 2026-10）HashMap 底层结构与 put/查找流程
  - `ML-BD-Q045`（百度·改写，3 篇，最近 2026-10）HashMap 为什么线程不安全？有哪些线程安全的替代
  - `ML-BD-Q047`（百度·改写，1 篇，最近 2026-10）哈希冲突有哪些解决方法
  - `QB-BYTE-052`（字节·改写，面灵 7 篇；平台跨公司考察 159 次，仅供参考）HashMap 如何组织桶内节点、处理碰撞并触发扩容？
  - `QB-BYTE-071`（字节·改写，面灵 1 篇；平台跨公司考察 46 次，仅供参考）散列表如何处理不同键落入同一位置的问题？

<a id="jb-chm"></a>
### ConcurrentHashMap 线程安全实现（JDK7/8）

- 合计 25｜原题场次 2｜网页篇数 1｜面灵题次 22｜涉及公司：字节（原题1/网页1/面灵10）、腾讯（面灵4）、百度（面灵8）、未注明（原题1）
- 代表问法：ConcurrentHashMap 线程安全实现（JDK7/8）
- Interview Q (EN)：How does ConcurrentHashMap achieve thread safety, and what changed between JDK 7 and 8?
- 原始问法：
  - `EXP-001-Q15`（未注明）HashMap 是线程安全的吗？如何保证线程安全？
  - `EXP-001-Q16`（未注明）ConcurrentHashMap 如何实现线程安全？
  - `EXP-006-Q18`（字节）ConcurrentHashMap 与 HashMap 的区别是什么？
  - `EXP-006-Q19`（字节）它如何实现线程安全？加锁的粒度是什么？
  - `WEB-BYTE-138-Q01`（字节·改写）不同 JDK 下 ConcurrentHashMap 的计数与并发机制有何差别？
  - `ML-BYTE-Q053`（字节·改写，5 篇，最近 2026-10）ConcurrentHashMap 线程安全原理及 JDK7/8 差异
  - `ML-BYTE-Q061`（字节·改写，1 篇，最近 2026-09）ConcurrentHashMap 的 size() 是否精确
  - `ML-TX-Q061`（腾讯·改写，4 篇，最近 2026-11）ConcurrentHashMap 如何保证线程安全？1.7 分段锁到 1.8 的演进，与 HashMap 区别
  - `ML-BD-Q044`（百度·改写，5 篇，最近 2026-10）ConcurrentHashMap 如何保证线程安全
  - `ML-BD-Q045`（百度·改写，3 篇，最近 2026-10）HashMap 为什么线程不安全？有哪些线程安全的替代
  - `ML-BYTE-U05`（字节·改写，12-16 新增 1 篇，累计 6 篇，对应 `ML-BYTE-Q053`）ConcurrentHashMap 线程安全原理及 JDK7/8 差异
  - `QB-BYTE-048`（字节·改写，面灵 3 篇；平台跨公司考察 175 次，仅供参考）多线程用 HashMap 有什么风险？ConcurrentHashMap 怎样实现并发安全？

<a id="jb-lang-compare"></a>
### 语言对比：Java vs Python / C++（编译、内存管理）

- 合计 13｜原题场次 0｜网页篇数 1｜面灵题次 12｜涉及公司：字节（网页1/面灵5）、腾讯（面灵7）
- 代表问法：语言对比：Java vs Python / C++（编译、内存管理）
- Interview Q (EN)：How do Java and Python differ in compilation and memory management?
- 原始问法：
  - `WEB-BYTE-147-Q01`（字节·改写）Python 与 Java 的内存管理差异应如何解释？
  - `ML-BYTE-Q047`（字节·改写，1 篇，最近 2026-09）Java 与 Python 编译执行方式的区别
  - `ML-BYTE-Q258`（字节·改写，4 篇，最近 2026-11）语言对比：Java vs Python / C++ vs Java（编译、内存管理、GC）
  - `ML-TX-Q059`（腾讯·改写，1 篇，最近 2026-04）Java 跨平台原理，与 C++ 有何区别
  - `ML-TX-Q220`（腾讯·改写，6 篇，最近 2026-09）Java、Go、Python、C++ 等语言对比；解释型与编译型语言区别

<a id="jb-collections"></a>
### Java 常用集合 / 栈与队列实现类

- 合计 10｜原题场次 1｜网页篇数 0｜面灵题次 9｜涉及公司：字节（原题1/面灵5）、腾讯（面灵1）、百度（面灵3）
- 代表问法：Java 常用集合 / 栈与队列实现类
- Interview Q (EN)：What collections do you use in Java? Why use ArrayDeque instead of Stack?
- 原始问法：
  - `EXP-006-Q04`（字节）Java 中常用的数据结构有哪些？
  - `EXP-006-Q09`（字节）Java 中实现栈、队列一般用哪个类？是否使用 Stack？
  - `EXP-006-Q10`（字节）算法题中用了栈，为什么开发中不用 Stack 而用其他实现类？
  - `ML-BYTE-Q057`（字节·改写，2 篇，最近 2026-11）ArrayList 与 LinkedList 底层结构、复杂度及选型
  - `ML-BYTE-Q058`（字节·改写，2 篇，最近 2026-10）了解哪些 Java 集合；java.util 与 J.U.C 包
  - `ML-BYTE-Q063`（字节·改写，1 篇，最近 2026-05）ArrayList 等集合如何实现线程安全
  - `ML-TX-Q064`（腾讯·改写，1 篇，最近 2026-04）介绍 Java 常见集合
  - `ML-BD-Q046`（百度·改写，2 篇，最近 2026-10）ArrayList 与 LinkedList 的区别
  - `ML-BD-Q048`（百度·改写，1 篇，最近 2026-09）线程安全的集合有哪些？必须用 List 又要线程安全怎么办

<a id="jb-oop"></a>
### 面向对象：三大特性、抽象类与接口、重载与重写

- 合计 10｜原题场次 1｜网页篇数 0｜面灵题次 9｜涉及公司：字节（面灵3）、腾讯（面灵6）、未注明（原题1）
- 代表问法：面向对象：三大特性、抽象类与接口、重载与重写
- Interview Q (EN)：What are the three pillars of OOP? Abstract class vs interface?
- 原始问法：
  - `EXP-001-Q11`（未注明）面向对象的三大特性是什么？
  - `ML-BYTE-Q043`（字节·改写，3 篇，最近 2026-09）抽象类与接口的区别及应用场景
  - `ML-TX-Q051`（腾讯·改写，3 篇，最近 2026-08）接口和抽象类的区别？能否 new，抽象方法能否用 static 修饰
  - `ML-TX-Q053`（腾讯·改写，3 篇，最近 2026-03）面向对象三大特性；多态的作用及 Java 中如何实现
  - `QB-BYTE-055`（字节·改写，面灵 0 篇；平台跨公司考察 143 次，仅供参考）如何用代码解释封装、继承和多态？
  - `QB-BYTE-058`（字节·改写，面灵 0 篇；平台跨公司考察 131 次，仅供参考）方法重载与重写的判断规则和调用时机有什么区别？

<a id="jb-string"></a>
### String / StringBuilder / StringBuffer

- 合计 9｜原题场次 1｜网页篇数 1｜面灵题次 7｜涉及公司：字节（网页1/面灵2）、腾讯（面灵4）、百度（面灵1）、未注明（原题1）
- 代表问法：String / StringBuilder / StringBuffer
- Interview Q (EN)：String vs StringBuilder vs StringBuffer — mutability and thread safety.
- 原始问法：
  - `EXP-001-Q09`（未注明）String 和 StringBuilder 有什么区别？
  - `EXP-001-Q10`（未注明）StringBuilder 和 StringBuffer 有什么区别？
  - `WEB-BYTE-172-Q02`（字节·改写）JVM 字符串构建工具的同步成本怎样比较？
  - `ML-TX-Q052`（腾讯·改写，3 篇，最近 2026-05）String、StringBuilder、StringBuffer 区别？循环拼接几万次用哪个
  - `ML-TX-Q056`（腾讯·改写，1 篇，最近 2026-08）字符串常量池：两个字面量是否指向同一内存；能否把 str1 的内容改掉
  - `ML-BD-Q049`（百度·改写，1 篇，最近 2026-09）字符串拼接有哪些方式，各有什么特点
  - `QB-BYTE-049`（字节·改写，面灵 2 篇；平台跨公司考察 173 次，仅供参考）String、StringBuilder 和 StringBuffer 的可变性及线程安全性有何差别？

<a id="jb-reflect-generic"></a>
### 反射 / 泛型（类型擦除）

- 合计 7｜原题场次 0｜网页篇数 1｜面灵题次 6｜涉及公司：字节（网页1/面灵5）、腾讯（面灵1）
- 代表问法：反射 / 泛型（类型擦除）
- Interview Q (EN)：What can reflection do at runtime, and what is type erasure?
- 原始问法：
  - `WEB-BYTE-154-Q01`（字节·改写）泛型、反射与集合选型如何对应实际开发需求？
  - `ML-BYTE-Q049`（字节·改写，1 篇，最近 2026-05）泛型原理（类型擦除）及与基本类型的约束
  - `ML-TX-Q057`（腾讯·改写，1 篇，最近 2026-08）Java 反射机制的原理
  - `QB-BYTE-061`（字节·改写，面灵 4 篇；平台跨公司考察 51 次，仅供参考）反射可以获得和操作哪些运行时信息？哪些框架场景会使用它？

<a id="jb-designpattern"></a>
### 设计模式实战

- 合计 6｜原题场次 0｜网页篇数 0｜面灵题次 6｜涉及公司：字节（面灵3）、腾讯（面灵3）
- 代表问法：设计模式实战
- Interview Q (EN)：Which design patterns have you used in a real project, and why?
- 原始问法：
  - `ML-TX-Q221`（腾讯·改写，3 篇，最近 2026-09）了解哪些设计模式？举一个实际用过的例子
  - `QB-BYTE-060`（字节·改写，面灵 3 篇；平台跨公司考察 114 次，仅供参考）设计模式在实际项目里解决过什么问题？

<a id="jb-local-cache"></a>
### 本地缓存 Guava / Caffeine 淘汰策略

- 合计 6｜原题场次 0｜网页篇数 1｜面灵题次 5｜涉及公司：字节（网页1/面灵2）、腾讯（面灵3）
- 代表问法：本地缓存 Guava / Caffeine 淘汰策略
- Interview Q (EN)：How do Guava Cache and Caffeine (W-TinyLFU) evict entries?
- 原始问法：
  - `WEB-BYTE-167-Q01`（字节·改写）Guava 与 Caffeine 的淘汰策略应怎样按命中率评估？
  - `ML-BYTE-Q052`（字节·改写，1 篇，最近 2026-04）Guava Cache 与 Caffeine 的淘汰算法（LRU / W-TinyLFU）
  - `ML-TX-Q157`（腾讯·改写，3 篇，最近 2026-10）设计带过期时间的缓存：过期清理、淘汰，续期和删除冲突怎么处理
  - `ML-BYTE-Q402`（字节·改写，1 篇，最近 2026-12）实现一个支持过期时间的本地缓存

<a id="jb-jdk"></a>
### JDK 版本新特性 / JDK、JRE、JVM

- 合计 5｜原题场次 1｜网页篇数 0｜面灵题次 4｜涉及公司：字节（原题1/面灵2）、腾讯（面灵2）
- 代表问法：JDK 版本新特性 / JDK、JRE、JVM
- Interview Q (EN)：What changed between JDK 8 and 17?
- 原始问法：
  - `EXP-006-Q11`（字节）团队使用哪个 JDK 版本？JDK 8 与 17 的差异及主要更新有哪些？
  - `ML-BYTE-Q045`（字节·改写，1 篇，最近 2026-10）常用 JDK 版本及新特性
  - `ML-BYTE-Q050`（字节·改写，1 篇，最近 2026-05）JDK、JRE 与 JVM 的关系
  - `ML-TX-Q054`（腾讯·改写，2 篇，最近 2026-11）项目为什么选 JDK 17/21、Spring Boot 3？兼容性与商用考量

<a id="jb-proxy"></a>
### 动态代理：JDK vs CGLIB

- 合计 5｜原题场次 0｜网页篇数 1｜面灵题次 4｜涉及公司：字节（网页1/面灵4）
- 代表问法：动态代理：JDK vs CGLIB
- Interview Q (EN)：How do JDK dynamic proxies differ from CGLIB?
- 原始问法：
  - `WEB-BYTE-157-Q01`（字节·改写）JDK 动态代理与 CGLIB 的实现边界有什么不同？
  - `ML-BYTE-Q042`（字节·改写，4 篇，最近 2026-11）动态代理：JDK 代理与 CGLIB 的实现与性能差异

<a id="jb-pass"></a>
### 值传递 vs 引用传递

- 合计 4｜原题场次 2｜网页篇数 0｜面灵题次 2｜涉及公司：腾讯（原题1/面灵2）、未注明（原题1）
- 代表问法：值传递 vs 引用传递
- Interview Q (EN)：Is Java pass-by-value or pass-by-reference? Why?
- 原始问法：
  - `EXP-001-Q12`（未注明）Java 是值传递还是引用传递？为什么？
  - `EXP-005-Q03`（腾讯）什么是值传递，什么是引用传递
  - `ML-TX-Q055`（腾讯·改写，2 篇，最近 2026-03）Java 中有没有「指针」；是否用过匿名内部类

<a id="jb-types"></a>
### 基本数据类型与包装类

- 合计 3｜原题场次 1｜网页篇数 0｜面灵题次 2｜涉及公司：字节（原题1/面灵1）、腾讯（面灵1）
- 代表问法：基本数据类型与包装类
- Interview Q (EN)：What are the primitive types, and how do int and Integer differ?
- 原始问法：
  - `EXP-006-Q05`（字节）基础数据类型有哪些？请分别说明。
  - `ML-BYTE-Q048`（字节·改写，1 篇，最近 2026-05）基本类型与包装类：Integer vs int、各类型字节数
  - `ML-TX-Q058`（腾讯·改写，1 篇，最近 2026-04）基本类型与包装类型区别；Integer 200 == 200 的结果

<a id="jb-lambda"></a>
### Lambda 与函数式接口

- 合计 2｜原题场次 0｜网页篇数 0｜面灵题次 2｜涉及公司：字节（面灵2）
- 代表问法：Lambda 与函数式接口
- Interview Q (EN)：What is a functional interface, and how would you do it without lambdas?
- 原始问法：
  - `ML-BYTE-Q044`（字节·改写，2 篇，最近 2026-09）Lambda 与函数式接口；没有 Lambda 时如何实现

<a id="jb-exception"></a>
### Java 异常体系

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 代表问法：Java 异常体系
- Interview Q (EN)：Describe the Java exception hierarchy.
- 原始问法：
  - `ML-BYTE-Q046`（字节·改写，1 篇，最近 2026-09）Java 异常体系结构

<a id="jb-hashcode"></a>
### hashCode 定义与实现

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 代表问法：hashCode 定义与实现
- Interview Q (EN)：How is hashCode defined and implemented?
- 原始问法：
  - `ML-BYTE-Q051`（字节·改写，1 篇，最近 2026-04）hashCode 的定义与实现

<a id="jb-copy"></a>
### 深拷贝 vs 浅拷贝

- 合计 1｜原题场次 1｜网页篇数 0｜面灵题次 0｜涉及公司：未注明（原题1）
- 代表问法：深拷贝 vs 浅拷贝
- Interview Q (EN)：What's the difference between deep copy and shallow copy?
- 原始问法：
  - `EXP-001-Q17`（未注明）深拷贝和浅拷贝有什么区别？

## 并发

<a id="cc-threadpool"></a>
### 线程池：参数、提交流程、队列、拒绝策略、调优

- 合计 36｜原题场次 0｜网页篇数 4｜面灵题次 32｜涉及公司：字节（网页4/面灵16）、腾讯（面灵5）、百度（面灵11）
- 代表问法：线程池：参数、提交流程、队列、拒绝策略、调优
- Interview Q (EN)：How does a thread pool process a task, and how do you tune its parameters?
- 原始问法：
  - `WEB-BYTE-074-Q01`（字节·改写）线程池优化应先采集哪些运行指标？
  - `WEB-BYTE-076-Q02`（字节·改写）RPC 已有线程池时，业务线程池拆分还解决哪些问题？
  - `WEB-BYTE-118-Q01`（字节·改写）线程池配置怎样根据任务特性与压测结果确定？
  - `WEB-BYTE-131-Q01`（字节·改写）线程池拒绝后交由提交方执行，会带来什么背压？
  - `ML-BYTE-Q073`（字节·改写，5 篇，最近 2026-12）线程池参数如何设置与调优（IO 密集/慢调用场景）
  - `ML-BYTE-Q074`（字节·改写，2 篇，最近 2026-12）线程池队列选型与保护：无界队列风险、下游超时
  - `ML-BYTE-Q075`（字节·改写，1 篇，最近 2026-10）RPC 框架自带线程池，为何还需业务线程池
  - `ML-BYTE-Q076`（字节·改写，1 篇，最近 2026-09）线程池有哪些拒绝策略
  - `ML-BYTE-Q077`（字节·改写，1 篇，最近 2026-09）线程池相关代码 CR
  - `ML-TX-Q071`（腾讯·改写，5 篇，最近 2026-10）线程池参数与工作流程？参数怎么设，满了怎么办
  - `ML-BD-Q056`（百度·改写，5 篇，最近 2026-12）线程池参数怎么定？CPU 密集与 IO 密集为何不同
  - `ML-BD-Q057`（百度·改写，4 篇，最近 2026-11）线程池核心参数与任务提交流程
  - `ML-BD-Q058`（百度·改写，1 篇，最近 2026-09）线程池满载后的拒绝策略
  - `ML-BD-Q059`（百度·改写，1 篇，最近 2026-09）线程池按特点分哪几类
  - `QB-BYTE-045`（字节·改写，面灵 6 篇；平台跨公司考察 198 次，仅供参考）线程池接收任务后怎样调度？哪些参数与拒绝策略影响运行行为？

<a id="cc-safety"></a>
### 并发安全综合：count++、转账代码审查、共享状态

- 合计 20｜原题场次 1｜网页篇数 5｜面灵题次 14｜涉及公司：字节（原题1/网页5/面灵10）、腾讯（面灵4）
- 代表问法：并发安全综合：count++、转账代码审查、共享状态
- Interview Q (EN)：10 threads each do count++ 10,000 times — what's the result and how do you make it exact?
- 原始问法：
  - `EXP-008-Q08`（字节）10 个线程各做 1 万次 count++，预估输出结果范围？如果要让最终结果等于 10 万，可以有哪些实现方式？只在 count 成员变量上加 volatile 关键字，能不能解决这个并发问题？为什么？
  - `WEB-BYTE-059-Q02`（字节·改写）除互斥锁外，还能怎样组织并发数据访问？
  - `WEB-BYTE-063-Q01`（字节·改写）转账代码审查中，怎样找出并发与原子性缺陷？
  - `WEB-BYTE-116-Q01`（字节·改写）代码审查如何发现缓存工单与转账逻辑中的竞态？
  - `WEB-BYTE-152-Q02`（字节·改写）Java 并发安全应如何按共享状态和同步边界设计？
  - `WEB-BYTE-158-Q02`（字节·改写）线程间传参应怎样处理共享对象与生命周期？
  - `ML-BYTE-Q078`（字节·改写，4 篇，最近 2026-10）保障并发安全/控制资源并发访问有哪些方式
  - `ML-BYTE-Q079`（字节·改写，3 篇，最近 2026-10）代码审查：转账/扣减代码的并发与原子性问题
  - `ML-BYTE-Q080`（字节·改写，2 篇，最近 2026-11）多线程操作任务队列如何保证线程安全
  - `ML-BYTE-Q083`（字节·改写，1 篇，最近 2026-10）并发编程本质要解决什么问题；设计并发框架要考虑什么
  - `ML-TX-Q066`（腾讯·改写，4 篇，最近 2026-05）如何理解线程安全？Java 有哪些实现线程安全的手段

<a id="cc-cas"></a>
### CAS 原理、ABA、与加锁对比

- 合计 18｜原题场次 3｜网页篇数 0｜面灵题次 15｜涉及公司：字节（原题2/面灵7）、腾讯（面灵3）、百度（面灵5）、未注明（原题1）
- 代表问法：CAS 原理、ABA、与加锁对比
- Interview Q (EN)：How does CAS work, what are its drawbacks, and is it always faster than locking?
- 原始问法：
  - `EXP-001-Q20`（未注明）synchronized、CAS、ReentrantLock 相关知识。
  - `EXP-006-Q20`（字节）CAS 的原理与缺点是什么？
  - `EXP-014-Q12`（字节）乐观锁的具体机制，和 CAS 有什么区别？
  - `ML-BYTE-Q064`（字节·改写，5 篇，最近 2026-11）CAS 原理、底层实现与问题
  - `ML-BYTE-Q068`（字节·改写，2 篇，最近 2026-11）CAS 与加锁的对比：优缺点、是否一定更快
  - `ML-TX-Q205`（腾讯·改写，3 篇，最近 2026-09）CAS 是什么？有哪些问题，ABA 如何解决
  - `ML-BD-Q050`（百度·改写，5 篇，最近 2026-10）CAS 原理及问题

<a id="cc-sync"></a>
### synchronized 原理、锁升级、与 ReentrantLock 对比

- 合计 17｜原题场次 1｜网页篇数 0｜面灵题次 16｜涉及公司：字节（面灵6）、腾讯（面灵4）、百度（面灵6）、未注明（原题1）
- 代表问法：synchronized 原理、锁升级、与 ReentrantLock 对比
- Interview Q (EN)：How does synchronized work, how does lock escalation happen, and when use ReentrantLock instead?
- 原始问法：
  - `EXP-001-Q20`（未注明）synchronized、CAS、ReentrantLock 相关知识。
  - `ML-BYTE-Q069`（字节·改写，2 篇，最近 2026-11）synchronized 锁升级过程与条件
  - `ML-TX-Q065`（腾讯·改写，4 篇，最近 2026-10）volatile 与 synchronized 的区别和底层实现
  - `ML-BD-Q051`（百度·改写，3 篇，最近 2026-11）synchronized 与 Lock/ReentrantLock 的区别
  - `ML-BD-Q053`（百度·改写，3 篇，最近 2026-09）Java 有哪些锁？synchronized 底层原理
  - `QB-BYTE-044`（字节·改写，面灵 3 篇；平台跨公司考察 200 次，仅供参考）synchronized 怎样获取和释放锁？怎样解释锁状态变化？
  - `QB-BYTE-050`（字节·改写，面灵 1 篇；平台跨公司考察 169 次，仅供参考）ReentrantLock 和 synchronized 怎样选？公平与非公平获取怎样实现？

<a id="cc-volatile"></a>
### volatile、可见性、JMM、happens-before

- 合计 14｜原题场次 2｜网页篇数 1｜面灵题次 11｜涉及公司：字节（原题2/网页1/面灵5）、腾讯（面灵3）、百度（面灵3）
- 代表问法：volatile、可见性、JMM、happens-before
- Interview Q (EN)：What does volatile guarantee, and why doesn't it make count++ atomic?
- 原始问法：
  - `EXP-006-Q12`（字节）volatile 关键字的作用是什么？
  - `EXP-006-Q13`（字节）什么是可见性？为什么加了该关键字其他线程就能看到，不加则看不到？
  - `EXP-006-Q14`（字节）happen-before 规则包含哪些？
  - `EXP-008-Q08`（字节）10 个线程各做 1 万次 count++，预估输出结果范围？如果要让最终结果等于 10 万，可以有哪些实现方式？只在 count 成员变量上加 volatile 关键字，能不能解决这个并发问题？为什么？
  - `WEB-BYTE-181-Q01`（字节·改写）JMM 下的可见性、有序性与原子性应怎样区分？
  - `ML-BYTE-Q070`（字节·改写，2 篇，最近 2026-04）Java 内存模型（JMM）
  - `ML-TX-Q067`（腾讯·改写，3 篇，最近 2026-10）JMM 如何保证可见性、有序性、原子性？工作内存与主内存如何同步
  - `ML-BD-Q052`（百度·改写，3 篇，最近 2026-11）volatile 与 Java 内存模型
  - `QB-BYTE-057`（字节·改写，面灵 3 篇；平台跨公司考察 137 次，仅供参考）volatile 提供哪些可见性与有序性保证？对复合操作的原子性有何限制？

<a id="cc-threadlocal"></a>
### ThreadLocal 原理、线程池下泄漏、TraceId 传递

- 合计 13｜原题场次 0｜网页篇数 2｜面灵题次 11｜涉及公司：字节（网页2/面灵7）、腾讯（面灵1）、百度（面灵3）
- 代表问法：ThreadLocal 原理、线程池下泄漏、TraceId 传递
- Interview Q (EN)：How does ThreadLocal work, and how do you pass a TraceId across thread pools?
- 原始问法：
  - `WEB-BYTE-014-Q01`（字节·改写）跨线程执行时，如何保留请求链路的 Trace 上下文？
  - `WEB-BYTE-091-Q01`（字节·改写）线程池复用场景下，ThreadLocal 为什么需要清理？
  - `ML-BYTE-Q085`（字节·改写，3 篇，最近 2026-11）主线程与线程池/子线程如何传递 TraceId
  - `ML-BYTE-Q086`（字节·改写，3 篇，最近 2026-09）线程池/虚拟线程下 ThreadLocal 的问题
  - `ML-BYTE-Q087`（字节·改写，1 篇，最近 2026-10）ThreadLocal 实现原理与线程隔离
  - `ML-TX-Q072`（腾讯·改写，1 篇，最近 2026-05）ThreadLocal 的作用、原理及如何实现线程隔离
  - `ML-BD-Q060`（百度·改写，3 篇，最近 2026-09）ThreadLocal 原理与内存泄漏

<a id="cc-vthread"></a>
### 虚拟线程：原理、Pinning、适用场景

- 合计 11｜原题场次 1｜网页篇数 4｜面灵题次 6｜涉及公司：字节（网页4/面灵3）、腾讯（原题1）、百度（面灵3）
- 代表问法：虚拟线程：原理、Pinning、适用场景
- Interview Q (EN)：What are virtual threads, why are they cheap, and when do they pin?
- 原始问法：
  - `EXP-005-Q09`（腾讯）怎么理解虚拟线程，用自己的话讲一下
  - `WEB-BYTE-077-Q01`（字节·改写）虚拟线程的适用边界与事务原子性应如何分别说明？
  - `WEB-BYTE-139-Q01`（字节·改写）虚拟线程和原生镜像应怎样按工作负载评估收益？
  - `WEB-BYTE-144-Q02`（字节·改写）虚拟线程 Pinning 与阻塞调用怎样影响调度？
  - `WEB-BYTE-174-Q01`（字节·改写）虚拟线程与普通线程的执行和切换有什么差异？
  - `ML-BYTE-Q089`（字节·改写，3 篇，最近 2026-11）虚拟线程：与平台线程的区别、为何开销小、适用场景
  - `ML-BD-Q061`（百度·改写，3 篇，最近 2026-09）虚拟线程是什么，与平台线程/协程的区别

<a id="cc-locks"></a>
### Java 锁分类：乐观/悲观、公平/非公平

- 合计 11｜原题场次 0｜网页篇数 0｜面灵题次 11｜涉及公司：字节（面灵7）、腾讯（面灵1）、百度（面灵3）
- 代表问法：Java 锁分类：乐观/悲观、公平/非公平
- Interview Q (EN)：What kinds of locks does Java have (optimistic/pessimistic, fair/unfair)?
- 原始问法：
  - `ML-BYTE-Q066`（字节·改写，3 篇，最近 2026-10）Java 中有哪些锁？本地锁的实现方式
  - `ML-BYTE-Q067`（字节·改写，3 篇，最近 2026-10）乐观锁与悲观锁的区别
  - `ML-BYTE-Q071`（字节·改写，1 篇，最近 2026-03）公平锁与非公平锁
  - `ML-TX-Q070`（腾讯·改写，1 篇，最近 2026-03）Java 锁有哪些实现方式
  - `ML-BD-Q053`（百度·改写，3 篇，最近 2026-09）Java 有哪些锁？synchronized 底层原理

<a id="cc-aqs"></a>
### AQS 原理与 ReentrantLock 实现

- 合计 7｜原题场次 0｜网页篇数 1｜面灵题次 6｜涉及公司：字节（网页1/面灵4）、百度（面灵2）
- 代表问法：AQS 原理与 ReentrantLock 实现
- Interview Q (EN)：How does AQS manage the sync state and wait queue? How is ReentrantLock built on it?
- 原始问法：
  - `WEB-BYTE-052-Q01`（字节·改写）AQS 怎样组织等待线程与同步状态？
  - `ML-BYTE-Q065`（字节·改写，4 篇，最近 2026-11）AQS 原理及 ReentrantLock 实现
  - `ML-BD-Q054`（百度·改写，2 篇，最近 2026-08）AQS 如何实现同步

<a id="cc-completable"></a>
### CompletableFuture 异步编排与异常传播

- 合计 7｜原题场次 0｜网页篇数 1｜面灵题次 6｜涉及公司：字节（网页1/面灵5）、百度（面灵1）
- 代表问法：CompletableFuture 异步编排与异常传播
- Interview Q (EN)：How do you orchestrate async tasks with CompletableFuture and handle partial failures?
- 原始问法：
  - `WEB-BYTE-113-Q01`（字节·改写）CompletableFuture 的部分任务失败时，怎样汇总结果？
  - `ML-BYTE-Q088`（字节·改写，3 篇，最近 2026-12）CompletableFuture 编排：并行、依赖、失败处理
  - `ML-BYTE-Q090`（字节·改写，2 篇，最近 2026-09）Java 异步执行的实现方式及异常如何传播
  - `ML-BD-Q063`（百度·改写，1 篇，最近 2026-08）CompletableFuture 解决什么问题、实现原理，get() 会阻塞吗

<a id="cc-limit"></a>
### 并发度控制：信号量、会话内串行/会话间并行、异步调度器

- 合计 6｜原题场次 2｜网页篇数 2｜面灵题次 2｜涉及公司：字节（原题2/网页2/面灵2）
- 代表问法：并发度控制：信号量、会话内串行/会话间并行、异步调度器
- Interview Q (EN)：How do you limit concurrency (semaphores, per-session serial / cross-session parallel)?
- 原始问法：
  - `EXP-007-Q17`（字节）会话内串行、会话间并行的任务调度具体是如何实现的？
  - `EXP-011-Q01`（字节）系统的分层并发控制是怎么实现的？
  - `EXP-011-Q02`（字节）如何使用信号量控制整个任务生命周期的并发量？
  - `EXP-011-Q03`（字节）为什么选择信号量进行并发控制？
  - `EXP-011-Q04`（字节）为什么控制整条任务链路的并发，而不是只控制某一个执行环节？
  - `EXP-011-Q12`（字节）请求级幂等和会话级并发控制有什么区别？
  - `WEB-BYTE-042-Q02`（字节·改写）并发受限的异步调度器，怎样确保失败也释放执行名额？
  - `WEB-BYTE-130-Q01`（字节·改写）异步调度器怎样限制并发并返回各任务完成状态？
  - `ML-BYTE-Q082`（字节·改写，1 篇，最近 2026-11）信号量与线程池分别如何限制并发
  - `ML-BYTE-Q323`（字节·改写，1 篇，最近 2026-06）实现支持动态批处理的请求队列（伪代码）

<a id="cc-singleton"></a>
### 线程安全的延迟单例（DCL + volatile）

- 合计 5｜原题场次 0｜网页篇数 2｜面灵题次 3｜涉及公司：字节（网页2/面灵3）
- 代表问法：线程安全的延迟单例（DCL + volatile）
- Interview Q (EN)：Write a thread-safe lazy singleton with double-checked locking.
- 原始问法：
  - `WEB-BYTE-146-Q02`（字节·改写）线程安全的延迟单例应怎样组织初始化？
  - `WEB-BYTE-155-Q01`（字节·改写）如何实现线程安全且延迟创建的单例？
  - `ML-BYTE-Q081`（字节·改写，2 篇，最近 2026-08）手写线程安全的懒汉式单例（双重检查锁 + volatile）
  - `ML-BYTE-U06`（字节·改写，12-16 新增 1 篇，累计 3 篇，对应 `ML-BYTE-Q081`）手写线程安全的懒汉式单例（双重检查锁 + volatile）

<a id="cc-singleflight"></a>
### 请求合并 / singleflight

- 合计 4｜原题场次 0｜网页篇数 2｜面灵题次 2｜涉及公司：字节（网页2/面灵2）
- 代表问法：请求合并 / singleflight
- Interview Q (EN)：How do you collapse concurrent requests for the same key into one backend call?
- 原始问法：
  - `WEB-BYTE-007-Q02`（字节·改写）同一素材的并发计算如何合并，并阻止旧版本覆盖新缓存？
  - `WEB-BYTE-127-Q01`（字节·改写）热点请求怎样合并为一次回源，而不串行化不同键？
  - `ML-BYTE-Q120`（字节·改写，2 篇，最近 2026-10）手写 singleflight

<a id="cc-ways"></a>
### Java 并发编程方式 / 创建线程的方式

- 合计 3｜原题场次 1｜网页篇数 0｜面灵题次 2｜涉及公司：腾讯（面灵1）、百度（面灵1）、未注明（原题1）
- 代表问法：Java 并发编程方式 / 创建线程的方式
- Interview Q (EN)：What are the ways to do concurrent programming / create threads in Java?
- 原始问法：
  - `EXP-001-Q18`（未注明）Java 有哪些并发编程方式？
  - `EXP-001-Q19`（未注明）除了线程，还有哪些并发方式？
  - `ML-TX-Q073`（腾讯·改写，1 篇，最近 2026-03）线程的创建方式、创建过程和生命周期
  - `ML-BD-Q062`（百度·改写，1 篇，最近 2026-09）Java 创建线程有哪些方式
  - `QB-BYTE-059`（字节·改写，面灵 0 篇；平台跨公司考察 122 次，仅供参考）Java 可以通过哪些方式创建并执行线程任务？

<a id="cc-wait-sleep"></a>
### wait vs sleep

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 代表问法：wait vs sleep
- Interview Q (EN)：What is the difference between wait() and sleep() regarding the monitor lock?
- 原始问法：
  - `ML-TX-Q068`（腾讯·改写，1 篇，最近 2026-04）sleep() 和 wait() 的区别
  - `QB-BYTE-051`（字节·改写，面灵 0 篇；平台跨公司考察 166 次，仅供参考）线程调用 wait 与 sleep 之后，对象锁和恢复条件有何区别？

## JVM

<a id="jvm-gc"></a>
### GC：对象存活判定、回收算法、收集器（G1/CMS/ZGC）、STW

- 合计 34｜原题场次 1｜网页篇数 0｜面灵题次 33｜涉及公司：字节（面灵13）、腾讯（面灵11）、百度（面灵9）、未注明（原题1）
- 代表问法：GC：对象存活判定、回收算法、收集器（G1/CMS/ZGC）、STW
- Interview Q (EN)：How does the JVM decide an object is garbage, and how do G1 and CMS differ?
- 原始问法：
  - `EXP-001-Q21`（未注明）Java 垃圾回收是怎么实现的？
  - `ML-BYTE-Q092`（字节·改写，4 篇，最近 2026-09）垃圾收集器分类；G1 工作过程；CMS vs G1
  - `ML-BYTE-Q093`（字节·改写，3 篇，最近 2026-06）如何判断对象已死亡/可回收
  - `ML-BYTE-Q094`（字节·改写，1 篇，最近 2026-09）ZGC 如何让回收与应用线程并发执行
  - `ML-BYTE-Q095`（字节·改写，1 篇，最近 2026-04）STW 是什么；GC 是否必须 STW
  - `ML-TX-Q077`（腾讯·改写，10 篇，最近 2026-06）Java 垃圾回收机制：怎么判断垃圾，有哪些 GC 算法和收集器（CMS/G1/ZGC）
  - `ML-TX-Q079`（腾讯·改写，1 篇，最近 2026-04）强、软、弱、虚引用的回收逻辑
  - `ML-BD-Q064`（百度·改写，5 篇，最近 2026-11）垃圾回收算法与分代
  - `ML-BD-Q065`（百度·改写，2 篇，最近 2026-11）如何判定对象是垃圾？为何不用引用计数
  - `ML-BD-Q066`（百度·改写，2 篇，最近 2026-09）常见垃圾回收器；并发标记的影响（SATB/增量更新）
  - `QB-BYTE-046`（字节·改写，面灵 4 篇；平台跨公司考察 195 次，仅供参考）JVM 怎样识别和回收垃圾对象？常见算法有什么取舍？

<a id="jvm-tuning"></a>
### OOM、内存泄漏、Full GC 频繁、线上排查

- 合计 33｜原题场次 0｜网页篇数 1｜面灵题次 32｜涉及公司：字节（网页1/面灵13）、腾讯（面灵12）、百度（面灵7）
- 代表问法：OOM、内存泄漏、Full GC 频繁、线上排查
- Interview Q (EN)：Full GC is happening frequently in production — how do you troubleshoot?
- 原始问法：
  - `WEB-BYTE-180-Q02`（字节·改写）Kafka 可靠性与 JVM 故障排查应分别收集什么证据？
  - `ML-BYTE-Q096`（字节·改写，3 篇，最近 2026-12）内存泄漏与 OOM 的区别；有 GC 为何还会泄漏
  - `ML-BYTE-Q097`（字节·改写，3 篇，最近 2026-10）线上 Full GC 频繁如何排查
  - `ML-BYTE-Q098`（字节·改写，2 篇，最近 2026-09）GC 只停 10ms，系统却卡顿 10s，如何排查
  - `ML-BYTE-Q099`（字节·改写，2 篇，最近 2026-09）线上 OOM 如何定位与优化；JVM 排查调优经历
  - `ML-BYTE-Q100`（字节·改写，1 篇，最近 2026-09）直接内存/堆外内存持续增长如何定位
  - `ML-BYTE-Q101`（字节·改写，1 篇，最近 2026-04）栈溢出的常见情况
  - `ML-TX-Q078`（腾讯·改写，1 篇，最近 2026-12）有 GC 为什么还会内存泄漏？常见场景
  - `ML-TX-Q080`（腾讯·改写，8 篇，最近 2026-11）什么情况下会频繁 Full GC？线上频繁 GC/OOM 怎么排查
  - `ML-TX-Q081`（腾讯·改写，3 篇，最近 2026-04）Java 内存使用率过高如何定位？JVM 排查常用命令，是否有调优经验
  - `ML-BD-Q067`（百度·改写，5 篇，最近 2026-09）JVM/GC 问题怎么排查和调优？
  - `ML-BD-Q068`（百度·改写，2 篇，最近 2026-08）Full GC 很长或很频繁怎么办
  - `ML-BYTE-U08`（字节·改写，12-16 新增 1 篇，累计 4 篇，对应 `ML-BYTE-Q096`）内存泄漏与 OOM 的区别；有 GC 为何还会泄漏

<a id="jvm-memory"></a>
### 运行时数据区 / 对象创建 / JNI

- 合计 24｜原题场次 0｜网页篇数 0｜面灵题次 24｜涉及公司：字节（面灵9）、腾讯（面灵11）、百度（面灵4）
- 代表问法：运行时数据区 / 对象创建 / JNI
- Interview Q (EN)：What does each JVM runtime data area store?
- 原始问法：
  - `ML-BYTE-Q091`（字节·改写，2 篇，最近 2026-10）对象创建步骤与生命周期
  - `ML-BYTE-Q104`（字节·改写，1 篇，最近 2026-04）Native 方法（JNI）在 JVM 中如何运行
  - `ML-TX-Q060`（腾讯·改写，1 篇，最近 2026-03）自定义类 TreeNode{String name; int value} 一个对象占多少内存
  - `ML-TX-Q074`（腾讯·改写，8 篇，最近 2026-11）JVM 运行时内存区域如何划分？哪些线程共享、哪些独占
  - `ML-TX-Q075`（腾讯·改写，1 篇，最近 2026-11）为什么区分虚拟机栈和本地方法栈？本地方法栈执行什么，Java 是否嵌入了 C/C++
  - `ML-TX-Q076`（腾讯·改写，1 篇，最近 2026-11）JDK 8 永久代改为元空间的背景，解决了什么问题
  - `ML-BD-Q069`（百度·改写，3 篇，最近 2026-09）JVM 运行时数据区，哪些线程共享
  - `ML-BD-Q070`（百度·改写，1 篇，最近 2026-08）堆外内存是什么？Java 程序如何跑在操作系统上
  - `ML-BYTE-U07`（字节·改写，12-16 新增 1 篇，累计 6 篇，对应 `QB-BYTE-054`）JVM 运行时数据区如何划分
  - `QB-BYTE-054`（字节·改写，面灵 5 篇；平台跨公司考察 146 次，仅供参考）JVM 的运行时数据区分别保存什么？

<a id="jvm-jit"></a>
### JIT / GraalVM 原生镜像 / AOT

- 合计 4｜原题场次 0｜网页篇数 1｜面灵题次 3｜涉及公司：字节（网页1/面灵3）
- 代表问法：JIT / GraalVM 原生镜像 / AOT
- Interview Q (EN)：How does JIT tiered compilation balance startup and peak performance? When use GraalVM native image?
- 原始问法：
  - `WEB-BYTE-139-Q01`（字节·改写）虚拟线程和原生镜像应怎样按工作负载评估收益？
  - `ML-BYTE-Q102`（字节·改写，1 篇，最近 2026-09）JIT 与分层编译如何平衡启动与运行性能
  - `ML-BYTE-Q103`（字节·改写，1 篇，最近 2026-09）GraalVM 原生镜像相比 JVM 的优势与适用场景
  - `ML-BYTE-Q113`（字节·改写，1 篇，最近 2026-09）Spring Boot 3 的 AOT 编译与 GraalVM 的关系

<a id="jvm-classload"></a>
### 类加载与双亲委派

- 合计 3｜原题场次 0｜网页篇数 0｜面灵题次 3｜涉及公司：字节（面灵1）、腾讯（面灵1）、百度（面灵1）
- 代表问法：类加载与双亲委派
- Interview Q (EN)：How does class loading work under the parent delegation model?
- 原始问法：
  - `ML-TX-Q091`（腾讯·改写，1 篇，最近 2026-03）Spring Boot 如何加载外部依赖（类加载器）
  - `ML-BD-Q071`（百度·改写，1 篇，最近 2026-07）类加载流程（new User() 时发生什么）
  - `QB-BYTE-053`（字节·改写，面灵 1 篇；平台跨公司考察 153 次，仅供参考）类加载器怎样按双亲委派规则查找类？

## Spring

<a id="sp-boot"></a>
### Spring Boot 自动配置、常用注解、设计模式

- 合计 13｜原题场次 0｜网页篇数 0｜面灵题次 13｜涉及公司：字节（面灵10）、腾讯（面灵3）
- 代表问法：Spring Boot 自动配置、常用注解、设计模式
- Interview Q (EN)：How does Spring Boot decide which auto-configurations to load?
- 原始问法：
  - `ML-BYTE-Q107`（字节·改写，2 篇，最近 2026-11）（无具体题）Spring / Spring Boot 泛问八股
  - `ML-BYTE-Q108`（字节·改写，2 篇，最近 2026-09）Spring 常用注解；@Value 的用法
  - `ML-BYTE-Q112`（字节·改写，1 篇，最近 2026-10）Spring 中用到的设计模式
  - `ML-BYTE-Q114`（字节·改写，1 篇，最近 2026-09）项目中用了 MVC 哪些部分、Spring Cloud 哪些组件
  - `ML-TX-Q088`（腾讯·改写，1 篇，最近 2026-08）如何提升 Spring Boot 项目的启动速度
  - `ML-TX-Q090`（腾讯·改写，1 篇，最近 2026-03）Spring Boot 启动类有哪些注解；如何解决跨域
  - `ML-TX-Q091`（腾讯·改写，1 篇，最近 2026-03）Spring Boot 如何加载外部依赖（类加载器）
  - `ML-BYTE-U09`（字节·改写，12-16 新增 1 篇，累计 4 篇，对应 `QB-BYTE-056`）Spring Boot 启动流程、自动配置与自定义 Starter
  - `QB-BYTE-056`（字节·改写，面灵 3 篇；平台跨公司考察 139 次，仅供参考）Spring Boot 在启动时如何决定加载哪些自动配置？

<a id="sp-ioc"></a>
### IoC / DI、三层架构协作

- 合计 11｜原题场次 1｜网页篇数 1｜面灵题次 9｜涉及公司：字节（网页1/面灵2）、腾讯（面灵4）、百度（面灵3）、未注明（原题1）
- 代表问法：IoC / DI、三层架构协作
- Interview Q (EN)：What is IoC / dependency injection, and what are its benefits?
- 原始问法：
  - `EXP-001-Q22`（未注明）Spring IoC 是什么？
  - `WEB-BYTE-166-Q02`（字节·改写）控制器、业务层和持久层怎样通过依赖注入协作？
  - `ML-BYTE-Q110`（字节·改写，2 篇，最近 2026-09）IoC/依赖注入是什么及好处；三层架构如何交互
  - `ML-TX-Q082`（腾讯·改写，3 篇，最近 2026-10）了解哪些 Java 框架？Spring 的核心原理（IOC/AOP），是否用过 Maven
  - `ML-TX-Q089`（腾讯·改写，1 篇，最近 2026-05）Java 中哪些注解可以实现依赖注入
  - `ML-BD-Q072`（百度·改写，2 篇，最近 2026-08）IoC/DI 的原理与好处
  - `ML-BD-Q076`（百度·改写，1 篇，最近 2026-08）注入注解 @Autowired 与 @Resource 的区别；同类型多个 Bean 怎么注入、如何控制优先级

<a id="sp-bean"></a>
### Bean 生命周期与扩展点

- 合计 7｜原题场次 1｜网页篇数 1｜面灵题次 5｜涉及公司：字节（网页1/面灵3）、百度（面灵2）、未注明（原题1）
- 代表问法：Bean 生命周期与扩展点
- Interview Q (EN)：Describe the Spring Bean lifecycle and its extension points.
- 原始问法：
  - `EXP-001-Q23`（未注明）Spring Bean 的生命周期是怎样的？
  - `WEB-BYTE-176-Q02`（字节·改写）Spring Bean 创建与循环依赖如何联系起来解释？
  - `ML-BYTE-Q106`（字节·改写，3 篇，最近 2026-09）Bean 初始化流程/生命周期；初始化前可用哪些扩展点
  - `ML-BD-Q074`（百度·改写，2 篇，最近 2026-08）Bean 是单例吗？生命周期与后置处理器

<a id="sp-aop"></a>
### AOP 底层原理

- 合计 6｜原题场次 0｜网页篇数 0｜面灵题次 6｜涉及公司：字节（面灵1）、腾讯（面灵3）、百度（面灵2）
- 代表问法：AOP 底层原理
- Interview Q (EN)：How is Spring AOP implemented under the hood?
- 原始问法：
  - `ML-BYTE-Q115`（字节·改写，1 篇，最近 2026-04）AOP 底层原理
  - `ML-TX-Q082`（腾讯·改写，3 篇，最近 2026-10）了解哪些 Java 框架？Spring 的核心原理（IOC/AOP），是否用过 Maven
  - `ML-BD-Q073`（百度·改写，2 篇，最近 2026-08）AOP 原理与分类

<a id="sp-circular"></a>
### 循环依赖与三级缓存

- 合计 6｜原题场次 0｜网页篇数 2｜面灵题次 4｜涉及公司：字节（网页2/面灵3）、百度（面灵1）
- 代表问法：循环依赖与三级缓存
- Interview Q (EN)：How does Spring resolve circular dependencies with the three-level cache?
- 原始问法：
  - `WEB-BYTE-173-Q01`（字节·改写）Spring 的循环依赖应怎样结合对象创建过程解释？
  - `WEB-BYTE-176-Q02`（字节·改写）Spring Bean 创建与循环依赖如何联系起来解释？
  - `ML-BD-Q075`（百度·改写，1 篇，最近 2026-08）循环依赖为什么用三级缓存而不是二级
  - `QB-BYTE-047`（字节·改写，面灵 3 篇；平台跨公司考察 183 次，仅供参考）Spring 怎样处理 Bean 循环依赖？三级缓存各做什么？

<a id="sp-mybatis"></a>
### MyBatis 与 Spring Boot 集成

- 合计 5｜原题场次 0｜网页篇数 1｜面灵题次 4｜涉及公司：字节（网页1/面灵1）、腾讯（面灵3）
- 代表问法：MyBatis 与 Spring Boot 集成
- Interview Q (EN)：How does MyBatis plug into Spring Boot?
- 原始问法：
  - `WEB-BYTE-027-Q01`（字节·改写）MyBatis 接入 Spring Boot 的关键衔接点在哪里？
  - `ML-BYTE-Q111`（字节·改写，1 篇，最近 2026-11）MyBatis 源码：Environment 类及如何适配 Spring Boot
  - `ML-TX-Q083`（腾讯·改写，2 篇，最近 2026-05）什么是 SQL 注入？MyBatis 如何防止
  - `ML-TX-Q092`（腾讯·改写，1 篇，最近 2026-03）MyBatis 的缓存机制

<a id="sp-tx"></a>
### @Transactional 原理与失效场景

- 合计 5｜原题场次 0｜网页篇数 0｜面灵题次 5｜涉及公司：字节（面灵3）、腾讯（面灵2）
- 代表问法：@Transactional 原理与失效场景
- Interview Q (EN)：How does @Transactional work, and when does it silently fail?
- 原始问法：
  - `ML-BYTE-Q105`（字节·改写，3 篇，最近 2026-11）@Transactional 原理与事务失效场景
  - `ML-TX-Q084`（腾讯·改写，2 篇，最近 2026-05）@Transactional 什么时候不生效？同类内部调用后抛异常是否回滚

<a id="sp-mvc"></a>
### Spring MVC 请求处理流程

- 合计 3｜原题场次 0｜网页篇数 0｜面灵题次 3｜涉及公司：字节（面灵2）、腾讯（面灵1）
- 代表问法：Spring MVC 请求处理流程
- Interview Q (EN)：How does Spring MVC route a request to a controller?
- 原始问法：
  - `ML-BYTE-Q109`（字节·改写，2 篇，最近 2026-09）Spring MVC 如何处理一次请求并映射到 Controller
  - `ML-TX-Q085`（腾讯·改写，1 篇，最近 2026-11）Spring Boot 中一个 HTTP 请求如何分发到业务代码？让你实现路由怎么做

## MySQL

<a id="db-isolation"></a>
### 隔离级别、并发问题、RR 与幻读

- 合计 48｜原题场次 3｜网页篇数 3｜面灵题次 42｜涉及公司：字节（原题1/网页3/面灵23）、腾讯（原题1/面灵11）、百度（面灵8）、未注明（原题1）
- 代表问法：隔离级别、并发问题、RR 与幻读
- Interview Q (EN)：What are the isolation levels, and does Repeatable Read fully prevent phantom reads?
- 原始问法：
  - `EXP-005-Q18`（腾讯）mysql 并发事务产生的问题和事务隔离级别
  - `EXP-010-Q25`（未注明）了解 MySQL 的事务隔离机制吗？
  - `EXP-010-Q26`（未注明）事务之间的冲突，比如幻读，是怎么回事？
  - `EXP-014-Q05`（字节）可重复读是否完全消除了幻读？解决幻读要把数据库的隔离级别要设置成什么？
  - `WEB-BYTE-143-Q02`（字节·改写）RR 隔离、间隙锁与联合索引怎样共同影响查询？
  - `WEB-BYTE-157-Q02`（字节·改写）事务隔离如何防止不同类型的并发读取异常？
  - `WEB-BYTE-173-Q02`（字节·改写）事务读异常与 B+ 树索引各解决什么问题？
  - `ML-BYTE-Q015`（字节·改写，7 篇，最近 2026-10）RR 下如何解决幻读？MVCC 与间隙锁/临键锁如何配合
  - `ML-TX-Q013`（腾讯·改写，7 篇，最近 2026-05）事务隔离级别有哪些？各解决什么问题，InnoDB 默认哪个
  - `ML-TX-Q014`（腾讯·改写，4 篇，最近 2026-05）MVCC 原理是什么？RR 下如何解决幻读
  - `ML-BD-Q016`（百度·改写，6 篇，最近 2026-11）四种隔离级别及脏读、不可重复读、幻读
  - `ML-BD-Q020`（百度·改写，2 篇，最近 2026-10）MySQL 如何解决不可重复读与幻读？
  - `QB-BYTE-034`（字节·改写，面灵 16 篇；平台跨公司考察 292 次，仅供参考）事务隔离级别各自允许哪些并发现象？如何理解默认配置？

<a id="db-bplus"></a>
### 索引底层：为什么用 B+ 树（vs B 树/哈希/二叉树/跳表）

- 合计 42｜原题场次 6｜网页篇数 2｜面灵题次 34｜涉及公司：字节（原题3/网页2/面灵15）、腾讯（原题1/面灵13）、百度（面灵6）、未注明（原题2）
- 代表问法：索引底层：为什么用 B+ 树（vs B 树/哈希/二叉树/跳表）
- Interview Q (EN)：Why does InnoDB use a B+ tree instead of a hash table, binary tree or skip list?
- 原始问法：
  - `EXP-001-Q27`（未注明）MySQL 索引是什么？底层如何实现？
  - `EXP-001-Q28`（未注明）为什么 MySQL 索引采用 B+ 树？
  - `EXP-005-Q15`（腾讯）mysql 的 innodb 为什么是 b+树索引
  - `EXP-009-Q20`（字节）B+ 树和二叉树有什么区别
  - `EXP-009-Q21`（字节）为什么 Mysql 不用哈希表用二叉树
  - `EXP-011-Q27`（字节）MySQL 索引的物理结构和逻辑结构是什么？
  - `EXP-011-Q28`（字节）B+ 树索引有什么特点？
  - `EXP-012-Q09`（未注明）MySQL 索引为什么用 B+ 树，聚簇和非聚簇区别
  - `EXP-014-Q09`（字节）索引为什么用 B+ 树而不用其他数据结构？为什么不用跳表？
  - `WEB-BYTE-028-Q01`（字节·改写）B+ 树的结构特点如何影响 SQL 调优？
  - `WEB-BYTE-173-Q02`（字节·改写）事务读异常与 B+ 树索引各解决什么问题？
  - `ML-TX-Q001`（腾讯·改写，10 篇，最近 2026-10）MySQL 索引为什么用 B+ 树（而非 B 树/红黑树/哈希表）？B 树与 B+ 树有何区别
  - `ML-TX-Q004`（腾讯·改写，3 篇，最近 2026-09）B+ 树增删查改的复杂度与更新过程；页分裂；并发访问时如何加锁
  - `ML-BD-Q003`（百度·改写，4 篇，最近 2026-11）MySQL 索引为什么用 B+ 树（而不是 B 树/红黑树/哈希）？
  - `ML-BD-Q006`（百度·改写，2 篇，最近 2026-11）B+ 树索引的存储细节：叶子/非叶子存什么、单值查询怎么走、树高几层
  - `ML-BYTE-U01`（字节·改写，12-16 新增 1 篇，累计 15 篇，对应 `QB-BYTE-037`）MySQL 索引为什么用 B+ 树（而非 B 树/红黑树/哈希）？
  - `QB-BYTE-037`（字节·改写，面灵 14 篇；平台跨公司考察 232 次，仅供参考）为什么 InnoDB 选用 B+ 树来组织索引？与 B 树或哈希相比有何取舍？

<a id="db-acid"></a>
### 事务 ACID 及实现（undo/redo/锁/MVCC）

- 合计 33｜原题场次 4｜网页篇数 2｜面灵题次 27｜涉及公司：字节（原题3/网页2/面灵18）、腾讯（原题1/面灵4）、百度（面灵5）
- 代表问法：事务 ACID 及实现（undo/redo/锁/MVCC）
- Interview Q (EN)：What are ACID properties and how does InnoDB implement each one?
- 原始问法：
  - `EXP-005-Q17`（腾讯）mysql 事务的特性，分别是怎么实现的
  - `EXP-007-Q04`（字节）MySQL 事务有哪些特性？
  - `EXP-007-Q05`（字节）MySQL 事务的原子性、一致性、隔离性和持久性分别是如何实现的？
  - `EXP-009-Q22`（字节）什么是事务，事务的特性的什么
  - `EXP-009-Q23`（字节）Mysql 是怎么实现事务特性的
  - `EXP-011-Q20`（字节）什么是数据库事务？
  - `EXP-011-Q21`（字节）数据库事务的 ACID 四个特性分别是什么？
  - `EXP-011-Q22`（字节）数据库通过什么机制实现事务的 ACID 特性？
  - `WEB-BYTE-077-Q01`（字节·改写）虚拟线程的适用边界与事务原子性应如何分别说明？
  - `WEB-BYTE-178-Q01`（字节·改写）索引设计与事务使用怎样结合真实项目举例？
  - `ML-BYTE-Q016`（字节·改写，4 篇，最近 2026-10）事务回滚/原子性如何实现（undo log）？
  - `ML-TX-Q015`（腾讯·改写，3 篇，最近 2026-03）事务 ACID 是什么？MySQL 如何实现事务
  - `ML-TX-Q043`（腾讯·改写，1 篇，最近 2026-04）MySQL 事务和 Redis 事务有什么区别
  - `ML-BD-Q017`（百度·改写，5 篇，最近 2026-11）事务是什么？ACID 及各自如何保证
  - `ML-BYTE-U03`（字节·改写，12-16 新增 2 篇，累计 14 篇，对应 `QB-BYTE-039`）事务的 ACID 特性及 InnoDB 如何保证
  - `QB-BYTE-039`（字节·改写，面灵 12 篇；平台跨公司考察 176 次，仅供参考）数据库如何实现事务的四项 ACID 保证？

<a id="db-slow"></a>
### 慢查询定位与优化（EXPLAIN、执行计划）

- 合计 33｜原题场次 1｜网页篇数 5｜面灵题次 27｜涉及公司：字节（原题1/网页5/面灵12）、腾讯（面灵11）、百度（面灵4）
- 代表问法：慢查询定位与优化（EXPLAIN、执行计划）
- Interview Q (EN)：A SQL query suddenly gets slow in production. How do you locate the cause?
- 原始问法：
  - `EXP-008-Q09`（字节）给出表结构与 SQL 查询语句，找出会造成慢查询的问题点。
  - `WEB-BYTE-017-Q01`（字节·改写）作为数据库负责人，怎样从多个层次安排性能治理？
  - `WEB-BYTE-064-Q02`（字节·改写）线上 SQL 延迟突然变大时，应怎样收集证据定位？
  - `WEB-BYTE-111-Q02`（字节·改写）分析数据库优化与实时轮播场景应怎样分别拆解瓶颈？
  - `WEB-BYTE-135-Q02`（字节·改写）慢 SQL 排查应怎样区分索引使用与其他耗时？
  - `WEB-BYTE-183-Q02`（字节·改写）MySQL 查询变慢时，应怎样从执行计划定位问题？
  - `ML-BYTE-Q008`（字节·改写，1 篇，最近 2026-11）什么是 N+1 查询问题？如何优化？
  - `ML-TX-Q008`（腾讯·改写，11 篇，最近 2026-09）慢查询如何定位和优化？EXPLAIN 看哪些字段
  - `ML-BD-Q010`（百度·改写，4 篇，最近 2026-10）慢 SQL 如何排查与优化？
  - `QB-BYTE-036`（字节·改写，面灵 11 篇；平台跨公司考察 243 次，仅供参考）线上 SQL 变慢时，如何定位原因并验证优化效果？

<a id="db-log"></a>
### redo / undo / binlog 与两阶段提交

- 合计 28｜原题场次 0｜网页篇数 3｜面灵题次 25｜涉及公司：字节（网页3/面灵10）、腾讯（面灵8）、百度（面灵7）
- 代表问法：redo / undo / binlog 与两阶段提交
- Interview Q (EN)：What do redo log, undo log and binlog do, and why is two-phase commit needed?
- 原始问法：
  - `WEB-BYTE-120-Q01`（字节·改写）MySQL 各类日志如何配合提交与故障恢复？
  - `WEB-BYTE-154-Q02`（字节·改写）事务回滚与宕机恢复的日志职责应怎样区分？
  - `WEB-BYTE-155-Q02`（字节·改写）数据库日志的提交先后与故障恢复如何关联？
  - `ML-BYTE-Q019`（字节·改写，5 篇，最近 2026-11）redo log、undo log、binlog 各自作用
  - `ML-BYTE-Q020`（字节·改写，5 篇，最近 2026-10）为什么需要两阶段提交？redo 与 binlog 如何协调、崩溃后如何恢复
  - `ML-TX-Q018`（腾讯·改写，3 篇，最近 2026-05）redo log、undo log、binlog 各自作用？为什么需要这些日志
  - `ML-TX-Q019`（腾讯·改写，2 篇，最近 2026-03）MySQL（与 Redis）主从复制如何进行？主从延迟可以从哪些层面避免
  - `ML-TX-Q020`（腾讯·改写，1 篇，最近 2026-05）binlog 怎么用于数据同步？全量同步与增量同步的区别
  - `ML-TX-Q021`（腾讯·改写，1 篇，最近 2026-03）redo log 在磁盘上怎么存、有哪些落盘策略
  - `ML-TX-Q022`（腾讯·改写，1 篇，最近 2026-03）UPDATE t SET t=t+1 WHERE id=10 的完整执行过程
  - `ML-BD-Q024`（百度·改写，4 篇，最近 2026-11）主从复制如何工作？从库延迟大怎么定位
  - `ML-BD-Q025`（百度·改写，3 篇，最近 2026-09）MySQL 有哪些日志？redo/undo/binlog 各做什么，有了 binlog 为何还要 redo

<a id="db-cluster"></a>
### 聚簇索引 / 二级索引 / 回表 / 覆盖索引

- 合计 27｜原题场次 3｜网页篇数 0｜面灵题次 24｜涉及公司：字节（原题2/面灵9）、腾讯（面灵8）、百度（面灵7）、未注明（原题1）
- 代表问法：聚簇索引 / 二级索引 / 回表 / 覆盖索引
- Interview Q (EN)：What is stored in clustered vs secondary index leaves? When does a lookup go back to the table?
- 原始问法：
  - `EXP-011-Q29`（字节）二级索引的叶子节点保存的是什么？
  - `EXP-012-Q09`（未注明）MySQL 索引为什么用 B+ 树，聚簇和非聚簇区别
  - `EXP-014-Q08`（字节）说一下覆盖索引和回表
  - `ML-TX-Q002`（腾讯·改写，6 篇，最近 2026-11）索引有哪些类型？聚簇索引与二级（非聚簇）索引的区别
  - `ML-TX-Q006`（腾讯·改写，2 篇，最近 2026-06）覆盖索引与回表是什么？覆盖索引有什么好处
  - `ML-BD-Q001`（百度·改写，7 篇，最近 2026-11）聚簇索引与二级索引区别？什么是回表、覆盖索引？
  - `QB-BYTE-035`（字节·改写，面灵 9 篇；平台跨公司考察 286 次，仅供参考）聚簇索引与二级索引如何组织数据？什么情况下会回表？

<a id="db-mvcc"></a>
### MVCC 与 ReadView、快照读 vs 当前读

- 合计 27｜原题场次 3｜网页篇数 1｜面灵题次 23｜涉及公司：字节（原题1/网页1/面灵10）、腾讯（面灵4）、百度（面灵9）、未注明（原题2）
- 代表问法：MVCC 与 ReadView、快照读 vs 当前读
- Interview Q (EN)：How does MVCC use undo versions and ReadView to decide visibility?
- 原始问法：
  - `EXP-004-Q24`（未注明）介绍一下 MySQL MVCC 的原理，以及快照读和当前读的区别。
  - `EXP-012-Q10`（未注明）MVCC 和 ReadView 怎么解决脏读和不可重复读
  - `EXP-014-Q04`（字节）InnoDB 的 MVCC 是如何实现的？
  - `WEB-BYTE-134-Q02`（字节·改写）分布式锁与 MVCC 分别处理哪些并发冲突？
  - `ML-TX-Q014`（腾讯·改写，4 篇，最近 2026-05）MVCC 原理是什么？RR 下如何解决幻读
  - `ML-BD-Q018`（百度·改写，5 篇，最近 2026-11）MVCC 如何实现？
  - `ML-BD-Q019`（百度·改写，2 篇，最近 2026-11）ReadView 什么时候生成？RC 与 RR 有何不同
  - `ML-BD-Q020`（百度·改写，2 篇，最近 2026-10）MySQL 如何解决不可重复读与幻读？
  - `QB-BYTE-040`（字节·改写，面灵 10 篇；平台跨公司考察 156 次，仅供参考）MVCC 如何基于版本数据和 ReadView 决定记录是否可见？

<a id="db-index-design"></a>
### 索引设计原则、成本与验证（EXPLAIN、ICP）

- 合计 23｜原题场次 2｜网页篇数 3｜面灵题次 18｜涉及公司：字节（原题2/网页3/面灵10）、腾讯（面灵1）、百度（面灵7）
- 代表问法：索引设计原则、成本与验证（EXPLAIN、ICP）
- Interview Q (EN)：How do you decide which columns to index and verify that an index is used?
- 原始问法：
  - `EXP-007-Q12`（字节）链路追踪数据表建立了哪些索引？
  - `EXP-014-Q06`（字节）建立索引的判断标准是什么？
  - `WEB-BYTE-029-Q02`（字节·改写）给表增加索引前，应如何衡量查询收益与维护成本？
  - `WEB-BYTE-052-Q02`（字节·改写）数据库选择索引时，应怎样结合查询条件与成本判断？
  - `WEB-BYTE-178-Q01`（字节·改写）索引设计与事务使用怎样结合真实项目举例？
  - `ML-BYTE-Q001`（字节·改写，9 篇，最近 2026-12）如何设计索引？依据什么原则、如何验证生效？
  - `ML-BYTE-Q004`（字节·改写，1 篇，最近 2026-11）了解索引下推（ICP）吗？
  - `ML-TX-Q007`（腾讯·改写，1 篇，最近 2026-04）业务表的索引怎么设计（签到表等）
  - `ML-BD-Q007`（百度·改写，2 篇，最近 2026-11）给定 SQL 如何建索引？要考虑哪些因素？
  - `ML-BD-Q008`（百度·改写，1 篇，最近 2026-08）索引下推（ICP）如何减少回表？
  - `ML-BD-Q009`（百度·改写，4 篇，最近 2026-11）如何设计一张表（用户表、关注表、会话/消息表）？

<a id="db-locks"></a>
### MySQL 锁：行/表/页锁、共享/排他、间隙锁/临键锁

- 合计 21｜原题场次 2｜网页篇数 2｜面灵题次 17｜涉及公司：字节（原题1/网页2/面灵13）、腾讯（面灵2）、百度（面灵2）、未注明（原题1）
- 代表问法：MySQL 锁：行/表/页锁、共享/排他、间隙锁/临键锁
- Interview Q (EN)：What locks does InnoDB take, and when are gap and next-key locks used?
- 原始问法：
  - `EXP-011-Q23`（字节）你了解哪些数据库锁？
  - `EXP-011-Q24`（字节）行锁、页锁和表锁有什么区别？
  - `EXP-011-Q25`（字节）共享锁和排他锁有什么区别？
  - `EXP-012-Q11`（未注明）间隙锁和临键锁在什么语句下触发
  - `WEB-BYTE-027-Q02`（字节·改写）联合索引选择与 RR 隔离下的加锁应怎样结合分析？
  - `WEB-BYTE-143-Q02`（字节·改写）RR 隔离、间隙锁与联合索引怎样共同影响查询？
  - `ML-BYTE-Q015`（字节·改写，7 篇，最近 2026-10）RR 下如何解决幻读？MVCC 与间隙锁/临键锁如何配合
  - `ML-BYTE-Q017`（字节·改写，6 篇，最近 2026-12）MySQL 有哪些锁？行锁/表锁及 RR 下的加锁规则
  - `ML-TX-Q016`（腾讯·改写，2 篇，最近 2026-04）MySQL 有哪些锁？什么情况下锁表、什么情况下加记录锁/临键锁
  - `ML-BD-Q022`（百度·改写，1 篇，最近 2026-10）死锁怎么排查？
  - `ML-BD-Q023`（百度·改写，1 篇，最近 2026-09）MySQL 行锁、间隙锁、临键锁

<a id="db-composite"></a>
### 联合索引与最左前缀（含范围/排序场景）

- 合计 20｜原题场次 2｜网页篇数 2｜面灵题次 16｜涉及公司：字节（原题1/网页2/面灵10）、腾讯（原题1/面灵2）、百度（面灵4）
- 代表问法：联合索引与最左前缀（含范围/排序场景）
- Interview Q (EN)：For index (a,b,c), can "a=1 AND c=3" use the index? What about "a>1 AND b>2 ORDER BY b"?
- 原始问法：
  - `EXP-005-Q16`（腾讯）联合索引为什么要遵循最左前缀规则
  - `EXP-014-Q07`（字节）联合索引 (a, b, c)，a=1 AND c=3 能用索引吗？a>1 AND b>2 呢？如果加一个 ORDER BY b 呢？
  - `WEB-BYTE-027-Q02`（字节·改写）联合索引选择与 RR 隔离下的加锁应怎样结合分析？
  - `WEB-BYTE-158-Q01`（字节·改写）联合索引怎样根据排序结构支持查询？
  - `ML-BYTE-Q002`（字节·改写，2 篇，最近 2026-11）联合索引底层如何存储/实现？
  - `ML-TX-Q005`（腾讯·改写，2 篇，最近 2026-11）联合索引最左前缀：给出几种查询判断能否命中、为何只能部分命中
  - `ML-BD-Q004`（百度·改写，4 篇，最近 2026-11）联合索引最左匹配：缺中间列、顺序颠倒、遇范围时能用到几列？
  - `QB-BYTE-043`（字节·改写，面灵 8 篇；平台跨公司考察 63 次，仅供参考）联合索引按什么顺序生效？怎样判断能否利用最左前缀？

<a id="db-optimistic"></a>
### 数据库乐观锁 vs 悲观锁（版本号/CAS）

- 合计 19｜原题场次 3｜网页篇数 1｜面灵题次 15｜涉及公司：字节（原题2/网页1/面灵7）、腾讯（面灵2）、百度（面灵6）、未注明（原题1）
- 代表问法：数据库乐观锁 vs 悲观锁（版本号/CAS）
- Interview Q (EN)：Optimistic vs pessimistic locking in the database — how do they resolve conflicts?
- 原始问法：
  - `EXP-004-Q21`（未注明）支付和关单时乐观锁如何使用？为什么选择乐观锁而不是悲观锁？
  - `EXP-011-Q26`（字节）乐观锁和悲观锁有什么区别？
  - `EXP-014-Q12`（字节）乐观锁的具体机制，和 CAS 有什么区别？
  - `WEB-BYTE-102-Q02`（字节·改写）文档并发更新怎样保留版本并防止相互覆盖？
  - `ML-BYTE-Q133`（字节·改写，1 篇，最近 2026-09）多个任务竞争更新同一状态如何避免？
  - `ML-BYTE-Q174`（字节·改写，2 篇，最近 2026-10）若投递是 exactly once，还需要乐观锁兜底吗？
  - `ML-BYTE-Q190`（字节·改写，1 篇，最近 2026-11）多线程并发改 status，A 改后 B 再改应失败，怎么设计？
  - `ML-BYTE-Q269`（字节·改写，1 篇，最近 2026-10）MongoDB 字段级 Patch 与 CAS 版本控制各解决什么问题
  - `ML-TX-Q017`（腾讯·改写，2 篇，最近 2026-04）只靠 MySQL 如何保证并发更新安全（余额扣减、重复点赞）？乐观锁与悲观锁怎么选
  - `ML-BD-Q021`（百度·改写，4 篇，最近 2026-10）乐观锁与悲观锁的区别和实现
  - `ML-BD-Q096`（百度·改写，1 篇，最近 2026-11）同一账户并发变更拿不到锁怎么办；如何防止旧数据覆盖新数据
  - `ML-BD-Q222`（百度·改写，1 篇，最近 2026-08）用 Java 乐观锁（版本号）实现库存扣减
  - `QB-BYTE-042`（字节·改写，面灵 2 篇；平台跨公司考察 64 次，仅供参考）数据库乐观锁与悲观锁如何处理冲突，分别适合什么情况？

<a id="db-index-fail"></a>
### 索引失效场景

- 合计 17｜原题场次 0｜网页篇数 0｜面灵题次 17｜涉及公司：字节（面灵9）、腾讯（面灵3）、百度（面灵5）
- 代表问法：索引失效场景
- Interview Q (EN)：Which query patterns prevent MySQL from using an index?
- 原始问法：
  - `ML-TX-Q003`（腾讯·改写，3 篇，最近 2026-10）索引失效有哪些场景
  - `ML-BD-Q002`（百度·改写，5 篇，最近 2026-11）索引失效有哪些场景？
  - `QB-BYTE-033`（字节·改写，面灵 9 篇；平台跨公司考察 326 次，仅供参考）哪些查询写法会让 MySQL 索引无法有效使用？

<a id="db-engine"></a>
### 存储引擎：InnoDB 特性、MyISAM、LSM、Server 层

- 合计 16｜原题场次 1｜网页篇数 1｜面灵题次 14｜涉及公司：字节（网页1/面灵6）、腾讯（面灵4）、百度（面灵4）、未注明（原题1）
- 代表问法：存储引擎：InnoDB 特性、MyISAM、LSM、Server 层
- Interview Q (EN)：What storage engines do you know, and what makes InnoDB different?
- 原始问法：
  - `EXP-001-Q24`（未注明）MySQL 使用的存储引擎是什么？
  - `EXP-001-Q25`（未注明）除了 InnoDB，还知道哪些存储引擎？
  - `EXP-001-Q26`（未注明）InnoDB 有什么特性？
  - `WEB-BYTE-021-Q01`（字节·改写）选择 LSM 存储引擎时，应怎样与 InnoDB 比较？
  - `ML-BYTE-Q011`（字节·改写，1 篇，最近 2026-11）MySQL Server 层与引擎层如何划分？
  - `ML-BYTE-Q012`（字节·改写，1 篇，最近 2026-11）LSM-Tree 与 InnoDB（B+ 树）有何不同？
  - `ML-BYTE-Q013`（字节·改写，1 篇，最近 2026-09）数据碎片是什么、如何处理？数据页如何组织？
  - `ML-TX-Q023`（腾讯·改写，2 篇，最近 2026-09）MySQL 整体结构是怎样的？你对 MySQL 了解多少
  - `ML-TX-Q024`（腾讯·改写，1 篇，最近 2026-09）MySQL 和 PostgreSQL 的区别与各自优缺点
  - `ML-TX-Q026`（腾讯·改写，1 篇，最近 2026-04）MySQL 有哪些存储引擎？InnoDB 与 MyISAM 区别（事务、外键）
  - `ML-BD-Q013`（百度·改写，2 篇，最近 2026-10）介绍 InnoDB / MySQL 整体架构
  - `ML-BD-Q014`（百度·改写，1 篇，最近 2026-10）B+ 树与 LSM 树的读写特点及适用场景
  - `ML-BD-Q015`（百度·改写，1 篇，最近 2026-10）数据库备份：单机还是集群，逻辑备份与物理备份区别
  - `QB-BYTE-041`（字节·改写，面灵 3 篇；平台跨公司考察 152 次，仅供参考）InnoDB 和 MyISAM 的索引、事务与锁能力有什么差异？

<a id="db-sql"></a>
### 手写 SQL：分组聚合、HAVING、TopN

- 合计 15｜原题场次 1｜网页篇数 2｜面灵题次 12｜涉及公司：字节（原题1/网页2/面灵8）、腾讯（面灵2）、百度（面灵2）
- 代表问法：手写 SQL：分组聚合、HAVING、TopN
- Interview Q (EN)：Write SQL with GROUP BY / HAVING / Top-N (e.g. top students by total score).
- 原始问法：
  - `EXP-009-Q24`（字节）sql 写个索引
  - `WEB-BYTE-174-Q02`（字节·改写）SQL 分组聚合后，怎样求学生总分的前几名？
  - `WEB-BYTE-179-Q02`（字节·改写）查询每门选课都达标的学生，应怎样写分组条件？
  - `ML-BYTE-Q005`（字节·改写，8 篇，最近 2026-12）手写 SQL（分组聚合/HAVING/TopN/第 N 高等）
  - `ML-TX-Q012`（腾讯·改写，1 篇，最近 2026-04）查看表结构用什么 SQL
  - `ML-TX-Q305`（腾讯·改写，1 篇，最近 2026-03）滑动窗口算法题 + SQL 题
  - `ML-BD-Q011`（百度·改写，2 篇，最近 2026-12）手写 SQL（条件聚合、分组 TopN、第 N 名）

<a id="db-index-types"></a>
### MySQL 索引类型

- 合计 14｜原题场次 0｜网页篇数 0｜面灵题次 14｜涉及公司：字节（面灵10）、百度（面灵4）
- 代表问法：MySQL 索引类型
- Interview Q (EN)：What index types does MySQL have, and what queries do they suit?
- 原始问法：
  - `ML-BD-Q005`（百度·改写，4 篇，最近 2026-08）索引有什么作用？有哪些分类？项目里用了哪些索引？
  - `ML-BYTE-U02`（字节·改写，12-16 新增 1 篇，累计 10 篇，对应 `QB-BYTE-038`）MySQL 索引有哪些类型？谈谈你对索引的理解
  - `QB-BYTE-038`（字节·改写，面灵 9 篇；平台跨公司考察 182 次，仅供参考）常见 MySQL 索引类型分别适合什么查询？

<a id="db-sharding"></a>
### 分库分表与跨片查询/分页

- 合计 11｜原题场次 1｜网页篇数 0｜面灵题次 10｜涉及公司：字节（面灵2）、腾讯（面灵3）、百度（面灵5）、未注明（原题1）
- 代表问法：分库分表与跨片查询/分页
- Interview Q (EN)：Why shard, and how do you handle cross-shard queries and pagination?
- 原始问法：
  - `EXP-012-Q20`（未注明）分库分表后，跨片查询和分页怎么处理
  - `ML-BYTE-Q007`（字节·改写，2 篇，最近 2026-12）为什么要分库分表？分表流程及分表后的事务问题
  - `ML-TX-Q009`（腾讯·改写，3 篇，最近 2026-04）数据量和并发上来后 MySQL 怎么扛？几十亿数据如何优化、何时分库分表
  - `ML-BD-Q102`（百度·改写，2 篇，最近 2026-08）分库分表怎么做，迁移时如何不停服
  - `ML-BD-Q115`（百度·改写，3 篇，最近 2026-10）如何让 MySQL 扛住海量请求、避免请求直接打到 DB

<a id="db-pagination"></a>
### 深分页优化与游标分页

- 合计 10｜原题场次 0｜网页篇数 2｜面灵题次 8｜涉及公司：字节（网页2/面灵4）、腾讯（面灵2）、百度（面灵2）
- 代表问法：深分页优化与游标分页
- Interview Q (EN)：How do you optimize deep pagination, and why does a cursor need a stable unique sort key?
- 原始问法：
  - `WEB-BYTE-128-Q02`（字节·改写）深分页改为游标后，为什么还需稳定的唯一排序条件？
  - `WEB-BYTE-182-Q01`（字节·改写）大表深分页如何改用稳定游标？
  - `ML-BYTE-Q006`（字节·改写，4 篇，最近 2026-12）深分页如何优化？
  - `ML-TX-Q010`（腾讯·改写，1 篇，最近 2026-09）LIMIT offset 深分页为什么越往后越慢？怎么优化
  - `ML-TX-Q011`（腾讯·改写，1 篇，最近 2026-06）数据库上百万条数据要一次取出，如何优化
  - `ML-BD-Q012`（百度·改写，2 篇，最近 2026-09）深分页如何优化？

<a id="db-es"></a>
### Elasticsearch 原理与 MySQL 对比 / 读写分离

- 合计 8｜原题场次 1｜网页篇数 0｜面灵题次 7｜涉及公司：字节（面灵2）、腾讯（面灵3）、百度（面灵2）、未注明（原题1）
- 代表问法：Elasticsearch 原理与 MySQL 对比 / 读写分离
- Interview Q (EN)：How does Elasticsearch index data differently from MySQL?
- 原始问法：
  - `EXP-012-Q22`（未注明）ES 写入和查询分离怎么设计，深分页怎么优化
  - `ML-BYTE-Q009`（字节·改写，1 篇，最近 2026-09）MySQL 与 Elasticsearch 区别，两者索引有何不同？
  - `ML-BYTE-Q272`（字节·改写，1 篇，最近 2026-09）Elasticsearch 基本原理与适用场景
  - `ML-TX-Q025`（腾讯·改写，1 篇，最近 2026-05）项目为何同时用 MySQL 和 ES？只用一个行不行，两者数据如何保持一致
  - `ML-TX-Q223`（腾讯·改写，2 篇，最近 2026-12）倒排索引为什么叫「倒排」？原理是什么（ES）
  - `ML-BD-Q118`（百度·改写，2 篇，最近 2026-09）搜索平台设计；什么场景用 Elasticsearch、为什么快

<a id="db-types"></a>
### 数据类型：CHAR/VARCHAR、INT 字节、大文本

- 合计 5｜原题场次 0｜网页篇数 0｜面灵题次 5｜涉及公司：字节（面灵5）
- 代表问法：数据类型：CHAR/VARCHAR、INT 字节、大文本
- Interview Q (EN)：CHAR vs VARCHAR; how many bytes is INT/BIGINT; should large text be indexed?
- 原始问法：
  - `ML-BYTE-Q003`（字节·改写，2 篇，最近 2026-10）大文本字段（如聊天内容）用什么类型，适合放进索引吗？
  - `ML-BYTE-Q010`（字节·改写，2 篇，最近 2026-09）CHAR 与 VARCHAR 区别？用 CHAR 存字符串 "0" 如何处理？
  - `ML-BYTE-Q014`（字节·改写，1 篇，最近 2026-03）int/bigint 占几字节？varchar(20) 存几个字符？int(11) 含义？

## Redis

<a id="rd-cache-problems"></a>
### 缓存穿透 / 击穿 / 雪崩、布隆过滤器

- 合计 41｜原题场次 1｜网页篇数 3｜面灵题次 37｜涉及公司：字节（网页3/面灵17）、腾讯（面灵13）、百度（面灵7）、未注明（原题1）
- 代表问法：缓存穿透 / 击穿 / 雪崩、布隆过滤器
- Interview Q (EN)：What are cache penetration, breakdown and avalanche, and how do you handle each?
- 原始问法：
  - `EXP-012-Q13`（未注明）缓存穿透、击穿、雪崩分别怎么处理，布隆过滤器误判率怎么降
  - `WEB-BYTE-094-Q02`（字节·改写）缓存过滤、并发回源和空值保护怎样组合？
  - `WEB-BYTE-127-Q01`（字节·改写）热点请求怎样合并为一次回源，而不串行化不同键？
  - `WEB-BYTE-166-Q01`（字节·改写）缓存删除失败和集中失效时，怎样维持可用性？
  - `ML-BYTE-Q030`（字节·改写，3 篇，最近 2026-10）布隆过滤器原理、误判率及不支持删除怎么办
  - `ML-TX-Q045`（腾讯·改写，4 篇，最近 2026-11）布隆过滤器的原理、特点和如何提高准确率
  - `ML-TX-Q046`（腾讯·改写，4 篇，最近 2026-05）缓存穿透、击穿、雪崩分别是什么，怎么解决
  - `ML-TX-Q047`（腾讯·改写，3 篇，最近 2026-11）逻辑过期怎么防击穿？和物理过期有什么区别，为什么要配分布式锁
  - `ML-TX-Q049`（腾讯·改写，2 篇，最近 2026-04）缓存雪崩已经压垮数据库和服务，如何立即止损
  - `ML-BD-Q033`（百度·改写，5 篇，最近 2026-11）缓存穿透、击穿、雪崩及解决
  - `ML-BD-Q036`（百度·改写，2 篇，最近 2026-10）布隆过滤器原理，会误判吗？在秒杀链路起什么作用
  - `QB-BYTE-025`（字节·改写，面灵 14 篇；平台跨公司考察 410 次，仅供参考）什么情况下会出现缓存穿透、击穿和雪崩？如何分别处理？

<a id="rd-consistency"></a>
### 缓存与数据库一致性：更新顺序、删除失败补偿

- 合计 36｜原题场次 2｜网页篇数 7｜面灵题次 27｜涉及公司：字节（原题2/网页7/面灵14）、腾讯（面灵8）、百度（面灵5）
- 代表问法：缓存与数据库一致性：更新顺序、删除失败补偿
- Interview Q (EN)：Should you update the DB or the cache first? How do you compensate if the cache delete fails?
- 原始问法：
  - `EXP-003-Q09`（字节）更新数据库的时候应该先更新mysql还是redis
  - `EXP-009-Q11`（字节）最终数据还是存在数据库里吗，那这些商铺的数据新增或者修改的时候 redis 怎么感知的
  - `EXP-009-Q12`（字节）要下架一个商铺的数据，是先写数据库再写 redis 吗
  - `WEB-BYTE-007-Q02`（字节·改写）同一素材的并发计算如何合并，并阻止旧版本覆盖新缓存？
  - `WEB-BYTE-075-Q01`（字节·改写）消息顺序和缓存一致性应如何落到实际业务链路？
  - `WEB-BYTE-097-Q02`（字节·改写）缓存更新失败与秒杀扣库存失败应怎样分别恢复？
  - `WEB-BYTE-114-Q02`（字节·改写）数据库更新后的缓存删除失败，应怎样补偿？
  - `WEB-BYTE-162-Q01`（字节·改写）缓存异步刷库除一致性外，还需要防范哪些风险？
  - `WEB-BYTE-166-Q01`（字节·改写）缓存删除失败和集中失效时，怎样维持可用性？
  - `WEB-BYTE-167-Q02`（字节·改写）先写缓存再批量落库时，故障与恶意流量如何影响数据？
  - `ML-BYTE-Q032`（字节·改写，2 篇，最近 2026-10）先写缓存再刷库如何同步？缓存读写策略有哪些
  - `ML-BYTE-Q034`（字节·改写，1 篇，最近 2026-09）代码审查：查库并写入缓存的代码有哪些问题
  - `ML-BYTE-Q226`（字节·改写，1 篇，最近 2026-10）代码审查：查库工单并缓存的代码有何问题？
  - `ML-TX-Q044`（腾讯·改写，6 篇，最近 2026-11）缓存与数据库一致性：更新数据库时缓存怎么处理？删缓存失败、乱序怎么办
  - `ML-TX-Q048`（腾讯·改写，2 篇，最近 2026-04）延迟双删是什么？基于什么考虑，sleep 时间怎么定
  - `ML-BD-Q034`（百度·改写，5 篇，最近 2026-11）缓存与数据库一致性怎么保证？
  - `QB-BYTE-028`（字节·改写，面灵 10 篇；平台跨公司考察 258 次，仅供参考）数据库发生变更后，如何处理缓存更新、失效与失败补偿？

<a id="rd-ds"></a>
### Redis 数据结构底层（SDS、Hash、Set、GEO）

- 合计 33｜原题场次 2｜网页篇数 2｜面灵题次 29｜涉及公司：字节（网页2/面灵8）、腾讯（原题1/面灵10）、百度（面灵11）、未注明（原题1）
- 代表问法：Redis 数据结构底层（SDS、Hash、Set、GEO）
- Interview Q (EN)：What are the underlying encodings of Redis data types?
- 原始问法：
  - `EXP-004-Q25`（未注明）结合项目中的 Redis 使用，讲一下 Redis 常用数据结构的底层实现。
  - `EXP-005-Q19`（腾讯）redis 的基础数据结构
  - `WEB-BYTE-083-Q01`（字节·改写）位置检索选择 Redis GEO 时，应怎样比较数据库方案？
  - `WEB-BYTE-118-Q02`（字节·改写）Redis 底层结构与常见网络问题应怎样结合场景解释？
  - `ML-BYTE-Q023`（字节·改写，1 篇，最近 2026-11）String 底层 SDS 如何实现与扩容？
  - `ML-BYTE-Q024`（字节·改写，1 篇，最近 2026-10）GEO 底层原理，为何不直接查数据库？
  - `ML-BYTE-Q025`（字节·改写，1 篇，最近 2026-03）Set 底层如何存储与实现？
  - `ML-TX-Q027`（腾讯·改写，7 篇，最近 2026-10）Redis 有哪些数据结构？各自底层实现和使用场景
  - `ML-TX-Q029`（腾讯·改写，2 篇，最近 2026-04）HyperLogLog、Bitmap 的原理和场景（如统计连续 7 天都活跃的用户）
  - `ML-TX-Q030`（腾讯·改写，1 篇，最近 2026-09）String（SDS）和 Set 的底层实现
  - `ML-BD-Q026`（百度·改写，8 篇，最近 2026-11）Redis 常见数据结构及底层编码
  - `ML-BD-Q028`（百度·改写，1 篇，最近 2026-11）SDS 如何实现？是否以 \0 结尾、是否二进制安全
  - `ML-BD-Q029`（百度·改写，1 篇，最近 2026-11）稀疏的雪花 ID 直接当 Bitmap 偏移量有什么后果
  - `ML-BD-Q030`（百度·改写，1 篇，最近 2026-09）Hash 的底层原理
  - `QB-BYTE-026`（字节·改写，面灵 5 篇；平台跨公司考察 392 次，仅供参考）Redis 常用数据类型的底层表示与适用场景有哪些？

<a id="rd-cluster"></a>
### 主从复制、哨兵、Cluster、槽迁移

- 合计 30｜原题场次 2｜网页篇数 2｜面灵题次 26｜涉及公司：字节（网页2/面灵9）、腾讯（原题1/面灵10）、百度（面灵7）、未注明（原题1）
- 代表问法：主从复制、哨兵、Cluster、槽迁移
- Interview Q (EN)：How does Redis replication work, and what happens if the master dies before syncing?
- 原始问法：
  - `EXP-005-Q20`（腾讯）redis 有哪些集群模式
  - `EXP-005-Q22`（腾讯）redis 是 cp 还是 ap
  - `EXP-010-Q20`（未注明）了解 Redis 的巨从架构吗？
  - `EXP-010-Q21`（未注明）为什么需要主节点？能不能复制十个节点后访问任意一个？
  - `EXP-010-Q22`（未注明）主节点挂了，如何保证从节点与它有相同的数据？
  - `EXP-010-Q23`（未注明）如果主节点挂之前，数据还没同步到从节点，怎么办？
  - `WEB-BYTE-066-Q02`（字节·改写）Redis 的线程与集群设计各解决什么问题？
  - `WEB-BYTE-187-Q01`（字节·改写）Redis Cluster 扩缩容怎样迁移槽与数据？
  - `ML-BYTE-Q039`（字节·改写，4 篇，最近 2026-10）Redis Cluster 原理：哈希槽分配与扩缩容迁移
  - `ML-BYTE-Q040`（字节·改写，3 篇，最近 2026-10）主从复制如何实现？主节点向从节点传什么
  - `ML-BYTE-Q041`（字节·改写，2 篇，最近 2026-10）Redis 宕机如何保证可用性（哨兵/集群）？
  - `ML-TX-Q019`（腾讯·改写，2 篇，最近 2026-03）MySQL（与 Redis）主从复制如何进行？主从延迟可以从哪些层面避免
  - `ML-TX-Q038`（腾讯·改写，5 篇，最近 2026-06）Redis 有哪些高可用方案？主从、哨兵、Cluster 有何区别，挂了怎么办
  - `ML-TX-Q039`（腾讯·改写，3 篇，最近 2026-11）Redis Cluster 架构：key 如何落到 slot，集群如何保持一致
  - `ML-BD-Q024`（百度·改写，4 篇，最近 2026-11）主从复制如何工作？从库延迟大怎么定位
  - `ML-BD-Q041`（百度·改写，2 篇，最近 2026-10）Redis 主从同步如何做，能保证一致吗
  - `ML-BD-Q042`（百度·改写，1 篇，最近 2026-08）Redis 故障后系统怎么处理、如何高可用

<a id="rd-zset"></a>
### ZSet 与跳表

- 合计 25｜原题场次 1｜网页篇数 1｜面灵题次 23｜涉及公司：字节（网页1/面灵11）、腾讯（面灵9）、百度（面灵3）、未注明（原题1）
- 代表问法：ZSet 与跳表
- Interview Q (EN)：How is ZSet implemented, and how does a skip list support range queries?
- 原始问法：
  - `EXP-004-Q26`（未注明）ZSet 底层使用什么数据结构实现？
  - `WEB-BYTE-165-Q01`（字节·改写）排行榜选用 ZSet 时，怎样解释跳表与业务查询的关系？
  - `ML-TX-Q028`（腾讯·改写，6 篇，最近 2026-10）ZSet 底层结构是什么？跳表怎么实现查找、插入、删除
  - `ML-TX-Q031`（腾讯·改写，1 篇，最近 2026-04）ZSet 和 Set 的区别
  - `ML-TX-Q032`（腾讯·改写，1 篇，最近 2026-04）ZSet 太重、频繁操作压力大怎么办
  - `ML-TX-Q314`（腾讯·改写，1 篇，最近 2025-10）LevelDB 为何选择跳表，适合哪些场景
  - `ML-BD-Q027`（百度·改写，2 篇，最近 2026-09）ZSet 底层结构，跳表如何支持查找与范围查询
  - `ML-BD-Q189`（百度·改写，1 篇，最近 2026-09）红黑树与跳表的区别
  - `QB-BYTE-032`（字节·改写，面灵 11 篇；平台跨公司考察 56 次，仅供参考）跳表怎样支持有序集合操作？

<a id="rd-why"></a>
### 何时引入 Redis、缓存与数据库职责边界

- 合计 24｜原题场次 3｜网页篇数 1｜面灵题次 20｜涉及公司：字节（原题3/网页1/面灵10）、腾讯（面灵5）、百度（面灵5）
- 代表问法：何时引入 Redis、缓存与数据库职责边界
- Interview Q (EN)：When should you introduce Redis in front of MySQL, and what problem does it solve?
- 原始问法：
  - `EXP-003-Q08`（字节）mysql什么时候需要去引入redis
  - `EXP-007-Q02`（字节）Redis 存储待确认操作的具体流程是什么？解决了什么问题？
  - `EXP-009-Q10`（字节）为什么商铺查询要用 redis，解决了什么问题
  - `WEB-BYTE-011-Q01`（字节·改写）缓存系统与关系数据库的职责边界应怎样解释？
  - `ML-TX-Q050`（腾讯·改写，3 篇，最近 2026-04）项目里 Redis 用来做什么？一般什么场景会用 Redis
  - `ML-TX-Q228`（腾讯·改写，2 篇，最近 2026-03）MySQL、Redis（Hive）各自适用场景与异同
  - `ML-BD-Q040`（百度·改写，5 篇，最近 2026-11）为什么用 Redis？与 MySQL 的区别，哪些数据该缓存
  - `QB-BYTE-031`（字节·改写，面灵 10 篇；平台跨公司考察 83 次，仅供参考）项目里哪些场景值得引入 Redis？

<a id="rd-bigkey"></a>
### 大 Key / 热 Key 发现与治理

- 合计 23｜原题场次 1｜网页篇数 4｜面灵题次 18｜涉及公司：字节（网页4/面灵8）、腾讯（面灵7）、百度（面灵3）、未注明（原题1）
- 代表问法：大 Key / 热 Key 发现与治理
- Interview Q (EN)：How do you detect and handle big keys and hot keys in Redis?
- 原始问法：
  - `EXP-012-Q23`（未注明）热 Key 怎么发现，怎么治理，本地缓存和 Redis 怎么配合
  - `WEB-BYTE-123-Q02`（字节·改写）超内存日志排序与 Redis 热点应怎样分别处理？
  - `WEB-BYTE-127-Q02`（字节·改写）大 Key、热 Key 与令牌桶分别怎样治理？
  - `WEB-BYTE-179-Q01`（字节·改写）一人一券的资格记录变大时，怎样避免 Redis 大 Key？
  - `WEB-BYTE-182-Q02`（字节·改写）热 Key 与排行榜的存储结构应怎样按访问模式选择？
  - `ML-BYTE-Q029`（字节·改写，8 篇，最近 2026-11）大 Key 与热 Key 如何发现和解决
  - `ML-TX-Q035`（腾讯·改写，1 篇，最近 2026-04）Redis 内存不够如何定位
  - `ML-TX-Q040`（腾讯·改写，4 篇，最近 2026-11）大 Key 有什么影响、为什么会变慢？怎么拆分和安全删除
  - `ML-TX-Q041`（腾讯·改写，2 篇，最近 2026-11）热点 Key 是什么现象？除本地缓存外还有哪些解法
  - `ML-BD-Q035`（百度·改写，3 篇，最近 2026-11）热 key / 大量相同请求怎么处理？

<a id="rd-persist"></a>
### 持久化 RDB vs AOF

- 合计 20｜原题场次 1｜网页篇数 1｜面灵题次 18｜涉及公司：字节（网页1/面灵9）、腾讯（面灵4）、百度（面灵5）、未注明（原题1）
- 代表问法：持久化 RDB vs AOF
- Interview Q (EN)：How do RDB and AOF persist data, and how do you choose?
- 原始问法：
  - `EXP-012-Q12`（未注明）Redis 为什么快，持久化 RDB 和 AOF 怎么选
  - `WEB-BYTE-078-Q01`（字节·改写）Redis 容量不足时，淘汰与持久化分别怎样影响写入？
  - `ML-TX-Q036`（腾讯·改写，4 篇，最近 2026-09）RDB 与 AOF 的原理、区别和风险；混合持久化是什么
  - `ML-BD-Q031`（百度·改写，5 篇，最近 2026-11）RDB 与 AOF 的机制和优缺点
  - `ML-BYTE-U04`（字节·改写，12-16 新增 1 篇，累计 9 篇，对应 `QB-BYTE-030`）RDB 与 AOF 原理、区别与选择；为何用子进程
  - `QB-BYTE-030`（字节·改写，面灵 8 篇；平台跨公司考察 230 次，仅供参考）RDB 和 AOF 怎样落盘？如何选择持久化策略？

<a id="rd-lua"></a>
### Lua 脚本原子性

- 合计 19｜原题场次 2｜网页篇数 1｜面灵题次 16｜涉及公司：字节（原题1/网页1/面灵5）、腾讯（面灵6）、百度（面灵5）、未注明（原题1）
- 代表问法：Lua 脚本原子性
- Interview Q (EN)：Why is a Redis Lua script atomic, and what if it fails halfway?
- 原始问法：
  - `EXP-004-Q18`（未注明）项目中使用 Redis 和脚本判断用户下单资格，脚本具体做了哪些事情？
  - `EXP-007-Q03`（字节）为什么 Redis 中的 Lua 脚本能够实现原子操作？
  - `WEB-BYTE-103-Q02`（字节·改写）Redis 令牌桶如何完成原子的令牌补充与扣减？
  - `ML-BYTE-Q035`（字节·改写，5 篇，最近 2026-10）Lua 脚本为什么能保证原子性？执行一半报错怎么办
  - `ML-TX-Q042`（腾讯·改写，5 篇，最近 2026-05）Lua 脚本如何保证原子性？单条命令为何原子、Redis 有哪些原子指令
  - `ML-TX-Q043`（腾讯·改写，1 篇，最近 2026-04）MySQL 事务和 Redis 事务有什么区别
  - `ML-BD-Q038`（百度·改写，5 篇，最近 2026-11）Lua 脚本 / 原子命令如何保证扣库存不超卖？

<a id="rd-expire"></a>
### 过期删除与内存淘汰策略

- 合计 18｜原题场次 0｜网页篇数 2｜面灵题次 16｜涉及公司：字节（网页2/面灵10）、腾讯（面灵3）、百度（面灵3）
- 代表问法：过期删除与内存淘汰策略
- Interview Q (EN)：Is a key deleted immediately when it expires? What eviction policies exist?
- 原始问法：
  - `WEB-BYTE-078-Q01`（字节·改写）Redis 容量不足时，淘汰与持久化分别怎样影响写入？
  - `WEB-BYTE-113-Q02`（字节·改写）Redis 过期与淘汰策略怎样影响容量边界上的写入？
  - `ML-BYTE-Q027`（字节·改写，6 篇，最近 2026-12）内存满了怎么办？内存淘汰策略有哪些
  - `ML-BYTE-Q028`（字节·改写，4 篇，最近 2026-11）Key 过期后会立即删除、释放内存吗？
  - `ML-TX-Q037`（腾讯·改写，3 篇，最近 2026-09）Redis 的过期删除和内存淘汰：TTL 怎么实现，LRU 策略是怎样的
  - `ML-BD-Q032`（百度·改写，3 篇，最近 2026-11）内存满了怎么办？过期删除与淘汰策略

<a id="rd-perf"></a>
### Redis 为什么快 / 线程模型 / IO 线程

- 合计 15｜原题场次 1｜网页篇数 2｜面灵题次 12｜涉及公司：字节（网页2/面灵9）、腾讯（面灵3）、未注明（原题1）
- 代表问法：Redis 为什么快 / 线程模型 / IO 线程
- Interview Q (EN)：Why is Redis fast? How do IO threads relate to the command-execution thread?
- 原始问法：
  - `EXP-012-Q12`（未注明）Redis 为什么快，持久化 RDB 和 AOF 怎么选
  - `WEB-BYTE-066-Q02`（字节·改写）Redis 的线程与集群设计各解决什么问题？
  - `WEB-BYTE-181-Q02`（字节·改写）Redis 的 IO 线程与命令执行线程应如何解释？
  - `ML-BYTE-Q026`（字节·改写，1 篇，最近 2026-10）是否测过 Redis 性能，怎么测？
  - `ML-TX-Q033`（腾讯·改写，2 篇，最近 2026-06）Redis 为什么快？是单线程吗，哪里用了多线程，IO 模型是什么
  - `ML-TX-Q034`（腾讯·改写，1 篇，最近 2026-06）Redis 有没有慢查询
  - `QB-BYTE-029`（字节·改写，面灵 8 篇；平台跨公司考察 243 次，仅供参考）Redis 请求处理的高性能来自哪些设计？

<a id="rd-multilevel"></a>
### 多级缓存 / 本地缓存 / TTL 与命中率

- 合计 8｜原题场次 1｜网页篇数 1｜面灵题次 6｜涉及公司：字节（网页1/面灵5）、百度（面灵1）、未注明（原题1）
- 代表问法：多级缓存 / 本地缓存 / TTL 与命中率
- Interview Q (EN)：How do local cache and Redis work together, and how do you evaluate hit rate?
- 原始问法：
  - `EXP-012-Q23`（未注明）热 Key 怎么发现，怎么治理，本地缓存和 Redis 怎么配合
  - `WEB-BYTE-085-Q01`（字节·改写）多级缓存从冷启动到稳定运行，应怎样评估命中与成本？
  - `ML-BYTE-Q031`（字节·改写，2 篇，最近 2026-11）缓存 TTL 如何设置与评估？命中率低的原因
  - `ML-BYTE-Q033`（字节·改写，1 篇，最近 2026-11）Redis 中数据冷转热是怎么做的？
  - `ML-BYTE-Q233`（字节·改写，1 篇，最近 2026-04）为什么使用本地缓存？
  - `ML-BYTE-Q268`（字节·改写，1 篇，最近 2026-11）这算缓存吗？缓存三要素（数据、介质、失效策略）
  - `ML-BD-Q121`（百度·改写，1 篇，最近 2026-09）本地缓存与 Redis 怎么选；进程内缓存放不下怎么办

<a id="rd-key-design"></a>
### Redis Key 设计与结构选择

- 合计 5｜原题场次 0｜网页篇数 0｜面灵题次 5｜涉及公司：字节（面灵5）
- 代表问法：Redis Key 设计与结构选择
- Interview Q (EN)：How do you design Redis keys and choose between String and Hash?
- 原始问法：
  - `ML-BYTE-Q021`（字节·改写，5 篇，最近 2026-11）Redis Key 如何设计？String 还是 Hash，如何选结构

<a id="rd-stream"></a>
### Redis Stream vs Pub/Sub、进度回放

- 合计 3｜原题场次 1｜网页篇数 0｜面灵题次 2｜涉及公司：字节（原题1/面灵2）
- 代表问法：Redis Stream vs Pub/Sub、进度回放
- Interview Q (EN)：Why use Redis Stream instead of Pub/Sub for replayable progress?
- 原始问法：
  - `EXP-011-Q30`（字节）为什么使用 Redis Stream 保存和回放任务进度？
  - `EXP-011-Q31`（字节）Redis Stream 如何通过消息 ID 或游标实现进度回放？
  - `EXP-011-Q32`（字节）Redis Stream 和 Redis Pub/Sub 有什么区别？
  - `EXP-011-Q33`（字节）为什么这个场景不使用 Redis Pub/Sub？
  - `ML-BYTE-Q022`（字节·改写，2 篇，最近 2026-12）Redis Stream 解决什么问题？消费者宕机如何恢复

## 网络

<a id="nw-handshake"></a>
### TCP 三次握手：状态、标志位、为什么不能两次

- 合计 30｜原题场次 2｜网页篇数 1｜面灵题次 27｜涉及公司：字节（网页1/面灵8）、腾讯（原题1/面灵14）、百度（面灵5）、未注明（原题1）
- 代表问法：TCP 三次握手：状态、标志位、为什么不能两次
- Interview Q (EN)：Walk through the TCP three-way handshake. Why not two?
- 原始问法：
  - `EXP-005-Q13`（腾讯）讲一下 tcp 的三次握手，每个阶段是什么状态，分别发送的 ack、syn信号
  - `EXP-005-Q14`（腾讯）为什么 tcp 不能是两次握手
  - `EXP-010-Q12`（未注明）了解 TCP 吗？
  - `EXP-010-Q13`（未注明）TCP 三次握手的原理是什么？
  - `EXP-010-Q14`（未注明）第一次握手丢失或卡住，客户端不是会重传吗？
  - `EXP-010-Q15`（未注明）SYN 发了两次，是不是就有两条连接？
  - `EXP-010-Q16`（未注明）如果只做两次握手，会有什么问题？
  - `WEB-BYTE-163-Q02`（字节·改写）TCP 的建立、释放与可靠传输机制怎样联系起来？
  - `ML-TX-Q170`（腾讯·改写，12 篇，最近 2026-11）TCP 三次握手、四次挥手过程；为什么握手三次、挥手四次
  - `ML-TX-Q178`（腾讯·改写，1 篇，最近 2026-04）客户端 ESTABLISHED 而服务端还在 LISTEN 是什么问题；断电后如何判断连接存活
  - `ML-TX-Q181`（腾讯·改写，1 篇，最近 2026-03）TCP 第一次真正发送数据是什么时候
  - `ML-BD-Q137`（百度·改写，5 篇，最近 2026-09）TCP 三次握手与四次挥手
  - `ML-BYTE-U17`（字节·改写，12-16 新增 1 篇，累计 8 篇，对应 `QB-BYTE-005`、`QB-BYTE-007`）TCP 三次握手与四次挥手，为什么不能是两次/三次
  - `QB-BYTE-005`（字节·改写，面灵 7 篇；平台跨公司考察 313 次，仅供参考）TCP 连接建立的报文和状态怎样变化？为何需要第三次确认？

<a id="nw-tcp-udp"></a>
### TCP vs UDP、UDP 场景、UDP 上做可靠

- 合计 28｜原题场次 1｜网页篇数 0｜面灵题次 27｜涉及公司：字节（面灵7）、腾讯（面灵12）、百度（面灵8）、未注明（原题1）
- 代表问法：TCP vs UDP、UDP 场景、UDP 上做可靠
- Interview Q (EN)：TCP vs UDP — semantics and suitable scenarios. How do you add reliability on UDP?
- 原始问法：
  - `EXP-010-Q17`（未注明）除了 TCP，还知道哪些传输协议？
  - `EXP-010-Q18`（未注明）UDP 有哪些优势和劣势？
  - `EXP-010-Q19`（未注明）什么场景下可以使用 UDP？
  - `ML-TX-Q171`（腾讯·改写，9 篇，最近 2026-10）TCP 与 UDP 的区别和适用场景？有了 TCP 为什么还要 UDP
  - `ML-TX-Q175`（腾讯·改写，3 篇，最近 2026-09）弱网下如何兼顾可靠与实时（QUIC/KCP）？UDP 视频弱网如何优化，HTTP 能否基于 UDP
  - `ML-BD-Q136`（百度·改写，7 篇，最近 2026-10）TCP 与 UDP 的区别及使用场景
  - `ML-BD-Q140`（百度·改写，1 篇，最近 2026-09）UDP、TCP 头部各包含什么
  - `QB-BYTE-001`（字节·改写，面灵 7 篇；平台跨公司考察 1211 次，仅供参考）TCP 与 UDP 的语义有何差别？各自适合哪些业务？
  - `QB-BYTE-012`（字节·改写，面灵 0 篇；平台跨公司考察 66 次，仅供参考）如何给 UDP 之上的应用协议增加可靠交付能力？

<a id="nw-wave"></a>
### TCP 四次挥手、TIME_WAIT

- 合计 26｜原题场次 0｜网页篇数 1｜面灵题次 25｜涉及公司：字节（网页1/面灵8）、腾讯（面灵15）、百度（面灵2）
- 代表问法：TCP 四次挥手、TIME_WAIT
- Interview Q (EN)：Why does closing a TCP connection usually take four steps? What is TIME_WAIT for?
- 原始问法：
  - `WEB-BYTE-065-Q02`（字节·改写）结束 TCP 连接时，怎样解释各次确认的必要性？
  - `ML-TX-Q170`（腾讯·改写，12 篇，最近 2026-11）TCP 三次握手、四次挥手过程；为什么握手三次、挥手四次
  - `ML-TX-Q172`（腾讯·改写，3 篇，最近 2026-10）TIME_WAIT 有什么用、等多久，过多怎么优化？CLOSE_WAIT 堆积是什么原因
  - `ML-BD-Q138`（百度·改写，2 篇，最近 2026-09）TCP 状态机与 TIME_WAIT
  - `ML-BYTE-U17`（字节·改写，12-16 新增 1 篇，累计 8 篇，对应 `QB-BYTE-005`、`QB-BYTE-007`）TCP 三次握手与四次挥手，为什么不能是两次/三次
  - `QB-BYTE-007`（字节·改写，面灵 7 篇；平台跨公司考察 278 次，仅供参考）TCP 双向连接如何关闭？为什么一般有四次挥手？
  - `QB-BYTE-013`（字节·改写，面灵 0 篇；平台跨公司考察 48 次，仅供参考）主动关闭 TCP 一端的 TIME_WAIT 有什么作用？

<a id="nw-https"></a>
### HTTPS / TLS 握手 / 版本协商（ALPN）

- 合计 25｜原题场次 0｜网页篇数 1｜面灵题次 24｜涉及公司：字节（网页1/面灵6）、腾讯（面灵12）、百度（面灵6）
- 代表问法：HTTPS / TLS 握手 / 版本协商（ALPN）
- Interview Q (EN)：What does HTTPS add on top of HTTP, and how are protocol version and keys negotiated?
- 原始问法：
  - `WEB-BYTE-014-Q02`（字节·改写）HTTPS 连接建立时，协议版本和密钥分别怎样确定？
  - `ML-BYTE-Q238`（字节·改写，1 篇，最近 2026-11）客户端与服务端如何协商 HTTP 版本（ALPN / Upgrade）
  - `ML-TX-Q182`（腾讯·改写，7 篇，最近 2026-11）HTTP 与 HTTPS 的区别
  - `ML-TX-Q183`（腾讯·改写，5 篇，最近 2026-05）HTTPS 原理：TLS 握手流程，为什么先非对称后对称，证书能否伪造
  - `ML-BD-Q144`（百度·改写，4 篇，最近 2026-10）HTTPS 握手与加密过程
  - `ML-BD-Q146`（百度·改写，2 篇，最近 2026-10）HTTP 与 HTTPS 的区别
  - `QB-BYTE-002`（字节·改写，面灵 5 篇；平台跨公司考察 698 次，仅供参考）HTTPS 在 HTTP 之上提供哪些保护？TLS 握手和数据传输如何分工？

<a id="nw-url"></a>
### 输入 URL 到页面显示

- 合计 21｜原题场次 0｜网页篇数 0｜面灵题次 21｜涉及公司：字节（面灵12）、腾讯（面灵4）、百度（面灵5）
- 代表问法：输入 URL 到页面显示
- Interview Q (EN)：What happens from typing a URL to the page being displayed?
- 原始问法：
  - `ML-TX-Q184`（腾讯·改写，4 篇，最近 2026-11）从输入 URL 到页面展示（或一次 HTTP 请求从 DNS 到执行）的全过程
  - `ML-BD-Q142`（百度·改写，5 篇，最近 2026-11）从输入 URL 到页面展示的全过程
  - `ML-BYTE-U16`（字节·改写，12-16 新增 1 篇，累计 12 篇，对应 `QB-BYTE-004`）从输入 URL 到页面展示（前端到后端）的完整过程
  - `QB-BYTE-004`（字节·改写，面灵 11 篇；平台跨公司考察 349 次，仅供参考）从输入网址到页面显示，经历了哪些步骤？

<a id="nw-reliable"></a>
### TCP 可靠传输与拥塞控制

- 合计 17｜原题场次 0｜网页篇数 3｜面灵题次 14｜涉及公司：字节（网页3/面灵7）、腾讯（面灵6）、百度（面灵1）
- 代表问法：TCP 可靠传输与拥塞控制
- Interview Q (EN)：How does TCP guarantee reliable, ordered delivery, and how does congestion control work?
- 原始问法：
  - `WEB-BYTE-132-Q02`（字节·改写）HTTP/3 的改进与 TCP 拥塞恢复应如何区分？
  - `WEB-BYTE-163-Q02`（字节·改写）TCP 的建立、释放与可靠传输机制怎样联系起来？
  - `WEB-BYTE-185-Q01`（字节·改写）网络可靠性与拥塞控制应怎样分别解释？
  - `ML-TX-Q174`（腾讯·改写，3 篇，最近 2026-09）TCP 如何保证可靠传输？丢包、一直重传失败会怎样
  - `ML-TX-Q176`（腾讯·改写，3 篇，最近 2026-08）TCP 滑动窗口与拥塞控制原理（窗口能否变小/左移、BBR）
  - `ML-BD-Q141`（百度·改写，1 篇，最近 2026-02）TCP 为什么可靠
  - `QB-BYTE-003`（字节·改写，面灵 7 篇；平台跨公司考察 506 次，仅供参考）TCP 用哪些机制保持数据可靠、有序？

<a id="nw-ws-sse"></a>
### WebSocket / SSE / 长轮询 / 直接用 TCP 的取舍

- 合计 16｜原题场次 3｜网页篇数 2｜面灵题次 11｜涉及公司：字节（原题3/网页2/面灵4）、腾讯（面灵6）、百度（面灵1）
- 代表问法：WebSocket / SSE / 长轮询 / 直接用 TCP 的取舍
- Interview Q (EN)：WebSocket vs SSE vs HTTP long polling — why WebSocket instead of raw TCP?
- 原始问法：
  - `EXP-006-Q21`（字节）WebSocket 是做什么的？为什么不用 HTTP 长轮询实现同类需求？
  - `EXP-006-Q22`（字节）WebSocket 需要维护连接，你们如何评估资源占用与维护成本？
  - `EXP-006-Q23`（字节）WebSocket 与 HTTP 是什么关系？底层基于 TCP 还是 UDP？
  - `EXP-006-Q24`（字节）WebSocket 连接建立的过程是怎样的？
  - `EXP-011-Q35`（字节）SSE 和 WebSocket 有什么区别？
  - `EXP-011-Q36`（字节）SSE 的数据传输方向是什么？
  - `EXP-013-Q03`（字节）你的项目为什么使用 WebSocket，而不直接使用 TCP？
  - `EXP-013-Q04`（字节）TCP 不也有重传、保活和连接管理等机制吗？为什么没有考虑直接使用 TCP？
  - `WEB-BYTE-037-Q01`（字节·改写）Agent 流式交互为什么选择 SSE，何时应改用双向连接？
  - `WEB-BYTE-177-Q01`（字节·改写）音频流改用 WebSocket 后，分段与端到端延迟怎样定义？
  - `ML-BYTE-Q235`（字节·改写，4 篇，最近 2026-10）SSE、WebSocket 与普通 HTTP 的区别
  - `ML-TX-Q185`（腾讯·改写，3 篇，最近 2026-04）WebSocket 如何实现全双工？与轮询/长轮询的区别
  - `ML-TX-Q186`（腾讯·改写，3 篇，最近 2026-04）SSE 是什么？和 WebSocket、普通 HTTP 有何区别，是否单向
  - `ML-BD-Q150`（百度·改写，1 篇，最近 2026-09）WebSocket 与 SSE 的选型

<a id="nw-osi"></a>
### 网络分层、协议栈收发、ARP、抓包、跨网关寻址

- 合计 15｜原题场次 0｜网页篇数 4｜面灵题次 11｜涉及公司：字节（网页4/面灵2）、腾讯（面灵3）、百度（面灵6）
- 代表问法：网络分层、协议栈收发、ARP、抓包、跨网关寻址
- Interview Q (EN)：Describe the OSI layers and what happens from NIC driver to application.
- 原始问法：
  - `WEB-BYTE-012-Q01`（字节·改写）用户态网络加速与 eBPF 各解决哪些性能问题？
  - `WEB-BYTE-071-Q01`（字节·改写）一次网络请求从驱动到应用层经过哪些关键阶段？
  - `WEB-BYTE-099-Q01`（字节·改写）两台主机通过网关完成请求，逐跳需要哪些寻址步骤？
  - `WEB-BYTE-161-Q01`（字节·改写）抓包怎样观察网络层之间的协议行为？
  - `ML-BYTE-Q240`（字节·改写，1 篇，最近 2026-11）Linux 协议栈收发包流程
  - `ML-BYTE-Q243`（字节·改写，1 篇，最近 2026-10）ARP 协议的作用及首次无 MAC 时如何发送
  - `ML-TX-Q190`（腾讯·改写，1 篇，最近 2026-11）HTTP 与 TCP 的区别及所在层次
  - `ML-TX-Q191`（腾讯·改写，2 篇，最近 2026-04）协议头字段：IP 头 protocol 字段中 TCP 的值；UDP 包头有哪些字段
  - `ML-BD-Q152`（百度·改写，2 篇，最近 2026-09）如何由 IP 获取 MAC（ARP）
  - `ML-BD-Q154`（百度·改写，2 篇，最近 2026-08）OSI 七层与 TCP/IP 四层模型
  - `ML-BD-Q161`（百度·改写，1 篇，最近 2026-06）二层交换与三层路由的区别
  - `ML-BD-Q162`（百度·改写，1 篇，最近 2026-06）抓包工具怎么用、如何分析请求
  - `QB-BYTE-006`（字节·改写，面灵 0 篇；平台跨公司考察 294 次，仅供参考）OSI 各层承担什么职责？

<a id="nw-http-basic"></a>
### HTTP 报文、方法、状态码、GET vs POST

- 合计 14｜原题场次 0｜网页篇数 0｜面灵题次 14｜涉及公司：字节（面灵4）、腾讯（面灵4）、百度（面灵6）
- 代表问法：HTTP 报文、方法、状态码、GET vs POST
- Interview Q (EN)：HTTP message structure, methods, status codes, GET vs POST.
- 原始问法：
  - `ML-BYTE-Q236`（字节·改写，3 篇，最近 2026-11）HTTP 报文结构、常见请求方法与请求头
  - `ML-TX-Q187`（腾讯·改写，2 篇，最近 2026-10）HTTP 长连接与短连接区别；连接复用时如何区分请求对应的响应
  - `ML-TX-Q188`（腾讯·改写，2 篇，最近 2026-04）HTTP 报文有哪些部分，请求头里有什么
  - `ML-BD-Q143`（百度·改写，4 篇，最近 2026-11）常见 HTTP 状态码
  - `ML-BD-Q148`（百度·改写，1 篇，最近 2026-10）URI 是什么；443 能否改；为什么是两个斜杠；HTTP 谁提出的
  - `ML-BD-Q149`（百度·改写，1 篇，最近 2026-09）HTTP 请求方法；请求参数能放在哪里
  - `QB-BYTE-009`（字节·改写，面灵 1 篇；平台跨公司考察 221 次，仅供参考）如何按类别解释常见 HTTP 状态码？
  - `QB-BYTE-010`（字节·改写，面灵 0 篇；平台跨公司考察 138 次，仅供参考）GET 与 POST 在语义和用法上有什么差异？

<a id="nw-cookie-auth"></a>
### 登录认证：Cookie/Session、JWT、提前失效

- 合计 12｜原题场次 0｜网页篇数 2｜面灵题次 10｜涉及公司：字节（网页2/面灵4）、腾讯（面灵6）
- 代表问法：登录认证：Cookie/Session、JWT、提前失效
- Interview Q (EN)：Cookie-Session vs JWT — how do you design login and revoke a JWT early?
- 原始问法：
  - `WEB-BYTE-001-Q02`（字节·改写）从交互、认证到异常处理，如何规划登录功能？
  - `WEB-BYTE-160-Q01`（字节·改写）不依赖令牌黑名单时，JWT 如何实现提前失效？
  - `ML-BYTE-Q116`（字节·改写，1 篇，最近 2026-04）鉴权如何实现（Spring Security）
  - `ML-BYTE-Q186`（字节·改写，2 篇，最近 2026-12）登录鉴权设计：JWT 与 Cookie-Session 如何取舍？
  - `ML-BYTE-Q245`（字节·改写，1 篇，最近 2026-10）登录认证与鉴权怎么做，JWT 原理
  - `ML-TX-Q087`（腾讯·改写，1 篇，最近 2026-09）若依框架的登录流程和关键细节
  - `ML-TX-Q125`（腾讯·改写，3 篇，最近 2026-04）JWT 鉴权的原理与实现，相比 Session 有何优缺点
  - `ML-TX-Q153`（腾讯·改写，2 篇，最近 2026-05）设计登录业务如何保证通信和数据安全？MD5 不安全怎么完善（加盐）
  - `QB-BYTE-008`（字节·改写，面灵 0 篇；平台跨公司考察 255 次，仅供参考）Cookie 与 Session 分别保存什么，怎么配合识别会话？

<a id="nw-http-ver"></a>
### HTTP/1.1、2、3 演进、多路复用、队头阻塞、QUIC

- 合计 11｜原题场次 1｜网页篇数 2｜面灵题次 8｜涉及公司：字节（原题1/网页2/面灵3）、腾讯（面灵2）、百度（面灵3）
- 代表问法：HTTP/1.1、2、3 演进、多路复用、队头阻塞、QUIC
- Interview Q (EN)：How did HTTP evolve from 1.1 to 2 to 3? What is head-of-line blocking and how does QUIC fix it?
- 原始问法：
  - `EXP-013-Q05`（字节）HTTP 各个版本分别有哪些升级和改进？
  - `EXP-013-Q06`（字节）HTTP/2 的多路复用具体是什么？
  - `EXP-013-Q07`（字节）多个请求分片交错传输，那不还是会发生顺序阻塞吗？
  - `EXP-013-Q08`（字节）了解 QUIC 协议吗？QUIC 是怎么实现的？
  - `EXP-013-Q09`（字节）既然已经有 TCP 了，为什么还要设计 QUIC？
  - `WEB-BYTE-056-Q02`（字节·改写）HTTP 版本升级是否一定改善性能，应怎样验证？
  - `WEB-BYTE-132-Q02`（字节·改写）HTTP/3 的改进与 TCP 拥塞恢复应如何区分？
  - `ML-BYTE-Q237`（字节·改写，2 篇，最近 2026-10）HTTP 1.0/1.1/2.0/3.0 的区别
  - `ML-TX-Q189`（腾讯·改写，2 篇，最近 2026-03）HTTP 发展历程：HTTP/1.0、1.1、2、3 区别
  - `ML-BD-Q147`（百度·改写，2 篇，最近 2026-10）HTTP 各版本特性；如何确认走的是 HTTP/2，多路复用是什么
  - `ML-BD-Q151`（百度·改写，1 篇，最近 2026-09）QUIC 相比 TCP 上的 HTTP 的优势
  - `ML-BYTE-U18`（字节·改写，12-16 新增 1 篇，累计 3 篇，对应 `ML-BYTE-Q237`）HTTP 1.0/1.1/2.0/3.0 的区别

<a id="nw-dns"></a>
### DNS 解析过程

- 合计 4｜原题场次 0｜网页篇数 0｜面灵题次 4｜涉及公司：字节（面灵3）、百度（面灵1）
- 代表问法：DNS 解析过程
- Interview Q (EN)：How does DNS resolve a domain name?
- 原始问法：
  - `ML-BD-Q159`（百度·改写，1 篇，最近 2026-06）DNS 解析过程
  - `QB-BYTE-011`（字节·改写，面灵 3 篇；平台跨公司考察 118 次，仅供参考）DNS 如何把域名解析为地址？

<a id="nw-misc-ml-tx-q173"></a>
### TCP 粘包、拆包怎么产生、怎么解决？UDP 有没有粘包

- 合计 3｜原题场次 0｜网页篇数 0｜面灵题次 3｜涉及公司：腾讯（面灵3）
- 原始问法：
  - `ML-TX-Q173`（腾讯·改写，3 篇，最近 2026-10）TCP 粘包、拆包怎么产生、怎么解决？UDP 有没有粘包

<a id="nw-misc-ml-bd-q139"></a>
### TCP 粘包与半包

- 合计 2｜原题场次 0｜网页篇数 0｜面灵题次 2｜涉及公司：百度（面灵2）
- 原始问法：
  - `ML-BD-Q139`（百度·改写，2 篇，最近 2026-09）TCP 粘包与半包

<a id="nw-misc-ml-bd-q145"></a>
### 同一台服务器多个服务，请求如何分发

- 合计 2｜原题场次 0｜网页篇数 0｜面灵题次 2｜涉及公司：百度（面灵2）
- 原始问法：
  - `ML-BD-Q145`（百度·改写，2 篇，最近 2026-11）同一台服务器多个服务，请求如何分发

<a id="nw-misc-ml-bd-q153"></a>
### 进程/服务之间如何用 socket 通信

- 合计 2｜原题场次 0｜网页篇数 0｜面灵题次 2｜涉及公司：百度（面灵2）
- 原始问法：
  - `ML-BD-Q153`（百度·改写，2 篇，最近 2026-09）进程/服务之间如何用 socket 通信

<a id="nw-general"></a>
### 计网综合深入追问

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 代表问法：计网综合深入追问
- Interview Q (EN)：(General deep-dive on networking fundamentals.)
- 原始问法：
  - `ML-BYTE-Q246`（字节·改写，1 篇，最近 2026-04）计网核心八股深入追问（原帖未列具体题）

<a id="nw-misc-ml-bd-q155"></a>
### 内网文件并发传输与串行传输哪个快，瓶颈在哪

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q155`（百度·改写，1 篇，最近 2026-10）内网文件并发传输与串行传输哪个快，瓶颈在哪

<a id="nw-misc-ml-bd-q157"></a>
### RDMA 远程读如何实现

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q157`（百度·改写，1 篇，最近 2026-09）RDMA 远程读如何实现

<a id="nw-misc-ml-bd-q158"></a>
### 什么是字节序

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q158`（百度·改写，1 篇，最近 2026-09）什么是字节序

<a id="nw-misc-ml-bd-q160"></a>
### ICMP 的用途，ping 如何工作

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q160`（百度·改写，1 篇，最近 2026-06）ICMP 的用途，ping 如何工作

<a id="nw-misc-ml-byte-q219"></a>
### 断点续传如何实现？如何保证本地与远端一致？

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q219`（字节·改写，1 篇，最近 2026-12）断点续传如何实现？如何保证本地与远端一致？

<a id="nw-misc-ml-byte-q239"></a>
### TCP 粘包/拆包问题及解决方案

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q239`（字节·改写，1 篇，最近 2026-11）TCP 粘包/拆包问题及解决方案

<a id="nw-misc-ml-byte-q241"></a>
### CDN 与负载均衡分别是什么

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q241`（字节·改写，1 篇，最近 2026-11）CDN 与负载均衡分别是什么

<a id="nw-misc-ml-byte-q242"></a>
### 断点续传：Range 请求与 206，分片大小由谁决定

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q242`（字节·改写，1 篇，最近 2026-11）断点续传：Range 请求与 206，分片大小由谁决定

<a id="nw-misc-ml-byte-q244"></a>
### 浏览器缓存：强缓存与协商缓存如何配合

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q244`（字节·改写，1 篇，最近 2026-10）浏览器缓存：强缓存与协商缓存如何配合

<a id="nw-misc-ml-tx-q177"></a>
### 设计一个 TCP 客户端和服务端

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q177`（腾讯·改写，1 篇，最近 2026-06）设计一个 TCP 客户端和服务端

<a id="nw-misc-ml-tx-q179"></a>
### TCP 一定比 UDP 慢吗？下载速度为何时快时慢，滑动窗口与带宽的关系

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q179`（腾讯·改写，1 篇，最近 2026-03）TCP 一定比 UDP 慢吗？下载速度为何时快时慢，滑动窗口与带宽的关系

<a id="nw-misc-ml-tx-q180"></a>
### 服务端循环发 1 字节、客户端每次用 4 字节缓冲读，会发生什么

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q180`（腾讯·改写，1 篇，最近 2026-03）服务端循环发 1 字节、客户端每次用 4 字节缓冲读，会发生什么

<a id="nw-misc-ml-tx-q193"></a>
### iptables 原理；VLAN 是什么

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q193`（腾讯·改写，1 篇，最近 2026-09）iptables 原理；VLAN 是什么

<a id="nw-misc-ml-tx-q194"></a>
### 是否了解 SDN、网络路由协议

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q194`（腾讯·改写，1 篇，最近 2026-04）是否了解 SDN、网络路由协议

<a id="nw-misc-web-byte-024-q01"></a>
### HTTP 服务器的阻塞点、缓冲区和跨线程队列如何分析？

- 合计 1｜原题场次 0｜网页篇数 1｜面灵题次 0｜涉及公司：字节（网页1）
- 原始问法：
  - `WEB-BYTE-024-Q01`（字节·改写）HTTP 服务器的阻塞点、缓冲区和跨线程队列如何分析？

<a id="nw-misc-web-byte-031-q02"></a>
### 文件断点续传的分片与恢复职责应由哪一侧承担？

- 合计 1｜原题场次 0｜网页篇数 1｜面灵题次 0｜涉及公司：字节（网页1）
- 原始问法：
  - `WEB-BYTE-031-Q02`（字节·改写）文件断点续传的分片与恢复职责应由哪一侧承担？

<a id="nw-misc-web-byte-080-q01"></a>
### 浏览器强缓存和条件请求应怎样协同？

- 合计 1｜原题场次 0｜网页篇数 1｜面灵题次 0｜涉及公司：字节（网页1）
- 原始问法：
  - `WEB-BYTE-080-Q01`（字节·改写）浏览器强缓存和条件请求应怎样协同？

<a id="nw-misc-web-byte-153-q02"></a>
### 长短连接如何影响请求交互与资源使用？

- 合计 1｜原题场次 0｜网页篇数 1｜面灵题次 0｜涉及公司：字节（网页1）
- 原始问法：
  - `WEB-BYTE-153-Q02`（字节·改写）长短连接如何影响请求交互与资源使用？

## OS

<a id="os-proc-thread"></a>
### 进程 / 线程 / 协程，内核线程与用户线程

- 合计 51｜原题场次 1｜网页篇数 1｜面灵题次 49｜涉及公司：字节（网页1/面灵13）、腾讯（原题1/面灵25）、百度（面灵11）
- 代表问法：进程 / 线程 / 协程，内核线程与用户线程
- Interview Q (EN)：What are the differences among processes, threads and coroutines?
- 原始问法：
  - `EXP-005-Q07`（腾讯）进程、线程和协程的区别
  - `WEB-BYTE-098-Q02`（字节·改写）Agent 服务怎样解释线程、进程与系统调用的边界？
  - `ML-BYTE-Q251`（字节·改写，2 篇，最近 2026-11）内核线程与用户线程；Java 线程与 OS 线程的关系
  - `ML-TX-Q195`（腾讯·改写，12 篇，最近 2026-11）进程、线程、协程的区别
  - `ML-TX-Q197`（腾讯·改写，4 篇，最近 2026-04）协程是什么、解决什么问题？切换时保存什么，适合什么场景
  - `ML-TX-Q198`（腾讯·改写，2 篇，最近 2026-11）什么场景用多进程、什么场景用多线程（如秒杀）
  - `ML-TX-Q199`（腾讯·改写，2 篇，最近 2026-09）为什么进程切换比线程切换开销大？进程上下文包含什么，切换时 OS 做了什么
  - `ML-TX-Q200`（腾讯·改写，2 篇，最近 2026-09）僵尸进程是什么？与孤儿进程的区别，如何回收
  - `ML-TX-Q201`（腾讯·改写，2 篇，最近 2026-09）kill 终止进程的底层原理；进程有 100 个线程时如何保证全部退出
  - `ML-TX-Q202`（腾讯·改写，1 篇，最近 2026-12）一个 .py 脚本/Java 程序在操作系统里怎么跑起来？解释器/JVM 与业务代码是什么关系
  - `ML-BD-Q163`（百度·改写，7 篇，最近 2026-10）进程、线程、协程的区别
  - `ML-BD-Q165`（百度·改写，2 篇，最近 2026-10）同一进程的线程共享哪些资源
  - `ML-BD-Q168`（百度·改写，1 篇，最近 2026-09）创建大量协程有什么问题，协程执行 IO 时会怎样
  - `ML-BD-Q169`（百度·改写，1 篇，最近 2026-02）并行与并发的区别
  - `ML-BYTE-U19`（字节·改写，12-16 新增 1 篇，累计 11 篇，对应 `QB-BYTE-015`）进程、线程、协程的区别
  - `QB-BYTE-015`（字节·改写，面灵 10 篇；平台跨公司考察 363 次，仅供参考）进程、线程、协程在哪些层级组织执行？
  - `QB-BYTE-024`（字节·改写，面灵 0 篇；平台跨公司考察 55 次，仅供参考）进程有哪些状态？哪些事件会触发状态转换？

<a id="os-io"></a>
### IO 模型与多路复用：select / poll / epoll、ET/LT

- 合计 27｜原题场次 1｜网页篇数 2｜面灵题次 24｜涉及公司：字节（网页2/面灵3）、腾讯（原题1/面灵11）、百度（面灵10）
- 代表问法：IO 模型与多路复用：select / poll / epoll、ET/LT
- Interview Q (EN)：Compare select, poll and epoll. Why must edge-triggered mode read until EAGAIN?
- 原始问法：
  - `EXP-005-Q11`（腾讯）有哪些 IO 模式
  - `EXP-005-Q12`（腾讯）讲一下 IO 多路复用
  - `WEB-BYTE-144-Q01`（字节·改写）epoll 边缘触发模式为何需要持续读到暂无数据？
  - `WEB-BYTE-153-Q01`（字节·改写）epoll 相比 select、poll 改进了哪些成本？
  - `ML-TX-Q211`（腾讯·改写，4 篇，最近 2026-10）IO 多路复用有哪些（select/poll/epoll）？区别与 epoll 的优势
  - `ML-TX-Q212`（腾讯·改写，3 篇，最近 2026-09）什么是零拷贝？sendfile 如何减少拷贝，Go 中怎么用
  - `ML-TX-Q213`（腾讯·改写，2 篇，最近 2026-09）epoll 的 ET 与 LT 区别？ET 下如何一次读完数据
  - `ML-TX-Q216`（腾讯·改写，1 篇，最近 2026-09）什么是惊群效应，epoll 如何缓解
  - `ML-TX-Q217`（腾讯·改写，1 篇，最近 2026-04）什么是 Reactor 模型，底层如何实现
  - `ML-BD-Q077`（百度·改写，3 篇，最近 2026-10）Netty 为什么高效？零拷贝体现在哪
  - `ML-BD-Q156`（百度·改写，1 篇，最近 2026-09）Reactor 是什么？有了 epoll 为什么还要封装 Reactor
  - `ML-BD-Q175`（百度·改写，4 篇，最近 2026-09）IO 多路复用：select/poll/epoll 区别
  - `ML-BD-Q176`（百度·改写，2 篇，最近 2026-10）零拷贝及对应函数
  - `QB-BYTE-016`（字节·改写，面灵 3 篇；平台跨公司考察 332 次，仅供参考）比较 select、poll 和 epoll 的事件查询方式及代价。
  - `QB-BYTE-023`（字节·改写，面灵 0 篇；平台跨公司考察 65 次，仅供参考）阻塞 I/O、非阻塞 I/O 和异步 I/O 怎样区分？

<a id="os-linux"></a>
### Linux 命令、文件系统、软硬链接、CPU 100% 排查

- 合计 20｜原题场次 1｜网页篇数 1｜面灵题次 18｜涉及公司：字节（网页1/面灵4）、腾讯（面灵5）、百度（面灵9）、未注明（原题1）
- 代表问法：Linux 命令、文件系统、软硬链接、CPU 100% 排查
- Interview Q (EN)：What Linux commands do you use to inspect processes, files and resources?
- 原始问法：
  - `EXP-010-Q07`（未注明）用过 Linux 吗？简单介绍一下 Linux 文件系统。
  - `WEB-BYTE-043-Q02`（字节·改写）仅用基础命令处理访问日志时，怎样统计高频 IP？
  - `ML-BYTE-Q249`（字节·改写，2 篇，最近 2026-12）CPU 100% / 锁竞争 / 热点函数如何排查
  - `ML-BYTE-Q257`（字节·改写，1 篇，最近 2026-03）软链接与硬链接的区别
  - `ML-TX-Q218`（腾讯·改写，5 篇，最近 2026-04）Linux 常用命令：查看进程、端口、内存、磁盘；chmod 644 等文件权限含义
  - `ML-BD-Q130`（百度·改写，2 篇，最近 2026-08）线上 CPU 飙到 100% 如何排查
  - `ML-BD-Q177`（百度·改写，1 篇，最近 2026-10）rm -rf 后磁盘为何不释放
  - `ML-BD-Q179`（百度·改写，3 篇，最近 2026-11）常用 Linux 命令（改权限、看文件头尾）
  - `ML-BD-Q180`（百度·改写，3 篇，最近 2026-09）如何查看 CPU、内存、磁盘 IO
  - `ML-BYTE-U20`（字节·改写，12-16 新增 1 篇，累计 3 篇，对应 `ML-BYTE-Q249`）CPU 100% / 锁竞争 / 热点函数如何排查
  - `QB-BYTE-017`（字节·改写，面灵 0 篇；平台跨公司考察 279 次，仅供参考）排查 Linux 进程、文件和系统资源时会用哪些命令？

<a id="os-vm"></a>
### 虚拟内存、进程地址空间、栈与堆

- 合计 20｜原题场次 1｜网页篇数 2｜面灵题次 17｜涉及公司：字节（网页2/面灵4）、腾讯（原题1/面灵7）、百度（面灵6）
- 代表问法：虚拟内存、进程地址空间、栈与堆
- Interview Q (EN)：How does virtual memory organize a process's address space? Stack vs heap?
- 原始问法：
  - `EXP-005-Q08`（腾讯）进程镜像从下到上依次是什么
  - `WEB-BYTE-029-Q01`（字节·改写）虚拟内存如何帮助进程组织地址空间？
  - `WEB-BYTE-171-Q01`（字节·改写）虚拟内存与多核共享访问分别需要哪些保护机制？
  - `ML-TX-Q206`（腾讯·改写，4 篇，最近 2026-03）什么是虚拟内存？虚拟地址如何映射到物理地址，malloc 返回什么地址
  - `ML-TX-Q207`（腾讯·改写，1 篇，最近 2026-09）512M 内存的机器 malloc 1G 会怎样？overcommit 策略有何影响
  - `ML-TX-Q208`（腾讯·改写，1 篇，最近 2026-04）操作系统内存淘汰（页面置换）算法，随机淘汰有什么好处
  - `ML-TX-Q209`（腾讯·改写，1 篇，最近 2026-03）Linux 进程虚拟地址空间布局；栈和堆的增长方向
  - `ML-BD-Q170`（百度·改写，2 篇，最近 2026-10）虚拟内存、缺页与页面置换；CPU 访问内存的过程
  - `ML-BD-Q171`（百度·改写，2 篇，最近 2026-09）malloc 原理，与 mmap 的区别
  - `ML-BD-Q172`（百度·改写，2 篇，最近 2026-08）进程内存布局（代码段、数据段、堆、栈）
  - `QB-BYTE-020`（字节·改写，面灵 0 篇；平台跨公司考察 173 次，仅供参考）栈与堆的分配方式、生命周期和用途有何区别？
  - `QB-BYTE-022`（字节·改写，面灵 4 篇；平台跨公司考察 91 次，仅供参考）虚拟内存如何组织进程地址空间？

<a id="os-container"></a>
### Linux 容器：Docker 隔离、文件共享、K8s

- 合计 18｜原题场次 1｜网页篇数 0｜面灵题次 17｜涉及公司：字节（面灵1）、腾讯（面灵3）、百度（面灵13）、未注明（原题1）
- 代表问法：Linux 容器：Docker 隔离、文件共享、K8s
- Interview Q (EN)：How does Docker isolate the filesystem from the host? What does K8s do?
- 原始问法：
  - `EXP-010-Q08`（未注明）了解虚拟机、容器和 K8s 吗？
  - `EXP-010-Q09`（未注明）Docker 如何实现文件系统与宿主机的隔离？
  - `EXP-010-Q10`（未注明）Docker 容器与宿主机之间如何共享和操作文件？
  - `EXP-010-Q11`（未注明）了解 K8s 这种大规模分布式系统吗？
  - `ML-BYTE-Q160`（字节·改写，1 篇，最近 2026-12）k8s 在部署上线中起什么作用？各组件如何协同？
  - `ML-TX-Q219`（腾讯·改写，2 篇，最近 2026-09）容器如何隔离资源？容器网络怎么配，与虚拟机的本质区别
  - `ML-TX-Q235`（腾讯·改写，1 篇，最近 2026-04）实习中 K8s 怎么用、是否做过服务监控
  - `ML-BD-Q181`（百度·改写，4 篇，最近 2026-11）Docker 原理：Namespace 隔离与 Cgroup 资源限制
  - `ML-BD-Q182`（百度·改写，3 篇，最近 2026-10）K8s 组件与创建 Pod 的流程
  - `ML-BD-Q183`（百度·改写，2 篇，最近 2026-09）Docker 常用命令、如何进入容器
  - `ML-BD-Q184`（百度·改写，1 篇，最近 2026-10）Docker 的 CMD 与 ENTRYPOINT 区别
  - `ML-BD-Q185`（百度·改写，1 篇，最近 2026-09）Docker 镜像分层
  - `ML-BD-Q186`（百度·改写，1 篇，最近 2026-09）请求到达后容器运行时内部的处理流程
  - `ML-BD-Q187`（百度·改写，1 篇，最近 2026-08）单机上两个容器如何通信

<a id="os-deadlock"></a>
### 死锁：必要条件、避免、检测

- 合计 14｜原题场次 1｜网页篇数 1｜面灵题次 12｜涉及公司：字节（网页1/面灵4）、腾讯（原题1/面灵6）、百度（面灵2）
- 代表问法：死锁：必要条件、避免、检测
- Interview Q (EN)：What are the necessary conditions for deadlock, and how do you avoid or detect it?
- 原始问法：
  - `EXP-005-Q10`（腾讯）死锁的几个必要条件
  - `WEB-BYTE-053-Q02`（字节·改写）如何把死锁检测转化为可运行的图监控方案？
  - `ML-BYTE-Q018`（字节·改写，1 篇，最近 2026-10）死锁的必要条件是什么？
  - `ML-BYTE-Q072`（字节·改写，1 篇，最近 2026-03）死锁的四个必要条件
  - `ML-TX-Q069`（腾讯·改写，1 篇，最近 2026-04）Java 程序死锁如何定位
  - `ML-TX-Q204`（腾讯·改写，5 篇，最近 2026-09）死锁是什么？四个必要条件，工程上如何避免
  - `ML-BD-Q055`（百度·改写，1 篇，最近 2026-11）手写一个死锁，为什么不用 JDK API
  - `ML-BD-Q167`（百度·改写，1 篇，最近 2026-09）死锁的必要条件
  - `QB-BYTE-019`（字节·改写，面灵 2 篇；平台跨公司考察 186 次，仅供参考）形成死锁需要哪些条件？如何避免？

<a id="os-ipc"></a>
### 进程间通信 / 线程间同步

- 合计 13｜原题场次 0｜网页篇数 0｜面灵题次 13｜涉及公司：字节（面灵5）、腾讯（面灵5）、百度（面灵3）
- 代表问法：进程间通信 / 线程间同步
- Interview Q (EN)：How do processes exchange data and synchronize?
- 原始问法：
  - `ML-TX-Q196`（腾讯·改写，5 篇，最近 2026-11）进程间通信有哪些方式？与线程间通信有何区别
  - `ML-BD-Q164`（百度·改写，3 篇，最近 2026-09）进程间通信方式及优缺点
  - `QB-BYTE-014`（字节·改写，面灵 3 篇；平台跨公司考察 465 次，仅供参考）进程间如何交换数据或同步？
  - `QB-BYTE-021`（字节·改写，面灵 2 篇；平台跨公司考察 112 次，仅供参考）多线程之间有哪些通信与同步方式？

<a id="os-kernel"></a>
### 用户态 vs 内核态、系统调用权限

- 合计 10｜原题场次 1｜网页篇数 1｜面灵题次 8｜涉及公司：字节（原题1/网页1/面灵4）、腾讯（面灵2）、百度（面灵2）
- 代表问法：用户态 vs 内核态、系统调用权限
- Interview Q (EN)：What are user mode and kernel mode, and how does the OS check syscall privileges?
- 原始问法：
  - `EXP-013-Q12`（字节）什么是用户态和内核态？
  - `EXP-013-Q13`（字节）用户态发起系统调用时，操作系统如何判断其是否具有相应权限？
  - `WEB-BYTE-098-Q02`（字节·改写）Agent 服务怎样解释线程、进程与系统调用的边界？
  - `ML-TX-Q214`（腾讯·改写，2 篇，最近 2026-03）用户态与内核态的区别
  - `ML-BD-Q166`（百度·改写，2 篇，最近 2026-10）用户态与内核态；什么是系统调用
  - `QB-BYTE-018`（字节·改写，面灵 4 篇；平台跨公司考察 205 次，仅供参考）用户态与内核态有什么权限差异，何时发生切换？

<a id="os-locks"></a>
### 互斥锁 vs 自旋锁、多核同步

- 合计 5｜原题场次 0｜网页篇数 2｜面灵题次 3｜涉及公司：字节（网页2/面灵3）
- 代表问法：互斥锁 vs 自旋锁、多核同步
- Interview Q (EN)：Mutex vs spinlock — how do multiple cores synchronize access?
- 原始问法：
  - `WEB-BYTE-171-Q01`（字节·改写）虚拟内存与多核共享访问分别需要哪些保护机制？
  - `WEB-BYTE-172-Q01`（字节·改写）多进程共享资源时，怎样解释锁的获取与释放？
  - `ML-BYTE-Q248`（字节·改写，3 篇，最近 2026-04）互斥锁与自旋锁；多核并发访问同一资源的同步

<a id="os-sched"></a>
### CPU 调度算法

- 合计 4｜原题场次 0｜网页篇数 0｜面灵题次 4｜涉及公司：字节（面灵3）、腾讯（面灵1）
- 代表问法：CPU 调度算法
- Interview Q (EN)：What CPU scheduling algorithms do you know?
- 原始问法：
  - `ML-BYTE-Q247`（字节·改写，3 篇，最近 2026-11）CPU 调度算法有哪些
  - `ML-TX-Q203`（腾讯·改写，1 篇，最近 2026-04）进程调度算法；如何查看和修改进程优先级

<a id="os-general"></a>
### 操作系统体系化理解

- 合计 2｜原题场次 0｜网页篇数 0｜面灵题次 2｜涉及公司：字节（面灵2）
- 代表问法：操作系统体系化理解
- Interview Q (EN)：(Give a structured overview of operating systems.)
- 原始问法：
  - `ML-BYTE-Q252`（字节·改写，2 篇，最近 2026-09）体系化讲讲你对操作系统的理解（核心八股深入）

<a id="os-misc-ml-byte-q250"></a>
### 内存碎片：内部/外部碎片及内存池管理

- 合计 2｜原题场次 0｜网页篇数 0｜面灵题次 2｜涉及公司：字节（面灵2）
- 原始问法：
  - `ML-BYTE-Q250`（字节·改写，2 篇，最近 2026-11）内存碎片：内部/外部碎片及内存池管理

<a id="os-misc-exp-013-q10"></a>
### Windows 和 Linux 操作系统有哪些区别？

- 合计 1｜原题场次 1｜网页篇数 0｜面灵题次 0｜涉及公司：字节（原题1）
- 原始问法：
  - `EXP-013-Q10`（字节）Windows 和 Linux 操作系统有哪些区别？

<a id="os-misc-exp-013-q11"></a>
### Windows 和 Linux 的线程创建机制有什么不同？

- 合计 1｜原题场次 1｜网页篇数 0｜面灵题次 0｜涉及公司：字节（原题1）
- 原始问法：
  - `EXP-013-Q11`（字节）Windows 和 Linux 的线程创建机制有什么不同？

<a id="os-misc-ml-bd-q173"></a>
### Linux 中 LRU 的近似实现

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q173`（百度·改写，1 篇，最近 2026-08）Linux 中 LRU 的近似实现

<a id="os-misc-ml-bd-q174"></a>
### 寄存器的作用，与内存的区别

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q174`（百度·改写，1 篇，最近 2026-08）寄存器的作用，与内存的区别

<a id="os-misc-ml-bd-q178"></a>
### 打开、读取、写入另一个文件、关闭的过程中会出什么问题

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q178`（百度·改写，1 篇，最近 2026-09）打开、读取、写入另一个文件、关闭的过程中会出什么问题

<a id="os-misc-ml-byte-q253"></a>
### 磁盘顺序读写快，为什么不都用顺序读写

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q253`（字节·改写，1 篇，最近 2026-10）磁盘顺序读写快，为什么不都用顺序读写

<a id="os-misc-ml-byte-q254"></a>
### 了解网卡驱动吗

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q254`（字节·改写，1 篇，最近 2026-10）了解网卡驱动吗

<a id="os-misc-ml-byte-q255"></a>
### 可执行文件从加载到执行经历哪些步骤

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q255`（字节·改写，1 篇，最近 2026-09）可执行文件从加载到执行经历哪些步骤

<a id="os-misc-ml-byte-q256"></a>
### CPU 各级存储（寄存器/Cache/内存/磁盘）速度对比

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q256`（字节·改写，1 篇，最近 2026-04）CPU 各级存储（寄存器/Cache/内存/磁盘）速度对比

<a id="os-misc-ml-tx-q210"></a>
### NUMA 架构是什么，对性能有何影响

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q210`（腾讯·改写，1 篇，最近 2026-03）NUMA 架构是什么，对性能有何影响

<a id="os-misc-ml-tx-q215"></a>
### 从键盘输入字符 A 到屏幕显示的全过程

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q215`（腾讯·改写，1 篇，最近 2026-10）从键盘输入字符 A 到屏幕显示的全过程

## 分布式

<a id="ds-mq-basic"></a>
### MQ 作用、选型、Kafka 架构与高性能

- 合计 46｜原题场次 2｜网页篇数 2｜面灵题次 42｜涉及公司：字节（原题1/网页2/面灵25）、腾讯（面灵12）、百度（面灵5）、未注明（原题1）
- 代表问法：MQ 作用、选型、Kafka 架构与高性能
- Interview Q (EN)：What problems does a message queue solve, and how do you choose between Kafka/RocketMQ/RabbitMQ?
- 原始问法：
  - `EXP-009-Q15`（字节）kafka 组件是什么架构，解决了什么问题
  - `EXP-012-Q21`（未注明）RocketMQ 和 Kafka 在你项目里怎么选，顺序消费怎么保证
  - `WEB-BYTE-062-Q01`（字节·改写）Kafka 的顺序处理与存储性能应如何分别解释？
  - `WEB-BYTE-169-Q02`（字节·改写）采用 RabbitMQ 和定时调度各解决什么问题？
  - `ML-BYTE-Q165`（字节·改写，8 篇，最近 2026-11）消息队列解决什么问题？有哪些使用场景？
  - `ML-BYTE-Q166`（字节·改写，6 篇，最近 2026-12）MQ 如何选型？考虑哪些方面？
  - `ML-BYTE-Q170`（字节·改写，3 篇，最近 2026-11）Kafka 架构：topic、partition、消费组与 ACK 机制
  - `ML-BYTE-Q171`（字节·改写，2 篇，最近 2026-10）Kafka 为什么性能高？
  - `ML-BYTE-Q175`（字节·改写，2 篇，最近 2026-10）为什么用 MQ 异步写入聊天记录？入库瓶颈在哪？
  - `ML-BYTE-Q176`（字节·改写，1 篇，最近 2026-11）RabbitMQ 和 Kafka 有什么区别？
  - `ML-BYTE-Q178`（字节·改写，1 篇，最近 2026-10）Kafka 如何保证高可用？
  - `ML-BYTE-Q179`（字节·改写，1 篇，最近 2026-10）什么场景用同步调用，什么场景用 MQ 异步？
  - `ML-BYTE-Q181`（字节·改写，1 篇，最近 2026-09）任务从分发到执行的完整流程是怎样的？
  - `ML-TX-Q139`（腾讯·改写，3 篇，最近 2026-10）消息队列有什么作用？了解哪些 MQ，可能带来什么问题
  - `ML-TX-Q140`（腾讯·改写，2 篇，最近 2026-05）RabbitMQ/RocketMQ 与 Kafka 怎么选型
  - `ML-TX-Q141`（腾讯·改写，1 篇，最近 2026-05）数据从 Hive 同步到下游为什么中间要加 MQ
  - `ML-TX-Q145`（腾讯·改写，3 篇，最近 2026-11）Kafka 为什么高吞吐、如何高可用？分区有什么作用
  - `ML-TX-Q146`（腾讯·改写，1 篇，最近 2026-11）Consumer Group 是什么？组、Topic、分区、消费者之间的对应关系
  - `ML-TX-Q147`（腾讯·改写，2 篇，最近 2026-05）RabbitMQ 队列怎么实现？普通集群与镜像集群区别，高可用与持久化
  - `ML-BD-Q105`（百度·改写，3 篇，最近 2026-11）Kafka 与 RabbitMQ 区别与选型
  - `ML-BD-Q108`（百度·改写，1 篇，最近 2026-08）RabbitMQ 如何监听并广播，里面存的是什么
  - `ML-BD-Q109`（百度·改写，1 篇，最近 2026-06）Kafka 的核心机制

<a id="ds-rpc"></a>
### RPC 框架、注册发现、负载均衡、一致性哈希、序列化

- 合计 43｜原题场次 1｜网页篇数 4｜面灵题次 38｜涉及公司：字节（原题1/网页4/面灵22）、腾讯（面灵13）、百度（面灵3）
- 代表问法：RPC 框架、注册发现、负载均衡、一致性哈希、序列化
- Interview Q (EN)：How does an RPC call work end to end, and how does service discovery handle node failures?
- 原始问法：
  - `EXP-014-Q11`（字节）HTTP 和 gRPC 使用场景怎么划分？protobuf 的定义如何管理？
  - `WEB-BYTE-023-Q01`（字节·改写）注册中心故障与服务节点故障应分别怎样处理？
  - `WEB-BYTE-024-Q02`（字节·改写）RPC 负载均衡采用一致性哈希时，需要处理哪些节点变化？
  - `WEB-BYTE-160-Q02`（字节·改写）Nacos 与 ZooKeeper 的服务发现怎样比较？
  - `WEB-BYTE-171-Q02`（字节·改写）上游服务怎样确定下游实例与路由？
  - `ML-BYTE-Q142`（字节·改写，4 篇，最近 2026-12）RPC 框架如何设计？核心组成与一次调用流程？
  - `ML-BYTE-Q143`（字节·改写，3 篇，最近 2026-11）服务注册与发现如何实现？注册中心原理是什么？
  - `ML-BYTE-Q144`（字节·改写，3 篇，最近 2026-11）RPC 为何自定义协议而不直接用 HTTP？
  - `ML-BYTE-Q145`（字节·改写，2 篇，最近 2026-11）服务节点宕机，注册中心如何感知并通知客户端？
  - `ML-BYTE-Q146`（字节·改写，2 篇，最近 2026-09）Nacos 的架构与主要职责是什么？
  - `ML-BYTE-Q147`（字节·改写，1 篇，最近 2026-11）如何优雅下线服务/接口并让所有调用方知道？
  - `ML-BYTE-Q148`（字节·改写，1 篇，最近 2026-09）配置中心动态刷新如何保证优先级和一致性？
  - `ML-BYTE-Q149`（字节·改写，3 篇，最近 2026-11）常见负载均衡策略（轮询/加权轮询/哈希）及实现？
  - `ML-BYTE-Q150`（字节·改写，1 篇，最近 2026-11）一致性哈希原理：哈希环如何构建？增删节点有何影响？
  - `ML-BYTE-Q162`（字节·改写，1 篇，最近 2026-10）为什么同时使用 OpenFeign 和 Dubbo？
  - `ML-BYTE-Q265`（字节·改写，1 篇，最近 2026-11）序列化：协议对比与 Protobuf 原理
  - `ML-TX-Q123`（腾讯·改写，3 篇，最近 2026-10）有哪些负载均衡方法？如何实现带权重的轮询
  - `ML-TX-Q124`（腾讯·改写，3 篇，最近 2026-10）如何设计服务发现（注册、心跳、健康检查、剔除）
  - `ML-TX-Q126`（腾讯·改写，2 篇，最近 2026-10）如果自己做 RPC 框架从哪些方面入手；gRPC 底层如何通信
  - `ML-TX-Q127`（腾讯·改写，1 篇，最近 2026-10）如何保证注册中心集群高可用
  - `ML-TX-Q129`（腾讯·改写，1 篇，最近 2026-03）网络传输选 Protobuf 还是 JSON
  - `ML-TX-Q134`（腾讯·改写，3 篇，最近 2026-03）一致性哈希原理，如何处理节点增减和数据倾斜
  - `ML-BD-Q101`（百度·改写，2 篇，最近 2026-09）RPC 是什么？让你设计 RPC 框架有哪些模块
  - `ML-BD-Q103`（百度·改写，1 篇，最近 2026-06）负载均衡实现方式；Keepalived 基于什么协议

<a id="ds-ratelimit"></a>
### 限流 / 熔断 / 降级（令牌桶、滑动窗口、分布式限流）

- 合计 42｜原题场次 2｜网页篇数 5｜面灵题次 35｜涉及公司：字节（原题1/网页5/面灵17）、腾讯（面灵14）、百度（面灵4）、未注明（原题1）
- 代表问法：限流 / 熔断 / 降级（令牌桶、滑动窗口、分布式限流）
- Interview Q (EN)：Token bucket vs leaky bucket; how do you implement distributed rate limiting?
- 原始问法：
  - `EXP-007-Q22`（字节）对于 Agent 中的工具调用和大模型调用，有没有考虑限流保护？
  - `EXP-012-Q18`（未注明）项目里怎么做限流的，令牌桶和漏桶区别，分布式限流怎么落地
  - `WEB-BYTE-070-Q02`（字节·改写）工具调用的限流规则应怎样按资源和租户划分？
  - `WEB-BYTE-096-Q01`（字节·改写）核心服务流量骤增时，怎样组合限流、降级与隔离？
  - `WEB-BYTE-103-Q02`（字节·改写）Redis 令牌桶如何完成原子的令牌补充与扣减？
  - `WEB-BYTE-127-Q02`（字节·改写）大 Key、热 Key 与令牌桶分别怎样治理？
  - `WEB-BYTE-176-Q01`（字节·改写）多机房限流如何处理本地决策与全局一致性？
  - `ML-BYTE-Q038`（字节·改写，2 篇，最近 2026-04）Redis 如何实现限流/防刷单？
  - `ML-BYTE-Q151`（字节·改写，11 篇，最近 2026-12）常见限流算法有哪些？令牌桶、滑动窗口如何实现？
  - `ML-BYTE-Q153`（字节·改写，4 篇，最近 2026-11）熔断与降级如何设计？如何避免故障阻断核心业务？
  - `ML-TX-Q122`（腾讯·改写，7 篇，最近 2026-08）了解哪些限流算法？令牌桶/滑动窗口原理与优缺点
  - `ML-TX-Q128`（腾讯·改写，1 篇，最近 2026-05）微服务的熔断和降级
  - `ML-TX-Q162`（腾讯·改写，1 篇，最近 2026-09）设计限流器：每个 key 每秒最多 N 次，固定窗口临界突发怎么办，key 很多时如何省内存
  - `ML-TX-Q239`（腾讯·改写，5 篇，最近 2026-11）手撕限流器：滑动窗口/令牌桶（如 allow(userId, ts) 10 秒内超 3 次拒绝）
  - `ML-BD-Q098`（百度·改写，3 篇，最近 2026-10）常见限流算法与实现
  - `ML-BD-Q099`（百度·改写，1 篇，最近 2026-09）服务雪崩与降级熔断；调大模型接口被限流时怎么办

<a id="ds-lock"></a>
### 分布式锁：Redis/ZK 实现、续期、RedLock 边界

- 合计 38｜原题场次 0｜网页篇数 6｜面灵题次 32｜涉及公司：字节（网页6/面灵15）、腾讯（面灵11）、百度（面灵6）
- 代表问法：分布式锁：Redis/ZK 实现、续期、RedLock 边界
- Interview Q (EN)：How do you implement a distributed lock safely (acquire, renew, release), and where does RedLock fall short?
- 原始问法：
  - `WEB-BYTE-074-Q02`（字节·改写）跨节点锁的故障假设与 RedLock 的边界应怎样分析？
  - `WEB-BYTE-083-Q02`（字节·改写）多个进程竞争共享资源时，分布式锁应保护什么边界？
  - `WEB-BYTE-091-Q02`（字节·改写）服务端锁的作用域和有效期应怎样选择？
  - `WEB-BYTE-095-Q01`（字节·改写）不同分布式锁实现，应怎样比较可靠性和故障成本？
  - `WEB-BYTE-134-Q02`（字节·改写）分布式锁与 MVCC 分别处理哪些并发冲突？
  - `WEB-BYTE-145-Q01`（字节·改写）Harness 的状态职责与 ZooKeeper 锁分别怎样说明？
  - `ML-BYTE-Q157`（字节·改写，4 篇，最近 2026-10）分布式锁如何实现？有哪些方式？
  - `ML-BYTE-Q158`（字节·改写，2 篇，最近 2026-10）Redis 锁过期时间怎么定？主从切换丢锁怎么办？
  - `ML-TX-Q117`（腾讯·改写，5 篇，最近 2026-11）锁过期但业务没执行完、持有者宕机或进程退出、主从切换丢锁怎么办
  - `ML-TX-Q118`（腾讯·改写，5 篇，最近 2026-05）Redis 分布式锁怎么实现？SETNX 的作用，与 Redisson 有何区别
  - `ML-TX-Q119`（腾讯·改写，1 篇，最近 2026-10）分布式锁与各类防重机制（互斥锁、幂等锁、租约锁、乐观锁）分别应对什么场景
  - `ML-BD-Q037`（百度·改写，5 篇，最近 2026-11）Redis 分布式锁怎么实现、怎么释放？
  - `ML-BD-Q039`（百度·改写，1 篇，最近 2026-08）RedLock 算法及其争议
  - `QB-BYTE-027`（字节·改写，面灵 9 篇；平台跨公司考察 331 次，仅供参考）用 Redis 实现分布式锁时，如何安全地获取、续期和释放？

<a id="ds-perf-monitor"></a>
### 性能指标、RT 升高排查、监控、压测（P99）

- 合计 37｜原题场次 1｜网页篇数 6｜面灵题次 30｜涉及公司：字节（网页6/面灵10）、腾讯（面灵10）、百度（面灵10）、未注明（原题1）
- 代表问法：性能指标、RT 升高排查、监控、压测（P99）
- Interview Q (EN)：Response time suddenly rises — walk through your troubleshooting from gateway to DB.
- 原始问法：
  - `EXP-012-Q24`（未注明）系统突然 RT 升高，你的排查链路是什么，从网关到 DB 怎么一层层看
  - `WEB-BYTE-023-Q02`（字节·改写）服务器吞吐提升后，怎样检查尾延迟是否退化？
  - `WEB-BYTE-069-Q01`（字节·改写）Agent 评测与服务监控应分别选择哪些指标？
  - `WEB-BYTE-085-Q02`（字节·改写）慢接口的耗时怎样按调用阶段拆分，而非直接归因数据库？
  - `WEB-BYTE-120-Q02`（字节·改写）高并发中间件场景中，怎样定位 IO 与存储瓶颈？
  - `WEB-BYTE-137-Q02`（字节·改写）全链路压测应如何组织流量、隔离与指标？
  - `WEB-BYTE-141-Q02`（字节·改写）性能优化上线后，如何防止后续迭代造成退化？
  - `ML-BYTE-Q213`（字节·改写，2 篇，最近 2026-11）衡量服务性能的指标有哪些？为何看 P99 而非平均值？
  - `ML-BYTE-Q214`（字节·改写，2 篇，最近 2026-11）接口耗时高或大量超时，如何定位瓶颈？
  - `ML-BYTE-Q215`（字节·改写，2 篇，最近 2026-10）监控体系如何设计？哪些指标值得采集？
  - `ML-BYTE-Q216`（字节·改写，2 篇，最近 2026-09）设计全链路压测平台
  - `ML-BYTE-Q217`（字节·改写，1 篇，最近 2026-12）上千条告警如何从系统角度归因？
  - `ML-BYTE-Q270`（字节·改写，1 篇，最近 2026-10）P99 响应时间含义及如何测量
  - `ML-TX-Q165`（腾讯·改写，5 篇，最近 2026-11）线上 CPU/内存飙高、响应变慢怎么排查
  - `ML-TX-Q166`（腾讯·改写，2 篇，最近 2026-05）除读代码外如何排查代码或业务问题
  - `ML-TX-Q167`（腾讯·改写，2 篇，最近 2026-04）Prometheus 监控：推模式与拉模式区别，指标如何设计（业务层与应用层）
  - `ML-TX-Q169`（腾讯·改写，1 篇，最近 2026-06）大量服务产生大量告警如何处理
  - `ML-BD-Q100`（百度·改写，2 篇，最近 2026-10）全链路可观测与 trace 怎么做
  - `ML-BD-Q129`（百度·改写，3 篇，最近 2026-09）接口变慢 / 部分服务变慢怎么定位和优化
  - `ML-BD-Q131`（百度·改写，2 篇，最近 2026-04）接口报警 / 报 500 怎么排查
  - `ML-BD-Q132`（百度·改写，1 篇，最近 2026-09）用户反馈消息发不出去、只有单个用户出问题怎么查
  - `ML-BD-Q134`（百度·改写，1 篇，最近 2026-08）单节点吞吐偏高、连接池耗尽如何发现和排查
  - `ML-BD-Q135`（百度·改写，1 篇，最近 2026-08）压测：怎么做、怎么判断到上限、不扩容如何把 QPS 从 4000 提到 6000

<a id="ds-seckill"></a>
### 秒杀：防超卖、一人一单、Redis 预扣与补偿

- 合计 36｜原题场次 2｜网页篇数 6｜面灵题次 28｜涉及公司：字节（原题1/网页6/面灵16）、腾讯（面灵5）、百度（面灵7）、未注明（原题1）
- 代表问法：秒杀：防超卖、一人一单、Redis 预扣与补偿
- Interview Q (EN)：Design a flash-sale system: prevent overselling, one order per user, compensation on failure.
- 原始问法：
  - `EXP-004-Q18`（未注明）项目中使用 Redis 和脚本判断用户下单资格，脚本具体做了哪些事情？
  - `EXP-004-Q19`（未注明）下单资格判断是先检查库存，再检查用户是否已购吗？
  - `EXP-004-Q20`（未注明）是否使用用户 ID 作为唯一键？
  - `EXP-009-Q13`（字节）讲讲秒杀系统的设计
  - `EXP-009-Q14`（字节）redis 扣减库存超时了怎么处理（没考虑过）
  - `WEB-BYTE-064-Q01`（字节·改写）Redis 预扣库存后订单失败，应怎样补偿并防止重复？
  - `WEB-BYTE-073-Q02`（字节·改写）库存有限而流量突增时，怎样设计服务端保护链路？
  - `WEB-BYTE-097-Q02`（字节·改写）缓存更新失败与秒杀扣库存失败应怎样分别恢复？
  - `WEB-BYTE-105-Q02`（字节·改写）秒杀场景中，锁、索引与库存状态如何配合？
  - `WEB-BYTE-179-Q01`（字节·改写）一人一券的资格记录变大时，怎样避免 Redis 大 Key？
  - `WEB-BYTE-186-Q01`（字节·改写）库存扣减、一人一单与补偿怎样形成可靠链路？
  - `ML-BYTE-Q036`（字节·改写，5 篇，最近 2026-04）秒杀防超卖与一人一单如何用 Redis 保证
  - `ML-BYTE-Q037`（字节·改写，2 篇，最近 2026-10）Lua 预扣减后为什么还要乐观锁兜底？
  - `ML-BYTE-Q183`（字节·改写，3 篇，最近 2026-10）秒杀系统如何设计？完整链路与带来的问题
  - `ML-BYTE-Q184`（字节·改写，3 篇，最近 2026-10）如何防超卖、不超发，且每人限领一张？
  - `ML-BYTE-Q187`（字节·改写，2 篇，最近 2026-10）Redis 预扣库存成功，但下单或发 MQ 失败怎么办？
  - `ML-TX-Q150`（腾讯·改写，5 篇，最近 2026-11）设计秒杀系统：防超卖、一人一单、流量过滤和异步下单
  - `ML-BD-Q110`（百度·改写，5 篇，最近 2026-11）秒杀如何防超卖（用/不用 Redis，数据库层兜底）
  - `ML-BD-Q112`（百度·改写，1 篇，最近 2026-08）实时抵扣优惠券额度如何不超扣
  - `ML-BD-Q113`（百度·改写，1 篇，最近 2026-04）抢购成功但创建订单失败怎么办
  - `ML-BYTE-U15`（字节·改写，12-16 新增 1 篇，累计 4 篇，对应 `ML-BYTE-Q184`）如何防超卖、不超发，且每人限领一张？

<a id="ds-tx"></a>
### 分布式事务：TCC / Saga / 消息最终一致

- 合计 29｜原题场次 0｜网页篇数 6｜面灵题次 23｜涉及公司：字节（网页6/面灵14）、腾讯（面灵2）、百度（面灵7）
- 代表问法：分布式事务：TCC / Saga / 消息最终一致
- Interview Q (EN)：When do you need distributed transactions, and how do TCC, Saga and transactional messaging compare?
- 原始问法：
  - `WEB-BYTE-025-Q02`（字节·改写）Kafka 与数据库的场景题中，怎样识别一致性边界？
  - `WEB-BYTE-122-Q02`（字节·改写）知识图谱发布失败时，Saga 应如何安排补偿？
  - `WEB-BYTE-136-Q01`（字节·改写）优惠券预扣成功而消息发送失败，应怎样修复状态？
  - `WEB-BYTE-137-Q01`（字节·改写）大促系统如何组合容量保护与跨服务事务方案？
  - `WEB-BYTE-138-Q02`（字节·改写）TCC、Saga 与消息最终一致性应怎样按场景选型？
  - `WEB-BYTE-168-Q02`（字节·改写）跨领域事务与消息可靠发送应怎样协调？
  - `ML-BYTE-Q129`（字节·改写，6 篇，最近 2026-10）何时需要分布式事务？有哪些方案？
  - `ML-BYTE-Q131`（字节·改写，3 篇，最近 2026-09）TCC、Saga、消息最终一致性分别适用什么场景？
  - `ML-BYTE-Q132`（字节·改写，1 篇，最近 2026-09）两个存储双写一边成功一边失败怎么办？以哪个为准？
  - `ML-BYTE-Q187`（字节·改写，2 篇，最近 2026-10）Redis 预扣库存成功，但下单或发 MQ 失败怎么办？
  - `ML-TX-Q135`（腾讯·改写，2 篇，最近 2026-06）分布式事务：2PC 与 3PC 区别，谈谈对分布式事务的理解
  - `ML-BD-Q095`（百度·改写，1 篇，最近 2026-11）分布式事务与本地事务、分布式锁的关系
  - `ML-BD-Q104`（百度·改写，5 篇，最近 2026-12）DB 更新后消息一定要发出：本地消息表/事务消息怎么做
  - `ML-BD-Q113`（百度·改写，1 篇，最近 2026-04）抢购成功但创建订单失败怎么办
  - `ML-BYTE-U10`（字节·改写，12-16 新增 1 篇，累计 7 篇，对应 `ML-BYTE-Q129`）何时需要分布式事务？有哪些方案？
  - `ML-BYTE-U11`（字节·改写，12-16 新增 1 篇，累计 2 篇，对应 `ML-BYTE-Q132`）两个存储双写一边成功一边失败怎么办？以哪个为准？

<a id="ds-mq-reliable"></a>
### 消息不丢 / 可靠投递

- 合计 22｜原题场次 3｜网页篇数 1｜面灵题次 18｜涉及公司：字节（原题2/网页1/面灵8）、腾讯（面灵5）、百度（面灵5）、未注明（原题1）
- 代表问法：消息不丢 / 可靠投递
- Interview Q (EN)：How do you make sure messages are not lost from producer to consumer?
- 原始问法：
  - `EXP-006-Q25`（字节）消息的可靠性如何保证？
  - `EXP-009-Q16`（字节）kafka 如何保证消息不丢
  - `EXP-012-Q14`（未注明）Kafka 怎么保证消息不丢，消费重复怎么处理
  - `WEB-BYTE-180-Q02`（字节·改写）Kafka 可靠性与 JVM 故障排查应分别收集什么证据？
  - `ML-TX-Q142`（腾讯·改写，5 篇，最近 2026-09）如何保证消息不丢失？Kafka 在哪些场景会丢数据，积压怎么办
  - `ML-BD-Q104`（百度·改写，5 篇，最近 2026-12）DB 更新后消息一定要发出：本地消息表/事务消息怎么做
  - `ML-BYTE-U14`（字节·改写，12-16 新增 1 篇，累计 8 篇，对应 `QB-BYTE-082`）如何保证消息不丢失（生产者/Broker/消费者）？
  - `QB-BYTE-082`（字节·改写，面灵 7 篇；平台跨公司考察 72 次，仅供参考）从发布、存储到消费各阶段，怎么减少消息丢失并应对重试？

<a id="ds-massive"></a>
### 海量数据：Top K、超内存排序/统计、去重

- 合计 22｜原题场次 1｜网页篇数 7｜面灵题次 14｜涉及公司：字节（网页7/面灵7）、腾讯（面灵4）、百度（面灵3）、未注明（原题1）
- 代表问法：海量数据：Top K、超内存排序/统计、去重
- Interview Q (EN)：Find the top 100 users from huge logs on a single 64 GB machine.
- 原始问法：
  - `EXP-002-Q24`（未注明）每次用户请求都按用户 ID 记一条日志。只有一台 64 GB 机器，怎么从海量日志找出请求最多的 100 个用户？先说朴素方案；数据装不进内存怎么办？若分片按什么规则？
  - `WEB-BYTE-003-Q02`（字节·改写）内存小于文件大小时，如何定位文件内的匹配行？
  - `WEB-BYTE-043-Q02`（字节·改写）仅用基础命令处理访问日志时，怎样统计高频 IP？
  - `WEB-BYTE-058-Q02`（字节·改写）小内存处理海量 URL 时，如何获得高频结果？
  - `WEB-BYTE-081-Q02`（字节·改写）大量访问记录中求高频 IP，应怎样控制内存和并发？
  - `WEB-BYTE-122-Q01`（字节·改写）广告去重怎样在数据规模与内存消耗之间取舍？
  - `WEB-BYTE-123-Q02`（字节·改写）超内存日志排序与 Redis 热点应怎样分别处理？
  - `WEB-BYTE-186-Q02`（字节·改写）超内存访问日志的高频查询怎样通过分治完成？
  - `ML-BYTE-Q199`（字节·改写，1 篇，最近 2026-09）十亿用户、百万广告下如何低内存做频控和去重？
  - `ML-BYTE-Q203`（字节·改写，4 篇，最近 2026-10）海量数据求 Top K（Top 100 Query / Top 10 IP）
  - `ML-BYTE-Q204`（字节·改写，1 篇，最近 2026-12）2TB 单词文件、4核8G，如何统计词频？
  - `ML-BYTE-Q205`（字节·改写，1 篇，最近 2026-09）只有 4GB 内存如何对 1TB 数据排序？
  - `ML-TX-Q163`（腾讯·改写，2 篇，最近 2026-10）海量整数（几十亿 QQ 号/int）中找只出现一次的数、去重
  - `ML-TX-Q164`（腾讯·改写，2 篇，最近 2026-04）海量数据 Top K（1 亿 int 找前 1000 大、出现次数最多的前 K 个）
  - `ML-BD-Q126`（百度·改写，1 篇，最近 2026-12）2 核 2G 单机统计几十亿条日志的日/周/月成功率
  - `ML-BD-Q127`（百度·改写，1 篇，最近 2026-11）内存远小于数据量的外排序（200MB 内存排 2GB int32）
  - `ML-BD-Q128`（百度·改写，1 篇，最近 2026-09）日志 Top-K IP（1MB / 100G / 一条 Linux 命令）

<a id="ds-idempotent"></a>
### 接口幂等：幂等键、唯一索引、请求级 vs 会话级

- 合计 20｜原题场次 2｜网页篇数 4｜面灵题次 14｜涉及公司：字节（原题2/网页4/面灵6）、腾讯（面灵5）、百度（面灵3）
- 代表问法：接口幂等：幂等键、唯一索引、请求级 vs 会话级
- Interview Q (EN)：How do you make an API idempotent? How is an idempotency key different from a unique index?
- 原始问法：
  - `EXP-011-Q08`（字节）什么是幂等键？它解决什么问题？
  - `EXP-011-Q09`（字节）活动任务唯一索引解决什么问题？
  - `EXP-011-Q10`（字节）活动任务唯一索引和幂等键有什么区别？
  - `EXP-011-Q11`（字节）为什么不能直接使用唯一索引代替幂等键？
  - `EXP-011-Q12`（字节）请求级幂等和会话级并发控制有什么区别？
  - `EXP-015-Q04`（字节）四种编排策略动态切换如何防震荡、防副作用重放、拒迟到事件？
  - `WEB-BYTE-055-Q02`（字节·改写）消息确认与请求幂等怎样配合处理重复交付？
  - `WEB-BYTE-065-Q01`（字节·改写）并发控制与幂等去重应如何分别保证业务一致性？
  - `WEB-BYTE-117-Q01`（字节·改写）事件分发系统如何共同处理并发、幂等和一致性？
  - `WEB-BYTE-184-Q02`（字节·改写）账户充值扣款接口怎样处理重试与并发？
  - `ML-BYTE-Q136`（字节·改写，4 篇，最近 2026-10）高并发接口如何保证幂等？
  - `ML-BYTE-Q202`（字节·改写，1 篇，最近 2026-03）设计账户充值/扣款接口，如何保证幂等？
  - `ML-TX-Q119`（腾讯·改写，1 篇，最近 2026-10）分布式锁与各类防重机制（互斥锁、幂等锁、租约锁、乐观锁）分别应对什么场景
  - `ML-TX-Q120`（腾讯·改写，4 篇，最近 2026-05）什么是幂等？支付、积分、发货等场景如何防重复与做失败补偿
  - `ML-BD-Q094`（百度·改写，3 篇，最近 2026-11）接口幂等怎么做？如何判断重复请求
  - `ML-BYTE-U12`（字节·改写，12-16 新增 1 篇，累计 5 篇，对应 `ML-BYTE-Q136`）高并发接口如何保证幂等？

<a id="ds-stability"></a>
### 稳定性设计：资损防护、故障隔离、流量突增

- 合计 17｜原题场次 2｜网页篇数 1｜面灵题次 14｜涉及公司：字节（原题1/网页1/面灵6）、腾讯（面灵6）、百度（面灵2）、未注明（原题1）
- 代表问法：稳定性设计：资损防护、故障隔离、流量突增
- Interview Q (EN)：How do you keep a payment-like system stable and prevent financial loss?
- 原始问法：
  - `EXP-012-Q27`（未注明）你做过敏感系统（支付/风控类）的稳定性设计么，怎么防资损和误杀
  - `EXP-012-Q29`（未注明）RAG 或 Agent 如果接进你现有系统，你会怎么设计调用链路和兜底
  - `EXP-015-Q12`（字节）多 Agent出现慢调用占槽、重试放大、依赖拖垮，如何从租户配额、任务预算、就绪调度、取消传播、幂等重试治理？
  - `WEB-BYTE-067-Q02`（字节·改写）外部系统同步失败时，如何不阻断核心业务？
  - `ML-BYTE-Q155`（字节·改写，1 篇，最近 2026-10）Nginx→网关→服务→Redis→MySQL 任一环故障如何保证可用？
  - `ML-BYTE-Q156`（字节·改写，1 篇，最近 2026-03）生产环境如何保证鲁棒性？自动化补偿怎么做？
  - `ML-BYTE-Q185`（字节·改写，3 篇，最近 2026-10）流量突增 10 倍如何保障系统稳定？
  - `ML-BYTE-Q209`（字节·改写，1 篇，最近 2026-11）任务处理跟不上、队列满了怎么办？
  - `ML-TX-Q131`（腾讯·改写，2 篇，最近 2026-11）服务高可用：单机与分布式差异，单节点宕机怎么办；如何理解单应用多实例部署
  - `ML-TX-Q151`（腾讯·改写，4 篇，最近 2026-09）高并发请求怎么扛？单机/多机如何提升性能，流量高如何预防
  - `ML-BD-Q116`（百度·改写，2 篇，最近 2026-09）削峰填谷有哪些方法

<a id="ds-rank-like"></a>
### 排行榜 / 点赞 / 直播评论等高频计数设计

- 合计 15｜原题场次 0｜网页篇数 6｜面灵题次 9｜涉及公司：字节（网页6/面灵5）、腾讯（面灵2）、百度（面灵2）
- 代表问法：排行榜 / 点赞 / 直播评论等高频计数设计
- Interview Q (EN)：Design a live-stream like counter and leaderboard under heavy writes.
- 原始问法：
  - `WEB-BYTE-017-Q02`（字节·改写）直播间点赞计数应怎样连接客户端交互与服务端聚合？
  - `WEB-BYTE-026-Q01`（字节·改写）全服排行榜如何划分 Redis 冷热数据？
  - `WEB-BYTE-068-Q02`（字节·改写）直播点赞系统的高峰写入与计数查询怎样设计？
  - `WEB-BYTE-095-Q02`（字节·改写）直播点赞排名怎样处理高频更新与查询？
  - `WEB-BYTE-177-Q02`（字节·改写）全站积分排行榜怎样处理热点、分片与跨片更新？
  - `WEB-BYTE-182-Q02`（字节·改写）热 Key 与排行榜的存储结构应怎样按访问模式选择？
  - `ML-BYTE-Q182`（字节·改写，3 篇，最近 2026-11）排行榜如何设计（全服/直播点赞 Top100/分片）？
  - `ML-BYTE-Q192`（字节·改写，1 篇，最近 2026-10）设计直播间点赞系统
  - `ML-BYTE-Q193`（字节·改写，1 篇，最近 2026-10）设计高并发直播间评论系统
  - `ML-TX-Q152`（腾讯·改写，2 篇，最近 2026-05）设计点赞功能：表与索引、Redis 存储结构、最近点赞的人
  - `ML-BD-Q117`（百度·改写，2 篇，最近 2026-09）点赞系统 / 点赞排行榜设计

<a id="ds-mq-dup"></a>
### 重复消费与消费幂等

- 合计 14｜原题场次 1｜网页篇数 2｜面灵题次 11｜涉及公司：字节（网页2/面灵9）、腾讯（面灵2）、未注明（原题1）
- 代表问法：重复消费与消费幂等
- Interview Q (EN)：How do you handle duplicate consumption and make consumers idempotent?
- 原始问法：
  - `EXP-012-Q14`（未注明）Kafka 怎么保证消息不丢，消费重复怎么处理
  - `WEB-BYTE-055-Q02`（字节·改写）消息确认与请求幂等怎样配合处理重复交付？
  - `WEB-BYTE-184-Q01`（字节·改写）Kafka 消息幂等与业务消费一次语义怎样区分？
  - `ML-BYTE-Q168`（字节·改写，5 篇，最近 2026-11）如何处理重复消费、保证消费幂等？
  - `ML-BYTE-Q172`（字节·改写，2 篇，最近 2026-10）Kafka 消费者如何负载均衡？Rebalance 会导致重复消费吗？
  - `ML-BYTE-Q174`（字节·改写，2 篇，最近 2026-10）若投递是 exactly once，还需要乐观锁兜底吗？
  - `ML-TX-Q143`（腾讯·改写，2 篇，最近 2026-09）如何避免重复消费、保证消费幂等

<a id="ds-mq-backlog"></a>
### 消息积压排查与处理

- 合计 12｜原题场次 0｜网页篇数 4｜面灵题次 8｜涉及公司：字节（网页4/面灵6）、百度（面灵2）
- 代表问法：消息积压排查与处理
- Interview Q (EN)：Consumer lag keeps growing — how do you troubleshoot and fix the backlog?
- 原始问法：
  - `WEB-BYTE-001-Q01`（字节·改写）消费滞后持续增加时，应按什么顺序检查 Kafka 链路？
  - `WEB-BYTE-032-Q01`（字节·改写）延迟消息持续积压时，应怎样扩展调度与消费能力？
  - `WEB-BYTE-047-Q02`（字节·改写）消息积压时，应怎样定位消费能力与下游瓶颈？
  - `WEB-BYTE-170-Q02`（字节·改写）增加消息消费者为何不一定能消除积压？
  - `ML-BYTE-Q167`（字节·改写，6 篇，最近 2026-11）消息大量积压如何排查和处理？
  - `ML-BD-Q106`（百度·改写，2 篇，最近 2026-08）消息积压怎么处理

<a id="ds-async-recovery"></a>
### 异步/定时任务宕机恢复、续跑、防重

- 合计 12｜原题场次 1｜网页篇数 4｜面灵题次 7｜涉及公司：字节（原题1/网页4/面灵7）
- 代表问法：异步/定时任务宕机恢复、续跑、防重
- Interview Q (EN)：How do you make async jobs survive restarts without losing or duplicating work?
- 原始问法：
  - `EXP-007-Q14`（字节）如果任务执行到一半机器重启，这个任务还能被重新取出并继续执行吗？
  - `WEB-BYTE-098-Q01`（字节·改写）不用消息中间件时，异步存取服务应怎样暴露任务状态？
  - `WEB-BYTE-121-Q01`（字节·改写）异步任务重启后，怎样恢复执行状态与补偿动作？
  - `WEB-BYTE-128-Q01`（字节·改写）亿级子记录的离线更新任务，怎样分批、续跑和防重？
  - `WEB-BYTE-135-Q01`（字节·改写）异步业务链路如何定义状态、失败和恢复入口？
  - `ML-BYTE-Q206`（字节·改写，4 篇，最近 2026-10）异步/定时任务宕机后如何恢复、避免丢失？
  - `ML-BYTE-Q208`（字节·改写，2 篇，最近 2026-10）耗时长任务如何异步化？如何提供心跳与进度？
  - `ML-BYTE-Q212`（字节·改写，1 篇，最近 2026-09）同一知识库并行构建、同时发布或一方失败如何处理？

<a id="ds-retry"></a>
### 超时重试、退避、结果未知的恢复

- 合计 11｜原题场次 1｜网页篇数 3｜面灵题次 7｜涉及公司：字节（原题1/网页3/面灵6）、腾讯（面灵1）
- 代表问法：超时重试、退避、结果未知的恢复
- Interview Q (EN)：A downstream call timed out but may have succeeded — how do you retry safely?
- 原始问法：
  - `EXP-015-Q12`（字节）多 Agent出现慢调用占槽、重试放大、依赖拖垮，如何从租户配额、任务预算、就绪调度、取消传播、幂等重试治理？
  - `WEB-BYTE-020-Q01`（字节·改写）下游超时但执行结果未知时，怎样安全恢复任务？
  - `WEB-BYTE-041-Q02`（字节·改写）自动重试请求封装怎样限制次数、间隔及错误传播？
  - `WEB-BYTE-096-Q02`（字节·改写）下游超时重试如何避免放大故障与重复副作用？
  - `ML-BYTE-Q137`（字节·改写，1 篇，最近 2026-11）调用下游超时但可能已成功，恢复后如何判断是否重试？
  - `ML-BYTE-Q152`（字节·改写，4 篇，最近 2026-11）调用失败或超时如何重试？次数与退避如何设计？
  - `ML-BYTE-Q154`（字节·改写，1 篇，最近 2026-11）批量查询多个下游时部分超时，接口如何返回？
  - `ML-TX-Q130`（腾讯·改写，1 篇，最近 2025-10）服务调用超时后主调方怎么处理

<a id="ds-consensus"></a>
### Raft / ZAB / ZooKeeper

- 合计 11｜原题场次 0｜网页篇数 0｜面灵题次 11｜涉及公司：字节（面灵7）、腾讯（面灵4）
- 代表问法：Raft / ZAB / ZooKeeper
- Interview Q (EN)：How does Raft elect a leader and commit logs? What is ZooKeeper used for?
- 原始问法：
  - `ML-BYTE-Q138`（字节·改写，2 篇，最近 2026-11）Raft/ZAB 原理：如何选主、复制日志、多数派提交？
  - `ML-BYTE-Q139`（字节·改写，2 篇，最近 2026-11）ZooKeeper 是什么？有哪些功能和节点类型？
  - `ML-BYTE-Q140`（字节·改写，2 篇，最近 2026-11）ZooKeeper 集群如何保证高可用？为何部署奇数个节点？
  - `ML-BYTE-Q141`（字节·改写，1 篇，最近 2026-11）ZooKeeper 与 etcd 有何区别？为何选 ZK 做注册中心？
  - `ML-TX-Q136`（腾讯·改写，2 篇，最近 2026-03）分布式脑裂是什么，怎么避免
  - `ML-TX-Q137`（腾讯·改写，2 篇，最近 2026-03）了解哪些分布式一致性算法（Raft/Paxos/ZAB）？哪些场景需要

<a id="ds-microservice"></a>
### 微服务拆分 / DDD / 部署

- 合计 11｜原题场次 0｜网页篇数 2｜面灵题次 9｜涉及公司：字节（网页2/面灵6）、腾讯（面灵3）
- 代表问法：微服务拆分 / DDD / 部署
- Interview Q (EN)：How do you split microservices along business boundaries? Explain DDD bounded contexts.
- 原始问法：
  - `WEB-BYTE-068-Q01`（字节·改写）微服务拆分应如何沿业务边界解释，而非只报组件名？
  - `WEB-BYTE-168-Q01`（字节·改写）DDD 的领域边界为何不能直接等同于数据库表？
  - `ML-BYTE-Q159`（字节·改写，3 篇，最近 2026-11）谈谈 DDD：分层、限界上下文、聚合根与领域划分
  - `ML-BYTE-Q161`（字节·改写，1 篇，最近 2026-10）微服务如何拆分？拆分思路是什么？
  - `ML-BYTE-Q164`（字节·改写，1 篇，最近 2026-04）是否接触过微服务架构？
  - `ML-TX-Q132`（腾讯·改写，2 篇，最近 2026-05）微服务是什么？相比单体有哪些优劣
  - `ML-TX-Q133`（腾讯·改写，1 篇，最近 2026-04）DDD 领域驱动设计的理解与分层
  - `ML-BYTE-U13`（字节·改写，12-16 新增 1 篇，累计 4 篇，对应 `ML-BYTE-Q159`）谈谈 DDD：分层、限界上下文、聚合根与领域划分

<a id="ds-mq-order"></a>
### 顺序消费

- 合计 10｜原题场次 1｜网页篇数 2｜面灵题次 7｜涉及公司：字节（网页2/面灵4）、腾讯（面灵2）、百度（面灵1）、未注明（原题1）
- 代表问法：顺序消费
- Interview Q (EN)：How do you guarantee message ordering in Kafka/RocketMQ?
- 原始问法：
  - `EXP-012-Q21`（未注明）RocketMQ 和 Kafka 在你项目里怎么选，顺序消费怎么保证
  - `WEB-BYTE-062-Q01`（字节·改写）Kafka 的顺序处理与存储性能应如何分别解释？
  - `WEB-BYTE-075-Q01`（字节·改写）消息顺序和缓存一致性应如何落到实际业务链路？
  - `ML-BYTE-Q169`（字节·改写，4 篇，最近 2026-11）Kafka 如何保证顺序消费？分区键怎么选？
  - `ML-TX-Q144`（腾讯·改写，2 篇，最近 2026-05）消息队列如何保证顺序消费；生产者顺序有没有影响
  - `ML-BD-Q107`（百度·改写，1 篇，最近 2026-08）Kafka 如何保证顺序消费

<a id="ds-push-resume"></a>
### 推送/流式断线续传与补发

- 合计 9｜原题场次 1｜网页篇数 5｜面灵题次 3｜涉及公司：字节（原题1/网页5/面灵2）、百度（面灵1）
- 代表问法：推送/流式断线续传与补发
- Interview Q (EN)：After a streaming client disconnects and reconnects, how does it fetch the messages it missed?
- 原始问法：
  - `EXP-011-Q34`（字节）客户端中断并重新连接后，如何获取中间遗漏的消息？
  - `WEB-BYTE-028-Q02`（字节·改写）持续推送中断后，怎样恢复尚未收到的数据？
  - `WEB-BYTE-042-Q01`（字节·改写）流式回答断线重连时，如何衔接服务端进度与客户端状态？
  - `WEB-BYTE-088-Q01`（字节·改写）客户端可靠接收服务端消息，需要哪些状态与确认？
  - `WEB-BYTE-130-Q02`（字节·改写）SSE 续传的任务标识与消息标识应怎样分配和保存？
  - `WEB-BYTE-132-Q01`（字节·改写）SSE 重连后的续传协议怎样与页面状态配合？
  - `ML-BYTE-Q207`（字节·改写，2 篇，最近 2026-11）流式输出/推送断线后如何恢复与补发？
  - `ML-BD-Q125`（百度·改写，1 篇，最近 2026-11）SSE 断开/服务重启后如何续传对话

<a id="ds-delay-task"></a>
### 延迟任务 / 超时取消订单 / 定时任务重叠

- 合计 8｜原题场次 0｜网页篇数 4｜面灵题次 4｜涉及公司：字节（网页4/面灵2）、腾讯（面灵2）
- 代表问法：延迟任务 / 超时取消订单 / 定时任务重叠
- Interview Q (EN)：Design a delayed-task system (e.g. cancel unpaid orders) with cancel and multi-instance safety.
- 原始问法：
  - `WEB-BYTE-004-Q01`（字节·改写）高吞吐延迟任务系统如何定义提交、取消和执行状态？
  - `WEB-BYTE-019-Q02`（字节·改写）可取消延迟任务在持久化与多实例抢占上如何设计？
  - `WEB-BYTE-077-Q02`（字节·改写）海量超时订单怎样调度取消，并处理支付竞争？
  - `WEB-BYTE-162-Q02`（字节·改写）定时任务执行超过调度周期时，怎样避免重叠与状态丢失？
  - `ML-BYTE-Q194`（字节·改写，1 篇，最近 2026-10）超时取消订单如何设计（海量数据+高并发）？
  - `ML-TX-Q159`（腾讯·改写，2 篇，最近 2026-09）定时器怎么实现？时间轮算法，如何让任务精准在 1 秒后执行
  - `ML-BYTE-Q401`（字节·改写，1 篇，最近 2026-12）实现一个支持动态新增、修改任务的定时任务调度器

<a id="ds-mq-delay"></a>
### 延迟消息 / 死信队列 / 消费失败重试

- 合计 8｜原题场次 0｜网页篇数 2｜面灵题次 6｜涉及公司：字节（网页2/面灵3）、腾讯（面灵3）
- 代表问法：延迟消息 / 死信队列 / 消费失败重试
- Interview Q (EN)：How do you design delayed messages and dead-letter handling?
- 原始问法：
  - `WEB-BYTE-032-Q01`（字节·改写）延迟消息持续积压时，应怎样扩展调度与消费能力？
  - `WEB-BYTE-133-Q01`（字节·改写）消息消费失败后，重试与死信容量怎样协同设计？
  - `ML-BYTE-Q173`（字节·改写，2 篇，最近 2026-10）消费失败如何处理？死信队列容量上限怎么设计？
  - `ML-BYTE-Q177`（字节·改写，1 篇，最近 2026-11）如何设计 RocketMQ 延迟消息的架构？
  - `ML-TX-Q148`（腾讯·改写，2 篇，最近 2026-04）RabbitMQ 死信队列是什么、怎么处理？如何用它做订单超时取消
  - `ML-TX-Q149`（腾讯·改写，1 篇，最近 2026-05）延迟队列、优先级队列如何实现（Kafka 是否支持、Redis 怎么做）

<a id="ds-ecommerce"></a>
### 电商系统设计：商品/订单/大促

- 合计 7｜原题场次 1｜网页篇数 1｜面灵题次 5｜涉及公司：字节（原题1/网页1/面灵3）、腾讯（面灵1）、百度（面灵1）
- 代表问法：电商系统设计：商品/订单/大促
- Interview Q (EN)：Design the product list and detail pages (tables, APIs, middleware) of an e-commerce system.
- 原始问法：
  - `EXP-003-Q10`（字节）场景题：让你来设计一个电商系统的商品列表和商品详情页，你会怎么设计数据库里的每张表，接口，中间件。
  - `WEB-BYTE-137-Q01`（字节·改写）大促系统如何组合容量保护与跨服务事务方案？
  - `ML-BYTE-Q189`（字节·改写，2 篇，最近 2026-09）设计支持亿级流量的电商大促系统
  - `ML-BYTE-Q201`（字节·改写，1 篇，最近 2026-04）订单系统设计：索引、分库分表、慢查询优化
  - `ML-TX-Q154`（腾讯·改写，1 篇，最近 2026-09）设计 12306 购票系统整体架构
  - `ML-BD-Q111`（百度·改写，1 篇，最近 2026-09）设计下单接口：方法、参数与请求过程

<a id="ds-cap"></a>
### CAP、强一致 vs 最终一致、Redis 是 CP 还是 AP

- 合计 7｜原题场次 2｜网页篇数 0｜面灵题次 5｜涉及公司：字节（面灵4）、腾讯（原题1/面灵1）、未注明（原题1）
- 代表问法：CAP、强一致 vs 最终一致、Redis 是 CP 还是 AP
- Interview Q (EN)：Explain CAP. Is Redis CP or AP? When do you choose eventual consistency?
- 原始问法：
  - `EXP-005-Q21`（腾讯）了解 CAP 吗，对应哪三个单词，怎么记忆它
  - `EXP-005-Q22`（腾讯）redis 是 cp 还是 ap
  - `EXP-012-Q26`（未注明）高并发下怎么保证一致性，最终一致和强一致怎么取舍
  - `ML-BYTE-Q130`（字节·改写，3 篇，最近 2026-10）CAP 是什么？强一致与最终一致有何区别？
  - `ML-BYTE-Q134`（字节·改写，1 篇，最近 2026-04）多机房多集群下如何保证数据一致性？
  - `ML-TX-Q138`（腾讯·改写，1 篇，最近 2026-03）CAP 中 CA/CP/AP 分别是什么？CAP 的一致性与事务一致性有何区别

<a id="ds-feed-social"></a>
### Feed 推拉模式 / 亿级关注关系

- 合计 5｜原题场次 0｜网页篇数 2｜面灵题次 3｜涉及公司：字节（网页2/面灵2）、百度（面灵1）
- 代表问法：Feed 推拉模式 / 亿级关注关系
- Interview Q (EN)：Push vs pull for a feed; how do you store and shard follow relationships at 100M scale?
- 原始问法：
  - `WEB-BYTE-097-Q01`（字节·改写）Feed 推拉模式与缓存结构应怎样按访问规模选择？
  - `WEB-BYTE-123-Q01`（字节·改写）亿级关注关系应怎样规划分片和查询路径？
  - `ML-BYTE-Q195`（字节·改写，1 篇，最近 2026-10）Feed 用推模式还是拉模式？为何用 ZSet 存？
  - `ML-BYTE-Q198`（字节·改写，1 篇，最近 2026-09）亿级关注系统如何设计存储、分库分表与访问？
  - `ML-BD-Q123`（百度·改写，1 篇，最近 2026-09）朋友圈 Feed 流如何实现

<a id="ds-id"></a>
### 全局 ID / 雪花算法

- 合计 4｜原题场次 0｜网页篇数 0｜面灵题次 4｜涉及公司：字节（面灵1）、腾讯（面灵3）
- 代表问法：全局 ID / 雪花算法
- Interview Q (EN)：How does the Snowflake ID algorithm work?
- 原始问法：
  - `ML-BYTE-Q135`（字节·改写，1 篇，最近 2026-04）雪花算法的原理是什么？
  - `ML-TX-Q121`（腾讯·改写，3 篇，最近 2026-04）分布式 ID 有哪些方案？如何设计发号器

<a id="ds-task-claim"></a>
### 多 Worker 抢任务：行锁、租约、心跳

- 合计 4｜原题场次 1｜网页篇数 2｜面灵题次 1｜涉及公司：字节（原题1/网页2/面灵1）
- 代表问法：多 Worker 抢任务：行锁、租约、心跳
- Interview Q (EN)：How do multiple workers safely claim tasks using row locks, leases and heartbeats?
- 原始问法：
  - `EXP-011-Q13`（字节）如何通过数据库行锁、租约和心跳管理任务执行权？
  - `EXP-011-Q14`（字节）Worker 在工程中具体是什么形式，是线程、协程还是独立进程？
  - `EXP-011-Q15`（字节）多个 Worker 如何竞争并获取任务的执行权？
  - `EXP-011-Q16`（字节）多个 Worker 如何分别持有数据库行锁？
  - `EXP-011-Q17`（字节）既然不同 Worker 处理不同数据行，为什么还需要加锁？
  - `EXP-011-Q18`（字节）Worker 获取任务锁失败后如何处理？
  - `EXP-011-Q19`（字节）为什么不提前对任务进行哈希分片或路由，而是让多个 Worker 抢任务？
  - `WEB-BYTE-004-Q02`（字节·改写）多实例轮询到相同任务时，如何确保只有一个执行者？
  - `WEB-BYTE-019-Q02`（字节·改写）可取消延迟任务在持久化与多实例抢占上如何设计？
  - `ML-BYTE-Q163`（字节·改写，1 篇，最近 2026-10）会话级 FIFO 能否保证顺序？多 Worker 并发如何协调？

<a id="ds-redpacket"></a>
### 抢红包系统设计

- 合计 3｜原题场次 0｜网页篇数 1｜面灵题次 2｜涉及公司：字节（网页1/面灵2）
- 代表问法：抢红包系统设计
- Interview Q (EN)：Design a red-packet (lucky money) grabbing system.
- 原始问法：
  - `WEB-BYTE-125-Q01`（字节·改写）抢红包系统怎样分配金额并处理高峰并发？
  - `ML-BYTE-Q188`（字节·改写，2 篇，最近 2026-10）设计一个抢红包系统

<a id="ds-video"></a>
### 长视频分片处理 / 播放流畅

- 合计 3｜原题场次 0｜网页篇数 1｜面灵题次 2｜涉及公司：字节（网页1/面灵2）
- 代表问法：长视频分片处理 / 播放流畅
- Interview Q (EN)：How do you split and process very long videos with bounded memory?
- 原始问法：
  - `WEB-BYTE-112-Q02`（字节·改写）长视频处理如何安排分块、并发与内存使用？
  - `ML-BYTE-Q220`（字节·改写，1 篇，最近 2026-12）抖音视频为什么能流畅播放？
  - `ML-BYTE-Q222`（字节·改写，1 篇，最近 2026-09）超长视频如何分片处理？相似内容如何去重？

<a id="ds-shortlink"></a>
### 短链系统设计

- 合计 2｜原题场次 1｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）、未注明（原题1）
- 代表问法：短链系统设计
- Interview Q (EN)：Design a URL shortener: ID generation and hot-key handling.
- 原始问法：
  - `EXP-012-Q19`（未注明）如果让你设计一个短链接系统，全局 ID 怎么生成，热点怎么扛
  - `ML-TX-Q307`（腾讯·改写，1 篇，最近 2026-03）实现短网址与长网址互转

<a id="ds-design-other-ml-bd-q124"></a>
### 分片上传与断点续传

- 合计 2｜原题场次 0｜网页篇数 0｜面灵题次 2｜涉及公司：百度（面灵2）
- 原始问法：
  - `ML-BD-Q124`（百度·改写，2 篇，最近 2026-10）分片上传与断点续传

<a id="ds-design-other-ml-tx-q158"></a>
### 设计消息/任务队列（MPSC）：有锁和无锁怎么做，满了怎么办

- 合计 2｜原题场次 0｜网页篇数 0｜面灵题次 2｜涉及公司：腾讯（面灵2）
- 原始问法：
  - `ML-TX-Q158`（腾讯·改写，2 篇，最近 2026-10）设计消息/任务队列（MPSC）：有锁和无锁怎么做，满了怎么办

<a id="ds-design-other-ml-bd-q114"></a>
### 活动预热；5 分钟内给 1000 万用户推送活动消息

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q114`（百度·改写，1 篇，最近 2026-04）活动预热；5 分钟内给 1000 万用户推送活动消息

<a id="ds-design-other-ml-bd-q119"></a>
### 从零设计高并发、高可靠的视频评论服务

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q119`（百度·改写，1 篇，最近 2026-10）从零设计高并发、高可靠的视频评论服务

<a id="ds-design-other-ml-bd-q120"></a>
### 百万级数据展示怎么做，LRU 用在哪

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q120`（百度·改写，1 篇，最近 2026-10）百万级数据展示怎么做，LRU 用在哪

<a id="ds-design-other-ml-bd-q122"></a>
### IM 消息的缓存与落库：近期消息放 Redis、写入顺序、回源时机

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q122`（百度·改写，1 篇，最近 2026-09）IM 消息的缓存与落库：近期消息放 Redis、写入顺序、回源时机

<a id="ds-design-other-ml-bd-q206"></a>
### 实现拉模式、无锁消费的消息队列，保证不重复消费

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q206`（百度·改写，1 篇，最近 2026-10）实现拉模式、无锁消费的消息队列，保证不重复消费

<a id="ds-design-other-ml-byte-q191"></a>
### 设计背包接口 Bag.addItem(itemid, count, maxcou…

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q191`（字节·改写，1 篇，最近 2026-11）设计背包接口 Bag.addItem(itemid, count, maxcount)

<a id="ds-design-other-ml-byte-q196"></a>
### 注册流程中布隆过滤器、分布式锁、唯一索引各解决什么？

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q196`（字节·改写，1 篇，最近 2026-10）注册流程中布隆过滤器、分布式锁、唯一索引各解决什么？

<a id="ds-design-other-ml-byte-q197"></a>
### 十万人抢一千座位且优先长途乘客的购票系统

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q197`（字节·改写，1 篇，最近 2026-09）十万人抢一千座位且优先长途乘客的购票系统

<a id="ds-design-other-ml-byte-q200"></a>
### 商家创建券模板后 C 端如何知道有哪些券可领？

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q200`（字节·改写，1 篇，最近 2026-09）商家创建券模板后 C 端如何知道有哪些券可领？

<a id="ds-design-other-ml-byte-q210"></a>
### 平台要支持多用户并发，哪些地方要改？

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q210`（字节·改写，1 篇，最近 2026-10）平台要支持多用户并发，哪些地方要改？

<a id="ds-design-other-ml-byte-q211"></a>
### 每段生成内容都写库，量大后如何处理？

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q211`（字节·改写，1 篇，最近 2026-10）每段生成内容都写库，量大后如何处理？

<a id="ds-design-other-ml-byte-q218"></a>
### 同步日志如何改为异步？丢失如何兜底？

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q218`（字节·改写，1 篇，最近 2026-11）同步日志如何改为异步？丢失如何兜底？

<a id="ds-design-other-ml-byte-q221"></a>
### 设计高可用分布式文件存储系统

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q221`（字节·改写，1 篇，最近 2026-09）设计高可用分布式文件存储系统

<a id="ds-design-other-ml-byte-q225"></a>
### 如何抽象统一的业务执行流程？

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q225`（字节·改写，1 篇，最近 2026-11）如何抽象统一的业务执行流程？

<a id="ds-design-other-ml-byte-q227"></a>
### 规则从几十条增到上万条，架构如何调整？

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q227`（字节·改写，1 篇，最近 2026-09）规则从几十条增到上万条，架构如何调整？

<a id="ds-design-other-ml-byte-q228"></a>
### 设计支持百万并发的 Serverless 函数平台

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q228`（字节·改写，1 篇，最近 2026-09）设计支持百万并发的 Serverless 函数平台

<a id="ds-design-other-ml-byte-q229"></a>
### 设计支持多模型混合部署的 AI 推理平台

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q229`（字节·改写，1 篇，最近 2026-06）设计支持多模型混合部署的 AI 推理平台

<a id="ds-design-other-ml-byte-q230"></a>
### 设计 AIGC 内容审核系统

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q230`（字节·改写，1 篇，最近 2026-06）设计 AIGC 内容审核系统

<a id="ds-design-other-ml-byte-q231"></a>
### 设计信息流自动化测试工具

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q231`（字节·改写，1 篇，最近 2026-06）设计信息流自动化测试工具

<a id="ds-design-other-ml-byte-q232"></a>
### 多租户架构如何设计？

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q232`（字节·改写，1 篇，最近 2026-04）多租户架构如何设计？

<a id="ds-design-other-ml-byte-q234"></a>
### 业务场景分析：接口设计与请求处理流程

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q234`（字节·改写，1 篇，最近 2026-03）业务场景分析：接口设计与请求处理流程

<a id="ds-design-other-ml-tx-q155"></a>
### 微信扫码支付：用户、商家、微信三方如何交互？付款码为何动态，断网还能否扣款

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q155`（腾讯·改写，1 篇，最近 2026-09）微信扫码支付：用户、商家、微信三方如何交互？付款码为何动态，断网还能否扣款

<a id="ds-design-other-ml-tx-q156"></a>
### 设计搜索框按人名搜索的数据结构（字典树）；做简易 QQ 会用到哪些数据结构

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q156`（腾讯·改写，1 篇，最近 2026-03）设计搜索框按人名搜索的数据结构（字典树）；做简易 QQ 会用到哪些数据结构

<a id="ds-design-other-ml-tx-q161"></a>
### 单线程收 10 万个计算请求，如何设计任务队列与 worker

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q161`（腾讯·改写，1 篇，最近 2026-09）单线程收 10 万个计算请求，如何设计任务队列与 worker

<a id="ds-design-other-ml-tx-q168"></a>
### 高性能日志与计数：日志落盘如何不乱序、多线程写内存池、不借助外部组件做统一计数

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q168`（腾讯·改写，1 篇，最近 2026-06）高性能日志与计数：日志落盘如何不乱序、多线程写内存池、不借助外部组件做统一计数

<a id="ds-design-other-web-byte-013-q01"></a>
### 怎样把重复业务步骤抽象为可复用的执行流程？

- 合计 1｜原题场次 0｜网页篇数 1｜面灵题次 0｜涉及公司：字节（网页1）
- 原始问法：
  - `WEB-BYTE-013-Q01`（字节·改写）怎样把重复业务步骤抽象为可复用的执行流程？

<a id="ds-design-other-web-byte-026-q02"></a>
### 带堆叠上限的背包写入接口，应怎样处理容量与累加？

- 合计 1｜原题场次 0｜网页篇数 1｜面灵题次 0｜涉及公司：字节（网页1）
- 原始问法：
  - `WEB-BYTE-026-Q02`（字节·改写）带堆叠上限的背包写入接口，应怎样处理容量与累加？

<a id="ds-design-other-web-byte-061-q01"></a>
### 注册流程中的过滤器、锁与唯一约束各防哪类问题？

- 合计 1｜原题场次 0｜网页篇数 1｜面灵题次 0｜涉及公司：字节（网页1）
- 原始问法：
  - `WEB-BYTE-061-Q01`（字节·改写）注册流程中的过滤器、锁与唯一约束各防哪类问题？

<a id="ds-design-other-web-byte-110-q01"></a>
### 预约服务怎样协调 Redis、数据库与并发请求？

- 合计 1｜原题场次 0｜网页篇数 1｜面灵题次 0｜涉及公司：字节（网页1）
- 原始问法：
  - `WEB-BYTE-110-Q01`（字节·改写）预约服务怎样协调 Redis、数据库与并发请求？

<a id="ds-design-other-web-byte-139-q02"></a>
### 百万并发函数平台如何拆解冷启动与资源调度？

- 合计 1｜原题场次 0｜网页篇数 1｜面灵题次 0｜涉及公司：字节（网页1）
- 原始问法：
  - `WEB-BYTE-139-Q02`（字节·改写）百万并发函数平台如何拆解冷启动与资源调度？

<a id="ds-design-other-web-byte-149-q01"></a>
### 多模型推理平台怎样安排动态批处理与部署？

- 合计 1｜原题场次 0｜网页篇数 1｜面灵题次 0｜涉及公司：字节（网页1）
- 原始问法：
  - `WEB-BYTE-149-Q01`（字节·改写）多模型推理平台怎样安排动态批处理与部署？

<a id="ds-design-other-web-byte-149-q02"></a>
### 内容审核平台如何兼顾模型输出与服务可靠性？

- 合计 1｜原题场次 0｜网页篇数 1｜面灵题次 0｜涉及公司：字节（网页1）
- 原始问法：
  - `WEB-BYTE-149-Q02`（字节·改写）内容审核平台如何兼顾模型输出与服务可靠性？

<a id="ds-design-other-web-byte-169-q01"></a>
### 多租户系统怎样划分数据与业务边界？

- 合计 1｜原题场次 0｜网页篇数 1｜面灵题次 0｜涉及公司：字节（网页1）
- 原始问法：
  - `WEB-BYTE-169-Q01`（字节·改写）多租户系统怎样划分数据与业务边界？

## AI Agent

<a id="ag-ai-coding"></a>
### AI Coding 实践：工具、流程、人工介入、利弊

- 合计 85｜原题场次 3｜网页篇数 3｜面灵题次 79｜涉及公司：字节（原题2/网页3/面灵26）、腾讯（面灵36）、百度（面灵17）、未注明（原题1）
- 代表问法：AI Coding 实践：工具、流程、人工介入、利弊
- Interview Q (EN)：How do you use AI coding tools in practice, and where do humans still need to step in?
- 原始问法：
  - `EXP-001-Q31`（未注明）如何使用 AI 辅助学习？
  - `EXP-003-Q06`（字节）项目二的coding agent跟SDD是什么关系
  - `EXP-003-Q07`（字节）你觉得ai开发相比古法编程有什么优势和劣势？
  - `EXP-007-Q23`（字节）你如何理解利用 AI 编程实现需求的完整流程？包含哪些环节？哪些环节需要人工介入？
  - `EXP-007-Q24`（字节）使用 AI 编程时，你会先让它输出技术方案再开发，还是直接让它编写代码？
  - `EXP-007-Q25`（字节）测试用例主要由 AI 生成，还是由你提供？你会如何参与测试设计？
  - `WEB-BYTE-049-Q02`（字节·改写）需求不断追加的 AI 编程任务，怎样控制代码质量？
  - `WEB-BYTE-054-Q02`（字节·改写）AI 生成的代码能运行但设计欠佳时，应怎样审查与纠正？
  - `WEB-BYTE-094-Q01`（字节·改写）AI 辅助修复规则代码时，怎样验证不同地区规则的可扩展性？
  - `ML-BYTE-Q262`（字节·改写，2 篇，最近 2026-10）AI coding 实践与 AI native 组织形态看法
  - `ML-BYTE-Q395`（字节·改写，8 篇，最近 2026-12）AI Coding 实践：用哪些工具、什么场景、注意什么、如何评估
  - `ML-BYTE-Q397`（字节·改写，2 篇，最近 2026-12）AI Coding 如何避免过度设计？了解 Spec Coding 吗
  - `ML-BYTE-Q400`（字节·改写，1 篇，最近 2026-10）有了 AI Coding 程序员还需要会写代码吗？交付方式有何变化
  - `ML-BYTE-P20`（字节·改写，12 篇，最近 2026-12）平时怎么用 AI 工具？怎么看 AI Coding 对程序员的影响？
  - `ML-TX-Q359`（腾讯·改写，17 篇，最近 2026-10）平时用哪些 AI 工具和大模型？在开发中怎么用、是否关注成本
  - `ML-TX-Q360`（腾讯·改写，7 篇，最近 2026-11）AI 写的代码如何保证质量？遇到过什么问题，如何验收和测试
  - `ML-TX-Q361`（腾讯·改写，1 篇，最近 2026-10）Codex 这类 AI 编程工具的基本原理
  - `ML-TX-Q362`（腾讯·改写，1 篇，最近 2026-09）需求到上线的研发全流程中，AI 可以怎样参与？哪些由人做
  - `ML-TX-Q363`（腾讯·改写，1 篇，最近 2026-06）50 分钟用 AI Coding 做一个前后端 AI 聊天应用，核心技术点和大规模时后端怎么处理
  - `ML-TX-P22`（腾讯·改写，3 篇，最近 2026-04）AI 在团队/实习中如何提效
  - `ML-TX-P28`（腾讯·改写，6 篇，最近 2026-11）对 AI 的看法：会不会替代程序员、还要不要考算法
  - `ML-BD-Q258`（百度·改写，3 篇，最近 2026-11）vibe coding 怎么做、流程怎么规范
  - `ML-BD-Q259`（百度·改写，3 篇，最近 2026-11）如何保证 AI 生成的代码符合预期、稳定
  - `ML-BD-Q260`（百度·改写，2 篇，最近 2026-11）AI 生成代码占比多少
  - `ML-BD-Q261`（百度·改写，2 篇，最近 2026-10）Coding Agent（Claude Code/Codex）的底层实现与区别
  - `ML-BD-Q263`（百度·改写，1 篇，最近 2026-09）笔试：Prompt 编写任务与 AI 辅助编程任务
  - `ML-BD-Q264`（百度·改写，1 篇，最近 2026-08）有没有用 AI 做线上排查的经验
  - `ML-BD-P23`（百度·改写，5 篇，最近 2026-10）怎么看 AI、平时用哪些模型和 AI 工具
  - `ML-BYTE-U34`（字节·改写，12-16 新增 1 篇，累计 13 篇，对应 `ML-BYTE-P20`）平时怎么用 AI 工具？怎么看 AI Coding 对程序员的影响？

<a id="ag-mcp-skill"></a>
### MCP / Skill / Function Call / A2A / Workflow 的区别与选型

- 合计 48｜原题场次 0｜网页篇数 10｜面灵题次 38｜涉及公司：字节（网页10/面灵15）、腾讯（面灵16）、百度（面灵7）
- 代表问法：MCP / Skill / Function Call / A2A / Workflow 的区别与选型
- Interview Q (EN)：What are the differences between MCP, Skills, function calling and workflows, and when do you use each?
- 原始问法：
  - `WEB-BYTE-005-Q02`（字节·改写）选用 MCP 或业务自定义工具时，需要比较哪些代价？
  - `WEB-BYTE-010-Q01`（字节·改写）MCP、A2A 和 Skill 分别位于什么抽象层？
  - `WEB-BYTE-010-Q02`（字节·改写）大量 Skill 的路由和加载怎样兼顾上下文成本与跨域任务？
  - `WEB-BYTE-015-Q02`（字节·改写）工作流中 Agent 节点与工具调用各承担什么职责？
  - `WEB-BYTE-016-Q02`（字节·改写）平台化建模与 CLI 配合 Skill，两种路线如何取舍？
  - `WEB-BYTE-035-Q02`（字节·改写）RAG、Skill 与不同执行范式怎样按任务需求选择？
  - `WEB-BYTE-046-Q02`（字节·改写）MCP、Skill、CLI 等能力怎样按运行场景装配？
  - `WEB-BYTE-082-Q02`（字节·改写）MCP 与 Skill 在能力接入和知识组织上有何分工？
  - `WEB-BYTE-105-Q01`（字节·改写）内部 Skill 平台怎样管理发布、分发与本地执行？
  - `WEB-BYTE-112-Q01`（字节·改写）Agent 不遵守 Skill 约束时，怎样定位并加强执行规则？
  - `WEB-BYTE-115-Q01`（字节·改写）MCP 调用怎样通过输入输出约束减少错误？
  - `WEB-BYTE-115-Q02`（字节·改写）Skill、工作流和 Agent 的职责边界如何说明？
  - `ML-BYTE-Q377`（字节·改写，5 篇，最近 2026-12）Skill、MCP、Function Call/Tool 的区别与关系，各自适用场景
  - `ML-BYTE-Q378`（字节·改写，3 篇，最近 2026-11）Skill 是什么、由哪几部分组成？发现机制怎么实现
  - `ML-BYTE-Q379`（字节·改写，3 篇，最近 2026-11）Skill、Workflow、Agent 三者联系与区别？为何用 Agent 而非 Skill
  - `ML-BYTE-Q381`（字节·改写，2 篇，最近 2026-10）开发 MCP 最重要的是什么？与 RPC 接口有何区别，入参出参怎么防错
  - `ML-BYTE-Q382`（字节·改写，1 篇，最近 2026-12）长流程需调用多个 MCP，如何减少模型调用次数
  - `ML-BYTE-Q383`（字节·改写，1 篇，最近 2026-11）工作流设计：入口拆分还是意图识别后路由？Action 粒度怎么定
  - `ML-TX-Q341`（腾讯·改写，8 篇，最近 2026-09）MCP 是什么？与 Skill、Function Call 有什么区别
  - `ML-TX-Q342`（腾讯·改写，7 篇，最近 2026-09）Skill 是什么、解决什么问题？如何发现和按需加载，能否省 token
  - `ML-TX-Q346`（腾讯·改写，1 篇，最近 2026-03）MCP 协议如何实现、Server 暴露哪些接口；调用由谁主导，参数校验失败怎么办
  - `ML-BD-Q245`（百度·改写，4 篇，最近 2026-11）MCP 是什么？底层协议和传输模式
  - `ML-BD-Q246`（百度·改写，3 篇，最近 2026-11）Skill 是什么，渐进式披露；为什么把逻辑封装成 Skill

<a id="ag-rag-pipeline"></a>
### RAG 全链路：解决什么问题、一次请求从输入到输出

- 合计 39｜原题场次 3｜网页篇数 1｜面灵题次 35｜涉及公司：字节（原题2/网页1/面灵18）、腾讯（面灵13）、百度（面灵4）、未注明（原题1）
- 代表问法：RAG 全链路：解决什么问题、一次请求从输入到输出
- Interview Q (EN)：Walk through one RAG request end to end. What problem does RAG solve?
- 原始问法：
  - `EXP-007-Q18`（字节）请介绍一下个人知识库智能问答系统的应用场景和完整流程。
  - `EXP-012-Q29`（未注明）RAG 或 Agent 如果接进你现有系统，你会怎么设计调用链路和兜底
  - `EXP-014-Q15`（字节）说出一次 RAG 请求从输入到输出的完整路径
  - `WEB-BYTE-110-Q02`（字节·改写）Agent 接入 RAG 时，应怎样解释召回到回答的链路？
  - `ML-BYTE-Q345`（字节·改写，6 篇，最近 2026-12）RAG 解决什么问题？与直接喂搜索结果、不用 RAG、写进 Skill 有何区别
  - `ML-TX-Q315`（腾讯·改写，10 篇，最近 2026-12）RAG 是什么、解决什么问题？完整流程与知识库怎么构建
  - `ML-TX-Q320`（腾讯·改写，2 篇，最近 2026-05）RAG 相比微调、传统搜索或纯关键词检索有什么优势
  - `ML-TX-Q326`（腾讯·改写，1 篇，最近 2026-03）召回时返回文档 ID 还是文档内容
  - `ML-BD-Q249`（百度·改写，4 篇，最近 2026-11）RAG 流程、解决什么问题，与图 RAG/ReAct 的适用场景
  - `QB-BYTE-083`（字节·改写，面灵 12 篇；平台跨公司考察 54 次，仅供参考）说明从收到用户查询、召回资料到交给模型生成回答的 RAG 链路。

<a id="ag-react"></a>
### ReAct / Plan-Execute：循环、终止条件、防死循环

- 合计 33｜原题场次 1｜网页篇数 10｜面灵题次 22｜涉及公司：字节（原题1/网页10/面灵9）、腾讯（面灵11）、百度（面灵2）
- 代表问法：ReAct / Plan-Execute：循环、终止条件、防死循环
- Interview Q (EN)：What is the ReAct loop, how does it terminate, and how do you prevent infinite loops?
- 原始问法：
  - `EXP-015-Q01`（字节）ReAct 循环重复相同tool call 死循环，如何设计控制面检测、终止与上报，而非仅 Max Iteration？
  - `WEB-BYTE-005-Q01`（字节·改写）Agent 中模型规划与框架调度的边界应如何划分？
  - `WEB-BYTE-009-Q02`（字节·改写）如何发现执行循环无法收敛，并让 Harness 可靠停止？
  - `WEB-BYTE-035-Q02`（字节·改写）RAG、Skill 与不同执行范式怎样按任务需求选择？
  - `WEB-BYTE-056-Q01`（字节·改写）Agent Loop 如何写成可解释的执行伪代码？
  - `WEB-BYTE-059-Q01`（字节·改写）Agent 下一步行动由谁决定，循环何时终止？
  - `WEB-BYTE-079-Q01`（字节·改写）ReAct 与反复规划模式，怎样按任务确定性选择？
  - `WEB-BYTE-104-Q02`（字节·改写）Agent 的执行轨迹怎样帮助解释 ReAct 的真实落地？
  - `WEB-BYTE-119-Q01`（字节·改写）如何把 ReAct 写成状态清晰、可停止的伪代码？
  - `WEB-BYTE-151-Q02`（字节·改写）ReAct 的采用理由应怎样结合项目问题说明？
  - `WEB-BYTE-156-Q01`（字节·改写）Agent 死循环怎样通过状态机与分层防护限制？
  - `ML-BYTE-Q362`（字节·改写，5 篇，最近 2026-10）ReAct 核心循环是什么？如何防止 Agent 死循环/无限执行
  - `ML-BYTE-Q363`（字节·改写，4 篇，最近 2026-10）为什么选 ReAct / Plan-Execute-Replan？二者区别与适用场景
  - `ML-TX-Q327`（腾讯·改写，8 篇，最近 2026-12）Agent 如何工作？讲讲 Agent Loop，一个最小 Agent 有哪些部分
  - `ML-TX-Q329`（腾讯·改写，3 篇，最近 2026-04）ReAct 范式是什么、如何实现？与 CoT 等架构区别，Agent 有哪些类型
  - `ML-BD-Q233`（百度·改写，2 篇，最近 2026-09）ReAct 原理，如何避免死循环；与 Plan-Execute 的区别

<a id="ag-context"></a>
### 上下文工程：超长上下文、压缩、滑窗/摘要、超大工具结果

- 合计 28｜原题场次 4｜网页篇数 9｜面灵题次 15｜涉及公司：字节（原题2/网页9/面灵5）、腾讯（面灵5）、百度（面灵5）、未注明（原题2）
- 代表问法：上下文工程：超长上下文、压缩、滑窗/摘要、超大工具结果
- Interview Q (EN)：How do you handle context that exceeds the window: compression, sliding window, large tool outputs?
- 原始问法：
  - `EXP-002-Q06`（未注明）工作记忆是同步压缩还是异步压缩？由什么触发？通过异步任务监听 Redis 会话消息数吗？
  - `EXP-002-Q17`（未注明）召回记忆后 Prompt 怎么组织？为什么把记忆追加在末尾？与前缀缓存命中率有什么关系？
  - `EXP-002-Q18`（未注明）召回内容太多、超过上下文窗口怎么处理？
  - `EXP-004-Q09`（未注明）假设系统里有 10 万个 markdown 文件，知识内容通过向量检索，如何保证检索内容不浪费 token，同时又尽量准确？
  - `EXP-008-Q04`（字节）上下文合并策略是什么？
  - `EXP-015-Q11`（字节）长期记忆追加写入产生矛盾事实，如何做写入校验、冲突消解、版本管理，并防压缩丢早期约束？
  - `WEB-BYTE-035-Q01`（字节·改写）记忆分层后，哪些信息必须在压缩中保留？
  - `WEB-BYTE-039-Q02`（字节·改写）上下文遇到超大工具结果时，如何在工程上限制输入量？
  - `WEB-BYTE-043-Q01`（字节·改写）上下文压缩策略怎样用评测而非主观感受比较？
  - `WEB-BYTE-045-Q01`（字节·改写）Coding Agent 怎样约束工具权限、持久化和大结果返回？
  - `WEB-BYTE-092-Q02`（字节·改写）超出上下文预算的多类交易资料，应怎样分层裁剪与保真？
  - `WEB-BYTE-102-Q01`（字节·改写）会话滑窗和摘要压缩分别适用于哪些信息？
  - `WEB-BYTE-106-Q01`（字节·改写）长期记忆与上下文压缩应怎样共同限制信息损失？
  - `WEB-BYTE-124-Q02`（字节·改写）检索到文档后，为什么还需要控制块大小与输入预算？
  - `WEB-BYTE-140-Q01`（字节·改写）读文件工具怎样表达截断、续读与超大结果？
  - `ML-BYTE-Q376`（字节·改写，5 篇，最近 2026-12）上下文工程：超长上下文怎么处理？分层压缩怎么做、如何评估
  - `ML-TX-Q324`（腾讯·改写，1 篇，最近 2026-06）上下文工程与知识库是什么关系
  - `ML-TX-Q332`（腾讯·改写，1 篇，最近 2026-10）长任务如何不发生行为漂移？模型强/弱时 Agent 工程重点分别是什么，容器重启后上下文怎么办
  - `ML-TX-Q336`（腾讯·改写，1 篇，最近 2026-05）多轮对话中如何根据用户反馈自我调整
  - `ML-TX-Q339`（腾讯·改写，2 篇，最近 2026-10）上下文压缩怎么做？长 Tool Result 如何压缩，压缩后如何找回原文
  - `ML-BD-Q247`（百度·改写，5 篇，最近 2026-11）上下文管理：超限怎么办、多轮对话怎么压缩

<a id="ag-memory"></a>
### Agent 记忆：短期/长期分层、存储、抽取、冲突、召回

- 合计 27｜原题场次 4｜网页篇数 10｜面灵题次 13｜涉及公司：字节（原题2/网页10/面灵5）、腾讯（面灵7）、百度（面灵1）、未注明（原题2）
- 代表问法：Agent 记忆：短期/长期分层、存储、抽取、冲突、召回
- Interview Q (EN)：How do you design short-term and long-term memory for an Agent, including conflicts and recall?
- 原始问法：
  - `EXP-002-Q03`（未注明）两个项目的记忆机制有什么区别？为什么没有共用一套方案？（记忆分层、写入与压缩）
  - `EXP-002-Q04`（未注明）为什么用 Redis 存工作记忆、用 ChromaDB 存长期记忆？用户画像存在哪里？
  - `EXP-002-Q05`（未注明）长期记忆里的内容如何按用户隔离？用会话 ID、用户 ID，还是两者一起？
  - `EXP-002-Q06`（未注明）工作记忆是同步压缩还是异步压缩？由什么触发？通过异步任务监听 Redis 会话消息数吗？
  - `EXP-002-Q07`（未注明）如果会话在达到压缩阈值前就结束，消息怎么处理？多久没有新消息会触发压缩？
  - `EXP-002-Q09`（未注明）工作记忆、情景记忆和用户画像的边界是什么？给一条信息如何判断归属？
  - `EXP-002-Q10`（未注明）情景记忆和用户画像分别从什么内容抽取？用户画像完整抽取流程如何实现，是否异步？两者抽取规则和系统 Prompt 有什么区别？
  - `EXP-002-Q11`（未注明）情景记忆已经包含用户画像信息，为什么还要单独保留画像？
  - `EXP-002-Q12`（未注明）工作记忆在请求到达和模型回答完成时分别写入什么？为什么不在回答结束后一次性写入？
  - `EXP-002-Q13`（未注明）用户原先住北京，后来搬到上海，如何判断画像冲突并处理？
  - `EXP-002-Q14`（未注明）情景记忆没有结构化字段，如何检测和处理冲突？召回十条能否在送入模型前判断冲突？缺少明确时间时如何判断哪条更新？
  - `EXP-002-Q15`（未注明）记忆召回后给模型多少条？全部交给模型判断的 Token 开销与效率影响？重新设计如何解决记忆冲突？
  - `EXP-002-Q16`（未注明）每轮都检索记忆，还是模型决定是否检索？各有什么优缺点？
  - `EXP-004-Q11`（未注明）agent 的上下文有限，你如何设计多轮对话的上下文记忆？哪些记忆需要记录？记忆如何处理和筛选？
  - `EXP-008-Q03`（字节）上下文记忆和长期记忆里面分别存储什么内容？
  - `EXP-015-Q11`（字节）长期记忆追加写入产生矛盾事实，如何做写入校验、冲突消解、版本管理，并防压缩丢早期约束？
  - `WEB-BYTE-035-Q01`（字节·改写）记忆分层后，哪些信息必须在压缩中保留？
  - `WEB-BYTE-037-Q02`（字节·改写）执行编排与长期记忆各自需要持久化哪些状态？
  - `WEB-BYTE-044-Q01`（字节·改写）长期记忆的写入与读取，怎样服务具体业务目标？
  - `WEB-BYTE-051-Q02`（字节·改写）长期记忆达到百万规模时，应怎样规划召回链路？
  - `WEB-BYTE-084-Q02`（字节·改写）Agent 的工具调用和记忆应怎样连接完整执行链路？
  - `WEB-BYTE-106-Q01`（字节·改写）长期记忆与上下文压缩应怎样共同限制信息损失？
  - `WEB-BYTE-109-Q01`（字节·改写）数据分析 Agent 的 Runtime 应怎样定制会话与记忆？
  - `WEB-BYTE-133-Q02`（字节·改写）Agent 短期与长期记忆怎样处理遗忘和失效？
  - `WEB-BYTE-150-Q01`（字节·改写）长期记忆抽取如何控制会话膨胀和无效信息？
  - `WEB-BYTE-156-Q02`（字节·改写）多层记忆怎样避免重复与上下文污染？
  - `ML-BYTE-Q375`（字节·改写，5 篇，最近 2026-12）Agent 记忆分哪几类？短期/长期记忆怎么实现、存在哪里
  - `ML-TX-Q338`（腾讯·改写，5 篇，最近 2026-12）Agent 记忆怎么做？短期/长期记忆设计，对话太长上下文窗口不够怎么办
  - `ML-TX-Q340`（腾讯·改写，2 篇，最近 2026-10）Claude Code、Codex、OpenClaw 的记忆体系是怎样的
  - `ML-BD-Q248`（百度·改写，1 篇，最近 2026-10）记忆系统：Claude Code 的记忆体系、schema free 与预定义 schema、怎么评测

<a id="ag-harness"></a>
### Harness / Agent Runtime：职责、自研 vs 框架

- 合计 25｜原题场次 2｜网页篇数 7｜面灵题次 16｜涉及公司：字节（原题2/网页7/面灵9）、腾讯（面灵1）、百度（面灵6）
- 代表问法：Harness / Agent Runtime：职责、自研 vs 框架
- Interview Q (EN)：What is an Agent harness, and what does a self-built runtime own that a framework doesn't?
- 原始问法：
  - `EXP-008-Q01`（字节）Agent 循环架构是自己实现的，还是使用成熟 Agent 框架？
  - `EXP-008-Q05`（字节）如果扩展平台，让 Agent 做长时间任务执行，Agent Harness 该如何设计？Harness 包含哪些组件（除底层 IAM 外）？
  - `EXP-015-Q04`（字节）四种编排策略动态切换如何防震荡、防副作用重放、拒迟到事件？
  - `WEB-BYTE-005-Q01`（字节·改写）Agent 中模型规划与框架调度的边界应如何划分？
  - `WEB-BYTE-009-Q01`（字节·改写）Agent 运行时收到补充指令，怎样合并而不破坏执行状态？
  - `WEB-BYTE-036-Q01`（字节·改写）自研 Harness 的状态管理如何区别于框架封装？
  - `WEB-BYTE-040-Q01`（字节·改写）自研 Agent Runtime 应承担哪些框架外的责任？
  - `WEB-BYTE-109-Q01`（字节·改写）数据分析 Agent 的 Runtime 应怎样定制会话与记忆？
  - `WEB-BYTE-126-Q01`（字节·改写）通用 Agent 怎样规划能力边界与 HTTPS 调用链路？
  - `WEB-BYTE-145-Q01`（字节·改写）Harness 的状态职责与 ZooKeeper 锁分别怎样说明？
  - `ML-BYTE-Q364`（字节·改写，3 篇，最近 2026-11）设计 Agent 要注意什么？做过哪些底层优化，约束如何落地
  - `ML-BYTE-Q366`（字节·改写，3 篇，最近 2026-10）Coding Agent 和通用 Agent 有什么区别？核心模块有哪些
  - `ML-BYTE-Q380`（字节·改写，3 篇，最近 2026-10）Harness 是什么，核心职责是什么？与 MCP、Skill 的关系
  - `ML-TX-Q334`（腾讯·改写，1 篇，最近 2026-06）如何定义 harness
  - `ML-BD-Q231`（百度·改写，3 篇，最近 2026-10）为什么用 Harness 构建 Agent？好的 harness 为何能长时间运行
  - `ML-BD-Q235`（百度·改写，2 篇，最近 2026-08）Agent 由哪些组件构成？大模型与 Agent 的区别
  - `ML-BD-Q236`（百度·改写，1 篇，最近 2026-11）用户请求到调用模型 API 的全过程

<a id="ag-recall-opt"></a>
### 召回优化：查询改写、元数据过滤、阈值拒答

- 合计 24｜原题场次 5｜网页篇数 0｜面灵题次 19｜涉及公司：字节（原题3/面灵12）、腾讯（面灵4）、百度（面灵3）、未注明（原题2）
- 代表问法：召回优化：查询改写、元数据过滤、阈值拒答
- Interview Q (EN)：How do you improve recall: query rewriting, metadata filtering, similarity thresholds?
- 原始问法：
  - `EXP-004-Q09`（未注明）假设系统里有 10 万个 markdown 文件，知识内容通过向量检索，如何保证检索内容不浪费 token，同时又尽量准确？
  - `EXP-009-Q06`（字节）你说经过了一系列的手段优化整体效果，具体用了哪些方法优化
  - `EXP-010-Q05`（未注明）检索模块做过几种尝试？效果分别怎样？
  - `EXP-014-Q16`（字节）查询改写和召回都解决了什么问题？融合和重排呢？
  - `EXP-015-Q05`（字节）多跳 RAG 召回随跳数衰减，如何设计图构建、路径检索、跳数预算、实体消歧并定位断点？
  - `ML-BYTE-Q344`（字节·改写，6 篇，最近 2026-12）RAG 召回质量差（错召回/漏召回）怎么优化，如何提升召回率
  - `ML-BYTE-Q350`（字节·改写，2 篇，最近 2026-12）检索不到或相关性低时怎么拒答、防止模型编造？相似度阈值怎么定
  - `ML-BYTE-Q351`（字节·改写，2 篇，最近 2026-12）元数据过滤与向量检索谁先谁后？时间等元数据怎么提取和使用
  - `ML-BYTE-Q356`（字节·改写，2 篇，最近 2026-09）查询重写解决什么问题？召回流程怎么组织
  - `ML-TX-Q319`（腾讯·改写，3 篇，最近 2026-05）检索效果怎么优化（查询重写等）？准确率提升如何量化，如何评估大模型准确率
  - `ML-TX-Q325`（腾讯·改写，1 篇，最近 2026-05）私有知识库没有相关内容但模型答对了，怎么看
  - `ML-BD-Q251`（百度·改写，2 篇，最近 2026-09）幻觉为什么出现；知识库没覆盖的问题怎么兜底
  - `ML-BD-Q254`（百度·改写，1 篇，最近 2026-09）多级/分层召回设计：提前返回、权重配比、批量入库、公私知识库隔离

<a id="ag-eval"></a>
### Agent 评测：指标、评测集、LLM Judge、回归验证

- 合计 24｜原题场次 2｜网页篇数 10｜面灵题次 12｜涉及公司：字节（原题1/网页10/面灵4）、腾讯（面灵3）、百度（面灵5）、未注明（原题1）
- 代表问法：Agent 评测：指标、评测集、LLM Judge、回归验证
- Interview Q (EN)：How do you build an evaluation system for an Agent (metrics, datasets, LLM-as-judge, regression)?
- 原始问法：
  - `EXP-002-Q22`（未注明）Coding Agent 评测用的十段对话怎么从公开测试集中选出？抽样是否区分类别？包含单跳、多跳、对话时序、跨会话等类型时，重测会选哪类？
  - `EXP-015-Q10`（字节）如何设计生成质量、轨迹质量、系统鲁棒性三维评测，并在失败时沿责任链定位首错节点？
  - `WEB-BYTE-034-Q01`（字节·改写）Agent 上线后，应怎样分别衡量业务效果和运行质量？
  - `WEB-BYTE-043-Q01`（字节·改写）上下文压缩策略怎样用评测而非主观感受比较？
  - `WEB-BYTE-048-Q01`（字节·改写）使用模型做裁判时，评测数据和判分标准应怎样构建？
  - `WEB-BYTE-054-Q01`（字节·改写）意图识别的准确率应怎样通过数据集持续验证？
  - `WEB-BYTE-069-Q01`（字节·改写）Agent 评测与服务监控应分别选择哪些指标？
  - `WEB-BYTE-086-Q01`（字节·改写）诊断 Agent 的置信度阈值应如何选择与验证？
  - `WEB-BYTE-093-Q01`（字节·改写）修复一种 Agent 失败案例后，怎样发现其他场景退化？
  - `WEB-BYTE-093-Q02`（字节·改写）评测为什么需要同时观察最终结果与执行轨迹？
  - `WEB-BYTE-107-Q02`（字节·改写）评测基准应怎样覆盖召回、执行和训练改进？
  - `WEB-BYTE-111-Q01`（字节·改写）AI Pipeline 的每个节点怎样建立可验证的质量门槛？
  - `WEB-BYTE-124-Q01`（字节·改写）Agent 回归评测怎样验证修复没有损伤其他能力？
  - `ML-BYTE-Q372`（字节·改写，1 篇，最近 2026-10）如何让 Agent 自进化？成功案例和 badcase 如何沉淀
  - `ML-BYTE-Q385`（字节·改写，3 篇，最近 2026-11）Agent 评测体系怎么搭？评测维度、评测集来源与可信度
  - `ML-TX-Q347`（腾讯·改写，3 篇，最近 2026-12）如何对 Agent/大模型应用做评测（指标、评测集）
  - `ML-BD-Q241`（百度·改写，4 篇，最近 2026-09）Agent 效果怎么评测、如何判断结果正确
  - `ML-BD-Q244`（百度·改写，1 篇，最近 2026-09）模型变化或重复执行结果不一致时如何保证稳定

<a id="ag-llm-basic"></a>
### LLM 基础：下一个词预测、注意力、Prefill/Decode、幻觉、蒸馏

- 合计 24｜原题场次 0｜网页篇数 1｜面灵题次 23｜涉及公司：字节（网页1/面灵11）、腾讯（面灵10）、百度（面灵2）
- 代表问法：LLM 基础：下一个词预测、注意力、Prefill/Decode、幻觉、蒸馏
- Interview Q (EN)：How does an LLM generate text, and where does hallucination come from?
- 原始问法：
  - `WEB-BYTE-008-Q01`（字节·改写）怎样分别定位模型 Prefill 与 Decode 阶段的耗时？
  - `ML-BYTE-Q368`（字节·改写，2 篇，最近 2026-12）Agent 与传统 Chatbot 有什么区别？Agent 开发的大致流程
  - `ML-BYTE-Q384`（字节·改写，3 篇，最近 2026-12）大模型幻觉的成因？如何降低（含长上下文幻觉）
  - `ML-BYTE-Q387`（字节·改写，3 篇，最近 2026-10）JEV（原文如此）与 BERT 有什么区别，对 Agent 有什么优化
  - `ML-BYTE-Q389`（字节·改写，1 篇，最近 2026-12）LLM 如何预测下一个词？注意力机制是什么
  - `ML-BYTE-Q391`（字节·改写，1 篇，最近 2026-11）什么是模型蒸馏
  - `ML-BYTE-Q393`（字节·改写，1 篇，最近 2026-10）调用 LLM 有哪些参数？输入输出是什么
  - `ML-TX-Q348`（腾讯·改写，3 篇，最近 2026-11）大模型如何生成输出？如何决定下一个 token、何时结束，训练与推理有何区别
  - `ML-TX-Q350`（腾讯·改写，1 篇，最近 2026-12）KV Cache 是做什么的？为什么新 token 要看前面所有 token
  - `ML-TX-Q351`（腾讯·改写，1 篇，最近 2026-09）大模型幻觉是如何产生的
  - `ML-TX-Q352`（腾讯·改写，1 篇，最近 2026-05）蒸馏时如何防止小模型学到大模型的错误推理链
  - `ML-TX-Q353`（腾讯·改写，1 篇，最近 2026-05）机器学习基础：反向传播、高斯混合模型、强化学习
  - `ML-TX-Q355`（腾讯·改写，1 篇，最近 2026-04）LoRA 微调原理；原模型参数量多大
  - `ML-TX-Q357`（腾讯·改写，1 篇，最近 2026-03）Dense 与 MoE 架构的区别
  - `ML-TX-Q358`（腾讯·改写，1 篇，最近 2025-12）PD 分离为何能提升推理吞吐，带来什么通信开销
  - `ML-BD-Q251`（百度·改写，2 篇，最近 2026-09）幻觉为什么出现；知识库没覆盖的问题怎么兜底

<a id="ag-tool"></a>
### 工具调用机制：谁决定、并行/串行、选错工具、工具多时准确率

- 合计 19｜原题场次 2｜网页篇数 3｜面灵题次 14｜涉及公司：字节（原题2/网页3/面灵6）、腾讯（面灵2）、百度（面灵6）
- 代表问法：工具调用机制：谁决定、并行/串行、选错工具、工具多时准确率
- Interview Q (EN)：Who decides which tool to call, and how do you keep tool selection accurate as tools grow?
- 原始问法：
  - `EXP-011-Q43`（字节）如果 Agent 选择了错误的工具，应该如何处理？
  - `EXP-015-Q02`（字节）工具调用同时遇超时、选错工具、参数错、格式异常，如何分层兜底并判定可重试边界？
  - `WEB-BYTE-050-Q01`（字节·改写）只使用消息上下文时，怎样组织工具调用与结果回传？
  - `WEB-BYTE-084-Q02`（字节·改写）Agent 的工具调用和记忆应怎样连接完整执行链路？
  - `WEB-BYTE-170-Q01`（字节·改写）大模型工具数量增长后，怎样维持调用准确性？
  - `ML-BYTE-Q361`（字节·改写，5 篇，最近 2026-11）工具调用机制：谁决定调用、多工具并行还是串行、自动还是手动执行
  - `ML-BYTE-Q374`（字节·改写，1 篇，最近 2026-04）工具集很大时如何保证调用准确、减少幻觉
  - `ML-TX-Q330`（腾讯·改写，2 篇，最近 2026-12）外部工具在哪执行？模型怎么知道有哪些工具，工具调用何时触发
  - `ML-BD-Q229`（百度·改写，4 篇，最近 2026-11）Function Calling / 模型怎么知道该调哪个工具
  - `ML-BD-Q234`（百度·改写，2 篇，最近 2026-09）工具太多挤占上下文、选不准怎么办

<a id="ag-multi"></a>
### 多 Agent：必要性、分工、通信、上下文传递

- 合计 18｜原题场次 3｜网页篇数 5｜面灵题次 10｜涉及公司：字节（原题2/网页5/面灵4）、百度（面灵6）、未注明（原题1）
- 代表问法：多 Agent：必要性、分工、通信、上下文传递
- Interview Q (EN)：Why use multiple agents instead of one, and how do they share context and results?
- 原始问法：
  - `EXP-004-Q12`（未注明）多 agent 主要解决什么问题？在这个项目里，为什么单 agent 不行？
  - `EXP-004-Q13`（未注明）多 agent 之间如何通信？通信成本如何？遇到异常和错误传播时怎么处理？
  - `EXP-011-Q37`（字节）主 Agent 和子 Agent 分别负责什么？
  - `EXP-011-Q38`（字节）多个 Agent 之间如何传递上下文和执行结果？
  - `EXP-011-Q39`（字节）多个 Agent 之间使用什么通信协议或调用机制？
  - `EXP-011-Q40`（字节）不使用多 Agent 架构，单 Agent 能不能实现相同功能？
  - `EXP-011-Q41`（字节）为什么选择多 Agent 架构？
  - `EXP-015-Q03`（字节）Planner/Executor/Critic 循环等待，如何拓扑与运行时破死锁，并仲裁共享状态写入？
  - `EXP-015-Q12`（字节）多 Agent出现慢调用占槽、重试放大、依赖拖垮，如何从租户配额、任务预算、就绪调度、取消传播、幂等重试治理？
  - `WEB-BYTE-038-Q01`（字节·改写）规划、执行和检查模块如何共享状态而不互相覆盖？
  - `WEB-BYTE-058-Q01`（字节·改写）多个 Agent 的编排状态如何结合 Redis 管理？
  - `WEB-BYTE-090-Q01`（字节·改写）已有 Skill 可并行调用时，多 Agent 还有什么独立价值？
  - `WEB-BYTE-107-Q01`（字节·改写）多层 Agent 编排如何避免上下文遗漏和职责重叠？
  - `WEB-BYTE-159-Q01`（字节·改写）运维 Agent 的规划、执行和监督应如何分工？
  - `ML-BYTE-Q369`（字节·改写，2 篇，最近 2026-11）多 Agent 框架：子 Agent 如何创建管理，多 Agent 间上下文如何协调
  - `ML-BYTE-Q373`（字节·改写，1 篇，最近 2026-09）子 Agent 能否递归创建？如何防无限递归和互相调用死循环
  - `ML-BD-Q228`（百度·改写，4 篇，最近 2026-11）为什么用多 Agent？单 Agent 加多工具不行吗？如何分工协同
  - `ML-BD-Q238`（百度·改写，1 篇，最近 2026-09）多 Agent 意图路由用大模型决策还是硬编码
  - `ML-BD-Q239`（百度·改写，1 篇，最近 2026-09）子 Agent 派活要给哪些信息，难易不同的子任务怎么派发协调
  - `ML-BYTE-U25`（字节·改写，12-16 新增 1 篇，累计 3 篇，对应 `ML-BYTE-Q369`）多 Agent 框架：子 Agent 如何创建管理，多 Agent 间上下文如何协调

<a id="ag-chunk"></a>
### RAG 文档切块：chunk 大小、父子块、重叠、语义完整

- 合计 18｜原题场次 2｜网页篇数 3｜面灵题次 13｜涉及公司：字节（原题1/网页3/面灵9）、腾讯（面灵4）、未注明（原题1）
- 代表问法：RAG 文档切块：chunk 大小、父子块、重叠、语义完整
- Interview Q (EN)：How do you choose chunk size and keep chunks semantically complete in RAG?
- 原始问法：
  - `EXP-004-Q07`（未注明）知识如何分片？作为输入，如何保证知识设计合理？整个知识框架以什么标准设计？
  - `EXP-007-Q21`（字节）这些文档是如何切分的？
  - `WEB-BYTE-079-Q02`（字节·改写）文档块过大导致无关内容进入召回时，怎样调整？
  - `WEB-BYTE-101-Q01`（字节·改写）Markdown 父子块与重叠区间应怎样设计？
  - `WEB-BYTE-106-Q02`（字节·改写）父子分块和重排各解决检索链路中的哪类问题？
  - `ML-BYTE-Q343`（字节·改写，9 篇，最近 2026-12）chunk 大小怎么定？过大/过小各有什么问题，怎么保证语义完整
  - `ML-TX-Q316`（腾讯·改写，4 篇，最近 2026-12）文档切片策略是什么？chunk size 怎么定、用什么指标判断

<a id="ag-hybrid"></a>
### 混合检索：BM25 + 向量、RRF 融合、权重

- 合计 18｜原题场次 3｜网页篇数 3｜面灵题次 12｜涉及公司：字节（原题2/网页3/面灵12）、未注明（原题1）
- 代表问法：混合检索：BM25 + 向量、RRF 融合、权重
- Interview Q (EN)：How do you fuse BM25 and vector retrieval results (RRF, weights), and why use both?
- 原始问法：
  - `EXP-002-Q20`（未注明）BM25 关键词检索和向量检索的结果怎么融合并排序？
  - `EXP-009-Q02`（字节）你说你用了几种不同的方式做数据的召回，分别用了哪几种方式，每种方式的特点是什么，为什么要选用这些方式
  - `EXP-009-Q03`（字节）BM25 的基本原理是什么
  - `EXP-009-Q04`（字节）rrf 是什么，简单介绍一下
  - `EXP-009-Q05`（字节）向量检索和关键词检索的权重是怎么设置的，为什么要这样设置
  - `EXP-011-Q05`（字节）BGE 向量检索和 BM25 关键词检索分别负责什么？
  - `EXP-011-Q06`（字节）为什么同时使用向量检索和关键词检索？
  - `EXP-011-Q07`（字节）两路检索结果如何融合？
  - `WEB-BYTE-034-Q02`（字节·改写）混合召回的分工、并行顺序和质量如何验证？
  - `WEB-BYTE-045-Q02`（字节·改写）评测检索质量时，如何联动混合召回与结果验证？
  - `WEB-BYTE-150-Q02`（字节·改写）混合检索的增量收益怎样用对照实验展示？
  - `ML-BYTE-Q321`（字节·改写，1 篇，最近 2026-09）场景题：知识库多路检索结果合并
  - `ML-BYTE-Q346`（字节·改写，5 篇，最近 2026-11）向量检索和关键词检索（BM25）的原理区别，为什么选向量检索
  - `ML-BYTE-Q347`（字节·改写，5 篇，最近 2026-10）混合检索多路结果怎么合并排序？不同来源分数能否直接比较
  - `ML-BYTE-Q357`（字节·改写，1 篇，最近 2026-11）关键词匹配怎么做？了解 IK 分词器和 AC 自动机吗

<a id="ag-ai-open"></a>
### AI 开放题：最近学的 AI 技术、行业方向、Codex/DeepSeek 等产品原理

- 合计 17｜原题场次 3｜网页篇数 1｜面灵题次 13｜涉及公司：字节（原题1/网页1/面灵6）、腾讯（面灵7）、未注明（原题2）
- 代表问法：AI 开放题：最近学的 AI 技术、行业方向、Codex/DeepSeek 等产品原理
- Interview Q (EN)：What new AI technology have you been following recently, and how does it work?
- 原始问法：
  - `EXP-001-Q33`（未注明）最近学习了什么 AI 新技术？介绍一下。
  - `EXP-001-Q34`（未注明）追问 DeepSeek Super Agent 相关。
  - `EXP-009-Q07`（字节）codex 和 deepseek harness 是怎么做数据和知识的检索和查找的？
  - `EXP-012-Q28`（未注明）最近在学什么，AI 或大模型方向有没有用在后端项目里
  - `WEB-BYTE-092-Q01`（字节·改写）如何核验代码检索工具采用的检索结构，而非照搬题目前提？
  - `ML-BYTE-Q396`（字节·改写，4 篇，最近 2026-11）对 AI/大模型方向了解多少？Agent 未来方向与挑战（开放题）
  - `ML-BYTE-Q398`（字节·改写，1 篇，最近 2026-12）介绍 RPA，为什么不用 computer use
  - `ML-BYTE-Q399`（字节·改写，1 篇，最近 2026-12）AI Native 聊天应用怎么实现
  - `ML-TX-Q343`（腾讯·改写，4 篇，最近 2026-05）主流 AI 概念（LLM、RAG、Agent、Skill、MCP）了解多少
  - `ML-TX-Q345`（腾讯·改写，3 篇，最近 2026-04）OpenClaw 是什么，底层怎么实现

<a id="ag-scenario"></a>
### Agent 场景设计：客服、会议纪要、资金操作、风控

- 合计 16｜原题场次 0｜网页篇数 5｜面灵题次 11｜涉及公司：字节（网页5/面灵4）、腾讯（面灵4）、百度（面灵3）
- 代表问法：Agent 场景设计：客服、会议纪要、资金操作、风控
- Interview Q (EN)：Design an Agent for a given business scenario. How do you separate decisions from reliable execution?
- 原始问法：
  - `WEB-BYTE-055-Q01`（字节·改写）Agent 涉及资金操作时，怎样隔离决策与可靠执行？
  - `WEB-BYTE-063-Q02`（字节·改写）面向云产品的客服系统，应怎样连接知识、诊断与人工支持？
  - `WEB-BYTE-076-Q01`（字节·改写）恶意充值识别为何使用 Agent，误封风险怎样控制？
  - `WEB-BYTE-081-Q01`（字节·改写）会议纪要 Agent 遇到转录错误，应怎样在模型之外兜底？
  - `WEB-BYTE-116-Q02`（字节·改写）智能客服怎样连通知识查询、资源操作与人工升级？
  - `ML-BYTE-Q223`（字节·改写，2 篇，最近 2026-10）从零设计云产品智能客服（知识、排障、转人工）
  - `ML-BYTE-Q371`（字节·改写，2 篇，最近 2026-10）场景题：设计一个会议纪要 Agent，语音转录出错怎么兜底
  - `ML-TX-Q323`（腾讯·改写，1 篇，最近 2026-06）如何构建 NL2SQL
  - `ML-TX-Q331`（腾讯·改写，1 篇，最近 2026-11）用 Agent 爬取游戏全量信息（英雄、技能、伤害）的实现思路
  - `ML-TX-Q333`（腾讯·改写，1 篇，最近 2026-09）搭建 Agent（如转人工客服）要考虑什么
  - `ML-TX-Q354`（腾讯·改写，1 篇，最近 2026-05）如何用模型推测用户喜好做推荐，如何根据实时数据优化模型
  - `ML-BD-Q256`（百度·改写，1 篇，最近 2026-09）基于 RAG 的高风险规则下发方案
  - `ML-BD-Q257`（百度·改写，1 篇，最近 2026-08）NL2SQL：生成的 SQL 的权限问题与慢 SQL 校验
  - `ML-BD-Q262`（百度·改写，1 篇，最近 2026-10）如何实现智能告警系统，其中 Agent 怎么做

<a id="ag-vector"></a>
### 向量检索原理：相似度、HNSW/IVF、Embedding 选型

- 合计 15｜原题场次 1｜网页篇数 0｜面灵题次 14｜涉及公司：字节（面灵4）、腾讯（面灵9）、百度（面灵1）、未注明（原题1）
- 代表问法：向量检索原理：相似度、HNSW/IVF、Embedding 选型
- Interview Q (EN)：How is vector similarity computed, and how do HNSW and IVF indexes differ?
- 原始问法：
  - `EXP-002-Q21`（未注明）向量召回如何计算距离或相似度？接口分数范围是多少？为什么选余弦相似度？欧氏距离和内积各适合什么场景？
  - `ML-BYTE-Q352`（字节·改写，2 篇，最近 2026-12）Embedding 模型怎么选？是否做过对比
  - `ML-BYTE-Q353`（字节·改写，2 篇，最近 2026-10）向量索引有哪些？HNSW 原理，与 IVF 对比
  - `ML-TX-Q317`（腾讯·改写，3 篇，最近 2026-12）向量检索的索引原理：FAISS 用什么索引、数据规模多大；向量库索引怎么设计
  - `ML-TX-Q318`（腾讯·改写，3 篇，最近 2026-10）向量相似度怎么算？稠密/稀疏/混合检索与重排序，关键词和向量如何融合
  - `ML-TX-Q321`（腾讯·改写，2 篇，最近 2026-04）Embedding 模型怎么选？是否用 LangChain
  - `ML-TX-Q322`（腾讯·改写，1 篇，最近 2026-06）哪些场景会用到向量数据库；如何理解「语义」
  - `ML-BD-Q253`（百度·改写，1 篇，最近 2026-09）为什么用向量数据库，MySQL 不行吗？语义查询原理

<a id="ag-kb-ingest"></a>
### 知识库建设：入库流程、增量更新、运维、时效性

- 合计 13｜原题场次 2｜网页篇数 6｜面灵题次 5｜涉及公司：字节（原题1/网页6/面灵3）、腾讯（面灵1）、百度（面灵1）、未注明（原题1）
- 代表问法：知识库建设：入库流程、增量更新、运维、时效性
- Interview Q (EN)：How is a knowledge base ingested, updated incrementally, and kept fresh?
- 原始问法：
  - `EXP-004-Q05`（未注明）展开讲讲知识库是怎么设计的？
  - `EXP-004-Q06`（未注明）输入文档后的向量化和存储是你开发的，还是使用了开源能力？
  - `EXP-004-Q08`（未注明）知识不断增加后，知识库需要哪些运维手段？你的知识库目前有哪些运维手段？
  - `EXP-004-Q10`（未注明）知识库迭代通常有哪些手段？一方面哪些知识应该进入知识库，另一方面知识进入知识库有哪些方式？系统和业务变化时，如何保证知识时效性？
  - `EXP-007-Q20`（字节）你的知识库主要包含哪些资料和文档格式？
  - `WEB-BYTE-070-Q01`（字节·改写）知识库异步入库与在线检索怎样衔接？
  - `WEB-BYTE-082-Q01`（字节·改写）业务知识库应怎样选择表与文档，并响应代码变更？
  - `WEB-BYTE-101-Q02`（字节·改写）包含图片的文档入库，如何权衡识别成本与保存时延？
  - `WEB-BYTE-108-Q02`（字节·改写）知识上传与在线问答应怎样拆成可观测的两条流程？
  - `WEB-BYTE-131-Q02`（字节·改写）PDF 从上传到被 RAG 召回，应有哪些处理阶段？
  - `WEB-BYTE-151-Q01`（字节·改写）知识入库怎样解释每一步输入、输出和验证？
  - `ML-BYTE-Q355`（字节·改写，2 篇，最近 2026-10）海量、未规范组织的外部/业务文档如何清洗、切块、入库
  - `ML-BYTE-Q358`（字节·改写，1 篇，最近 2026-10）知识库如何做增量更新
  - `ML-TX-Q324`（腾讯·改写，1 篇，最近 2026-06）上下文工程与知识库是什么关系
  - `ML-BD-Q255`（百度·改写，1 篇，最近 2026-09）RAG 如何做版本管理

<a id="ag-tool-reliability"></a>
### 工具调用可靠性：失败、超时、重试、重复执行、多写操作

- 合计 12｜原题场次 4｜网页篇数 3｜面灵题次 5｜涉及公司：字节（原题3/网页3/面灵3）、腾讯（面灵1）、百度（面灵1）、未注明（原题1）
- 代表问法：工具调用可靠性：失败、超时、重试、重复执行、多写操作
- Interview Q (EN)：How do you handle tool failures, timeouts, retries and duplicate side effects?
- 原始问法：
  - `EXP-004-Q16`（未注明）从被调用方/工具提供方视角看，executor 持续调用时，关于重复执行需要注意什么？
  - `EXP-007-Q08`（字节）工具调用中，如果有多个写操作，你会如何处理？
  - `EXP-007-Q13`（字节）如果工具调用或大模型调用失败，有没有补偿机制？
  - `EXP-011-Q42`（字节）工具调用失败时如何处理？
  - `EXP-011-Q44`（字节）工具调用没有报异常，但实际调用错误，系统如何发现？
  - `EXP-015-Q02`（字节）工具调用同时遇超时、选错工具、参数错、格式异常，如何分层兜底并判定可重试边界？
  - `WEB-BYTE-044-Q02`（字节·改写）工具稳定性优化的首月工作应如何排序与验证？
  - `WEB-BYTE-104-Q01`（字节·改写）工具调用校验失败与超时，应怎样组织有限重试？
  - `WEB-BYTE-141-Q01`（字节·改写）工具返回非标准结构时，Agent Runtime 怎样校验与恢复？
  - `ML-BYTE-Q365`（字节·改写，3 篇，最近 2026-10）工具超时/节点反复失败怎么办？重试多次仍出错如何处理
  - `ML-TX-Q335`（腾讯·改写，1 篇，最近 2026-05）Agent 执行失败或超时怎么处理
  - `ML-BD-Q240`（百度·改写，1 篇，最近 2026-09）SSE 流式只返回一半 JSON 时要不要执行工具

<a id="ag-security"></a>
### Agent 安全：提示词注入、沙箱、权限隔离

- 合计 11｜原题场次 2｜网页篇数 3｜面灵题次 6｜涉及公司：字节（原题1/网页3/面灵2）、腾讯（面灵1）、百度（面灵3）、未注明（原题1）
- 代表问法：Agent 安全：提示词注入、沙箱、权限隔离
- Interview Q (EN)：How do you defend against prompt injection and sandbox tool execution?
- 原始问法：
  - `EXP-002-Q19`（未注明）恶意指令被存进记忆，后续召回会不会造成提示词注入？
  - `EXP-015-Q07`（字节）高危写工具面对提示注入，如何做工具可见性、意图执行分离、二次确认、输出过滤并区分正常授权？
  - `WEB-BYTE-008-Q02`（字节·改写）让模型执行代码调用工具时，应设置哪些沙箱边界？
  - `WEB-BYTE-045-Q01`（字节·改写）Coding Agent 怎样约束工具权限、持久化和大结果返回？
  - `WEB-BYTE-140-Q02`（字节·改写）Coding Agent 从本地转向云端时，需要补充哪些执行边界？
  - `ML-BYTE-Q360`（字节·改写，1 篇，最近 2026-04）RAG 场景如何防止数据安全泄露（权限隔离）
  - `ML-BYTE-Q394`（字节·改写，1 篇，最近 2026-09）如何防御提示词注入（攻击性指令）
  - `ML-TX-Q337`（腾讯·改写，1 篇，最近 2026-03）如何控制 Agent 权限、防止越权和不合理操作
  - `ML-BD-Q232`（百度·改写，3 篇，最近 2026-10）高风险动作怎么管：审批、风险闭环、模型能否直接执行 SQL

<a id="ag-recovery"></a>
### Agent 中断恢复：重启、断网、取消、状态持久化

- 合计 11｜原题场次 3｜网页篇数 4｜面灵题次 4｜涉及公司：字节（原题1/网页4/面灵3）、百度（面灵1）、未注明（原题2）
- 代表问法：Agent 中断恢复：重启、断网、取消、状态持久化
- Interview Q (EN)：If an Agent crashes or the network drops mid-task, how do you resume from saved state?
- 原始问法：
  - `EXP-002-Q08`（未注明）如果服务在等待压缩期间重启，会发生什么？有没有考虑恢复方案？
  - `EXP-004-Q14`（未注明）executor 执行过程中因异常退出会怎样？
  - `EXP-004-Q15`（未注明）agent 执行时网络断开，恢复后如何保证基于之前状态继续执行？
  - `EXP-007-Q14`（字节）如果任务执行到一半机器重启，这个任务还能被重新取出并继续执行吗？
  - `EXP-007-Q15`（字节）任务恢复是自动触发的，还是需要用户手动发起？
  - `WEB-BYTE-037-Q02`（字节·改写）执行编排与长期记忆各自需要持久化哪些状态？
  - `WEB-BYTE-039-Q01`（字节·改写）运行中的 Agent 重启后，如何恢复状态并控制重试？
  - `WEB-BYTE-051-Q01`（字节·改写）Agent Loop 的失败状态怎样支持恢复而非盲目重跑？
  - `WEB-BYTE-061-Q02`（字节·改写）用户停止或断开连接时，后台任务是否取消应怎样决定？
  - `ML-BYTE-Q367`（字节·改写，3 篇，最近 2026-10）Agent 任务中途出错、中断或用户停止时，如何恢复/取消
  - `ML-BD-Q237`（百度·改写，1 篇，最近 2026-11）Agent 正在处理时用户追加指令或多次改需求怎么办

<a id="ag-rag-eval"></a>
### RAG 检索评测：Hit@K、Recall、MRR、评测集代表性

- 合计 10｜原题场次 1｜网页篇数 5｜面灵题次 4｜涉及公司：字节（网页5/面灵3）、百度（面灵1）、未注明（原题1）
- 代表问法：RAG 检索评测：Hit@K、Recall、MRR、评测集代表性
- Interview Q (EN)：How do you evaluate retrieval quality (Hit@K, Recall, MRR), and is the test set representative?
- 原始问法：
  - `EXP-010-Q04`（未注明）Hit@5 具体是什么意思？
  - `WEB-BYTE-013-Q02`（字节·改写）知识库建设的收益应如何通过评测证明？
  - `WEB-BYTE-040-Q02`（字节·改写）Hit、Recall 和 MRR 应如何对应不同检索评测目标？
  - `WEB-BYTE-045-Q02`（字节·改写）评测检索质量时，如何联动混合召回与结果验证？
  - `WEB-BYTE-073-Q01`（字节·改写）怎样区分检索召回率与最终回答准确度的优化？
  - `WEB-BYTE-148-Q01`（字节·改写）RAG 从小规模评测扩展到大量用户时，怎样保持评估可信？
  - `ML-BYTE-Q348`（字节·改写，3 篇，最近 2026-10）RAG 效果怎么评测？召回准确率指标口径、评测集能否代表真实用户
  - `ML-BD-Q252`（百度·改写，1 篇，最近 2026-11）一条回答引用多个片段，用户点踩如何分摊到片段

<a id="ag-framework"></a>
### LangChain vs LangGraph 等框架选型

- 合计 9｜原题场次 0｜网页篇数 1｜面灵题次 8｜涉及公司：字节（网页1/面灵2）、腾讯（面灵3）、百度（面灵3）
- 代表问法：LangChain vs LangGraph 等框架选型
- Interview Q (EN)：When would you pick LangGraph over LangChain for a stateful workflow?
- 原始问法：
  - `WEB-BYTE-080-Q02`（字节·改写）工作流有状态执行时，LangChain 与 LangGraph 如何选型？
  - `ML-BYTE-Q370`（字节·改写，2 篇，最近 2026-11）LangChain 与 LangGraph（Eino Chain 与 Graph）的区别与选型
  - `ML-TX-Q328`（腾讯·改写，3 篇，最近 2026-05）用过哪些 Agent 开发框架（Spring AI、LangChain、Eino）？用 workflow 还是让模型自主决策
  - `ML-BD-Q230`（百度·改写，3 篇，最近 2026-11）Agent 框架选型（Spring AI Alibaba、LangChain/LangGraph），工具是否自研

<a id="ag-stream"></a>
### 流式输出：SSE 选型、断线续流、中间过程与最终答案

- 合计 9｜原题场次 0｜网页篇数 3｜面灵题次 6｜涉及公司：字节（网页3/面灵2）、腾讯（面灵3）、百度（面灵1）
- 代表问法：流式输出：SSE 选型、断线续流、中间过程与最终答案
- Interview Q (EN)：How do you stream Agent output and keep intermediate steps from being shown as the final answer?
- 原始问法：
  - `WEB-BYTE-037-Q01`（字节·改写）Agent 流式交互为什么选择 SSE，何时应改用双向连接？
  - `WEB-BYTE-042-Q01`（字节·改写）流式回答断线重连时，如何衔接服务端进度与客户端状态？
  - `WEB-BYTE-090-Q02`（字节·改写）SSE 与知识图谱如何参与 Agent 的编排和结果展示？
  - `ML-BYTE-Q388`（字节·改写，2 篇，最近 2026-11）模型接入层如何处理流式输出与工具结果，避免中间过程当最终答案
  - `ML-TX-Q349`（腾讯·改写，3 篇，最近 2026-05）大模型流式输出怎么做（SSE）？断连重连、中断、分段格式，FastAPI+SSE 高并发瓶颈
  - `ML-BD-Q240`（百度·改写，1 篇，最近 2026-09）SSE 流式只返回一半 JSON 时要不要执行工具

<a id="ag-prompt"></a>
### Prompt 设计与结构化输出约束

- 合计 8｜原题场次 0｜网页篇数 2｜面灵题次 6｜涉及公司：字节（网页2/面灵3）、腾讯（面灵3）
- 代表问法：Prompt 设计与结构化输出约束
- Interview Q (EN)：How do you design and iterate prompts, and constrain structured output?
- 原始问法：
  - `WEB-BYTE-108-Q01`（字节·改写）评分类 Agent 如何约束输出结构与评分维度？
  - `WEB-BYTE-161-Q02`（字节·改写）代码审查 Agent 的规则与提示词应怎样共同优化？
  - `ML-BYTE-Q386`（字节·改写，3 篇，最近 2026-11）Prompt 怎么设计？用过哪些技巧，如何迭代优化
  - `ML-TX-Q344`（腾讯·改写，3 篇，最近 2026-05）Prompt 怎么设计？系统提示词与用户提示词区别，换模型要不要改提示词

<a id="ag-rag-debug"></a>
### RAG 回答错误排查：召回 vs 生成

- 合计 8｜原题场次 0｜网页篇数 2｜面灵题次 6｜涉及公司：字节（网页2/面灵3）、百度（面灵3）
- 代表问法：RAG 回答错误排查：召回 vs 生成
- Interview Q (EN)：When a RAG answer is wrong, how do you tell retrieval problems from generation problems?
- 原始问法：
  - `WEB-BYTE-047-Q01`（字节·改写）RAG 答案错误时，怎样区分召回、编排和生成问题？
  - `WEB-BYTE-114-Q01`（字节·改写）检索回答错误时，应怎样逐层检查切块、过滤与生成？
  - `ML-BYTE-Q349`（字节·改写，3 篇，最近 2026-10）模型回答错误/质量差时怎么排查定位是检索还是生成的问题
  - `ML-BD-Q250`（百度·改写，3 篇，最近 2026-09）知识库怎么构建与测评，检索质量差怎么排查

<a id="ag-llm-cost"></a>
### 模型调用成本与限流：Token 限额、429、重复计费

- 合计 7｜原题场次 3｜网页篇数 2｜面灵题次 2｜涉及公司：字节（原题3/网页2/面灵1）、腾讯（面灵1）
- 代表问法：模型调用成本与限流：Token 限额、429、重复计费
- Interview Q (EN)：How do you rate-limit model calls by requests and tokens, and avoid double billing on retries?
- 原始问法：
  - `EXP-003-Q03`（字节）对话理解用的是哪个模型？成本是多少？
  - `EXP-007-Q22`（字节）对于 Agent 中的工具调用和大模型调用，有没有考虑限流保护？
  - `EXP-015-Q06`（字节）Agentic RAG 如何用硬上限、早停、缓存、降级，在3-10 倍成本放大下约束P99与失败率？
  - `WEB-BYTE-067-Q01`（字节·改写）调用模型收到限流响应并切换供应方，怎样避免重复计费？
  - `WEB-BYTE-100-Q01`（字节·改写）模型调用的请求数与 Token 限额应怎样联合控制？
  - `WEB-BYTE-100-Q02`（字节·改写）输入预扣和事后核算怎样减少超额与浪费？
  - `ML-BYTE-Q392`（字节·改写，1 篇，最近 2026-10）遇到 429 切换模型重试时，如何避免重复生成和重复计费
  - `ML-TX-Q356`（腾讯·改写，1 篇，最近 2026-03）100 人同时请求打满大模型 API 限流怎么办

<a id="ag-observability"></a>
### Agent 链路追踪与可观测性：字段、存储、索引

- 合计 5｜原题场次 3｜网页篇数 1｜面灵题次 1｜涉及公司：字节（原题3/网页1）、百度（面灵1）
- 代表问法：Agent 链路追踪与可观测性：字段、存储、索引
- Interview Q (EN)：What do you record to trace an Agent's tool calls, and where do you store it?
- 原始问法：
  - `EXP-007-Q09`（字节）Agent 链路追踪会存储哪些关键信息？
  - `EXP-007-Q10`（字节）链路追踪数据存储在哪里？
  - `EXP-007-Q11`（字节）为什么选择 MySQL 存储链路追踪数据？
  - `EXP-007-Q12`（字节）链路追踪数据表建立了哪些索引？
  - `EXP-011-Q45`（字节）如何记录和观测 Agent 的工具调用过程？
  - `EXP-015-Q01`（字节）ReAct 循环重复相同tool call 死循环，如何设计控制面检测、终止与上报，而非仅 Max Iteration？
  - `EXP-015-Q10`（字节）如何设计生成质量、轨迹质量、系统鲁棒性三维评测，并在失败时沿责任链定位首错节点？
  - `WEB-BYTE-036-Q02`（字节·改写）长任务耗时恶化时，如何沿工具调用与执行轨迹定位？
  - `ML-BD-Q243`（百度·改写，1 篇，最近 2026-09）Agent 的 trace 指什么、记录哪些信息

<a id="ag-perf"></a>
### Agent 端到端延迟优化

- 合计 5｜原题场次 2｜网页篇数 0｜面灵题次 3｜涉及公司：字节（原题2/面灵1）、百度（面灵2）
- 代表问法：Agent 端到端延迟优化
- Interview Q (EN)：Besides parallel tool calls, how did you reduce Agent end-to-end latency?
- 原始问法：
  - `EXP-007-Q16`（字节）除了工具并发调用，Agent 请求端到端耗时的降低还做了哪些优化？
  - `EXP-015-Q06`（字节）Agentic RAG 如何用硬上限、早停、缓存、降级，在3-10 倍成本放大下约束P99与失败率？
  - `ML-BYTE-Q390`（字节·改写，1 篇，最近 2026-11）Agent 加了"请求增强"后响应变慢，如何定位和优化
  - `ML-BD-Q242`（百度·改写，2 篇，最近 2026-09）如何提高 Agent 效率、减少模型调用与 Token

<a id="ag-rerank"></a>
### Rerank 重排：为什么需要、怎么做

- 合计 5｜原题场次 3｜网页篇数 2｜面灵题次 0｜涉及公司：字节（原题3/网页2）
- 代表问法：Rerank 重排：为什么需要、怎么做
- Interview Q (EN)：Why do you need a reranker after retrieval, and how did you implement it?
- 原始问法：
  - `EXP-007-Q19`（字节）RAG 检索流程中，为什么需要 rerank？
  - `EXP-009-Q08`（字节）怎么做 rerank 的
  - `EXP-014-Q16`（字节）查询改写和召回都解决了什么问题？融合和重排呢？
  - `WEB-BYTE-106-Q02`（字节·改写）父子分块和重排各解决检索链路中的哪类问题？
  - `WEB-BYTE-159-Q02`（字节·改写）RAG 的重排、模型调优和后训练应怎样区分收益？

<a id="ag-graphrag"></a>
### 知识图谱 / GraphRAG：实体去重、多跳

- 合计 5｜原题场次 1｜网页篇数 1｜面灵题次 3｜涉及公司：字节（原题1/网页1/面灵3）
- 代表问法：知识图谱 / GraphRAG：实体去重、多跳
- Interview Q (EN)：Why add a knowledge graph on top of structured data, and how do you dedupe entities?
- 原始问法：
  - `EXP-015-Q05`（字节）多跳 RAG 召回随跳数衰减，如何设计图构建、路径检索、跳数预算、实体消歧并定位断点？
  - `WEB-BYTE-090-Q02`（字节·改写）SSE 与知识图谱如何参与 Agent 的编排和结果展示？
  - `ML-BYTE-Q354`（字节·改写，2 篇，最近 2026-10）知识图谱/GraphRAG：结构化数据为何还要图谱，多跳扩展深度怎么定
  - `ML-BYTE-Q359`（字节·改写，1 篇，最近 2026-09）知识图谱实体如何去重、防误合并、做歧义消解（如"苹果"）

<a id="ag-concurrency"></a>
### Python GIL 对 Agent 并发的影响

- 合计 3｜原题场次 0｜网页篇数 1｜面灵题次 2｜涉及公司：字节（网页1）、腾讯（面灵2）
- 代表问法：Python GIL 对 Agent 并发的影响
- Interview Q (EN)：How does Python's GIL affect concurrent Agent execution?
- 原始问法：
  - `WEB-BYTE-003-Q01`（字节·改写）Python 的 GIL 会怎样影响 Agent 的并发执行？
  - `ML-TX-Q227`（腾讯·改写，2 篇，最近 2026-05）Python 的 GIL 是什么？如何优化 Python 性能，为何用多进程解决 OOM

<a id="ag-rl"></a>
### 强化学习优化 Agent：过程奖励、轨迹采样

- 合计 2｜原题场次 2｜网页篇数 0｜面灵题次 0｜涉及公司：字节（原题1）、未注明（原题1）
- 代表问法：强化学习优化 Agent：过程奖励、轨迹采样
- Interview Q (EN)：How does a process reward model score trajectories and update the policy?
- 原始问法：
  - `EXP-010-Q28`（未注明）过程奖励模型的打分维度是什么？具体打在什么上面？
  - `EXP-010-Q29`（未注明）训练结束后，得到的是一条最优轨迹吗？
  - `EXP-010-Q30`（未注明）奖励分数具体如何更新模型参数？
  - `EXP-010-Q31`（未注明）采样四条轨迹，是不是把一个全局最优解变成了四个局部最优解？
  - `EXP-015-Q08`（字节）离线奖励上升但线上模式化、奉承、回避关键操作，如何从奖励模型、KL、分布偏移归因并缓解？
  - `EXP-015-Q09`（字节）多步任务仅未端序列奖励，Token级与 Seq 级奖励各适用何场景？如何设计混合奖励避免短视与稀疏？

<a id="ag-genui"></a>
### 工具返回动态 UI / 结构化输出失败兜底

- 合计 2｜原题场次 0｜网页篇数 2｜面灵题次 0｜涉及公司：字节（网页2）
- 代表问法：工具返回动态 UI / 结构化输出失败兜底
- Interview Q (EN)：How do you bind tool output to dynamic UI components and handle invalid structured output?
- 原始问法：
  - `WEB-BYTE-041-Q01`（字节·改写）工具调用返回动态界面时，如何约束数据与组件的绑定？
  - `WEB-BYTE-046-Q01`（字节·改写）动态组件的结构化输出失败时，前后端怎样协同兜底？

## 项目

<a id="pj-intro"></a>
### 项目 / 实习介绍：背景、目标、做了什么

- 合计 103｜原题场次 7｜网页篇数 2｜面灵题次 94｜涉及公司：字节（原题3/网页2/面灵55）、腾讯（面灵30）、百度（面灵9）、未注明（原题4）
- 代表问法：项目 / 实习介绍：背景、目标、做了什么
- Interview Q (EN)：Introduce your project: background, goals and what you built.
- 原始问法：
  - `EXP-001-Q01`（未注明）介绍一下项目，主要做了什么？遇到了哪些难点？
  - `EXP-004-Q02`（未注明）请先做个自我介绍，介绍一下基本情况；两个项目都简要讲一下，并重点讲一下你印象比较深或做得比较好的部分。
  - `EXP-007-Q18`（字节）请介绍一下个人知识库智能问答系统的应用场景和完整流程。
  - `EXP-009-Q17`（字节）客服系统具体做了什么
  - `EXP-010-Q27`（未注明）简单介绍一下 WebShop Agent 强化学习优化项目。
  - `EXP-012-Q02`（未注明）讲一个你觉得最有技术含量的项目，重点说你负责哪块
  - `EXP-014-Q02`（字节）实习介绍
  - `EXP-014-Q10`（字节）实习相关
  - `EXP-014-Q13`（字节）项目相关
  - `WEB-BYTE-011-Q02`（字节·改写）面对项目追问，怎样从业务目标逐步讲到实现取舍？
  - `WEB-BYTE-033-Q01`（字节·改写）项目介绍如何先讲清用户可见的功能与价值？
  - `ML-BYTE-P01`（字节·改写，54 篇，最近 2026-12）挑一段实习/项目讲清楚：背景、目标、整体做了什么
  - `ML-TX-P01`（腾讯·改写，25 篇，最近 2026-12）开场全景：介绍项目/实习（做了什么、架构、你的角色）
  - `ML-TX-P11`（腾讯·改写，5 篇，最近 2026-10）论文/科研/实验室项目
  - `ML-BD-P01`（百度·改写，9 篇，最近 2026-11）挑一段项目/实习讲清楚：背景、目标、做了什么
  - `ML-BYTE-U26`（字节·改写，12-16 新增 1 篇，累计 55 篇，对应 `ML-BYTE-P01`）挑一段实习/项目讲清楚：背景、目标、整体做了什么

<a id="pj-difficulty"></a>
### 项目难点与解决过程

- 合计 69｜原题场次 7｜网页篇数 1｜面灵题次 61｜涉及公司：字节（原题3/网页1/面灵40）、腾讯（面灵15）、百度（面灵6）、未注明（原题4）
- 代表问法：项目难点与解决过程
- Interview Q (EN)：What was the hardest problem in the project and how did you solve it?
- 原始问法：
  - `EXP-001-Q01`（未注明）介绍一下项目，主要做了什么？遇到了哪些难点？
  - `EXP-002-Q02`（未注明）两个项目是个人项目、课程组项目还是实习项目？独立完成了哪些部分、占比多少？实现或调研过程中最难的是哪一部分？
  - `EXP-006-Q26`（字节）接入过程中遇到过哪些印象较深的问题？
  - `EXP-010-Q01`（未注明）SupplierLens 项目遇到的主要困难是什么？
  - `EXP-010-Q32`（未注明）强化学习项目最大的难点是什么？
  - `EXP-012-Q17`（未注明）挑你项目里最复杂的一个模块，说清楚技术选型和踩坑
  - `EXP-013-Q02`（字节）项目实施过程中有没有遇到什么技术难点？是如何解决的？
  - `EXP-014-Q03`（字节）详细描述实习中解决的最关键的问题和难点
  - `EXP-014-Q14`（字节）描述项目中解决的你觉得困难或复杂的问题
  - `WEB-BYTE-164-Q02`（字节·改写）项目深挖时，如何说明实习中的技术责任与难点？
  - `ML-BYTE-Q180`（字节·改写，1 篇，最近 2026-10）使用 Kafka 等中间件遇到的最大困难是什么？
  - `ML-BYTE-P10`（字节·改写，11 篇，最近 2026-11）问题/瓶颈是怎么发现、排查、推进解决的
  - `ML-BYTE-P29`（字节·改写，1 篇，最近 2026-09）HR 面也会回到项目：哪个更有挑战、是否独立闭环、重做怎么改
  - `ML-TX-P02`（腾讯·改写，11 篇，最近 2026-11）最难点/技术挑战/亮点 Case
  - `ML-TX-P14`（腾讯·改写，4 篇，最近 2026-10）瓶颈定位与性能优化
  - `ML-BD-P04`（百度·改写，6 篇，最近 2026-11）最难 / 最有挑战的点，怎么解决的
  - `ML-BYTE-U37`（字节·改写，12-16 新增 1 篇，累计 2 篇，对应 `ML-BYTE-P29`）HR 面也会回到项目：哪个更有挑战、是否独立闭环、重做怎么改
  - `QB-BYTE-081`（字节·改写，面灵 26 篇；平台跨公司考察 120 次，仅供参考）挑出项目最难的问题，说明你采取的方案以及验证结果。

<a id="pj-choice"></a>
### 技术选型：为什么选 A 不选 B

- 合计 66｜原题场次 10｜网页篇数 7｜面灵题次 49｜涉及公司：字节（原题7/网页7/面灵24）、腾讯（面灵14）、百度（面灵11）、未注明（原题3）
- 代表问法：技术选型：为什么选 A 不选 B
- Interview Q (EN)：Why did you choose this technology over the alternatives?
- 原始问法：
  - `EXP-001-Q03`（未注明）为什么采用 Java + Python 双服务架构？
  - `EXP-001-Q04`（未注明）为什么使用 Python 开发 Agent，而不是 Java？
  - `EXP-002-Q03`（未注明）两个项目的记忆机制有什么区别？为什么没有共用一套方案？（记忆分层、写入与压缩）
  - `EXP-002-Q04`（未注明）为什么用 Redis 存工作记忆、用 ChromaDB 存长期记忆？用户画像存在哪里？
  - `EXP-003-Q01`（字节）问项目一，基本上在问为什么要做这个项目，当时怎么想到要商业化这个产品的，集中在技术选型上。
  - `EXP-003-Q03`（字节）对话理解用的是哪个模型？成本是多少？
  - `EXP-003-Q04`（字节）为什么选pg数据库而不是mysql？server服务端为什么选nestjs架构？
  - `EXP-003-Q05`（字节）自定义宠物用的是哪个模型，工程上成本会不会太高，为什么用户不直接用豆包？
  - `EXP-006-Q21`（字节）WebSocket 是做什么的？为什么不用 HTTP 长轮询实现同类需求？
  - `EXP-007-Q11`（字节）为什么选择 MySQL 存储链路追踪数据？
  - `EXP-008-Q01`（字节）Agent 循环架构是自己实现的，还是使用成熟 Agent 框架？
  - `EXP-009-Q02`（字节）你说你用了几种不同的方式做数据的召回，分别用了哪几种方式，每种方式的特点是什么，为什么要选用这些方式
  - `EXP-011-Q03`（字节）为什么选择信号量进行并发控制？
  - `EXP-011-Q04`（字节）为什么控制整条任务链路的并发，而不是只控制某一个执行环节？
  - `EXP-011-Q06`（字节）为什么同时使用向量检索和关键词检索？
  - `EXP-011-Q19`（字节）为什么不提前对任务进行哈希分片或路由，而是让多个 Worker 抢任务？
  - `EXP-011-Q30`（字节）为什么使用 Redis Stream 保存和回放任务进度？
  - `EXP-011-Q41`（字节）为什么选择多 Agent 架构？
  - `EXP-012-Q17`（未注明）挑你项目里最复杂的一个模块，说清楚技术选型和踩坑
  - `EXP-013-Q03`（字节）你的项目为什么使用 WebSocket，而不直接使用 TCP？
  - `WEB-BYTE-016-Q02`（字节·改写）平台化建模与 CLI 配合 Skill，两种路线如何取舍？
  - `WEB-BYTE-057-Q01`（字节·改写）DDS 与 HTTP 的选型怎样比较时延与可靠性？
  - `WEB-BYTE-076-Q01`（字节·改写）恶意充值识别为何使用 Agent，误封风险怎样控制？
  - `WEB-BYTE-088-Q02`（字节·改写）同步改为异步时，应怎样解释收益和新增故障边界？
  - `WEB-BYTE-117-Q02`（字节·改写）Kafka 的分发职责与 Redis 的状态职责应怎样划分？
  - `WEB-BYTE-151-Q02`（字节·改写）ReAct 的采用理由应怎样结合项目问题说明？
  - `WEB-BYTE-163-Q01`（字节·改写）网关协议选型应怎样比较可靠性和处理开销？
  - `ML-BYTE-Q175`（字节·改写，2 篇，最近 2026-10）为什么用 MQ 异步写入聊天记录？入库瓶颈在哪？
  - `ML-BYTE-P04`（字节·改写，21 篇，最近 2026-12）为什么这样设计/为什么选 A 不选 B，换方案有什么取舍
  - `ML-TX-P04`（腾讯·改写，8 篇，最近 2026-11）为什么这样设计/为什么选这个技术
  - `ML-TX-P18`（腾讯·改写，3 篇，最近 2026-11）项目技术栈与开发语言
  - `ML-TX-P19`（腾讯·改写，3 篇，最近 2026-10）项目中大模型的接入、选型与数据
  - `ML-BD-P02`（百度·改写，7 篇，最近 2026-12）为什么选这个技术/方案，有哪些替代，是不是重复造轮子
  - `ML-BD-P09`（百度·改写，4 篇，最近 2026-09）AI 项目的模型选择与训练细节
  - `ML-BYTE-U29`（字节·改写，12-16 新增 1 篇，累计 22 篇，对应 `ML-BYTE-P04`）为什么这样设计/为什么选 A 不选 B

<a id="pj-impl"></a>
### 简历名词具体怎么实现（细到字段/协议）

- 合计 62｜原题场次 6｜网页篇数 5｜面灵题次 51｜涉及公司：字节（原题4/网页5/面灵24）、腾讯（面灵13）、百度（面灵14）、未注明（原题2）
- 代表问法：简历名词具体怎么实现（细到字段/协议）
- Interview Q (EN)：What exactly does this term on your résumé mean, and how is it implemented?
- 原始问法：
  - `EXP-001-Q05`（未注明）Agent 在项目中主要负责什么？
  - `EXP-001-Q06`（未注明）Agent 任务如何触发？是定时任务还是手动触发？
  - `EXP-003-Q02`（字节）关于第一个项目：怎么识别用户有没有在专注？当时有调研过竞品吗？你们相比于竞品的优势是什么？
  - `EXP-007-Q02`（字节）Redis 存储待确认操作的具体流程是什么？解决了什么问题？
  - `EXP-007-Q17`（字节）会话内串行、会话间并行的任务调度具体是如何实现的？
  - `EXP-008-Q02`（字节）消息会话合并逻辑，消息等待窗口是怎么定义的？
  - `EXP-010-Q02`（未注明）项目里有没有 HTTP 请求？具体用来做什么？
  - `EXP-011-Q01`（字节）系统的分层并发控制是怎么实现的？
  - `WEB-BYTE-007-Q01`（字节·改写）文本清洗后，怎样维持字符位置与视频时间的对应关系？
  - `WEB-BYTE-016-Q01`（字节·改写）本体与 Action 的建模怎样关联实际业务能力？
  - `WEB-BYTE-019-Q01`（字节·改写）业务本体的元数据从注册到调用应怎样流转？
  - `WEB-BYTE-022-Q01`（字节·改写）代码审查中，平台底线与仓库规范冲突应如何裁决？
  - `WEB-BYTE-025-Q01`（字节·改写）开源分片组件的改动如何解释背景、实现和验证？
  - `ML-BYTE-P03`（字节·改写，23 篇，最近 2026-12）简历上某个名词/机制具体指什么、怎么实现（细到协议/字段）
  - `ML-TX-P03`（腾讯·改写，9 篇，最近 2026-11）具体功能怎么实现（流程、鉴权、规则、状态机）
  - `ML-TX-P13`（腾讯·改写，4 篇，最近 2026-11）Agent 项目实现细节（记忆、工具注册、实验）
  - `ML-BD-P03`（百度·改写，6 篇，最近 2026-12）核心机制具体怎么实现（细到算法/字段/规则）
  - `ML-BD-P11`（百度·改写，3 篇，最近 2026-11）会话与状态管理
  - `ML-BD-P15`（百度·改写，2 篇，最近 2026-11）设计模式与代码组织
  - `ML-BD-P16`（百度·改写，2 篇，最近 2026-09）底层轮子项目逐层拷问（内存池/Tcmalloc）
  - `ML-BD-P19`（百度·改写，1 篇，最近 2026-11）Agent 项目里的工程细节：比对容差、审批失效、反馈归因
  - `ML-BYTE-U28`（字节·改写，12-16 新增 1 篇，累计 24 篇，对应 `ML-BYTE-P03`）简历上某个名词/机制具体指什么、怎么实现

<a id="pj-metrics"></a>
### 指标口径、基线、测试条件

- 合计 55｜原题场次 3｜网页篇数 12｜面灵题次 40｜涉及公司：字节（原题1/网页12/面灵22）、腾讯（面灵13）、百度（面灵5）、未注明（原题2）
- 代表问法：指标口径、基线、测试条件
- Interview Q (EN)：How were these metrics measured, and what is the baseline?
- 原始问法：
  - `EXP-002-Q22`（未注明）Coding Agent 评测用的十段对话怎么从公开测试集中选出？抽样是否区分类别？包含单跳、多跳、对话时序、跨会话等类型时，重测会选哪类？
  - `EXP-002-Q23`（未注明）评测提升 8.96 个百分点，比较的基线是什么？是官方基线吗？
  - `EXP-007-Q07`（字节）简历中各项性能优化指标的初始值从哪里来？评测集、对照组和改进组是如何设置的？
  - `EXP-010-Q03`（未注明）简历上的指标是怎么来的？
  - `WEB-BYTE-013-Q02`（字节·改写）知识库建设的收益应如何通过评测证明？
  - `WEB-BYTE-022-Q02`（字节·改写）Agent 准确率提升应怎样定义统计口径并验证增量？
  - `WEB-BYTE-049-Q01`（字节·改写）科研方案如何用对照实验说明有效性与新增价值？
  - `WEB-BYTE-053-Q01`（字节·改写）性能指标的分子、分母和观测节点应怎样定义？
  - `WEB-BYTE-062-Q02`（字节·改写）聊天记录异步入库应怎样证明存在性能收益？
  - `WEB-BYTE-084-Q01`（字节·改写）性能指标没有改善时，怎样验证埋点与优化归因？
  - `WEB-BYTE-086-Q02`（字节·改写）诊断报告是否提升用户效率，应怎样设计指标证明？
  - `WEB-BYTE-089-Q01`（字节·改写）怎样结合业务指标说明项目最终产出？
  - `WEB-BYTE-136-Q02`（字节·改写）RAG 优化的分位延迟与效果指标应怎样测量？
  - `WEB-BYTE-143-Q01`（字节·改写）聊天内容异步入库的收益与表设计应怎样验证？
  - `WEB-BYTE-150-Q02`（字节·改写）混合检索的增量收益怎样用对照实验展示？
  - `WEB-BYTE-177-Q01`（字节·改写）音频流改用 WebSocket 后，分段与端到端延迟怎样定义？
  - `ML-BYTE-P08`（字节·改写，12 篇，最近 2026-12）效果指标（准确率/采纳率/收益）怎么定义、口径和对比基线是什么
  - `ML-BYTE-P12`（字节·改写，9 篇，最近 2026-12）性能数字（QPS/P99/延迟）怎么测出来的，测试条件是什么
  - `ML-TX-P06`（腾讯·改写，7 篇，最近 2026-09）QPS/TPS/压测：数字怎么来的
  - `ML-TX-P07`（腾讯·改写，6 篇，最近 2026-11）效果指标口径（提升 X% 怎么得出）
  - `ML-BD-P08`（百度·改写，5 篇，最近 2026-11）效果和性能怎么度量：优化前后对比、压测、长尾
  - `ML-BYTE-U32`（字节·改写，12-16 新增 1 篇，累计 10 篇，对应 `ML-BYTE-P12`）性能数字怎么测出来的，测试条件是什么

<a id="pj-role"></a>
### 个人职责、独立/协作、项目真实性

- 合计 44｜原题场次 5｜网页篇数 2｜面灵题次 37｜涉及公司：字节（原题2/网页2/面灵30）、腾讯（面灵5）、百度（面灵2）、未注明（原题3）
- 代表问法：个人职责、独立/协作、项目真实性
- Interview Q (EN)：Which part did you own? Was it individual or team work?
- 原始问法：
  - `EXP-002-Q02`（未注明）两个项目是个人项目、课程组项目还是实习项目？独立完成了哪些部分、占比多少？实现或调研过程中最难的是哪一部分？
  - `EXP-004-Q03`（未注明）这是一个面向 AI 的项目吗？它是企业内的项目，还是类似毕设、课设的项目？
  - `EXP-004-Q06`（未注明）输入文档后的向量化和存储是你开发的，还是使用了开源能力？
  - `EXP-004-Q17`（未注明）智能生活服务平台类似迷你本地生活，是独立项目吗？由你个人完成还是团队完成？
  - `EXP-009-Q09`（字节）这两个项目都是你自己做的吗，还是网上的
  - `EXP-012-Q02`（未注明）讲一个你觉得最有技术含量的项目，重点说你负责哪块
  - `EXP-013-Q01`（字节）实习期间，为什么团队会让你负责团队开发工具的建设？尤其你当时还是一名实习生？
  - `WEB-BYTE-060-Q01`（字节·改写）解释项目时，怎样把部门业务与个人技术贡献对应起来？
  - `WEB-BYTE-164-Q02`（字节·改写）项目深挖时，如何说明实习中的技术责任与难点？
  - `ML-BYTE-P02`（字节·改写，29 篇，最近 2026-12）你本人负责哪块？独立开发还是协作？偏前端还是后端？
  - `ML-TX-P12`（腾讯·改写，5 篇，最近 2026-09）个人边界：哪部分是你做的、是否独立完成、团队定位
  - `ML-BD-P14`（百度·改写，2 篇，最近 2026-12）你本人负责哪部分
  - `ML-BYTE-U27`（字节·改写，12-16 新增 1 篇，累计 30 篇，对应 `ML-BYTE-P02`）你本人负责哪块？独立开发还是协作？

<a id="pj-arch"></a>
### 项目整体架构 / 按一次请求讲完整链路

- 合计 39｜原题场次 1｜网页篇数 4｜面灵题次 34｜涉及公司：字节（网页4/面灵22）、腾讯（面灵7）、百度（面灵5）、未注明（原题1）
- 代表问法：项目整体架构 / 按一次请求讲完整链路
- Interview Q (EN)：Walk me through the architecture by following one user request.
- 原始问法：
  - `EXP-001-Q02`（未注明）项目目前接入了哪些平台？数据如何获取？
  - `WEB-BYTE-057-Q02`（字节·改写）流式数据系统应如何界定前后端职责与同步频率？
  - `WEB-BYTE-087-Q01`（字节·改写）项目深挖时，如何解释 Agent 与后端服务的协作边界？
  - `WEB-BYTE-121-Q02`（字节·改写）规则流转与文件存储怎样分离业务状态和物理数据？
  - `WEB-BYTE-152-Q01`（字节·改写）怎样把一次业务通信写成可核对的时序说明？
  - `ML-BYTE-P05`（字节·改写，21 篇，最近 2026-12）按一次用户请求讲完整链路/整体架构/数据流向
  - `ML-TX-P05`（腾讯·改写，7 篇，最近 2026-10）整体架构与调用链路
  - `ML-BD-P06`（百度·改写，5 篇，最近 2026-11）整体架构与完整链路
  - `ML-BYTE-U30`（字节·改写，12-16 新增 1 篇，累计 22 篇，对应 `ML-BYTE-P05`）按一次用户请求讲完整链路/整体架构/数据流向

<a id="pj-why"></a>
### 项目动机、商业化、与竞品/通用 AI 对比

- 合计 31｜原题场次 1｜网页篇数 0｜面灵题次 30｜涉及公司：字节（原题1/面灵10）、腾讯（面灵13）、百度（面灵7）
- 代表问法：项目动机、商业化、与竞品/通用 AI 对比
- Interview Q (EN)：Why build this? How is it better than competitors or a general-purpose AI?
- 原始问法：
  - `EXP-003-Q01`（字节）问项目一，基本上在问为什么要做这个项目，当时怎么想到要商业化这个产品的，集中在技术选型上。
  - `EXP-003-Q02`（字节）关于第一个项目：怎么识别用户有没有在专注？当时有调研过竞品吗？你们相比于竞品的优势是什么？
  - `EXP-003-Q05`（字节）自定义宠物用的是哪个模型，工程上成本会不会太高，为什么用户不直接用豆包？
  - `ML-BYTE-P14`（字节·改写，6 篇，最近 2026-11）和同类产品/原有工具/直接用通用 AI 相比优势在哪
  - `ML-BYTE-P16`（字节·改写，4 篇，最近 2026-11）项目从哪来？为什么做？是不是自己构思的？
  - `ML-TX-P09`（腾讯·改写，6 篇，最近 2026-09）业务理解：数据从哪来、结果怎么用、解决什么问题
  - `ML-TX-P16`（腾讯·改写，4 篇，最近 2026-10）与同类产品/开源方案对比
  - `ML-TX-P20`（腾讯·改写，3 篇，最近 2026-09）需求来源：为什么要做、谁提的
  - `ML-BD-P05`（百度·改写，5 篇，最近 2026-11）业务背景与合理性：平台做什么、用户是谁、为什么需要这个模块
  - `ML-BD-P17`（百度·改写，2 篇，最近 2026-09）对标成熟产品与部署细节

<a id="pj-data"></a>
### 数据存储、表设计、数据规模

- 合计 28｜原题场次 1｜网页篇数 1｜面灵题次 26｜涉及公司：字节（网页1/面灵15）、腾讯（面灵6）、百度（面灵5）、未注明（原题1）
- 代表问法：数据存储、表设计、数据规模
- Interview Q (EN)：Where is the data stored, how are tables designed, and how big is it?
- 原始问法：
  - `EXP-001-Q07`（未注明）MySQL 主要存储哪些数据？涉及哪些表？
  - `EXP-001-Q08`（未注明）为什么这样设计数据库表结构？为什么不拆表？
  - `WEB-BYTE-143-Q01`（字节·改写）聊天内容异步入库的收益与表设计应怎样验证？
  - `ML-BYTE-P06`（字节·改写，15 篇，最近 2026-11）数据存在哪、表怎么设计、数据规模多大
  - `ML-TX-P08`（腾讯·改写，6 篇，最近 2026-10）关键字段、数据结构与存储
  - `ML-BD-P07`（百度·改写，5 篇，最近 2026-11）规模与数字：用户量、QPS、数据量、资源占用

<a id="pj-middleware"></a>
### 项目里缓存/线程池/锁/MQ 的作用与前后对比

- 合计 26｜原题场次 0｜网页篇数 0｜面灵题次 26｜涉及公司：字节（面灵15）、腾讯（面灵8）、百度（面灵3）
- 代表问法：项目里缓存/线程池/锁/MQ 的作用与前后对比
- Interview Q (EN)：Why did you add this cache / thread pool / lock / MQ, and what changed before vs after?
- 原始问法：
  - `ML-BYTE-P07`（字节·改写，14 篇，最近 2026-12）项目里的缓存/线程池/锁/MQ 具体做什么、为何加、加前后对比
  - `ML-TX-P17`（腾讯·改写，4 篇，最近 2026-05）缓存方案设计（分级缓存、TTL 分档）
  - `ML-TX-P23`（腾讯·改写，2 篇，最近 2026-06）项目里的线程池与并发控制
  - `ML-TX-P24`（腾讯·改写，2 篇，最近 2026-04）项目里用到的 Redis/MySQL 知识
  - `ML-BD-P12`（百度·改写，3 篇，最近 2026-11）项目里的缓存、DB、并发具体怎么用
  - `ML-BYTE-U31`（字节·改写，12-16 新增 1 篇，累计 15 篇，对应 `ML-BYTE-P07`）项目里的缓存/线程池/锁/MQ 具体做什么、为何加

<a id="pj-improve"></a>
### 优化点、重做会怎么改、方案演进

- 合计 18｜原题场次 3｜网页篇数 0｜面灵题次 15｜涉及公司：字节（原题2/面灵9）、腾讯（面灵5）、百度（面灵1）、未注明（原题1）
- 代表问法：优化点、重做会怎么改、方案演进
- Interview Q (EN)：If you rebuilt the project, what would you change?
- 原始问法：
  - `EXP-007-Q16`（字节）除了工具并发调用，Agent 请求端到端耗时的降低还做了哪些优化？
  - `EXP-008-Q06`（字节）如果重新做一遍这个项目，有哪些地方可以优化？
  - `EXP-008-Q07`（字节）从后端架构角度看，项目还有哪些优化点？
  - `EXP-010-Q05`（未注明）检索模块做过几种尝试？效果分别怎样？
  - `ML-BYTE-P13`（字节·改写，7 篇，最近 2026-11）方案怎么一步步演进？换场景还适用吗？重做会怎么改？
  - `ML-BYTE-P29`（字节·改写，1 篇，最近 2026-09）HR 面也会回到项目：哪个更有挑战、是否独立闭环、重做怎么改
  - `ML-TX-P10`（腾讯·改写，5 篇，最近 2026-10）扩展与重做：改多机、上线高并发会出什么问题
  - `ML-BD-P20`（百度·改写，1 篇，最近 2026-10）还能怎么改进
  - `ML-BYTE-U37`（字节·改写，12-16 新增 1 篇，累计 2 篇，对应 `ML-BYTE-P29`）HR 面也会回到项目：哪个更有挑战、是否独立闭环、重做怎么改

<a id="pj-landing"></a>
### 是否上线、真实用户与业务收益

- 合计 16｜原题场次 2｜网页篇数 0｜面灵题次 14｜涉及公司：字节（原题1/面灵9）、百度（面灵5）、未注明（原题1）
- 代表问法：是否上线、真实用户与业务收益
- Interview Q (EN)：Is it in production? Who are the real users and what is the impact?
- 原始问法：
  - `EXP-004-Q04`（未注明）项目简介中提到致力于降低团队 oncall 人力成本。这个项目做完后你自己有使用吗？它是否依托于某个具体系统？主要是解决某个系统的具体问题，还是把整个 oncall 流程落地？
  - `EXP-007-Q06`（字节）Agent 项目有哪些实际应用场景？目前是否已经投入使用，还是只实现了底层能力？
  - `ML-BYTE-P11`（字节·改写，9 篇，最近 2026-12）有没有上线？真实用户和业务收益？还是练手 demo？
  - `ML-BD-P10`（百度·改写，3 篇，最近 2026-12）项目来源与真实性：自学还是业务、科研还是企业合作、有没有上线开源
  - `ML-BD-P18`（百度·改写，2 篇，最近 2026-09）新技术与研发范式落地

<a id="pj-fallback"></a>
### 异常、失败与边界场景兜底

- 合计 16｜原题场次 1｜网页篇数 0｜面灵题次 15｜涉及公司：字节（面灵11）、腾讯（面灵4）、未注明（原题1）
- 代表问法：异常、失败与边界场景兜底
- Interview Q (EN)：How do you handle failures, data conflicts and edge cases?
- 原始问法：
  - `EXP-002-Q07`（未注明）如果会话在达到压缩阈值前就结束，消息怎么处理？多久没有新消息会触发压缩？
  - `EXP-002-Q08`（未注明）如果服务在等待压缩期间重启，会发生什么？有没有考虑恢复方案？
  - `ML-BYTE-P09`（字节·改写，11 篇，最近 2026-12）失败/异常/数据冲突/边界场景怎么兜底
  - `ML-TX-P15`（腾讯·改写，4 篇，最近 2026-10）异常、失败兜底与线上排查

<a id="pj-consistency"></a>
### 项目里的并发、一致性、幂等怎么保证

- 合计 6｜原题场次 0｜网页篇数 0｜面灵题次 6｜涉及公司：字节（面灵6）
- 代表问法：项目里的并发、一致性、幂等怎么保证
- Interview Q (EN)：How does your project guarantee concurrency safety, consistency and idempotency?
- 原始问法：
  - `ML-BYTE-P15`（字节·改写，6 篇，最近 2026-11）项目里的并发、一致性、幂等具体怎么保证

<a id="pj-test"></a>
### 测试与上线质量保障

- 合计 5｜原题场次 1｜网页篇数 1｜面灵题次 3｜涉及公司：字节（网页1）、百度（面灵3）、未注明（原题1）
- 代表问法：测试与上线质量保障
- Interview Q (EN)：How did you test the system, and how would you ensure stability before a launch?
- 原始问法：
  - `EXP-004-Q22`（未注明）这个系统在实际开发中做过测试吗？
  - `EXP-004-Q23`（未注明）如果实际生产中该平台即将上线活动，要保证平台稳定性，你会如何做质量保障？
  - `WEB-BYTE-099-Q02`（字节·改写）项目部署上线时，怎样验证请求能完整往返？
  - `ML-BD-P13`（百度·改写，3 篇，最近 2026-11）重构与上线怎么验证，生产问题怎么发现和定位

<a id="pj-scene-extend"></a>
### 基于原项目约束做场景扩展

- 合计 1｜原题场次 0｜网页篇数 1｜面灵题次 0｜涉及公司：字节（网页1）
- 代表问法：基于原项目约束做场景扩展
- Interview Q (EN)：How would your design change if the business scenario expanded?
- 原始问法：
  - `WEB-BYTE-175-Q01`（字节·改写）业务场景扩展题怎样从原项目约束推导设计？

## 算法

<a id="al-lru"></a>
### LRU 缓存（含 TTL、线程安全）

- 合计 26｜原题场次 1｜网页篇数 2｜面灵题次 23｜涉及公司：字节（网页2/面灵9）、腾讯（原题1/面灵12）、百度（面灵2）
- 代表问法：LRU 缓存（含 TTL、线程安全）
- Interview Q (EN)：Implement an LRU cache (with TTL / thread safety).
- 原始问法：
  - `EXP-005-Q02`（腾讯）LRU
  - `WEB-BYTE-015-Q01`（字节·改写）给 LRU 加入 TTL 后，过期清理与访问更新怎样协调？
  - `WEB-BYTE-031-Q01`（字节·改写）LRU 中的定时失效怎样影响数据结构选择？
  - `ML-BYTE-Q084`（字节·改写，1 篇，最近 2026-09）如何实现线程安全的 LRU 缓存
  - `ML-TX-Q237`（腾讯·改写，8 篇，最近 2026-11）LRU 缓存（O(1) get/put）
  - `ML-TX-Q243`（腾讯·改写，3 篇，最近 2026-09）LRU 变形：访问次数达到 k 才进入缓存（LRU-K）
  - `ML-TX-Q269`（腾讯·改写，1 篇，最近 2026-09）并发安全、自动淘汰最久未用项的分布式缓存
  - `ML-BD-Q197`（百度·改写，2 篇，最近 2026-09）LC 146 LRU 缓存（含 TTL）
  - `ML-BYTE-U21`（字节·改写，12-16 新增 1 篇，累计 8 篇，对应 `QB-BYTE-069`）LC 146 LRU 缓存
  - `QB-BYTE-069`（字节·改写，面灵 7 篇；平台跨公司考察 91 次，仅供参考）实现满足最近最少使用淘汰规则的 LRU 缓存。

<a id="al-linkedlist"></a>
### 链表基础：判环、倒数第 K 个、相交、设计链表

- 合计 21｜原题场次 0｜网页篇数 2｜面灵题次 19｜涉及公司：字节（网页2/面灵7）、腾讯（面灵11）、百度（面灵1）
- 代表问法：链表基础：判环、倒数第 K 个、相交、设计链表
- Interview Q (EN)：Linked list basics: cycle detection, k-th from end, intersection, design a linked list.
- 原始问法：
  - `WEB-BYTE-006-Q02`（字节·改写）实现链表时，应怎样系统验证边界操作？
  - `WEB-BYTE-060-Q02`（字节·改写）链表定位倒数节点时，如何验证快慢指针的边界？
  - `ML-BYTE-Q327`（字节·改写，1 篇，最近 2026-04）LC 160 相交链表
  - `ML-TX-Q238`（腾讯·改写，7 篇，最近 2026-06）删除链表倒数第 N 个节点（双指针/栈）
  - `ML-TX-Q252`（腾讯·改写，2 篇，最近 2026-05）判断链表是否有环
  - `ML-TX-Q276`（腾讯·改写，1 篇，最近 2026-06）删除链表中的某个节点
  - `ML-TX-Q284`（腾讯·改写，1 篇，最近 2026-05）链表的中间节点
  - `ML-BD-Q200`（百度·改写，1 篇，最近 2026-11）LC 141/142 环形链表及入环点
  - `QB-BYTE-063`（字节·改写，面灵 3 篇；平台跨公司考察 260 次，仅供参考）如何检测单链表中的环？
  - `QB-BYTE-067`（字节·改写，面灵 3 篇；平台跨公司考察 110 次，仅供参考）怎样在一次遍历中删除链表倒数第 N 个节点？

<a id="al-window"></a>
### 滑动窗口：无重复最长子串及变体

- 合计 19｜原题场次 0｜网页篇数 2｜面灵题次 17｜涉及公司：字节（网页2/面灵9）、腾讯（面灵6）、百度（面灵2）
- 代表问法：滑动窗口：无重复最长子串及变体
- Interview Q (EN)：LeetCode 3 and variants: longest substring with window constraints.
- 原始问法：
  - `WEB-BYTE-033-Q02`（字节·改写）允许有限重复的最长子串，窗口约束应怎样定义？
  - `WEB-BYTE-185-Q02`（字节·改写）无重复字符的最长子串，怎样维护窗口状态？
  - `ML-BYTE-Q307`（字节·改写，1 篇，最近 2026-11）LC 209 长度最小的子数组（滑动窗口）
  - `ML-BYTE-Q324`（字节·改写，1 篇，最近 2026-04）LC 567 字符串的排列（滑动窗口）
  - `ML-TX-Q240`（腾讯·改写，3 篇，最近 2026-12）LC 3 无重复字符的最长子串
  - `ML-TX-Q287`（腾讯·改写，1 篇，最近 2026-05）最大连续 1 的个数 II
  - `ML-TX-Q292`（腾讯·改写，1 篇，最近 2026-04）滑动窗口最大值
  - `ML-TX-Q305`（腾讯·改写，1 篇，最近 2026-03）滑动窗口算法题 + SQL 题
  - `ML-BD-Q196`（百度·改写，2 篇，最近 2026-09）LC 3 无重复字符的最长子串
  - `QB-BYTE-068`（字节·改写，面灵 7 篇；平台跨公司考察 92 次，仅供参考）求字符串中无重复字符的最长连续子串长度。
  - `QB-BYTE-066`（字节·改写，面灵 0 篇；平台跨公司考察 116 次，仅供参考）如何处理元素连续且互不重复的最长子数组问题？页面简记，输入输出要求待核对。

<a id="al-ds-basic"></a>
### 数据结构基础：数组/链表、栈/队列、二叉树、复杂度、BFS/DFS

- 合计 18｜原题场次 2｜网页篇数 0｜面灵题次 16｜涉及公司：字节（原题2/面灵10）、腾讯（面灵6）
- 代表问法：数据结构基础：数组/链表、栈/队列、二叉树、复杂度、BFS/DFS
- Interview Q (EN)：What are the common data structures and their time complexities?
- 原始问法：
  - `EXP-006-Q06`（字节）栈与队列在实际开发中的使用场景，请举例。
  - `EXP-006-Q07`（字节）栈的进出规则请详细解释：什么情况下入栈、什么情况下出栈。
  - `EXP-006-Q08`（字节）栈和队列的区别是什么？
  - `EXP-009-Q18`（字节）你知道常见的数据结构有哪些
  - `EXP-009-Q19`（字节）二叉树的应用场景是什么，时间复杂度是什么
  - `ML-BYTE-Q336`（字节·改写，2 篇，最近 2026-03）了解哪些数据结构？如何分类
  - `ML-BYTE-Q337`（字节·改写，1 篇，最近 2026-11）二叉树/BST 复杂度及如何防止退化
  - `ML-BYTE-Q338`（字节·改写，1 篇，最近 2026-11）BFS 与 DFS 是什么
  - `ML-BYTE-Q339`（字节·改写，1 篇，最近 2026-11）栈与队列的区别
  - `ML-BYTE-Q340`（字节·改写，1 篇，最近 2026-11）时间复杂度与空间复杂度
  - `ML-BYTE-Q341`（字节·改写，1 篇，最近 2026-11）什么是二分查找
  - `ML-BYTE-Q342`（字节·改写，1 篇，最近 2026-09）递归与非递归的区别及适用场景
  - `ML-TX-Q308`（腾讯·改写，3 篇，最近 2026-09）哈希冲突有哪些解决方法？开放寻址与拉链法怎么取舍
  - `ML-TX-Q311`（腾讯·改写，1 篇，最近 2026-06）动态规划在业务开发中的使用场景
  - `ML-TX-Q312`（腾讯·改写，1 篇，最近 2026-04）数组与链表、栈与队列的区别
  - `ML-TX-Q313`（腾讯·改写，1 篇，最近 2026-03）如何理解优先队列
  - `QB-BYTE-062`（字节·改写，面灵 2 篇；平台跨公司考察 365 次，仅供参考）数组和链表在访问、插入与删除上有什么差别？

<a id="al-topk"></a>
### Top K / 第 K 大 / 前 K 高频

- 合计 12｜原题场次 1｜网页篇数 3｜面灵题次 8｜涉及公司：字节（网页3/面灵3）、腾讯（原题1/面灵4）、百度（面灵1）
- 代表问法：Top K / 第 K 大 / 前 K 高频
- Interview Q (EN)：Top K / k-th largest / top K frequent elements.
- 原始问法：
  - `EXP-005-Q01`（腾讯）logn寻找 topK
  - `WEB-BYTE-002-Q01`（字节·改写）多个升序数组求整体最大 K 项，如何利用已有顺序？
  - `WEB-BYTE-006-Q01`（字节·改写）有序数组 Top K 的逐轮扫描方案如何优化？
  - `WEB-BYTE-146-Q01`（字节·改写）持续到达的数据中，Top K 接口应怎样维护有限状态？
  - `ML-BYTE-Q303`（字节·改写，1 篇，最近 2026-11）LC 215 数组中第 K 大的数（用堆）
  - `ML-BYTE-Q317`（字节·改写，1 篇，最近 2026-09）LC 347 前 K 个高频元素
  - `ML-TX-Q253`（腾讯·改写，2 篇，最近 2026-04）数组中第 K 个最大元素
  - `ML-TX-Q274`（腾讯·改写，1 篇，最近 2026-06）有序矩阵中第 K 小的元素
  - `ML-TX-Q299`（腾讯·改写，1 篇，最近 2026-03）LC 692 前 K 个高频单词
  - `ML-BD-Q209`（百度·改写，1 篇，最近 2026-09）LC 347 Top-K 高频元素
  - `ML-BYTE-U23`（字节·改写，12-16 新增 1 篇，累计 2 篇，对应 `ML-BYTE-Q303`）LC 215 数组中第 K 大的数（用堆）

<a id="al-reverse-list"></a>
### LC 206 反转链表（递归 + 迭代）

- 合计 11｜原题场次 1｜网页篇数 0｜面灵题次 10｜涉及公司：字节（面灵3）、腾讯（面灵5）、百度（面灵2）、未注明（原题1）
- 代表问法：LC 206 反转链表（递归 + 迭代）
- Interview Q (EN)：LeetCode 206: Reverse Linked List, recursive and iterative.
- 原始问法：
  - `EXP-012-Q15`（未注明）手撕算法：反转链表，并要求讲清递归和迭代两种写法的时间空间复杂度
  - `ML-BYTE-Q289`（字节·改写，2 篇，最近 2026-11）LC 206 反转链表
  - `ML-TX-Q241`（腾讯·改写，3 篇，最近 2026-11）链表前后半段分别反转（对折链表）
  - `ML-TX-Q251`（腾讯·改写，2 篇，最近 2026-05）反转链表
  - `ML-BD-Q194`（百度·改写，2 篇，最近 2026-10）LC 206 反转链表
  - `ML-BYTE-U22`（字节·改写，12-16 新增 1 篇，累计 3 篇，对应 `ML-BYTE-Q289`）LC 206 反转链表

<a id="al-sort"></a>
### 排序算法与快排

- 合计 11｜原题场次 0｜网页篇数 0｜面灵题次 11｜涉及公司：字节（面灵3）、腾讯（面灵4）、百度（面灵4）
- 代表问法：排序算法与快排
- Interview Q (EN)：Common sorting algorithms; quicksort pitfalls and pivot choice.
- 原始问法：
  - `ML-BYTE-Q302`（字节·改写，1 篇，最近 2026-11）手写快速排序（LC 912）
  - `ML-BYTE-Q335`（字节·改写，2 篇，最近 2026-11）常见排序算法与选型；快排缺点与基准值优化
  - `ML-TX-Q267`（腾讯·改写，1 篇，最近 2026-09）原地归并排序
  - `ML-TX-Q306`（腾讯·改写，1 篇，最近 2026-03）手写一个常用排序算法
  - `ML-TX-Q310`（腾讯·改写，2 篇，最近 2026-09）常见排序算法及复杂度、稳定性（快排、堆排、归并）
  - `ML-BD-Q198`（百度·改写，1 篇，最近 2026-12）堆排序（自选题）
  - `ML-BD-Q226`（百度·改写，1 篇，最近 2026-03）快速排序
  - `ML-BD-Q227`（百度·改写，2 篇，最近 2026-10）常见排序算法与快排原理

<a id="al-levelorder"></a>
### 二叉树层序遍历 / 右视图

- 合计 10｜原题场次 1｜网页篇数 1｜面灵题次 8｜涉及公司：字节（原题1/网页1/面灵5）、腾讯（面灵2）、百度（面灵1）
- 代表问法：二叉树层序遍历 / 右视图
- Interview Q (EN)：LeetCode 102/199: Binary Tree Level Order Traversal / Right Side View.
- 原始问法：
  - `EXP-011-Q46`（字节）二叉树的层序遍历如何实现？
  - `WEB-BYTE-129-Q02`（字节·改写）二叉树右侧可见节点应怎样遍历并构造测试？
  - `ML-BYTE-Q277`（字节·改写，5 篇，最近 2026-10）LC 102 二叉树层序遍历
  - `ML-TX-Q275`（腾讯·改写，1 篇，最近 2026-06）二叉树右视图
  - `ML-TX-Q282`（腾讯·改写，1 篇，最近 2026-05）树的层序遍历（BFS）
  - `ML-BD-Q224`（百度·改写，1 篇，最近 2026-06）LC 102 二叉树层序遍历

<a id="al-reverse-k"></a>
### K 个一组翻转链表（LC 25）

- 合计 10｜原题场次 1｜网页篇数 1｜面灵题次 8｜涉及公司：字节（原题1/网页1/面灵7）、百度（面灵1）
- 代表问法：K 个一组翻转链表（LC 25）
- Interview Q (EN)：LeetCode 25: Reverse Nodes in k-Group.
- 原始问法：
  - `EXP-007-Q26`（字节）如何实现链表每 K 个节点一组翻转，并保持最后不足 K 个节点的部分不变？
  - `WEB-BYTE-164-Q01`（字节·改写）从链表尾端划分 K 个节点一组时，反转范围怎样确定？
  - `ML-BD-Q207`（百度·改写，1 篇，最近 2026-09）LC 25 K 个一组翻转链表
  - `QB-BYTE-070`（字节·改写，面灵 7 篇；平台跨公司考察 77 次，仅供参考）怎样每 K 个节点反转一次链表？

<a id="al-rbtree"></a>
### 红黑树：规则、复杂度、与哈希表/AVL 的取舍

- 合计 9｜原题场次 1｜网页篇数 0｜面灵题次 8｜涉及公司：字节（面灵2）、腾讯（原题1/面灵3）、百度（面灵3）
- 代表问法：红黑树：规则、复杂度、与哈希表/AVL 的取舍
- Interview Q (EN)：Red-black tree rules and complexity; when to use it over a hash table or AVL tree.
- 原始问法：
  - `EXP-005-Q04`（腾讯）哈希表和红黑树有什么区别，什么时候应该使用哪一种
  - `EXP-005-Q05`（腾讯）红黑树的时间复杂度
  - `EXP-005-Q06`（腾讯）红黑树的构建规则
  - `ML-BYTE-Q334`（字节·改写，2 篇，最近 2026-11）红黑树原理，与 AVL（完全平衡树）的区别
  - `ML-TX-Q309`（腾讯·改写，3 篇，最近 2026-09）红黑树的结构、性质与解决什么问题
  - `ML-BD-Q188`（百度·改写，2 篇，最近 2026-10）红黑树原理与平衡方式
  - `ML-BD-Q189`（百度·改写，1 篇，最近 2026-09）红黑树与跳表的区别

<a id="al-merge-list"></a>
### 合并有序链表（LC 21 / 23）

- 合计 8｜原题场次 0｜网页篇数 1｜面灵题次 7｜涉及公司：字节（网页1/面灵2）、腾讯（面灵2）、百度（面灵3）
- 代表问法：合并有序链表（LC 21 / 23）
- Interview Q (EN)：LeetCode 21/23: Merge Two / K Sorted Lists.
- 原始问法：
  - `WEB-BYTE-142-Q02`（字节·改写）多路有序链表怎样合并，并分析成本？
  - `ML-BYTE-Q294`（字节·改写，2 篇，最近 2026-09）LC 23 合并 K 个有序链表
  - `ML-TX-Q254`（腾讯·改写，2 篇，最近 2026-04）合并 K 个升序链表
  - `ML-BD-Q195`（百度·改写，2 篇，最近 2026-10）LC 23 合并 K 个有序链表/数组
  - `ML-BD-Q199`（百度·改写，1 篇，最近 2026-11）LC 21 合并两个有序链表
  - `QB-BYTE-065`（字节·改写，面灵 0 篇；平台跨公司考察 133 次，仅供参考）如何将两个有序单链表合并？

<a id="al-maxsub"></a>
### 最大子数组和 / 乘积最大子数组（LC 53 / 152）

- 合计 8｜原题场次 1｜网页篇数 1｜面灵题次 6｜涉及公司：字节（网页1/面灵5）、腾讯（面灵1）、未注明（原题1）
- 代表问法：最大子数组和 / 乘积最大子数组（LC 53 / 152）
- Interview Q (EN)：LeetCode 53/152: Maximum Subarray Sum / Product.
- 原始问法：
  - `EXP-002-Q25`（未注明）最大连续子数组和：讲解解题思路和时间复杂度。
  - `WEB-BYTE-030-Q01`（字节·改写）最大连续区间和问题如何用线性扫描解决？
  - `ML-BYTE-Q281`（字节·改写，3 篇，最近 2026-11）LC 53 最大子数组和
  - `ML-BYTE-Q288`（字节·改写，2 篇，最近 2026-11）LC 152 乘积最大子数组
  - `ML-TX-Q290`（腾讯·改写，1 篇，最近 2026-04）最大子数组和

<a id="al-permutation"></a>
### 全排列 / 第 k 个排列 / 分割回文串（回溯）

- 合计 7｜原题场次 0｜网页篇数 1｜面灵题次 6｜涉及公司：字节（网页1/面灵3）、腾讯（面灵2）、百度（面灵1）
- 代表问法：全排列 / 第 k 个排列 / 分割回文串（回溯）
- Interview Q (EN)：Permutations / k-th permutation / palindrome partitioning (backtracking).
- 原始问法：
  - `WEB-BYTE-030-Q02`（字节·改写）生成全排列时，怎样安排递归状态与回溯？
  - `ML-BYTE-Q304`（字节·改写，1 篇，最近 2026-11）LC 46 全排列
  - `ML-BYTE-Q329`（字节·改写，1 篇，最近 2026-04）LC 60 第 k 个排列
  - `ML-BYTE-Q330`（字节·改写，1 篇，最近 2026-03）LC 131 分割回文串（回溯）
  - `ML-TX-Q245`（腾讯·改写，2 篇，最近 2026-11）全排列 / 全排列 II
  - `ML-BD-Q225`（百度·改写，1 篇，最近 2026-04）LC 46 全排列

<a id="al-unknown"></a>
### 题目未公开的现场算法题

- 合计 7｜原题场次 0｜网页篇数 0｜面灵题次 7｜涉及公司：字节（面灵6）、腾讯（面灵1）
- 代表问法：题目未公开的现场算法题
- Interview Q (EN)：(On-site algorithm problems whose statements were not disclosed.)
- 原始问法：
  - `ML-BYTE-Q333`（字节·改写，6 篇，最近 2026-12）题目未公开的现场算法题（回溯剪枝、前缀和+DP、Hot100 等）
  - `ML-TX-Q280`（腾讯·改写，1 篇，最近 2026-06）实现字符串相关接口（原文未写明具体函数）

<a id="al-stack-queue"></a>
### 用栈实现队列 / 最小(大)栈

- 合计 6｜原题场次 0｜网页篇数 0｜面灵题次 6｜涉及公司：字节（面灵5）、腾讯（面灵1）
- 代表问法：用栈实现队列 / 最小(大)栈
- Interview Q (EN)：Implement a queue with two stacks / a max-stack.
- 原始问法：
  - `ML-BYTE-Q280`（字节·改写，3 篇，最近 2026-11）LC 232 用两个栈实现队列
  - `ML-BYTE-Q297`（字节·改写，2 篇，最近 2026-04）实现栈：数组实现 / O(1) 取最大值（类 LC 155）
  - `ML-TX-Q273`（腾讯·改写，1 篇，最近 2026-09）用两个队列实现栈

<a id="al-island"></a>
### LC 200 岛屿数量

- 合计 6｜原题场次 0｜网页篇数 0｜面灵题次 6｜涉及公司：字节（面灵6）
- 代表问法：LC 200 岛屿数量
- Interview Q (EN)：LeetCode 200: Number of Islands.
- 原始问法：
  - `ML-BYTE-Q276`（字节·改写，6 篇，最近 2026-10）LC 200 岛屿数量

<a id="al-graph"></a>
### 有向图判环 / 服务循环依赖检测

- 合计 5｜原题场次 0｜网页篇数 1｜面灵题次 4｜涉及公司：字节（网页1/面灵2）、腾讯（面灵1）、百度（面灵1）
- 代表问法：有向图判环 / 服务循环依赖检测
- Interview Q (EN)：Detect a cycle in a directed graph (e.g. service dependency cycle).
- 原始问法：
  - `WEB-BYTE-087-Q02`（字节·改写）有向图判环怎样选择遍历状态或拓扑方法？
  - `ML-BYTE-Q292`（字节·改写，2 篇，最近 2026-10）图判环 / 检测服务间循环依赖
  - `ML-TX-Q263`（腾讯·改写，1 篇，最近 2026-10）课程表变体：输出所有拓扑序列
  - `ML-BD-Q211`（百度·改写，1 篇，最近 2026-09）LC 207 判断有向图是否有环

<a id="al-rob"></a>
### LC 198 打家劫舍

- 合计 5｜原题场次 1｜网页篇数 0｜面灵题次 4｜涉及公司：字节（面灵3）、腾讯（面灵1）、未注明（原题1）
- 代表问法：LC 198 打家劫舍
- Interview Q (EN)：LeetCode 198: House Robber.
- 原始问法：
  - `EXP-001-Q29`（未注明）LeetCode 198 打家劫舍：给定一排房子，每个房子有对应的配送报酬，相邻房子不能在同一天配送，求一天内能够获得的最大报酬。
  - `ML-BYTE-Q283`（字节·改写，3 篇，最近 2026-10）LC 198 打家劫舍
  - `ML-TX-Q277`（腾讯·改写，1 篇，最近 2026-06）打家劫舍

<a id="al-lcs"></a>
### 最长公共子序列 / 子串（输出具体序列）

- 合计 5｜原题场次 0｜网页篇数 2｜面灵题次 3｜涉及公司：字节（网页2/面灵3）
- 代表问法：最长公共子序列 / 子串（输出具体序列）
- Interview Q (EN)：Longest Common Subsequence / Substring, and return the actual sequence.
- 原始问法：
  - `WEB-BYTE-002-Q02`（字节·改写）LCS 除求长度外，如何还原一组合法序列？
  - `WEB-BYTE-145-Q02`（字节·改写）最长公共子串如何同时得到长度与具体结果？
  - `ML-BYTE-Q295`（字节·改写，2 篇，最近 2026-08）最长公共子串并返回子串
  - `ML-BYTE-Q328`（字节·改写，1 篇，最近 2026-04）LC 1143 最长公共子序列（输出序列）

<a id="al-maxnum"></a>
### 用给定数字组成 ≤ n 的最大数（类 LC 902）

- 合计 5｜原题场次 0｜网页篇数 1｜面灵题次 4｜涉及公司：字节（网页1/面灵4）
- 代表问法：用给定数字组成 ≤ n 的最大数（类 LC 902）
- Interview Q (EN)：Form the largest number ≤ n from a digit set.
- 原始问法：
  - `WEB-BYTE-078-Q02`（字节·改写）给定数字集合组成受上界限制的最大数，应怎样搜索？
  - `ML-BYTE-Q278`（字节·改写，4 篇，最近 2026-12）用数组中的数字组成 ≤ n 的最大数（类 LC 902）

<a id="al-stock"></a>
### 买卖股票系列（LC 121 / 123 / 188）

- 合计 5｜原题场次 0｜网页篇数 2｜面灵题次 3｜涉及公司：字节（网页2/面灵3）
- 代表问法：买卖股票系列（LC 121 / 123 / 188）
- Interview Q (EN)：Best Time to Buy and Sell Stock series.
- 原始问法：
  - `WEB-BYTE-103-Q01`（字节·改写）多种交易次数约束下，股票收益问题怎样统一建模？
  - `WEB-BYTE-165-Q02`（字节·改写）股票一次与两次交易限制如何改变动态规划状态？
  - `ML-BYTE-Q285`（字节·改写，3 篇，最近 2026-09）LC 121 买卖股票的最佳时机（系列）

<a id="al-bracket"></a>
### 括号类：有效括号 / 最长有效括号 / 括号生成

- 合计 4｜原题场次 1｜网页篇数 0｜面灵题次 3｜涉及公司：字节（原题1/面灵2）、腾讯（面灵1）
- 代表问法：括号类：有效括号 / 最长有效括号 / 括号生成
- Interview Q (EN)：Valid Parentheses / Longest Valid Parentheses / Generate Parentheses.
- 原始问法：
  - `EXP-006-Q01`（字节）现场算法题：候选人选择括号匹配，先明确边界条件再实现。
  - `ML-BYTE-Q308`（字节·改写，1 篇，最近 2026-10）LC 32 最长有效括号
  - `ML-BYTE-Q316`（字节·改写，1 篇，最近 2026-09）LC 22 括号生成
  - `ML-TX-Q293`（腾讯·改写，1 篇，最近 2026-04）LC 20 有效的括号

<a id="al-dp-grid"></a>
### 网格路径计数（LC 62 不同路径）

- 合计 4｜原题场次 0｜网页篇数 1｜面灵题次 3｜涉及公司：字节（网页1/面灵1）、腾讯（面灵2）
- 代表问法：网格路径计数（LC 62 不同路径）
- Interview Q (EN)：LeetCode 62: Unique Paths.
- 原始问法：
  - `WEB-BYTE-175-Q02`（字节·改写）网格路径计数应怎样定义状态、递推与边界？
  - `ML-BYTE-Q326`（字节·改写，1 篇，最近 2026-04）LC 62 不同路径
  - `ML-TX-Q250`（腾讯·改写，2 篇，最近 2026-05）LC 64 最小路径和

<a id="al-hyperop"></a>
### 超运算 / 大数字符串模拟

- 合计 4｜原题场次 0｜网页篇数 1｜面灵题次 3｜涉及公司：字节（网页1/面灵2）、腾讯（面灵1）
- 代表问法：超运算 / 大数字符串模拟
- Interview Q (EN)：Implement hyperoperation (big-number string simulation).
- 原始问法：
  - `WEB-BYTE-125-Q02`（字节·改写）题意不完整的运算题，编码前应先澄清哪些约束？
  - `ML-BYTE-Q291`（字节·改写，2 篇，最近 2026-10）手撕超运算（大数字符串模拟）
  - `ML-TX-Q262`（腾讯·改写，1 篇，最近 2026-10）字符串相加

<a id="al-lis"></a>
### LC 300 最长递增子序列

- 合计 4｜原题场次 0｜网页篇数 0｜面灵题次 4｜涉及公司：字节（面灵3）、百度（面灵1）
- 代表问法：LC 300 最长递增子序列
- Interview Q (EN)：LeetCode 300: Longest Increasing Subsequence.
- 原始问法：
  - `ML-BYTE-Q286`（字节·改写，3 篇，最近 2026-06）LC 300 最长递增子序列
  - `ML-BD-Q219`（百度·改写，1 篇，最近 2026-08）LC 300 最长递增子序列

<a id="al-logcount"></a>
### 日志 / 数组频次统计（O(n)）

- 合计 4｜原题场次 0｜网页篇数 1｜面灵题次 3｜涉及公司：字节（网页1/面灵2）、腾讯（面灵1）
- 代表问法：日志 / 数组频次统计（O(n)）
- Interview Q (EN)：Count frequencies in a log or array in O(n).
- 原始问法：
  - `WEB-BYTE-147-Q02`（字节·改写）日志频次统计怎样避免平方级遍历？
  - `ML-BYTE-Q322`（字节·改写，1 篇，最近 2026-07）日志出现次数统计，要求 O(n)
  - `ML-BYTE-Q332`（字节·改写，1 篇，最近 2026-03）无序数组频率统计（O(n) 时间 / O(1) 空间）
  - `ML-TX-Q288`（腾讯·改写，1 篇，最近 2026-05）提取日志第 n 列并排序、去重

<a id="al-num2str"></a>
### 数字与字符串互转（符号、小数）

- 合计 4｜原题场次 0｜网页篇数 1｜面灵题次 3｜涉及公司：字节（网页1/面灵2）、腾讯（面灵1）
- 代表问法：数字与字符串互转（符号、小数）
- Interview Q (EN)：Convert numbers to/from strings, handling signs and decimals.
- 原始问法：
  - `WEB-BYTE-075-Q02`（字节·改写）数字转字符串实现应覆盖哪些符号与小数情况？
  - `ML-BYTE-Q293`（字节·改写，2 篇，最近 2026-10）数字与字符串互转（含正负号、小数点）
  - `ML-TX-Q270`（腾讯·改写，1 篇，最近 2026-09）string 与十六进制字符串互转

<a id="al-subtree"></a>
### 树的子结构（剑指 26）

- 合计 3｜原题场次 1｜网页篇数 1｜面灵题次 1｜涉及公司：字节（原题1/网页1/面灵1）
- 代表问法：树的子结构（剑指 26）
- Interview Q (EN)：Check whether one tree is a substructure of another.
- 原始问法：
  - `EXP-014-Q17`（字节）手撕并口述思路：树的子结构（ACM 模式，要手动建树）
  - `WEB-BYTE-071-Q02`（字节·改写）判断一棵树是否为另一棵树的子结构，应怎样递归？
  - `ML-BYTE-Q311`（字节·改写，1 篇，最近 2026-10）剑指 26 树的子结构

<a id="al-addtwo"></a>
### LC 2 / 445 两数相加

- 合计 3｜原题场次 0｜网页篇数 0｜面灵题次 3｜涉及公司：字节（面灵3）
- 代表问法：LC 2 / 445 两数相加
- Interview Q (EN)：LeetCode 2/445: Add Two Numbers.
- 原始问法：
  - `ML-BYTE-Q282`（字节·改写，3 篇，最近 2026-11）LC 2 / LC 445 两数相加（含 II）

<a id="al-lca"></a>
### LC 236 二叉树最近公共祖先

- 合计 3｜原题场次 0｜网页篇数 0｜面灵题次 3｜涉及公司：字节（面灵3）
- 代表问法：LC 236 二叉树最近公共祖先
- Interview Q (EN)：LeetCode 236: Lowest Common Ancestor of a Binary Tree.
- 原始问法：
  - `ML-BYTE-Q279`（字节·改写，3 篇，最近 2026-12）LC 236 二叉树的最近公共祖先

<a id="al-other-ml-byte-q284"></a>
### LC 31 下一个排列

- 合计 3｜原题场次 0｜网页篇数 0｜面灵题次 3｜涉及公司：字节（面灵3）
- 原始问法：
  - `ML-BYTE-Q284`（字节·改写，3 篇，最近 2026-10）LC 31 下一个排列

<a id="al-other-ml-tx-q242"></a>
### 找数组中重复的元素 / 数组去重

- 合计 3｜原题场次 0｜网页篇数 0｜面灵题次 3｜涉及公司：腾讯（面灵3）
- 原始问法：
  - `ML-TX-Q242`（腾讯·改写，3 篇，最近 2026-11）找数组中重复的元素 / 数组去重

<a id="al-merge-array"></a>
### LC 88 合并两个有序数组

- 合计 2｜原题场次 1｜网页篇数 0｜面灵题次 1｜涉及公司：字节（原题1）、腾讯（面灵1）
- 代表问法：LC 88 合并两个有序数组
- Interview Q (EN)：LeetCode 88: Merge Sorted Array.
- 原始问法：
  - `EXP-003-Q12`（字节）力扣合并两个有序数组，固定输入
  - `ML-TX-Q301`（腾讯·改写，1 篇，最近 2026-03）合并两个有序数组（O(1) 额外空间）
  - `QB-BYTE-064`（字节·改写，面灵 0 篇；平台跨公司考察 156 次，仅供参考）如何把两个有序数组合成一个有序序列？

<a id="al-trap"></a>
### LC 42 接雨水

- 合计 2｜原题场次 0｜网页篇数 1｜面灵题次 1｜涉及公司：字节（网页1）、百度（面灵1）
- 代表问法：LC 42 接雨水
- Interview Q (EN)：LeetCode 42: Trapping Rain Water.
- 原始问法：
  - `WEB-BYTE-048-Q02`（字节·改写）接雨水算法如何说明状态、复杂度与边界？
  - `ML-BD-Q220`（百度·改写，1 篇，最近 2026-08）LC 42 接雨水

<a id="al-majority"></a>
### LC 169 多数元素

- 合计 2｜原题场次 1｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）、未注明（原题1）
- 代表问法：LC 169 多数元素
- Interview Q (EN)：LeetCode 169: Majority Element.
- 原始问法：
  - `EXP-004-Q27`（未注明）寻找多数元素（easy）（hot100 技巧模块的题目）
  - `ML-BYTE-Q306`（字节·改写，1 篇，最近 2026-11）LC 169 多数元素（Boyer-Moore 投票）

<a id="al-binsearch"></a>
### 旋转排序数组二分（LC 33 / 153）

- 合计 2｜原题场次 0｜网页篇数 0｜面灵题次 2｜涉及公司：字节（面灵2）
- 代表问法：旋转排序数组二分（LC 33 / 153）
- Interview Q (EN)：LeetCode 33/153: Binary search in a rotated sorted array.
- 原始问法：
  - `ML-BYTE-Q290`（字节·改写，2 篇，最近 2026-11）旋转排序数组：LC 33 搜索 / LC 153 找最小值

<a id="al-kth"></a>
### 两个降序数组找第 K 大（LC 4 变体）

- 合计 2｜原题场次 0｜网页篇数 1｜面灵题次 1｜涉及公司：字节（网页1/面灵1）
- 代表问法：两个降序数组找第 K 大（LC 4 变体）
- Interview Q (EN)：Find the k-th largest element across two sorted arrays in O(log n).
- 原始问法：
  - `WEB-BYTE-032-Q02`（字节·改写）两个降序数组求第 K 大，怎样比较不同复杂度方案？
  - `ML-BYTE-Q305`（字节·改写，1 篇，最近 2026-11）两个降序数组找第 k 大，要求 O(log n)（LC 4 变体）

<a id="al-other-ml-byte-q287"></a>
### 质数：LC 204 计数质数 / 求第 n 个素数

- 合计 2｜原题场次 0｜网页篇数 0｜面灵题次 2｜涉及公司：字节（面灵2）
- 原始问法：
  - `ML-BYTE-Q287`（字节·改写，2 篇，最近 2026-12）质数：LC 204 计数质数 / 求第 n 个素数

<a id="al-other-ml-byte-q296"></a>
### LC 437 路径总和 III

- 合计 2｜原题场次 0｜网页篇数 0｜面灵题次 2｜涉及公司：字节（面灵2）
- 原始问法：
  - `ML-BYTE-Q296`（字节·改写，2 篇，最近 2026-05）LC 437 路径总和 III

<a id="al-other-ml-tx-q244"></a>
### 大数相乘（LC 43 字符串相乘）

- 合计 2｜原题场次 0｜网页篇数 0｜面灵题次 2｜涉及公司：腾讯（面灵2）
- 原始问法：
  - `ML-TX-Q244`（腾讯·改写，2 篇，最近 2026-12）大数相乘（LC 43 字符串相乘）

<a id="al-other-ml-tx-q246"></a>
### IP 地址（加端口）转无符号整数

- 合计 2｜原题场次 0｜网页篇数 0｜面灵题次 2｜涉及公司：腾讯（面灵2）
- 原始问法：
  - `ML-TX-Q246`（腾讯·改写，2 篇，最近 2026-10）IP 地址（加端口）转无符号整数

<a id="al-other-ml-tx-q247"></a>
### 用随机数等概率抽样（rand16 从 30 万人中抽 1 万、rand5 实现 …

- 合计 2｜原题场次 0｜网页篇数 0｜面灵题次 2｜涉及公司：腾讯（面灵2）
- 原始问法：
  - `ML-TX-Q247`（腾讯·改写，2 篇，最近 2026-10）用随机数等概率抽样（rand16 从 30 万人中抽 1 万、rand5 实现 rand7）

<a id="al-other-ml-tx-q249"></a>
### KMP / 字符串匹配

- 合计 2｜原题场次 0｜网页篇数 0｜面灵题次 2｜涉及公司：腾讯（面灵2）
- 原始问法：
  - `ML-TX-Q249`（腾讯·改写，2 篇，最近 2026-06）KMP / 字符串匹配

<a id="al-shuffle"></a>
### 不调库实现洗牌（Fisher-Yates）

- 合计 2｜原题场次 0｜网页篇数 1｜面灵题次 1｜涉及公司：字节（网页1/面灵1）
- 代表问法：不调库实现洗牌（Fisher-Yates）
- Interview Q (EN)：Implement a random shuffle without library calls (Fisher-Yates).
- 原始问法：
  - `WEB-BYTE-129-Q01`（字节·改写）不调用现成函数时，怎样实现并验证随机洗牌？
  - `ML-BYTE-Q315`（字节·改写，1 篇，最近 2026-09）不调用库函数实现 Shuffle（Fisher-Yates）

<a id="al-other-exp-009-q25"></a>
### 一个非 hot100 哈希表相关的

- 合计 1｜原题场次 1｜网页篇数 0｜面灵题次 0｜涉及公司：字节（原题1）
- 原始问法：
  - `EXP-009-Q25`（字节）一个非 hot100 哈希表相关的

<a id="al-other-ml-bd-q201"></a>
### 数组中 3 个数只出现一次、其余出现两次，找出这 3 个数

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q201`（百度·改写，1 篇，最近 2026-11）数组中 3 个数只出现一次、其余出现两次，找出这 3 个数

<a id="al-other-ml-bd-q202"></a>
### 微信红包随机分配算法（每人概率均等）

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q202`（百度·改写，1 篇，最近 2026-11）微信红包随机分配算法（每人概率均等）

<a id="al-other-ml-bd-q203"></a>
### LC 24 两两交换链表节点

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q203`（百度·改写，1 篇，最近 2026-10）LC 24 两两交换链表节点

<a id="al-other-ml-bd-q204"></a>
### LC 15 三数之和

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q204`（百度·改写，1 篇，最近 2026-10）LC 15 三数之和

<a id="al-other-ml-bd-q205"></a>
### 二分查找

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q205`（百度·改写，1 篇，最近 2026-10）二分查找

<a id="al-other-ml-bd-q208"></a>
### 有序数组中统计 k 出现的次数（LC 34）

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q208`（百度·改写，1 篇，最近 2026-09）有序数组中统计 k 出现的次数（LC 34）

<a id="al-other-ml-bd-q210"></a>
### LC 54 螺旋矩阵（变体：反向）

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q210`（百度·改写，1 篇，最近 2026-09）LC 54 螺旋矩阵（变体：反向）

<a id="al-other-ml-bd-q212"></a>
### 马走日最短步数（BFS）

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q212`（百度·改写，1 篇，最近 2026-09）马走日最短步数（BFS）

<a id="al-other-ml-bd-q213"></a>
### 3 个协程交替打印 1 到 100

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q213`（百度·改写，1 篇，最近 2026-09）3 个协程交替打印 1 到 100

<a id="al-other-ml-bd-q214"></a>
### 用条件变量实现线程安全的生产者-消费者队列

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q214`（百度·改写，1 篇，最近 2026-09）用条件变量实现线程安全的生产者-消费者队列

<a id="al-other-ml-bd-q215"></a>
### 笔试：反复删除相邻 01/10 能否清空二进制串

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q215`（百度·改写，1 篇，最近 2026-09）笔试：反复删除相邻 01/10 能否清空二进制串

<a id="al-other-ml-bd-q216"></a>
### 笔试：矩阵中被城墙完全围住的村庄数

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q216`（百度·改写，1 篇，最近 2026-09）笔试：矩阵中被城墙完全围住的村庄数

<a id="al-other-ml-bd-q217"></a>
### 笔试：B 进制第 K 个长度为 L 的回文串

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q217`（百度·改写，1 篇，最近 2026-09）笔试：B 进制第 K 个长度为 L 的回文串

<a id="al-other-ml-bd-q218"></a>
### 笔试：至多升级 K 条边的最大瓶颈带宽

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q218`（百度·改写，1 篇，最近 2026-09）笔试：至多升级 K 条边的最大瓶颈带宽

<a id="al-other-ml-bd-q221"></a>
### 求正整数二进制中 1 的个数

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q221`（百度·改写，1 篇，最近 2026-08）求正整数二进制中 1 的个数

<a id="al-other-ml-bd-q223"></a>
### 块存储中实现 read(offset, length)（C++）

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q223`（百度·改写，1 篇，最近 2026-08）块存储中实现 read(offset, length)（C++）

<a id="al-other-ml-byte-q298"></a>
### LC 3195 包含所有 1 的最小面积矩形

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q298`（字节·改写，1 篇，最近 2026-12）LC 3195 包含所有 1 的最小面积矩形

<a id="al-other-ml-byte-q299"></a>
### LC 108 有序数组转高度平衡 BST

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q299`（字节·改写，1 篇，最近 2026-12）LC 108 有序数组转高度平衡 BST

<a id="al-other-ml-byte-q300"></a>
### LC 543 二叉树的直径

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q300`（字节·改写，1 篇，最近 2026-12）LC 543 二叉树的直径

<a id="al-other-ml-byte-q301"></a>
### LC 45 跳跃游戏 II

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q301`（字节·改写，1 篇，最近 2026-12）LC 45 跳跃游戏 II

<a id="al-other-ml-byte-q309"></a>
### LC 253 会议室 II

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q309`（字节·改写，1 篇，最近 2026-10）LC 253 会议室 II

<a id="al-other-ml-byte-q310"></a>
### LC 867 矩阵转置

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q310`（字节·改写，1 篇，最近 2026-10）LC 867 矩阵转置

<a id="al-other-ml-byte-q312"></a>
### LC 5 变形：输出所有最长回文子串

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q312`（字节·改写，1 篇，最近 2026-10）LC 5 变形：输出所有最长回文子串

<a id="al-other-ml-byte-q313"></a>
### LC 127 单词接龙

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q313`（字节·改写，1 篇，最近 2026-10）LC 127 单词接龙

<a id="al-other-ml-byte-q314"></a>
### LC 287 寻找重复数

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q314`（字节·改写，1 篇，最近 2026-10）LC 287 寻找重复数

<a id="al-other-ml-byte-q318"></a>
### 求二叉树的第二大节点

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q318`（字节·改写，1 篇，最近 2026-09）求二叉树的第二大节点

<a id="al-other-ml-byte-q319"></a>
### LC 221 最大正方形

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q319`（字节·改写，1 篇，最近 2026-09）LC 221 最大正方形

<a id="al-other-ml-byte-q320"></a>
### 十六进制大数相乘

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q320`（字节·改写，1 篇，最近 2026-09）十六进制大数相乘

<a id="al-other-ml-byte-q325"></a>
### LC 739 每日温度 / 下一个更大元素（单调栈）

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q325`（字节·改写，1 篇，最近 2026-04）LC 739 每日温度 / 下一个更大元素（单调栈）

<a id="al-other-ml-byte-q331"></a>
### 用 rand10 实现 rand7（类 LC 470）

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q331`（字节·改写，1 篇，最近 2026-03）用 rand10 实现 rand7（类 LC 470）

<a id="al-other-ml-byte-u24"></a>
### LC 5 变形：输出所有最长回文子串

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-U24`（字节·改写，12-16 新增 1 篇，累计 2 篇，对应 `ML-BYTE-Q312`）LC 5 变形：输出所有最长回文子串

<a id="al-other-ml-tx-q255"></a>
### 可被三整除的最大和

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q255`（腾讯·改写，1 篇，最近 2026-11）可被三整除的最大和

<a id="al-other-ml-tx-q256"></a>
### 字符串压缩与解压（aaabbbc→a3b3c）

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q256`（腾讯·改写，1 篇，最近 2026-10）字符串压缩与解压（aaabbbc→a3b3c）

<a id="al-other-ml-tx-q257"></a>
### 两个线程交替打印奇偶数

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q257`（腾讯·改写，1 篇，最近 2026-10）两个线程交替打印奇偶数

<a id="al-other-ml-tx-q258"></a>
### 文件读写与 HTTP 请求解析小题（写文件再读取求和、请求 URL 解析 JSO…

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q258`（腾讯·改写，1 篇，最近 2026-10）文件读写与 HTTP 请求解析小题（写文件再读取求和、请求 URL 解析 JSON 字段求和）

<a id="al-other-ml-tx-q259"></a>
### 矩阵对角线 Z 字形遍历

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q259`（腾讯·改写，1 篇，最近 2026-10）矩阵对角线 Z 字形遍历

<a id="al-other-ml-tx-q260"></a>
### 人口最多的年份（差分数组）

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q260`（腾讯·改写，1 篇，最近 2026-10）人口最多的年份（差分数组）

<a id="al-other-ml-tx-q261"></a>
### 每日温度（单调栈）

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q261`（腾讯·改写，1 篇，最近 2026-10）每日温度（单调栈）

<a id="al-other-ml-tx-q264"></a>
### 字符串解码变体（额外处理 \| 分隔符）

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q264`（腾讯·改写，1 篇，最近 2026-10）字符串解码变体（额外处理 \| 分隔符）

<a id="al-other-ml-tx-q265"></a>
### 快速幂取模（O(log n)）

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q265`（腾讯·改写，1 篇，最近 2026-09）快速幂取模（O(log n)）

<a id="al-other-ml-tx-q266"></a>
### N 个有序数组多路归并（堆里只放 N 个头元素）

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q266`（腾讯·改写，1 篇，最近 2026-09）N 个有序数组多路归并（堆里只放 N 个头元素）

<a id="al-other-ml-tx-q268"></a>
### 实现 BitMap 的 Get/Set/Delete

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q268`（腾讯·改写，1 篇，最近 2026-09）实现 BitMap 的 Get/Set/Delete

<a id="al-other-ml-tx-q271"></a>
### 有序数组中查找 target 的第一个和最后一个位置

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q271`（腾讯·改写，1 篇，最近 2026-09）有序数组中查找 target 的第一个和最后一个位置

<a id="al-other-ml-tx-q272"></a>
### 二叉树的最大路径和

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q272`（腾讯·改写，1 篇，最近 2026-09）二叉树的最大路径和

<a id="al-other-ml-tx-q278"></a>
### 数组中只出现一次的数（其余出现 k 次）

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q278`（腾讯·改写，1 篇，最近 2026-06）数组中只出现一次的数（其余出现 k 次）

<a id="al-other-ml-tx-q279"></a>
### 数组中能组成三角形的三元组个数

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q279`（腾讯·改写，1 篇，最近 2026-06）数组中能组成三角形的三元组个数

<a id="al-other-ml-tx-q281"></a>
### 最短路径；俄罗斯套娃信封（LC 354）

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q281`（腾讯·改写，1 篇，最近 2026-05）最短路径；俄罗斯套娃信封（LC 354）

<a id="al-other-ml-tx-q283"></a>
### 树的最长路径（直径）

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q283`（腾讯·改写，1 篇，最近 2026-05）树的最长路径（直径）

<a id="al-other-ml-tx-q285"></a>
### 顺时针打印矩阵

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q285`（腾讯·改写，1 篇，最近 2026-05）顺时针打印矩阵

<a id="al-other-ml-tx-q286"></a>
### 任务调度器

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q286`（腾讯·改写，1 篇，最近 2026-05）任务调度器

<a id="al-other-ml-tx-q289"></a>
### LC 162 寻找峰值（二分）

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q289`（腾讯·改写，1 篇，最近 2026-04）LC 162 寻找峰值（二分）

<a id="al-other-ml-tx-q291"></a>
### 设计快照数组

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q291`（腾讯·改写，1 篇，最近 2026-04）设计快照数组

<a id="al-other-ml-tx-q294"></a>
### 判断两个压缩字符串（如 2a3b）是否相等

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q294`（腾讯·改写，1 篇，最近 2026-04）判断两个压缩字符串（如 2a3b）是否相等

<a id="al-other-ml-tx-q295"></a>
### 二维递增矩阵中查找元素

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q295`（腾讯·改写，1 篇，最近 2026-03）二维递增矩阵中查找元素

<a id="al-other-ml-tx-q296"></a>
### 二叉搜索树节点间的最小差值

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q296`（腾讯·改写，1 篇，最近 2026-03）二叉搜索树节点间的最小差值

<a id="al-other-ml-tx-q297"></a>
### LC 56 合并区间

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q297`（腾讯·改写，1 篇，最近 2026-03）LC 56 合并区间

<a id="al-other-ml-tx-q298"></a>
### LC 402 移掉 K 位数字

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q298`（腾讯·改写，1 篇，最近 2026-03）LC 402 移掉 K 位数字

<a id="al-other-ml-tx-q300"></a>
### LC 233 数字 1 的个数

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q300`（腾讯·改写，1 篇，最近 2026-03）LC 233 数字 1 的个数

<a id="al-other-ml-tx-q302"></a>
### 柱状图中最大的矩形

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q302`（腾讯·改写，1 篇，最近 2026-03）柱状图中最大的矩形

<a id="al-other-ml-tx-q303"></a>
### 比特翻转

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q303`（腾讯·改写，1 篇，最近 2026-03）比特翻转

<a id="al-other-ml-tx-q304"></a>
### 原地删除字符串中的空格并计数

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q304`（腾讯·改写，1 篇，最近 2026-03）原地删除字符串中的空格并计数

<a id="al-other-web-byte-038-q02"></a>
### 嵌套 JSON 合并时，如何定义冲突与列表处理规则？

- 合计 1｜原题场次 0｜网页篇数 1｜面灵题次 0｜涉及公司：字节（网页1）
- 原始问法：
  - `WEB-BYTE-038-Q02`（字节·改写）嵌套 JSON 合并时，如何定义冲突与列表处理规则？

<a id="al-other-web-byte-183-q01"></a>
### 嵌套重复串展开后再压缩，应怎样定义两阶段算法？

- 合计 1｜原题场次 0｜网页篇数 1｜面灵题次 0｜涉及公司：字节（网页1）
- 原始问法：
  - `WEB-BYTE-183-Q01`（字节·改写）嵌套重复串展开后再压缩，应怎样定义两阶段算法？

<a id="al-trie"></a>
### 前缀树（LC 208）

- 合计 1｜原题场次 0｜网页篇数 1｜面灵题次 0｜涉及公司：字节（网页1）
- 代表问法：前缀树（LC 208）
- Interview Q (EN)：LeetCode 208: Implement Trie.
- 原始问法：
  - `WEB-BYTE-126-Q02`（字节·改写）实现前缀树后，如何解释它适用的查询场景？

## 其他

<a id="ot-hr"></a>
### HR / 行为面：背景、到岗、语言、求职动机、自我评价

- 合计 146｜原题场次 2｜网页篇数 2｜面灵题次 142｜涉及公司：字节（原题1/网页2/面灵85）、腾讯（面灵31）、百度（面灵26）、未注明（原题1）
- 代表问法：HR / 行为面：背景、到岗、语言、求职动机、自我评价
- Interview Q (EN)：Behavioral: background, availability, motivation, strengths and weaknesses.
- 原始问法：
  - `EXP-006-Q02`（字节）日常写代码主要用 Java 吗？是否只有算法题用 C++？团队主语言是什么？
  - `EXP-006-Q03`（字节）实习过程中对 Java 概念性知识的掌握程度如何？
  - `EXP-010-Q06`（未注明）电子信息专业对计算机基础和常见中间件了解多少？
  - `EXP-010-Q24`（未注明）除了 Redis，了解 MySQL 吗？
  - `WEB-BYTE-018-Q01`（字节·改写）怎样证明 AI 能力已经跨业务复用，而非重复接入模型？
  - `WEB-BYTE-018-Q02`（字节·改写）面对陌生业务领域，如何说明学习计划和迁移能力？
  - `WEB-BYTE-089-Q02`（字节·改写）跨多轮面试，如何一致地说明能力边界和实习收获？
  - `ML-BYTE-Q267`（字节·改写，1 篇，最近 2026-11）熟悉哪些技术栈和中间件
  - `ML-BYTE-P17`（字节·改写，3 篇，最近 2026-10）所在部门的业务与内部技术环境
  - `ML-BYTE-P18`（字节·改写，15 篇，最近 2026-12）学业背景：年级、毕业时间、学过哪些课、成绩、读研/留学计划、怎么兼顾学业
  - `ML-BYTE-P19`（字节·改写，14 篇，最近 2026-12）实习时长、到岗时间、每周几天、base 地能否接受
  - `ML-BYTE-P21`（字节·改写，12 篇，最近 2026-11）掌握哪些语言？主力语言和版本？能否转 Go/Java？
  - `ML-BYTE-P23`（字节·改写，9 篇，最近 2026-12）为什么离职/没转正/没留用？在职为何想换机会？
  - `ML-BYTE-P24`（字节·改写，7 篇，最近 2026-12）求职进展与择业：其他 offer、拒 offer 原因、选岗看重什么、职业规划
  - `ML-BYTE-P25`（字节·改写，6 篇，最近 2026-12）技术之外：推进中最大困难、主动发现并推动的问题、实习最大收获
  - `ML-BYTE-P26`（字节·改写，6 篇，最近 2026-12）自我评价：优缺点、技术短板、沟通能力、别人怎么评价你
  - `ML-BYTE-P27`（字节·改写，5 篇，最近 2026-12）博客/开源/竞赛等经历：为什么做、怎么开始、有何收获
  - `ML-BYTE-P28`（字节·改写，4 篇，最近 2026-12）兴趣爱好与闲聊
  - `ML-TX-P21`（腾讯·改写，3 篇，最近 2026-09）团队业务与研发流程
  - `ML-TX-P26`（腾讯·改写，8 篇，最近 2026-11）技术栈与语言意愿：熟哪块、会不会 C++/Go、能否转语言
  - `ML-TX-P27`（腾讯·改写，6 篇，最近 2026-11）实习时间：何时到岗、能实习多久、学校是否有课、是否仍在实习
  - `ML-TX-P29`（腾讯·改写，5 篇，最近 2026-11）offer、职业规划与读研
  - `ML-TX-P30`（腾讯·改写，5 篇，最近 2026-11）协作与压力：与产品分歧、方案冲突、高压、dirty work
  - `ML-TX-P31`（腾讯·改写，2 篇，最近 2026-11）实习收获与新人成长
  - `ML-TX-P32`（腾讯·改写，2 篇，最近 2026-06）方向选择：为何转测开/前端，游戏兴趣
  - `ML-BD-P21`（百度·改写，6 篇，最近 2026-12）实习经历与去留：现在还在实习吗、为什么只做三个月、为什么没转正、为什么离职
  - `ML-BD-P22`（百度·改写，5 篇，最近 2026-11）掌握哪些语言、最熟哪门，能否转 Go
  - `ML-BD-P24`（百度·改写，3 篇，最近 2026-12）学业与科研背景：论文、保研、排名、研几、导师方向
  - `ML-BD-P25`（百度·改写，3 篇，最近 2026-12）岗位方向接受度
  - `ML-BD-P26`（百度·改写，2 篇，最近 2026-12）实习收获与成长
  - `ML-BD-P27`（百度·改写，2 篇，最近 2026-12）求职进展与择业
  - `ML-BD-P28`（百度·改写，2 篇，最近 2026-11）开发环境：平时用什么操作系统和服务器
  - `ML-BD-P29`（百度·改写，1 篇，最近 2026-12）实习时长与到岗
  - `ML-BD-P30`（百度·改写，1 篇，最近 2026-10）自我评价与短板
  - `ML-BD-P31`（百度·改写，1 篇，最近 2026-10）兴趣爱好与选专业
  - `ML-BYTE-U33`（字节·改写，12-16 新增 1 篇，累计 4 篇，对应 `ML-BYTE-P17`）所在部门的业务与内部技术环境
  - `ML-BYTE-U35`（字节·改写，12-16 新增 1 篇，累计 10 篇，对应 `ML-BYTE-P23`）为什么离职/没转正/没留用？在职为何想换机会？
  - `ML-BYTE-U36`（字节·改写，12-16 新增 1 篇，累计 8 篇，对应 `ML-BYTE-P24`）求职进展与择业：其他 offer、选岗看重什么、职业规划

<a id="ot-cpp"></a>
### C++ 八股

- 合计 61｜原题场次 0｜网页篇数 2｜面灵题次 59｜涉及公司：字节（网页2/面灵16）、腾讯（面灵33）、百度（面灵10）
- 代表问法：C++ 八股
- Interview Q (EN)：C++ fundamentals (pointers vs references, virtual functions, smart pointers, RAII).
- 原始问法：
  - `WEB-BYTE-021-Q02`（字节·改写）有栈和无栈协程的状态保存与恢复有什么区别？
  - `WEB-BYTE-142-Q01`（字节·改写）C++ 对象与内存管理应怎样结合资源生命周期解释？
  - `ML-BYTE-Q124`（字节·改写，1 篇，最近 2026-11）RAII 是什么
  - `ML-BYTE-Q125`（字节·改写，1 篇，最近 2026-11）异步回调与协程；有栈 vs 无栈协程
  - `ML-BYTE-Q126`（字节·改写，1 篇，最近 2026-11）static 关键字
  - `ML-BYTE-Q127`（字节·改写，1 篇，最近 2026-10）C++ 三大特性
  - `ML-BYTE-Q128`（字节·改写，1 篇，最近 2026-09）final 标识符的作用
  - `ML-TX-Q103`（腾讯·改写，7 篇，最近 2026-12）C++ 有哪几种智能指针？shared_ptr 引用计数原理，weak_ptr 为什么存在
  - `ML-TX-Q104`（腾讯·改写，4 篇，最近 2026-10）C++ 多态如何实现？虚函数表的原理与内存分布，和类还是对象相关
  - `ML-TX-Q105`（腾讯·改写，4 篇，最近 2026-09）map 和 unordered_map 的区别与底层原理、时间复杂度
  - `ML-TX-Q106`（腾讯·改写，3 篇，最近 2026-05）C++ 内存模型与内存管理：常见内存问题、内存泄漏怎么解决，为什么不做自动 GC
  - `ML-TX-Q107`（腾讯·改写，2 篇，最近 2026-10）C++ 原子计数、互斥锁和条件变量怎么用
  - `ML-TX-Q108`（腾讯·改写，2 篇，最近 2026-09）C++ 引用是怎么实现的？& 与 &&（右值引用）
  - `ML-TX-Q109`（腾讯·改写，2 篇，最近 2026-06）RAII 与 RTTI 是什么
  - `ML-TX-Q110`（腾讯·改写，2 篇，最近 2026-05）const 的作用；成员函数后加 const 有什么用
  - `ML-TX-Q111`（腾讯·改写，2 篇，最近 2026-04）vector 和 list 对比；如何减少 vector 扩容次数
  - `ML-TX-Q112`（腾讯·改写，1 篇，最近 2026-10）C++ 有哪些有趣的特性
  - `ML-TX-Q113`（腾讯·改写，1 篇，最近 2026-05）main 函数执行前还有哪些函数会先执行
  - `ML-TX-Q114`（腾讯·改写，1 篇，最近 2026-04）C++ 协程（用户态线程）如何实现
  - `ML-TX-Q115`（腾讯·改写，1 篇，最近 2026-03）C++11 之后各版本有哪些新特性
  - `ML-TX-Q116`（腾讯·改写，1 篇，最近 2026-03）对象指针能否调用私有方法，如何调用
  - `ML-BD-Q089`（百度·改写，5 篇，最近 2026-10）智能指针有哪些、区别和线程安全
  - `ML-BD-Q090`（百度·改写，2 篇，最近 2026-10）多态与虚函数原理
  - `ML-BD-Q091`（百度·改写，1 篇，最近 2026-09）C++ 与 Java 在开发和内存管理上的区别；用 C++ 写 IM 难在哪
  - `ML-BD-Q092`（百度·改写，1 篇，最近 2026-09）运行时怀疑内存泄漏怎么排查
  - `ML-BD-Q093`（百度·改写，1 篇，最近 2026-09）strlen 与 sizeof 区别；C++ volatile 的作用
  - `QB-BYTE-072`（字节·改写，面灵 2 篇；平台跨公司考察 238 次，仅供参考）指针和引用在绑定、空值和用法上有哪些区别？
  - `QB-BYTE-073`（字节·改写，面灵 2 篇；平台跨公司考察 210 次，仅供参考）比较 new/delete 与 malloc/free 在对象生命周期和内存管理上的行为。
  - `QB-BYTE-074`（字节·改写，面灵 2 篇；平台跨公司考察 173 次，仅供参考）C++ 如何实现运行时多态？
  - `QB-BYTE-075`（字节·改写，面灵 0 篇；平台跨公司考察 83 次，仅供参考）C++ 里的重载与虚函数重写如何区分？
  - `QB-BYTE-076`（字节·改写，面灵 1 篇；平台跨公司考察 67 次，仅供参考）map 与 unordered_map 的底层结构、复杂度及迭代顺序有何区别？
  - `QB-BYTE-077`（字节·改写，面灵 0 篇；平台跨公司考察 60 次，仅供参考）静态库和动态库何时链接或加载？各有何取舍？
  - `QB-BYTE-078`（字节·改写，面灵 3 篇；平台跨公司考察 58 次，仅供参考）shared_ptr 的引用计数、同一实例与被管理对象各有什么并发保证？
  - `QB-BYTE-079`（字节·改写，面灵 0 篇；平台跨公司考察 49 次，仅供参考）编译器为什么为结构体成员做内存对齐？
  - `QB-BYTE-080`（字节·改写，面灵 1 篇；平台跨公司考察 47 次，仅供参考）C++ 的 class 和 struct 在默认访问控制等方面有何区别？

<a id="ot-go"></a>
### Go 八股：GMP、GC、channel、slice、context、pprof

- 合计 51｜原题场次 1｜网页篇数 6｜面灵题次 44｜涉及公司：字节（网页6/面灵11）、腾讯（面灵20）、百度（面灵13）、未注明（原题1）
- 代表问法：Go 八股：GMP、GC、channel、slice、context、pprof
- Interview Q (EN)：Explain the Go GMP scheduler. What happens when a P is gone?
- 原始问法：
  - `EXP-012-Q03`（未注明）Go 里 GMP 模型讲一下，P 没了会怎样
  - `EXP-012-Q04`（未注明）goroutine 什么时候会泄露，举你踩过的例子
  - `EXP-012-Q05`（未注明）channel 底层结构说一下，有缓冲和无缓冲收发流程区别
  - `EXP-012-Q06`（未注明）slice 扩容机制，append 后什么情况下会污染原切片
  - `EXP-012-Q07`（未注明）map 并发读写为什么 panic，sync.Map 适合什么场景，不适合什么场景
  - `EXP-012-Q08`（未注明）context 是怎么做取消和超时的，底层靠什么传递
  - `EXP-012-Q25`（未注明）Go 服务内存涨了不降，怎么用 pprof 和 trace 定位
  - `WEB-BYTE-012-Q02`（字节·改写）Go 垃圾回收应从哪些阶段与运行成本说明？
  - `WEB-BYTE-050-Q02`（字节·改写）异步任务系统的进程与 Go 并发职责应怎样划分？
  - `WEB-BYTE-066-Q01`（字节·改写）GMP 调度与 Go 垃圾回收怎样共同影响运行性能？
  - `WEB-BYTE-109-Q02`（字节·改写）Go 并发执行分析任务时，怎样组织任务协作？
  - `WEB-BYTE-134-Q01`（字节·改写）Go 程序退出时，怎样通知并等待所有后台协程结束？
  - `WEB-BYTE-187-Q02`（字节·改写）GMP 调度与线程池怎样按并发任务比较？
  - `ML-BYTE-Q117`（字节·改写，4 篇，最近 2026-12）GMP 调度模型；goroutine 为何轻量、能否无限开
  - `ML-BYTE-Q118`（字节·改写，2 篇，最近 2026-11）Go 的 GC（三色标记 + 写屏障）
  - `ML-BYTE-Q119`（字节·改写，2 篇，最近 2026-11）Go 内存泄漏排查与复测（pprof）
  - `ML-BYTE-Q121`（字节·改写，1 篇，最近 2026-11）context 复用及与日志打印的配合
  - `ML-BYTE-Q122`（字节·改写，1 篇，最近 2026-09）程序退出前如何回收所有 goroutine
  - `ML-BYTE-Q123`（字节·改写，1 篇，最近 2026-09）slice/channel/map 用法，map 是否线程安全
  - `ML-TX-Q093`（腾讯·改写，5 篇，最近 2026-11）GMP 调度模型如何工作？P 的作用，本地队列挂在 P 还是 M 上，M 阻塞怎么办
  - `ML-TX-Q094`（腾讯·改写，3 篇，最近 2026-03）channel 底层原理？有缓冲/无缓冲区别，nil、已关闭、已满的 channel 收发会怎样
  - `ML-TX-Q095`（腾讯·改写，2 篇，最近 2026-10）Go 的 map 是否并发安全？sync.Map 如何实现，与加锁 map 的区别
  - `ML-TX-Q096`（腾讯·改写，2 篇，最近 2026-03）什么是内存逃逸？逃逸分析机制与内存分配优化
  - `ML-TX-Q097`（腾讯·改写，2 篇，最近 2026-03）Go 的 GC 机制；哪些分配模式让 GC 变慢，sync.Pool 和内存分配器有什么关系
  - `ML-TX-Q098`（腾讯·改写，1 篇，最近 2026-09）Go 的 channel 在什么场景可以替代锁
  - `ML-TX-Q099`（腾讯·改写，1 篇，最近 2026-03）Go 中 error 与 panic 的区别、panic 如何捕获；defer、Context、零值、闭包输出
  - `ML-TX-Q100`（腾讯·改写，1 篇，最近 2026-03）Go 反射原理及使用场景
  - `ML-TX-Q101`（腾讯·改写，1 篇，最近 2025-10）Go interface 如何工作，两个 interface 能否比较
  - `ML-TX-Q102`（腾讯·改写，1 篇，最近 2025-04）Go 常用数据结构；map 的桶和扩容机制，map 与切片的区别
  - `ML-TX-Q160`（腾讯·改写，1 篇，最近 2026-09）设计带锁的 Map（参考 sync.Map 的 read/dirty 设计），锁粒度怎么取舍
  - `ML-BD-Q078`（百度·改写，2 篇，最近 2026-10）GMP 调度模型与抢占
  - `ML-BD-Q079`（百度·改写，2 篇，最近 2026-09）协程间如何通信、如何保证并发安全
  - `ML-BD-Q080`（百度·改写，1 篇，最近 2026-11）读一段 Go 代码说输出；主协程结束后子协程会怎样
  - `ML-BD-Q081`（百度·改写，1 篇，最近 2026-11）多实例部署时 Go 内存索引用什么数据结构
  - `ML-BD-Q083`（百度·改写，1 篇，最近 2026-04）channel 的底层实现
  - `ML-BD-Q084`（百度·改写，2 篇，最近 2026-09）Go 的 GC 原理
  - `ML-BD-Q085`（百度·改写，1 篇，最近 2026-10）切片的底层与注意事项
  - `ML-BD-Q086`（百度·改写，1 篇，最近 2026-09）defer 原理与使用规范
  - `ML-BD-Q087`（百度·改写，1 篇，最近 2026-09）逃逸分析
  - `ML-BD-Q088`（百度·改写，1 篇，最近 2026-04）map 是否有序，如何按序输出

<a id="ot-learning"></a>
### 学习方法：怎么学新技术、最近在学什么

- 合计 21｜原题场次 2｜网页篇数 0｜面灵题次 19｜涉及公司：字节（面灵11）、腾讯（面灵8）、未注明（原题2）
- 代表问法：学习方法：怎么学新技术、最近在学什么
- Interview Q (EN)：How do you learn new technologies? What are you learning lately?
- 原始问法：
  - `EXP-001-Q30`（未注明）平时是怎么学习新技术的？
  - `EXP-001-Q32`（未注明）平时如何学习 AI 相关知识？
  - `EXP-012-Q28`（未注明）最近在学什么，AI 或大模型方向有没有用在后端项目里
  - `ML-BYTE-P22`（字节·改写，11 篇，最近 2026-12）怎么学习新技术/新语言？最近在学什么、读什么书？
  - `ML-TX-P25`（腾讯·改写，8 篇，最近 2026-11）学习方式：怎么学一门语言/课程/算法，自学瓶颈

<a id="ot-git"></a>
### Git 与 CI/CD

- 合计 7｜原题场次 0｜网页篇数 0｜面灵题次 7｜涉及公司：字节（面灵2）、腾讯（面灵3）、百度（面灵2）
- 代表问法：Git 与 CI/CD
- Interview Q (EN)：Basic Git commands and your CI/CD flow.
- 原始问法：
  - `ML-BYTE-Q260`（字节·改写，2 篇，最近 2026-11）Git 基本命令与 CI/CD 流程
  - `ML-TX-Q222`（腾讯·改写，3 篇，最近 2026-04）工程实践：代码规范与分层、版本控制与 CI/CD、git 冲突怎么解决
  - `ML-BD-Q191`（百度·改写，1 篇，最近 2026-10）CI/CD 搭建流程
  - `ML-BD-Q192`（百度·改写，1 篇，最近 2026-09）Git 了解多少

<a id="ot-brain"></a>
### 智力 / 概率题

- 合计 6｜原题场次 1｜网页篇数 0｜面灵题次 5｜涉及公司：字节（原题1/面灵3）、腾讯（面灵2）
- 代表问法：智力 / 概率题
- Interview Q (EN)：1000 bottles, 1 poisoned, 10 mice, one week — find the poison.
- 原始问法：
  - `EXP-008-Q10`（字节）1000 个瓶子，999 瓶水、1 瓶毒药；小白鼠喝毒药一周后死亡。只有 10 只小白鼠和一周时间，如何找出毒药瓶子？
  - `ML-BYTE-Q259`（字节·改写，3 篇，最近 2026-09）智力/概率题（烧绳计时、老虎吃羊、生女孩男女比例）
  - `ML-TX-Q225`（腾讯·改写，2 篇，最近 2026-09）智力题：100 枚硬币分两堆使反面数相同；赛马（25 匹 5 道 / 64 匹 8 道）

<a id="ot-intro"></a>
### 自我介绍

- 合计 6｜原题场次 6｜网页篇数 0｜面灵题次 0｜涉及公司：字节（原题3）、未注明（原题3）
- 代表问法：自我介绍
- Interview Q (EN)：Please introduce yourself.
- 原始问法：
  - `EXP-002-Q01`（未注明）自我介绍。
  - `EXP-004-Q02`（未注明）请先做个自我介绍，介绍一下基本情况；两个项目都简要讲一下，并重点讲一下你印象比较深或做得比较好的部分。
  - `EXP-007-Q01`（字节）请花 5 分钟介绍一下自己。
  - `EXP-009-Q01`（字节）自我介绍
  - `EXP-012-Q01`（未注明）自我介绍
  - `EXP-012-Q16`（未注明）自我介绍
  - `EXP-014-Q01`（字节）自我介绍

<a id="ot-cr"></a>
### 现场代码审查 / 重构

- 合计 5｜原题场次 0｜网页篇数 1｜面灵题次 4｜涉及公司：字节（网页1/面灵2）、腾讯（面灵1）、百度（面灵1）
- 代表问法：现场代码审查 / 重构
- Interview Q (EN)：Review this code live: find the issues, fix them and analyze complexity.
- 原始问法：
  - `WEB-BYTE-119-Q02`（字节·改写）代码审查发现缺陷后，怎样验证修改与复杂度？
  - `ML-BYTE-Q263`（字节·改写，1 篇，最近 2026-12）重构四五千行代码如何考虑，如何避免代码膨胀
  - `ML-BYTE-Q271`（字节·改写，1 篇，最近 2026-09）现场代码 CR：找问题、改代码并分析复杂度
  - `ML-TX-Q230`（腾讯·改写，1 篇，最近 2026-06）现场读代码找 Python 语法问题
  - `ML-BD-Q082`（百度·改写，1 篇，最近 2026-11）代码 review：一段 Go 调用 AI 服务的代码

<a id="ot-security"></a>
### 资源访问鉴权（越权校验）

- 合计 5｜原题场次 0｜网页篇数 1｜面灵题次 4｜涉及公司：字节（网页1）、腾讯（面灵1）、百度（面灵3）
- 代表问法：资源访问鉴权（越权校验）
- Interview Q (EN)：Before querying a resource across users, how do you verify identity and ownership?
- 原始问法：
  - `WEB-BYTE-148-Q02`（字节·改写）跨用户查询资源前，怎样验证身份与资源归属？
  - `ML-TX-Q192`（腾讯·改写，1 篇，最近 2026-09）给一个请求体分析有哪些安全漏洞；如何防中间人攻击
  - `ML-BD-Q097`（百度·改写，1 篇，最近 2026-11）接口如何防参数篡改
  - `ML-BD-Q133`（百度·改写，1 篇，最近 2026-09）数据脱敏最好怎么做
  - `ML-BD-Q193`（百度·改写，1 篇，最近 2026-08）XSS 攻击原理与防范

<a id="ot-olap"></a>
### 实时数据链路 / ClickHouse / 时序数据库

- 合计 5｜原题场次 0｜网页篇数 2｜面灵题次 3｜涉及公司：字节（网页2/面灵3）
- 代表问法：实时数据链路 / ClickHouse / 时序数据库
- Interview Q (EN)：How do you keep real-time metrics consistent with late, duplicate and backfilled events?
- 原始问法：
  - `WEB-BYTE-020-Q02`（字节·改写）实时指标存在迟到、重复与回补时，怎样保持统计口径一致？
  - `WEB-BYTE-069-Q02`（字节·改写）时序数据怎样帮助定位线上抖动的发生阶段？
  - `ML-BYTE-Q224`（字节·改写，1 篇，最近 2026-11）设计搜推广事件的实时数据链路
  - `ML-BYTE-Q261`（字节·改写，2 篇，最近 2026-11）ClickHouse / 时序数据库的设计（分区键、排序键、预聚合）

<a id="ot-reverse"></a>
### 反问

- 合计 4｜原题场次 4｜网页篇数 0｜面灵题次 0｜涉及公司：字节（原题2）、未注明（原题2）
- 代表问法：反问
- Interview Q (EN)：Do you have any questions for us?
- 原始问法：
  - `EXP-001-Q35`（未注明）实习生入职后的主要工作内容是什么？
  - `EXP-004-Q01`（未注明）关于团队业务，你有什么问题？
  - `EXP-004-Q28`（未注明）如果新人进入部门，你希望他具备哪些方面的能力？
  - `EXP-007-Q27`（字节）反问
  - `EXP-014-Q18`（字节）反问

<a id="ot-misc-ml-tx-q224"></a>
### 位运算与编码基础：原码反码补码、不用取余判奇偶、为什么用十六进制

- 合计 2｜原题场次 0｜网页篇数 0｜面灵题次 2｜涉及公司：腾讯（面灵2）
- 原始问法：
  - `ML-TX-Q224`（腾讯·改写，2 篇，最近 2026-10）位运算与编码基础：原码反码补码、不用取余判奇偶、为什么用十六进制

<a id="ot-misc-ml-tx-q226"></a>
### 了解哪些大数据组件（HDFS NameNode 的 fsimage 与 edit…

- 合计 2｜原题场次 0｜网页篇数 0｜面灵题次 2｜涉及公司：腾讯（面灵2）
- 原始问法：
  - `ML-TX-Q226`（腾讯·改写，2 篇，最近 2026-09）了解哪些大数据组件（HDFS NameNode 的 fsimage 与 edit log）

<a id="ot-solid"></a>
### SOLID 原则

- 合计 2｜原题场次 0｜网页篇数 1｜面灵题次 1｜涉及公司：字节（网页1/面灵1）
- 代表问法：SOLID 原则
- Interview Q (EN)：How do SOLID principles map to interfaces and module boundaries?
- 原始问法：
  - `WEB-BYTE-178-Q02`（字节·改写）SOLID 原则如何落实到接口与模块边界？
  - `ML-BYTE-Q274`（字节·改写，1 篇，最近 2026-03）软件工程 SOLID 原则

<a id="ot-spark"></a>
### Spark 数据倾斜

- 合计 2｜原题场次 0｜网页篇数 1｜面灵题次 1｜涉及公司：字节（网页1/面灵1）
- 代表问法：Spark 数据倾斜
- Interview Q (EN)：How do you locate and fix data skew in Spark?
- 原始问法：
  - `WEB-BYTE-180-Q01`（字节·改写）Spark 数据倾斜怎样先定位再选择调优策略？
  - `ML-BYTE-Q275`（字节·改写，1 篇，最近 2026-03）Spark 数据倾斜与调优策略

<a id="ot-english"></a>
### 英语水平

- 合计 1｜原题场次 1｜网页篇数 0｜面灵题次 0｜涉及公司：字节（原题1）
- 代表问法：英语水平
- Interview Q (EN)：How is your English?
- 原始问法：
  - `EXP-003-Q11`（字节）英语水平怎么样

<a id="ot-misc-ml-bd-q190"></a>
### 密码学实现“五人中至少三人签名才通过”

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：百度（面灵1）
- 原始问法：
  - `ML-BD-Q190`（百度·改写，1 篇，最近 2026-12）密码学实现“五人中至少三人签名才通过”

<a id="ot-misc-ml-byte-q264"></a>
### APScheduler 是什么

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q264`（字节·改写，1 篇，最近 2026-12）APScheduler 是什么

<a id="ot-misc-ml-byte-q266"></a>
### 了解编译原理吗

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q266`（字节·改写，1 篇，最近 2026-11）了解编译原理吗

<a id="ot-misc-ml-byte-q273"></a>
### JVM 了解吗（原文作“JEV”）

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：字节（面灵1）
- 原始问法：
  - `ML-BYTE-Q273`（字节·改写，1 篇，最近 2026-09）JVM 了解吗（原文作“JEV”）

<a id="ot-misc-ml-tx-q086"></a>
### FastAPI 是什么、主要做什么

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q086`（腾讯·改写，1 篇，最近 2026-11）FastAPI 是什么、主要做什么

<a id="ot-misc-ml-tx-q229"></a>
### 传统搜索引擎和推荐系统（协同过滤）怎么实现

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q229`（腾讯·改写，1 篇，最近 2026-10）传统搜索引擎和推荐系统（协同过滤）怎么实现

<a id="ot-misc-ml-tx-q231"></a>
### 游戏里的衰减函数怎么写，游戏引擎如何实现这类功能

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q231`（腾讯·改写，1 篇，最近 2026-06）游戏里的衰减函数怎么写，游戏引擎如何实现这类功能

<a id="ot-misc-ml-tx-q232"></a>
### Nginx 和 Tomcat 在项目中分别起什么作用

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q232`（腾讯·改写，1 篇，最近 2026-04）Nginx 和 Tomcat 在项目中分别起什么作用

<a id="ot-misc-ml-tx-q233"></a>
### 除限流、IP 限制外还如何防 DDoS

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q233`（腾讯·改写，1 篇，最近 2026-04）除限流、IP 限制外还如何防 DDoS

<a id="ot-misc-ml-tx-q234"></a>
### OpenCL 底层原理

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q234`（腾讯·改写，1 篇，最近 2026-04）OpenCL 底层原理

<a id="ot-misc-ml-tx-q236"></a>
### 前端基础：React Diff 算法、Vue、JS 原型链、读 JS 代码猜输出

- 合计 1｜原题场次 0｜网页篇数 0｜面灵题次 1｜涉及公司：腾讯（面灵1）
- 原始问法：
  - `ML-TX-Q236`（腾讯·改写，1 篇，最近 2026-03）前端基础：React Diff 算法、Vue、JS 原型链、读 JS 代码猜输出

