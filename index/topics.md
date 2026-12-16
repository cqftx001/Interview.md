# 知识点索引（topics）

> 由 `raw/面经.md`（v12，2026-12-11）生成，生成日期 2026-12-16。面经负责回答"考什么、考多少次"。
> 每个知识点的全部原始问法、来源 ID 和中英对照问法见 [topics-detail.md](topics-detail.md)。

## 统计口径（只数原文实际出现的次数，不估算）

原文里共有 4 层题目，口径不同，所以分列统计：

| 列名 | 数什么 | 原文范围 |
|---|---|---|
| 原题场次 | 有几套原始面经问到这个知识点（同一套里问多次只算 1） | `EXP-001`～`EXP-014`，14 套，348 条原题 |
| 网页篇数 | 有几篇网页面经提要问到这个知识点 | `WEB-BYTE-001`～`187`，187 篇，373 条改写题 |
| 面灵题次 | 面灵字节后端题单里，归到这个知识点的各题"篇数"之和 | `ML-BYTE` 429 条 + 已并入 `QB-BYTE` 主题的 64 条 |
| 合计 | 上面三列相加，用于排序 | |

需要知道的边界：
- 网页提要和面灵题单都来自面灵网站，同一篇面经可能同时出现在两批里，所以"合计"对字节题可能有重复，偏高。
- 面灵题次是"题的出现篇数之和"：同一篇面经在同一知识点下问了两道题，会算 2。
- `QB-BYTE` 表里的"考察次数（跨公司）"是平台统计，不是本库原文出现次数，没有计入，只在 topics-detail.md 里作参考。
- 涉及公司：网页提要和面灵题单都是字节；原题里 EXP-005 是腾讯，EXP-001/002/004/010/012 原文没写公司，记为"未注明"，不做推断。
- 排序：合计 → 涉及公司数（不含未注明）→ 原题场次。
- 一道题同时考两个知识点时，两个知识点都计 1 次。

状态：⬜ 未开始　🟡 学习中　✅ 已掌握　🔁 需复习（错题本里出现过）

## 分类汇总

| 分类 | 知识点数 | 合计次数 | 原题场次之和 | 最高频知识点 |
|---|---:|---:|---:|---|
| [Java基础](#java基础) | 17 | 81 | 12 | HashMap 底层：结构、冲突、扩容、树化、2 的幂（21） |
| [并发](#并发) | 15 | 111 | 11 | 线程池：参数、提交流程、队列、拒绝策略、调优（20） |
| [JVM](#jvm) | 5 | 40 | 1 | GC：对象存活判定、回收算法、收集器（G1/CMS/ZGC）、STW（14） |
| [Spring](#spring) | 8 | 31 | 2 | Spring Boot 自动配置、常用注解、设计模式（9） |
| [MySQL](#mysql) | 19 | 241 | 33 | 隔离级别、并发问题、RR 与幻读（29） |
| [Redis](#redis) | 14 | 166 | 18 | 缓存与数据库一致性：更新顺序、删除失败补偿（23） |
| [网络](#网络) | 22 | 97 | 7 | 输入 URL 到页面显示（11） |
| [OS](#os) | 18 | 69 | 9 | 进程 / 线程 / 协程，内核线程与用户线程（14） |
| [分布式](#分布式) | 54 | 347 | 23 | MQ 作用、选型、Kafka 架构与高性能（29） |
| [AI Agent](#ai-agent) | 34 | 354 | 49 | AI Coding 实践：工具、流程、人工介入、利弊（31） |
| [项目](#项目) | 16 | 367 | 48 | 项目 / 实习介绍：背景、目标、做了什么（63） |
| [算法](#算法) | 57 | 188 | 15 | 数据结构基础：数组/链表、栈/队列、二叉树、复杂度、BFS/DFS（12） |
| [其他](#其他) | 17 | 168 | 17 | HR / 行为面：背景、到岗、语言、求职动机、自我评价（86） |

## 总榜 Top 60（不含"项目"和"其他"分类，二者另见下方）

| # | 知识点 | 分类 | 合计 | 原题场次 | 网页篇数 | 面灵题次 | 涉及公司 | 状态 |
|---:|---|---|---:|---:|---:|---:|---|---|
| 1 | [AI Coding 实践：工具、流程、人工介入、利弊](topics-detail.md#ag-ai-coding) | AI Agent | 31 | 3 | 3 | 25 | 字节（原题2/网页3/面灵25）、未注明（原题1） | ⬜ 未开始 |
| 2 | [隔离级别、并发问题、RR 与幻读](topics-detail.md#db-isolation) | MySQL | 29 | 3 | 3 | 23 | 字节（原题1/网页3/面灵23）、腾讯（原题1）、未注明（原题1） | ⬜ 未开始 |
| 3 | [MQ 作用、选型、Kafka 架构与高性能](topics-detail.md#ds-mq-basic) | 分布式 | 29 | 2 | 2 | 25 | 字节（原题1/网页2/面灵25）、未注明（原题1） | ⬜ 未开始 |
| 4 | [RPC 框架、注册发现、负载均衡、一致性哈希、序列化](topics-detail.md#ds-rpc) | 分布式 | 27 | 1 | 4 | 22 | 字节（原题1/网页4/面灵22） | ⬜ 未开始 |
| 5 | [MCP / Skill / Function Call / A2A / Workflow 的区别与选型](topics-detail.md#ag-mcp-skill) | AI Agent | 25 | 0 | 10 | 15 | 字节（网页10/面灵15） | ⬜ 未开始 |
| 6 | [限流 / 熔断 / 降级（令牌桶、滑动窗口、分布式限流）](topics-detail.md#ds-ratelimit) | 分布式 | 24 | 2 | 5 | 17 | 字节（原题1/网页5/面灵17）、未注明（原题1） | ⬜ 未开始 |
| 7 | [秒杀：防超卖、一人一单、Redis 预扣与补偿](topics-detail.md#ds-seckill) | 分布式 | 23 | 2 | 6 | 15 | 字节（原题1/网页6/面灵15）、未注明（原题1） | ⬜ 未开始 |
| 8 | [缓存与数据库一致性：更新顺序、删除失败补偿](topics-detail.md#rd-consistency) | Redis | 23 | 2 | 7 | 14 | 字节（原题2/网页7/面灵14） | ⬜ 未开始 |
| 9 | [索引底层：为什么用 B+ 树（vs B 树/哈希/二叉树/跳表）](topics-detail.md#db-bplus) | MySQL | 22 | 6 | 2 | 14 | 字节（原题3/网页2/面灵14）、腾讯（原题1）、未注明（原题2） | ⬜ 未开始 |
| 10 | [事务 ACID 及实现（undo/redo/锁/MVCC）](topics-detail.md#db-acid) | MySQL | 22 | 4 | 2 | 16 | 字节（原题3/网页2/面灵16）、腾讯（原题1） | ⬜ 未开始 |
| 11 | [RAG 全链路：解决什么问题、一次请求从输入到输出](topics-detail.md#ag-rag-pipeline) | AI Agent | 22 | 3 | 1 | 18 | 字节（原题2/网页1/面灵18）、未注明（原题1） | ⬜ 未开始 |
| 12 | [HashMap 底层：结构、冲突、扩容、树化、2 的幂](topics-detail.md#jb-hashmap) | Java基础 | 21 | 2 | 1 | 18 | 字节（原题1/网页1/面灵18）、未注明（原题1） | ⬜ 未开始 |
| 13 | [缓存穿透 / 击穿 / 雪崩、布隆过滤器](topics-detail.md#rd-cache-problems) | Redis | 21 | 1 | 3 | 17 | 字节（网页3/面灵17）、未注明（原题1） | ⬜ 未开始 |
| 14 | [分布式锁：Redis/ZK 实现、续期、RedLock 边界](topics-detail.md#ds-lock) | 分布式 | 21 | 0 | 6 | 15 | 字节（网页6/面灵15） | ⬜ 未开始 |
| 15 | [线程池：参数、提交流程、队列、拒绝策略、调优](topics-detail.md#cc-threadpool) | 并发 | 20 | 0 | 4 | 16 | 字节（网页4/面灵16） | ⬜ 未开始 |
| 16 | [ReAct / Plan-Execute：循环、终止条件、防死循环](topics-detail.md#ag-react) | AI Agent | 19 | 0 | 10 | 9 | 字节（网页10/面灵9） | ⬜ 未开始 |
| 17 | [混合检索：BM25 + 向量、RRF 融合、权重](topics-detail.md#ag-hybrid) | AI Agent | 18 | 3 | 3 | 12 | 字节（原题2/网页3/面灵12）、未注明（原题1） | ⬜ 未开始 |
| 18 | [Agent 记忆：短期/长期分层、存储、抽取、冲突、召回](topics-detail.md#ag-memory) | AI Agent | 18 | 3 | 10 | 5 | 字节（原题1/网页10/面灵5）、未注明（原题2） | ⬜ 未开始 |
| 19 | [慢查询定位与优化（EXPLAIN、执行计划）](topics-detail.md#db-slow) | MySQL | 18 | 1 | 5 | 12 | 字节（原题1/网页5/面灵12） | ⬜ 未开始 |
| 20 | [分布式事务：TCC / Saga / 消息最终一致](topics-detail.md#ds-tx) | 分布式 | 18 | 0 | 6 | 12 | 字节（网页6/面灵12） | ⬜ 未开始 |
| 21 | [上下文工程：超长上下文、压缩、滑窗/摘要、超大工具结果](topics-detail.md#ag-context) | AI Agent | 17 | 3 | 9 | 5 | 字节（原题1/网页9/面灵5）、未注明（原题2） | ⬜ 未开始 |
| 22 | [MySQL 锁：行/表/页锁、共享/排他、间隙锁/临键锁](topics-detail.md#db-locks) | MySQL | 17 | 2 | 2 | 13 | 字节（原题1/网页2/面灵13）、未注明（原题1） | ⬜ 未开始 |
| 23 | [Harness / Agent Runtime：职责、自研 vs 框架](topics-detail.md#ag-harness) | AI Agent | 17 | 1 | 7 | 9 | 字节（原题1/网页7/面灵9） | ⬜ 未开始 |
| 24 | [性能指标、RT 升高排查、监控、压测（P99）](topics-detail.md#ds-perf-monitor) | 分布式 | 17 | 1 | 6 | 10 | 字节（网页6/面灵10）、未注明（原题1） | ⬜ 未开始 |
| 25 | [召回优化：查询改写、元数据过滤、阈值拒答](topics-detail.md#ag-recall-opt) | AI Agent | 16 | 4 | 0 | 12 | 字节（原题2/面灵12）、未注明（原题2） | ⬜ 未开始 |
| 26 | [并发安全综合：count++、转账代码审查、共享状态](topics-detail.md#cc-safety) | 并发 | 16 | 1 | 5 | 10 | 字节（原题1/网页5/面灵10） | ⬜ 未开始 |
| 27 | [索引设计原则、成本与验证（EXPLAIN、ICP）](topics-detail.md#db-index-design) | MySQL | 15 | 2 | 3 | 10 | 字节（原题2/网页3/面灵10） | ⬜ 未开始 |
| 28 | [Agent 评测：指标、评测集、LLM Judge、回归验证](topics-detail.md#ag-eval) | AI Agent | 15 | 1 | 10 | 4 | 字节（网页10/面灵4）、未注明（原题1） | ⬜ 未开始 |
| 29 | [海量数据：Top K、超内存排序/统计、去重](topics-detail.md#ds-massive) | 分布式 | 15 | 1 | 7 | 7 | 字节（网页7/面灵7）、未注明（原题1） | ⬜ 未开始 |
| 30 | [联合索引与最左前缀（含范围/排序场景）](topics-detail.md#db-composite) | MySQL | 14 | 2 | 2 | 10 | 字节（原题1/网页2/面灵10）、腾讯（原题1） | ⬜ 未开始 |
| 31 | [进程 / 线程 / 协程，内核线程与用户线程](topics-detail.md#os-proc-thread) | OS | 14 | 1 | 1 | 12 | 字节（网页1/面灵12）、腾讯（原题1） | ⬜ 未开始 |
| 32 | [MVCC 与 ReadView、快照读 vs 当前读](topics-detail.md#db-mvcc) | MySQL | 14 | 3 | 1 | 10 | 字节（原题1/网页1/面灵10）、未注明（原题2） | ⬜ 未开始 |
| 33 | [何时引入 Redis、缓存与数据库职责边界](topics-detail.md#rd-why) | Redis | 14 | 3 | 1 | 10 | 字节（原题3/网页1/面灵10） | ⬜ 未开始 |
| 34 | [RAG 文档切块：chunk 大小、父子块、重叠、语义完整](topics-detail.md#ag-chunk) | AI Agent | 14 | 2 | 3 | 9 | 字节（原题1/网页3/面灵9）、未注明（原题1） | ⬜ 未开始 |
| 35 | [GC：对象存活判定、回收算法、收集器（G1/CMS/ZGC）、STW](topics-detail.md#jvm-gc) | JVM | 14 | 1 | 0 | 13 | 字节（面灵13）、未注明（原题1） | ⬜ 未开始 |
| 36 | [主从复制、哨兵、Cluster、槽迁移](topics-detail.md#rd-cluster) | Redis | 13 | 2 | 2 | 9 | 字节（网页2/面灵9）、腾讯（原题1）、未注明（原题1） | ⬜ 未开始 |
| 37 | [大 Key / 热 Key 发现与治理](topics-detail.md#rd-bigkey) | Redis | 13 | 1 | 4 | 8 | 字节（网页4/面灵8）、未注明（原题1） | ⬜ 未开始 |
| 38 | [ZSet 与跳表](topics-detail.md#rd-zset) | Redis | 13 | 1 | 1 | 11 | 字节（网页1/面灵11）、未注明（原题1） | ⬜ 未开始 |
| 39 | [redo / undo / binlog 与两阶段提交](topics-detail.md#db-log) | MySQL | 13 | 0 | 3 | 10 | 字节（网页3/面灵10） | ⬜ 未开始 |
| 40 | [OOM、内存泄漏、Full GC 频繁、线上排查](topics-detail.md#jvm-tuning) | JVM | 13 | 0 | 1 | 12 | 字节（网页1/面灵12） | ⬜ 未开始 |
| 41 | [Redis 数据结构底层（SDS、Hash、Set、GEO）](topics-detail.md#rd-ds) | Redis | 12 | 2 | 2 | 8 | 字节（网页2/面灵8）、腾讯（原题1）、未注明（原题1） | ⬜ 未开始 |
| 42 | [聚簇索引 / 二级索引 / 回表 / 覆盖索引](topics-detail.md#db-cluster) | MySQL | 12 | 3 | 0 | 9 | 字节（原题2/面灵9）、未注明（原题1） | ⬜ 未开始 |
| 43 | [数据结构基础：数组/链表、栈/队列、二叉树、复杂度、BFS/DFS](topics-detail.md#al-ds-basic) | 算法 | 12 | 2 | 0 | 10 | 字节（原题2/面灵10） | ⬜ 未开始 |
| 44 | [ConcurrentHashMap 线程安全实现（JDK7/8）](topics-detail.md#jb-chm) | Java基础 | 12 | 2 | 1 | 9 | 字节（原题1/网页1/面灵9）、未注明（原题1） | ⬜ 未开始 |
| 45 | [异步/定时任务宕机恢复、续跑、防重](topics-detail.md#ds-async-recovery) | 分布式 | 12 | 1 | 4 | 7 | 字节（原题1/网页4/面灵7） | ⬜ 未开始 |
| 46 | [重复消费与消费幂等](topics-detail.md#ds-mq-dup) | 分布式 | 12 | 1 | 2 | 9 | 字节（网页2/面灵9）、未注明（原题1） | ⬜ 未开始 |
| 47 | [Redis 为什么快 / 线程模型 / IO 线程](topics-detail.md#rd-perf) | Redis | 12 | 1 | 2 | 9 | 字节（网页2/面灵9）、未注明（原题1） | ⬜ 未开始 |
| 48 | [LLM 基础：下一个词预测、注意力、Prefill/Decode、幻觉、蒸馏](topics-detail.md#ag-llm-basic) | AI Agent | 12 | 0 | 1 | 11 | 字节（网页1/面灵11） | ⬜ 未开始 |
| 49 | [过期删除与内存淘汰策略](topics-detail.md#rd-expire) | Redis | 12 | 0 | 2 | 10 | 字节（网页2/面灵10） | ⬜ 未开始 |
| 50 | [LRU 缓存（含 TTL、线程安全）](topics-detail.md#al-lru) | 算法 | 11 | 1 | 2 | 8 | 字节（网页2/面灵8）、腾讯（原题1） | ⬜ 未开始 |
| 51 | [数据库乐观锁 vs 悲观锁（版本号/CAS）](topics-detail.md#db-optimistic) | MySQL | 11 | 3 | 1 | 7 | 字节（原题2/网页1/面灵7）、未注明（原题1） | ⬜ 未开始 |
| 52 | [消息不丢 / 可靠投递](topics-detail.md#ds-mq-reliable) | 分布式 | 11 | 3 | 1 | 7 | 字节（原题2/网页1/面灵7）、未注明（原题1） | ⬜ 未开始 |
| 53 | [知识库建设：入库流程、增量更新、运维、时效性](topics-detail.md#ag-kb-ingest) | AI Agent | 11 | 2 | 6 | 3 | 字节（原题1/网页6/面灵3）、未注明（原题1） | ⬜ 未开始 |
| 54 | [手写 SQL：分组聚合、HAVING、TopN](topics-detail.md#db-sql) | MySQL | 11 | 1 | 2 | 8 | 字节（原题1/网页2/面灵8） | ⬜ 未开始 |
| 55 | [滑动窗口：无重复最长子串及变体](topics-detail.md#al-window) | 算法 | 11 | 0 | 2 | 9 | 字节（网页2/面灵9） | ⬜ 未开始 |
| 56 | [排行榜 / 点赞 / 直播评论等高频计数设计](topics-detail.md#ds-rank-like) | 分布式 | 11 | 0 | 6 | 5 | 字节（网页6/面灵5） | ⬜ 未开始 |
| 57 | [输入 URL 到页面显示](topics-detail.md#nw-url) | 网络 | 11 | 0 | 0 | 11 | 字节（面灵11） | ⬜ 未开始 |
| 58 | [TCP 三次握手：状态、标志位、为什么不能两次](topics-detail.md#nw-handshake) | 网络 | 10 | 2 | 1 | 7 | 字节（网页1/面灵7）、腾讯（原题1）、未注明（原题1） | ⬜ 未开始 |
| 59 | [AI 开放题：最近学的 AI 技术、行业方向、Codex/DeepSeek 等产品原理](topics-detail.md#ag-ai-open) | AI Agent | 10 | 3 | 1 | 6 | 字节（原题1/网页1/面灵6）、未注明（原题2） | ⬜ 未开始 |
| 60 | [Agent 中断恢复：重启、断网、取消、状态持久化](topics-detail.md#ag-recovery) | AI Agent | 10 | 3 | 4 | 3 | 字节（原题1/网页4/面灵3）、未注明（原题2） | ⬜ 未开始 |

## 按分类的完整清单

### Java基础

| # | 知识点 | 合计 | 原题场次 | 网页篇数 | 面灵题次 | 涉及公司 | 状态 |
|---:|---|---:|---:|---:|---:|---|---|
| 1 | [HashMap 底层：结构、冲突、扩容、树化、2 的幂](topics-detail.md#jb-hashmap) | 21 | 2 | 1 | 18 | 字节（原题1/网页1/面灵18）、未注明（原题1） | ⬜ 未开始 |
| 2 | [ConcurrentHashMap 线程安全实现（JDK7/8）](topics-detail.md#jb-chm) | 12 | 2 | 1 | 9 | 字节（原题1/网页1/面灵9）、未注明（原题1） | ⬜ 未开始 |
| 3 | [Java 常用集合 / 栈与队列实现类](topics-detail.md#jb-collections) | 6 | 1 | 0 | 5 | 字节（原题1/面灵5） | ⬜ 未开始 |
| 4 | [语言对比：Java vs Python / C++（编译、内存管理）](topics-detail.md#jb-lang-compare) | 6 | 0 | 1 | 5 | 字节（网页1/面灵5） | ⬜ 未开始 |
| 5 | [反射 / 泛型（类型擦除）](topics-detail.md#jb-reflect-generic) | 6 | 0 | 1 | 5 | 字节（网页1/面灵5） | ⬜ 未开始 |
| 6 | [动态代理：JDK vs CGLIB](topics-detail.md#jb-proxy) | 5 | 0 | 1 | 4 | 字节（网页1/面灵4） | ⬜ 未开始 |
| 7 | [面向对象：三大特性、抽象类与接口、重载与重写](topics-detail.md#jb-oop) | 4 | 1 | 0 | 3 | 字节（面灵3）、未注明（原题1） | ⬜ 未开始 |
| 8 | [String / StringBuilder / StringBuffer](topics-detail.md#jb-string) | 4 | 1 | 1 | 2 | 字节（网页1/面灵2）、未注明（原题1） | ⬜ 未开始 |
| 9 | [JDK 版本新特性 / JDK、JRE、JVM](topics-detail.md#jb-jdk) | 3 | 1 | 0 | 2 | 字节（原题1/面灵2） | ⬜ 未开始 |
| 10 | [设计模式实战](topics-detail.md#jb-designpattern) | 3 | 0 | 0 | 3 | 字节（面灵3） | ⬜ 未开始 |
| 11 | [值传递 vs 引用传递](topics-detail.md#jb-pass) | 2 | 2 | 0 | 0 | 腾讯（原题1）、未注明（原题1） | ⬜ 未开始 |
| 12 | [基本数据类型与包装类](topics-detail.md#jb-types) | 2 | 1 | 0 | 1 | 字节（原题1/面灵1） | ⬜ 未开始 |
| 13 | [Lambda 与函数式接口](topics-detail.md#jb-lambda) | 2 | 0 | 0 | 2 | 字节（面灵2） | ⬜ 未开始 |
| 14 | [本地缓存 Guava / Caffeine 淘汰策略](topics-detail.md#jb-local-cache) | 2 | 0 | 1 | 1 | 字节（网页1/面灵1） | ⬜ 未开始 |
| 15 | [Java 异常体系](topics-detail.md#jb-exception) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 16 | [hashCode 定义与实现](topics-detail.md#jb-hashcode) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 17 | [深拷贝 vs 浅拷贝](topics-detail.md#jb-copy) | 1 | 1 | 0 | 0 | 未注明（原题1） | ⬜ 未开始 |

### 并发

| # | 知识点 | 合计 | 原题场次 | 网页篇数 | 面灵题次 | 涉及公司 | 状态 |
|---:|---|---:|---:|---:|---:|---|---|
| 1 | [线程池：参数、提交流程、队列、拒绝策略、调优](topics-detail.md#cc-threadpool) | 20 | 0 | 4 | 16 | 字节（网页4/面灵16） | ⬜ 未开始 |
| 2 | [并发安全综合：count++、转账代码审查、共享状态](topics-detail.md#cc-safety) | 16 | 1 | 5 | 10 | 字节（原题1/网页5/面灵10） | ⬜ 未开始 |
| 3 | [CAS 原理、ABA、与加锁对比](topics-detail.md#cc-cas) | 10 | 3 | 0 | 7 | 字节（原题2/面灵7）、未注明（原题1） | ⬜ 未开始 |
| 4 | [ThreadLocal 原理、线程池下泄漏、TraceId 传递](topics-detail.md#cc-threadlocal) | 9 | 0 | 2 | 7 | 字节（网页2/面灵7） | ⬜ 未开始 |
| 5 | [虚拟线程：原理、Pinning、适用场景](topics-detail.md#cc-vthread) | 8 | 1 | 4 | 3 | 字节（网页4/面灵3）、腾讯（原题1） | ⬜ 未开始 |
| 6 | [volatile、可见性、JMM、happens-before](topics-detail.md#cc-volatile) | 8 | 2 | 1 | 5 | 字节（原题2/网页1/面灵5） | ⬜ 未开始 |
| 7 | [synchronized 原理、锁升级、与 ReentrantLock 对比](topics-detail.md#cc-sync) | 7 | 1 | 0 | 6 | 字节（面灵6）、未注明（原题1） | ⬜ 未开始 |
| 8 | [Java 锁分类：乐观/悲观、公平/非公平](topics-detail.md#cc-locks) | 7 | 0 | 0 | 7 | 字节（面灵7） | ⬜ 未开始 |
| 9 | [并发度控制：信号量、会话内串行/会话间并行、异步调度器](topics-detail.md#cc-limit) | 6 | 2 | 2 | 2 | 字节（原题2/网页2/面灵2） | ⬜ 未开始 |
| 10 | [CompletableFuture 异步编排与异常传播](topics-detail.md#cc-completable) | 6 | 0 | 1 | 5 | 字节（网页1/面灵5） | ⬜ 未开始 |
| 11 | [AQS 原理与 ReentrantLock 实现](topics-detail.md#cc-aqs) | 5 | 0 | 1 | 4 | 字节（网页1/面灵4） | ⬜ 未开始 |
| 12 | [请求合并 / singleflight](topics-detail.md#cc-singleflight) | 4 | 0 | 2 | 2 | 字节（网页2/面灵2） | ⬜ 未开始 |
| 13 | [线程安全的延迟单例（DCL + volatile）](topics-detail.md#cc-singleton) | 4 | 0 | 2 | 2 | 字节（网页2/面灵2） | ⬜ 未开始 |
| 14 | [Java 并发编程方式 / 创建线程的方式](topics-detail.md#cc-ways) | 1 | 1 | 0 | 0 | 未注明（原题1） | ⬜ 未开始 |
| 15 | [wait vs sleep](topics-detail.md#cc-wait-sleep) | 0 | 0 | 0 | 0 |  | ⬜ 未开始 |

### JVM

| # | 知识点 | 合计 | 原题场次 | 网页篇数 | 面灵题次 | 涉及公司 | 状态 |
|---:|---|---:|---:|---:|---:|---|---|
| 1 | [GC：对象存活判定、回收算法、收集器（G1/CMS/ZGC）、STW](topics-detail.md#jvm-gc) | 14 | 1 | 0 | 13 | 字节（面灵13）、未注明（原题1） | ⬜ 未开始 |
| 2 | [OOM、内存泄漏、Full GC 频繁、线上排查](topics-detail.md#jvm-tuning) | 13 | 0 | 1 | 12 | 字节（网页1/面灵12） | ⬜ 未开始 |
| 3 | [运行时数据区 / 对象创建 / JNI](topics-detail.md#jvm-memory) | 8 | 0 | 0 | 8 | 字节（面灵8） | ⬜ 未开始 |
| 4 | [JIT / GraalVM 原生镜像 / AOT](topics-detail.md#jvm-jit) | 4 | 0 | 1 | 3 | 字节（网页1/面灵3） | ⬜ 未开始 |
| 5 | [类加载与双亲委派](topics-detail.md#jvm-classload) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |

### Spring

| # | 知识点 | 合计 | 原题场次 | 网页篇数 | 面灵题次 | 涉及公司 | 状态 |
|---:|---|---:|---:|---:|---:|---|---|
| 1 | [Spring Boot 自动配置、常用注解、设计模式](topics-detail.md#sp-boot) | 9 | 0 | 0 | 9 | 字节（面灵9） | ⬜ 未开始 |
| 2 | [Bean 生命周期与扩展点](topics-detail.md#sp-bean) | 5 | 1 | 1 | 3 | 字节（网页1/面灵3）、未注明（原题1） | ⬜ 未开始 |
| 3 | [循环依赖与三级缓存](topics-detail.md#sp-circular) | 5 | 0 | 2 | 3 | 字节（网页2/面灵3） | ⬜ 未开始 |
| 4 | [IoC / DI、三层架构协作](topics-detail.md#sp-ioc) | 4 | 1 | 1 | 2 | 字节（网页1/面灵2）、未注明（原题1） | ⬜ 未开始 |
| 5 | [@Transactional 原理与失效场景](topics-detail.md#sp-tx) | 3 | 0 | 0 | 3 | 字节（面灵3） | ⬜ 未开始 |
| 6 | [Spring MVC 请求处理流程](topics-detail.md#sp-mvc) | 2 | 0 | 0 | 2 | 字节（面灵2） | ⬜ 未开始 |
| 7 | [MyBatis 与 Spring Boot 集成](topics-detail.md#sp-mybatis) | 2 | 0 | 1 | 1 | 字节（网页1/面灵1） | ⬜ 未开始 |
| 8 | [AOP 底层原理](topics-detail.md#sp-aop) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |

### MySQL

| # | 知识点 | 合计 | 原题场次 | 网页篇数 | 面灵题次 | 涉及公司 | 状态 |
|---:|---|---:|---:|---:|---:|---|---|
| 1 | [隔离级别、并发问题、RR 与幻读](topics-detail.md#db-isolation) | 29 | 3 | 3 | 23 | 字节（原题1/网页3/面灵23）、腾讯（原题1）、未注明（原题1） | ⬜ 未开始 |
| 2 | [索引底层：为什么用 B+ 树（vs B 树/哈希/二叉树/跳表）](topics-detail.md#db-bplus) | 22 | 6 | 2 | 14 | 字节（原题3/网页2/面灵14）、腾讯（原题1）、未注明（原题2） | ⬜ 未开始 |
| 3 | [事务 ACID 及实现（undo/redo/锁/MVCC）](topics-detail.md#db-acid) | 22 | 4 | 2 | 16 | 字节（原题3/网页2/面灵16）、腾讯（原题1） | ⬜ 未开始 |
| 4 | [慢查询定位与优化（EXPLAIN、执行计划）](topics-detail.md#db-slow) | 18 | 1 | 5 | 12 | 字节（原题1/网页5/面灵12） | ⬜ 未开始 |
| 5 | [MySQL 锁：行/表/页锁、共享/排他、间隙锁/临键锁](topics-detail.md#db-locks) | 17 | 2 | 2 | 13 | 字节（原题1/网页2/面灵13）、未注明（原题1） | ⬜ 未开始 |
| 6 | [索引设计原则、成本与验证（EXPLAIN、ICP）](topics-detail.md#db-index-design) | 15 | 2 | 3 | 10 | 字节（原题2/网页3/面灵10） | ⬜ 未开始 |
| 7 | [联合索引与最左前缀（含范围/排序场景）](topics-detail.md#db-composite) | 14 | 2 | 2 | 10 | 字节（原题1/网页2/面灵10）、腾讯（原题1） | ⬜ 未开始 |
| 8 | [MVCC 与 ReadView、快照读 vs 当前读](topics-detail.md#db-mvcc) | 14 | 3 | 1 | 10 | 字节（原题1/网页1/面灵10）、未注明（原题2） | ⬜ 未开始 |
| 9 | [redo / undo / binlog 与两阶段提交](topics-detail.md#db-log) | 13 | 0 | 3 | 10 | 字节（网页3/面灵10） | ⬜ 未开始 |
| 10 | [聚簇索引 / 二级索引 / 回表 / 覆盖索引](topics-detail.md#db-cluster) | 12 | 3 | 0 | 9 | 字节（原题2/面灵9）、未注明（原题1） | ⬜ 未开始 |
| 11 | [数据库乐观锁 vs 悲观锁（版本号/CAS）](topics-detail.md#db-optimistic) | 11 | 3 | 1 | 7 | 字节（原题2/网页1/面灵7）、未注明（原题1） | ⬜ 未开始 |
| 12 | [手写 SQL：分组聚合、HAVING、TopN](topics-detail.md#db-sql) | 11 | 1 | 2 | 8 | 字节（原题1/网页2/面灵8） | ⬜ 未开始 |
| 13 | [索引失效场景](topics-detail.md#db-index-fail) | 9 | 0 | 0 | 9 | 字节（面灵9） | ⬜ 未开始 |
| 14 | [MySQL 索引类型](topics-detail.md#db-index-types) | 9 | 0 | 0 | 9 | 字节（面灵9） | ⬜ 未开始 |
| 15 | [存储引擎：InnoDB 特性、MyISAM、LSM、Server 层](topics-detail.md#db-engine) | 8 | 1 | 1 | 6 | 字节（网页1/面灵6）、未注明（原题1） | ⬜ 未开始 |
| 16 | [深分页优化与游标分页](topics-detail.md#db-pagination) | 6 | 0 | 2 | 4 | 字节（网页2/面灵4） | ⬜ 未开始 |
| 17 | [数据类型：CHAR/VARCHAR、INT 字节、大文本](topics-detail.md#db-types) | 5 | 0 | 0 | 5 | 字节（面灵5） | ⬜ 未开始 |
| 18 | [Elasticsearch 原理与 MySQL 对比 / 读写分离](topics-detail.md#db-es) | 3 | 1 | 0 | 2 | 字节（面灵2）、未注明（原题1） | ⬜ 未开始 |
| 19 | [分库分表与跨片查询/分页](topics-detail.md#db-sharding) | 3 | 1 | 0 | 2 | 字节（面灵2）、未注明（原题1） | ⬜ 未开始 |

### Redis

| # | 知识点 | 合计 | 原题场次 | 网页篇数 | 面灵题次 | 涉及公司 | 状态 |
|---:|---|---:|---:|---:|---:|---|---|
| 1 | [缓存与数据库一致性：更新顺序、删除失败补偿](topics-detail.md#rd-consistency) | 23 | 2 | 7 | 14 | 字节（原题2/网页7/面灵14） | ⬜ 未开始 |
| 2 | [缓存穿透 / 击穿 / 雪崩、布隆过滤器](topics-detail.md#rd-cache-problems) | 21 | 1 | 3 | 17 | 字节（网页3/面灵17）、未注明（原题1） | ⬜ 未开始 |
| 3 | [何时引入 Redis、缓存与数据库职责边界](topics-detail.md#rd-why) | 14 | 3 | 1 | 10 | 字节（原题3/网页1/面灵10） | ⬜ 未开始 |
| 4 | [主从复制、哨兵、Cluster、槽迁移](topics-detail.md#rd-cluster) | 13 | 2 | 2 | 9 | 字节（网页2/面灵9）、腾讯（原题1）、未注明（原题1） | ⬜ 未开始 |
| 5 | [大 Key / 热 Key 发现与治理](topics-detail.md#rd-bigkey) | 13 | 1 | 4 | 8 | 字节（网页4/面灵8）、未注明（原题1） | ⬜ 未开始 |
| 6 | [ZSet 与跳表](topics-detail.md#rd-zset) | 13 | 1 | 1 | 11 | 字节（网页1/面灵11）、未注明（原题1） | ⬜ 未开始 |
| 7 | [Redis 数据结构底层（SDS、Hash、Set、GEO）](topics-detail.md#rd-ds) | 12 | 2 | 2 | 8 | 字节（网页2/面灵8）、腾讯（原题1）、未注明（原题1） | ⬜ 未开始 |
| 8 | [Redis 为什么快 / 线程模型 / IO 线程](topics-detail.md#rd-perf) | 12 | 1 | 2 | 9 | 字节（网页2/面灵9）、未注明（原题1） | ⬜ 未开始 |
| 9 | [过期删除与内存淘汰策略](topics-detail.md#rd-expire) | 12 | 0 | 2 | 10 | 字节（网页2/面灵10） | ⬜ 未开始 |
| 10 | [持久化 RDB vs AOF](topics-detail.md#rd-persist) | 10 | 1 | 1 | 8 | 字节（网页1/面灵8）、未注明（原题1） | ⬜ 未开始 |
| 11 | [Lua 脚本原子性](topics-detail.md#rd-lua) | 8 | 2 | 1 | 5 | 字节（原题1/网页1/面灵5）、未注明（原题1） | ⬜ 未开始 |
| 12 | [多级缓存 / 本地缓存 / TTL 与命中率](topics-detail.md#rd-multilevel) | 7 | 1 | 1 | 5 | 字节（网页1/面灵5）、未注明（原题1） | ⬜ 未开始 |
| 13 | [Redis Key 设计与结构选择](topics-detail.md#rd-key-design) | 5 | 0 | 0 | 5 | 字节（面灵5） | ⬜ 未开始 |
| 14 | [Redis Stream vs Pub/Sub、进度回放](topics-detail.md#rd-stream) | 3 | 1 | 0 | 2 | 字节（原题1/面灵2） | ⬜ 未开始 |

### 网络

| # | 知识点 | 合计 | 原题场次 | 网页篇数 | 面灵题次 | 涉及公司 | 状态 |
|---:|---|---:|---:|---:|---:|---|---|
| 1 | [输入 URL 到页面显示](topics-detail.md#nw-url) | 11 | 0 | 0 | 11 | 字节（面灵11） | ⬜ 未开始 |
| 2 | [TCP 三次握手：状态、标志位、为什么不能两次](topics-detail.md#nw-handshake) | 10 | 2 | 1 | 7 | 字节（网页1/面灵7）、腾讯（原题1）、未注明（原题1） | ⬜ 未开始 |
| 3 | [TCP 可靠传输与拥塞控制](topics-detail.md#nw-reliable) | 10 | 0 | 3 | 7 | 字节（网页3/面灵7） | ⬜ 未开始 |
| 4 | [WebSocket / SSE / 长轮询 / 直接用 TCP 的取舍](topics-detail.md#nw-ws-sse) | 9 | 3 | 2 | 4 | 字节（原题3/网页2/面灵4） | ⬜ 未开始 |
| 5 | [TCP vs UDP、UDP 场景、UDP 上做可靠](topics-detail.md#nw-tcp-udp) | 8 | 1 | 0 | 7 | 字节（面灵7）、未注明（原题1） | ⬜ 未开始 |
| 6 | [TCP 四次挥手、TIME_WAIT](topics-detail.md#nw-wave) | 8 | 0 | 1 | 7 | 字节（网页1/面灵7） | ⬜ 未开始 |
| 7 | [HTTPS / TLS 握手 / 版本协商（ALPN）](topics-detail.md#nw-https) | 7 | 0 | 1 | 6 | 字节（网页1/面灵6） | ⬜ 未开始 |
| 8 | [登录认证：Cookie/Session、JWT、提前失效](topics-detail.md#nw-cookie-auth) | 6 | 0 | 2 | 4 | 字节（网页2/面灵4） | ⬜ 未开始 |
| 9 | [网络分层、协议栈收发、ARP、抓包、跨网关寻址](topics-detail.md#nw-osi) | 6 | 0 | 4 | 2 | 字节（网页4/面灵2） | ⬜ 未开始 |
| 10 | [HTTP/1.1、2、3 演进、多路复用、队头阻塞、QUIC](topics-detail.md#nw-http-ver) | 5 | 1 | 2 | 2 | 字节（原题1/网页2/面灵2） | ⬜ 未开始 |
| 11 | [HTTP 报文、方法、状态码、GET vs POST](topics-detail.md#nw-http-basic) | 4 | 0 | 0 | 4 | 字节（面灵4） | ⬜ 未开始 |
| 12 | [DNS 解析过程](topics-detail.md#nw-dns) | 3 | 0 | 0 | 3 | 字节（面灵3） | ⬜ 未开始 |
| 13 | [计网综合深入追问](topics-detail.md#nw-general) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 14 | [断点续传如何实现？如何保证本地与远端一致？](topics-detail.md#nw-misc-ml-byte-q219) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 15 | [TCP 粘包/拆包问题及解决方案](topics-detail.md#nw-misc-ml-byte-q239) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 16 | [CDN 与负载均衡分别是什么](topics-detail.md#nw-misc-ml-byte-q241) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 17 | [断点续传：Range 请求与 206，分片大小由谁决定](topics-detail.md#nw-misc-ml-byte-q242) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 18 | [浏览器缓存：强缓存与协商缓存如何配合](topics-detail.md#nw-misc-ml-byte-q244) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 19 | [HTTP 服务器的阻塞点、缓冲区和跨线程队列如何分析？](topics-detail.md#nw-misc-web-byte-024-q01) | 1 | 0 | 1 | 0 | 字节（网页1） | ⬜ 未开始 |
| 20 | [文件断点续传的分片与恢复职责应由哪一侧承担？](topics-detail.md#nw-misc-web-byte-031-q02) | 1 | 0 | 1 | 0 | 字节（网页1） | ⬜ 未开始 |
| 21 | [浏览器强缓存和条件请求应怎样协同？](topics-detail.md#nw-misc-web-byte-080-q01) | 1 | 0 | 1 | 0 | 字节（网页1） | ⬜ 未开始 |
| 22 | [长短连接如何影响请求交互与资源使用？](topics-detail.md#nw-misc-web-byte-153-q02) | 1 | 0 | 1 | 0 | 字节（网页1） | ⬜ 未开始 |

### OS

| # | 知识点 | 合计 | 原题场次 | 网页篇数 | 面灵题次 | 涉及公司 | 状态 |
|---:|---|---:|---:|---:|---:|---|---|
| 1 | [进程 / 线程 / 协程，内核线程与用户线程](topics-detail.md#os-proc-thread) | 14 | 1 | 1 | 12 | 字节（网页1/面灵12）、腾讯（原题1） | ⬜ 未开始 |
| 2 | [虚拟内存、进程地址空间、栈与堆](topics-detail.md#os-vm) | 7 | 1 | 2 | 4 | 字节（网页2/面灵4）、腾讯（原题1） | ⬜ 未开始 |
| 3 | [死锁：必要条件、避免、检测](topics-detail.md#os-deadlock) | 6 | 1 | 1 | 4 | 字节（网页1/面灵4）、腾讯（原题1） | ⬜ 未开始 |
| 4 | [IO 模型与多路复用：select / poll / epoll、ET/LT](topics-detail.md#os-io) | 6 | 1 | 2 | 3 | 字节（网页2/面灵3）、腾讯（原题1） | ⬜ 未开始 |
| 5 | [用户态 vs 内核态、系统调用权限](topics-detail.md#os-kernel) | 6 | 1 | 1 | 4 | 字节（原题1/网页1/面灵4） | ⬜ 未开始 |
| 6 | [Linux 命令、文件系统、软硬链接、CPU 100% 排查](topics-detail.md#os-linux) | 5 | 1 | 1 | 3 | 字节（网页1/面灵3）、未注明（原题1） | ⬜ 未开始 |
| 7 | [进程间通信 / 线程间同步](topics-detail.md#os-ipc) | 5 | 0 | 0 | 5 | 字节（面灵5） | ⬜ 未开始 |
| 8 | [互斥锁 vs 自旋锁、多核同步](topics-detail.md#os-locks) | 5 | 0 | 2 | 3 | 字节（网页2/面灵3） | ⬜ 未开始 |
| 9 | [CPU 调度算法](topics-detail.md#os-sched) | 3 | 0 | 0 | 3 | 字节（面灵3） | ⬜ 未开始 |
| 10 | [Linux 容器：Docker 隔离、文件共享、K8s](topics-detail.md#os-container) | 2 | 1 | 0 | 1 | 字节（面灵1）、未注明（原题1） | ⬜ 未开始 |
| 11 | [操作系统体系化理解](topics-detail.md#os-general) | 2 | 0 | 0 | 2 | 字节（面灵2） | ⬜ 未开始 |
| 12 | [内存碎片：内部/外部碎片及内存池管理](topics-detail.md#os-misc-ml-byte-q250) | 2 | 0 | 0 | 2 | 字节（面灵2） | ⬜ 未开始 |
| 13 | [Windows 和 Linux 操作系统有哪些区别？](topics-detail.md#os-misc-exp-013-q10) | 1 | 1 | 0 | 0 | 字节（原题1） | ⬜ 未开始 |
| 14 | [Windows 和 Linux 的线程创建机制有什么不同？](topics-detail.md#os-misc-exp-013-q11) | 1 | 1 | 0 | 0 | 字节（原题1） | ⬜ 未开始 |
| 15 | [磁盘顺序读写快，为什么不都用顺序读写](topics-detail.md#os-misc-ml-byte-q253) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 16 | [了解网卡驱动吗](topics-detail.md#os-misc-ml-byte-q254) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 17 | [可执行文件从加载到执行经历哪些步骤](topics-detail.md#os-misc-ml-byte-q255) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 18 | [CPU 各级存储（寄存器/Cache/内存/磁盘）速度对比](topics-detail.md#os-misc-ml-byte-q256) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |

### 分布式

| # | 知识点 | 合计 | 原题场次 | 网页篇数 | 面灵题次 | 涉及公司 | 状态 |
|---:|---|---:|---:|---:|---:|---|---|
| 1 | [MQ 作用、选型、Kafka 架构与高性能](topics-detail.md#ds-mq-basic) | 29 | 2 | 2 | 25 | 字节（原题1/网页2/面灵25）、未注明（原题1） | ⬜ 未开始 |
| 2 | [RPC 框架、注册发现、负载均衡、一致性哈希、序列化](topics-detail.md#ds-rpc) | 27 | 1 | 4 | 22 | 字节（原题1/网页4/面灵22） | ⬜ 未开始 |
| 3 | [限流 / 熔断 / 降级（令牌桶、滑动窗口、分布式限流）](topics-detail.md#ds-ratelimit) | 24 | 2 | 5 | 17 | 字节（原题1/网页5/面灵17）、未注明（原题1） | ⬜ 未开始 |
| 4 | [秒杀：防超卖、一人一单、Redis 预扣与补偿](topics-detail.md#ds-seckill) | 23 | 2 | 6 | 15 | 字节（原题1/网页6/面灵15）、未注明（原题1） | ⬜ 未开始 |
| 5 | [分布式锁：Redis/ZK 实现、续期、RedLock 边界](topics-detail.md#ds-lock) | 21 | 0 | 6 | 15 | 字节（网页6/面灵15） | ⬜ 未开始 |
| 6 | [分布式事务：TCC / Saga / 消息最终一致](topics-detail.md#ds-tx) | 18 | 0 | 6 | 12 | 字节（网页6/面灵12） | ⬜ 未开始 |
| 7 | [性能指标、RT 升高排查、监控、压测（P99）](topics-detail.md#ds-perf-monitor) | 17 | 1 | 6 | 10 | 字节（网页6/面灵10）、未注明（原题1） | ⬜ 未开始 |
| 8 | [海量数据：Top K、超内存排序/统计、去重](topics-detail.md#ds-massive) | 15 | 1 | 7 | 7 | 字节（网页7/面灵7）、未注明（原题1） | ⬜ 未开始 |
| 9 | [异步/定时任务宕机恢复、续跑、防重](topics-detail.md#ds-async-recovery) | 12 | 1 | 4 | 7 | 字节（原题1/网页4/面灵7） | ⬜ 未开始 |
| 10 | [重复消费与消费幂等](topics-detail.md#ds-mq-dup) | 12 | 1 | 2 | 9 | 字节（网页2/面灵9）、未注明（原题1） | ⬜ 未开始 |
| 11 | [消息不丢 / 可靠投递](topics-detail.md#ds-mq-reliable) | 11 | 3 | 1 | 7 | 字节（原题2/网页1/面灵7）、未注明（原题1） | ⬜ 未开始 |
| 12 | [排行榜 / 点赞 / 直播评论等高频计数设计](topics-detail.md#ds-rank-like) | 11 | 0 | 6 | 5 | 字节（网页6/面灵5） | ⬜ 未开始 |
| 13 | [接口幂等：幂等键、唯一索引、请求级 vs 会话级](topics-detail.md#ds-idempotent) | 10 | 1 | 4 | 5 | 字节（原题1/网页4/面灵5） | ⬜ 未开始 |
| 14 | [消息积压排查与处理](topics-detail.md#ds-mq-backlog) | 10 | 0 | 4 | 6 | 字节（网页4/面灵6） | ⬜ 未开始 |
| 15 | [超时重试、退避、结果未知的恢复](topics-detail.md#ds-retry) | 9 | 0 | 3 | 6 | 字节（网页3/面灵6） | ⬜ 未开始 |
| 16 | [推送/流式断线续传与补发](topics-detail.md#ds-push-resume) | 8 | 1 | 5 | 2 | 字节（原题1/网页5/面灵2） | ⬜ 未开始 |
| 17 | [稳定性设计：资损防护、故障隔离、流量突增](topics-detail.md#ds-stability) | 8 | 1 | 1 | 6 | 字节（网页1/面灵6）、未注明（原题1） | ⬜ 未开始 |
| 18 | [顺序消费](topics-detail.md#ds-mq-order) | 7 | 1 | 2 | 4 | 字节（网页2/面灵4）、未注明（原题1） | ⬜ 未开始 |
| 19 | [Raft / ZAB / ZooKeeper](topics-detail.md#ds-consensus) | 7 | 0 | 0 | 7 | 字节（面灵7） | ⬜ 未开始 |
| 20 | [微服务拆分 / DDD / 部署](topics-detail.md#ds-microservice) | 7 | 0 | 2 | 5 | 字节（网页2/面灵5） | ⬜ 未开始 |
| 21 | [CAP、强一致 vs 最终一致、Redis 是 CP 还是 AP](topics-detail.md#ds-cap) | 6 | 2 | 0 | 4 | 字节（面灵4）、腾讯（原题1）、未注明（原题1） | ⬜ 未开始 |
| 22 | [电商系统设计：商品/订单/大促](topics-detail.md#ds-ecommerce) | 5 | 1 | 1 | 3 | 字节（原题1/网页1/面灵3） | ⬜ 未开始 |
| 23 | [延迟任务 / 超时取消订单 / 定时任务重叠](topics-detail.md#ds-delay-task) | 5 | 0 | 4 | 1 | 字节（网页4/面灵1） | ⬜ 未开始 |
| 24 | [延迟消息 / 死信队列 / 消费失败重试](topics-detail.md#ds-mq-delay) | 5 | 0 | 2 | 3 | 字节（网页2/面灵3） | ⬜ 未开始 |
| 25 | [多 Worker 抢任务：行锁、租约、心跳](topics-detail.md#ds-task-claim) | 4 | 1 | 2 | 1 | 字节（原题1/网页2/面灵1） | ⬜ 未开始 |
| 26 | [Feed 推拉模式 / 亿级关注关系](topics-detail.md#ds-feed-social) | 4 | 0 | 2 | 2 | 字节（网页2/面灵2） | ⬜ 未开始 |
| 27 | [抢红包系统设计](topics-detail.md#ds-redpacket) | 3 | 0 | 1 | 2 | 字节（网页1/面灵2） | ⬜ 未开始 |
| 28 | [长视频分片处理 / 播放流畅](topics-detail.md#ds-video) | 3 | 0 | 1 | 2 | 字节（网页1/面灵2） | ⬜ 未开始 |
| 29 | [设计背包接口 Bag.addItem(itemid, count, maxcou…](topics-detail.md#ds-design-other-ml-byte-q191) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 30 | [注册流程中布隆过滤器、分布式锁、唯一索引各解决什么？](topics-detail.md#ds-design-other-ml-byte-q196) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 31 | [十万人抢一千座位且优先长途乘客的购票系统](topics-detail.md#ds-design-other-ml-byte-q197) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 32 | [商家创建券模板后 C 端如何知道有哪些券可领？](topics-detail.md#ds-design-other-ml-byte-q200) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 33 | [平台要支持多用户并发，哪些地方要改？](topics-detail.md#ds-design-other-ml-byte-q210) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 34 | [每段生成内容都写库，量大后如何处理？](topics-detail.md#ds-design-other-ml-byte-q211) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 35 | [同步日志如何改为异步？丢失如何兜底？](topics-detail.md#ds-design-other-ml-byte-q218) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 36 | [设计高可用分布式文件存储系统](topics-detail.md#ds-design-other-ml-byte-q221) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 37 | [如何抽象统一的业务执行流程？](topics-detail.md#ds-design-other-ml-byte-q225) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 38 | [规则从几十条增到上万条，架构如何调整？](topics-detail.md#ds-design-other-ml-byte-q227) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 39 | [设计支持百万并发的 Serverless 函数平台](topics-detail.md#ds-design-other-ml-byte-q228) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 40 | [设计支持多模型混合部署的 AI 推理平台](topics-detail.md#ds-design-other-ml-byte-q229) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 41 | [设计 AIGC 内容审核系统](topics-detail.md#ds-design-other-ml-byte-q230) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 42 | [设计信息流自动化测试工具](topics-detail.md#ds-design-other-ml-byte-q231) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 43 | [多租户架构如何设计？](topics-detail.md#ds-design-other-ml-byte-q232) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 44 | [业务场景分析：接口设计与请求处理流程](topics-detail.md#ds-design-other-ml-byte-q234) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 45 | [怎样把重复业务步骤抽象为可复用的执行流程？](topics-detail.md#ds-design-other-web-byte-013-q01) | 1 | 0 | 1 | 0 | 字节（网页1） | ⬜ 未开始 |
| 46 | [带堆叠上限的背包写入接口，应怎样处理容量与累加？](topics-detail.md#ds-design-other-web-byte-026-q02) | 1 | 0 | 1 | 0 | 字节（网页1） | ⬜ 未开始 |
| 47 | [注册流程中的过滤器、锁与唯一约束各防哪类问题？](topics-detail.md#ds-design-other-web-byte-061-q01) | 1 | 0 | 1 | 0 | 字节（网页1） | ⬜ 未开始 |
| 48 | [预约服务怎样协调 Redis、数据库与并发请求？](topics-detail.md#ds-design-other-web-byte-110-q01) | 1 | 0 | 1 | 0 | 字节（网页1） | ⬜ 未开始 |
| 49 | [百万并发函数平台如何拆解冷启动与资源调度？](topics-detail.md#ds-design-other-web-byte-139-q02) | 1 | 0 | 1 | 0 | 字节（网页1） | ⬜ 未开始 |
| 50 | [多模型推理平台怎样安排动态批处理与部署？](topics-detail.md#ds-design-other-web-byte-149-q01) | 1 | 0 | 1 | 0 | 字节（网页1） | ⬜ 未开始 |
| 51 | [内容审核平台如何兼顾模型输出与服务可靠性？](topics-detail.md#ds-design-other-web-byte-149-q02) | 1 | 0 | 1 | 0 | 字节（网页1） | ⬜ 未开始 |
| 52 | [多租户系统怎样划分数据与业务边界？](topics-detail.md#ds-design-other-web-byte-169-q01) | 1 | 0 | 1 | 0 | 字节（网页1） | ⬜ 未开始 |
| 53 | [全局 ID / 雪花算法](topics-detail.md#ds-id) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 54 | [短链系统设计](topics-detail.md#ds-shortlink) | 1 | 1 | 0 | 0 | 未注明（原题1） | ⬜ 未开始 |

### AI Agent

| # | 知识点 | 合计 | 原题场次 | 网页篇数 | 面灵题次 | 涉及公司 | 状态 |
|---:|---|---:|---:|---:|---:|---|---|
| 1 | [AI Coding 实践：工具、流程、人工介入、利弊](topics-detail.md#ag-ai-coding) | 31 | 3 | 3 | 25 | 字节（原题2/网页3/面灵25）、未注明（原题1） | ⬜ 未开始 |
| 2 | [MCP / Skill / Function Call / A2A / Workflow 的区别与选型](topics-detail.md#ag-mcp-skill) | 25 | 0 | 10 | 15 | 字节（网页10/面灵15） | ⬜ 未开始 |
| 3 | [RAG 全链路：解决什么问题、一次请求从输入到输出](topics-detail.md#ag-rag-pipeline) | 22 | 3 | 1 | 18 | 字节（原题2/网页1/面灵18）、未注明（原题1） | ⬜ 未开始 |
| 4 | [ReAct / Plan-Execute：循环、终止条件、防死循环](topics-detail.md#ag-react) | 19 | 0 | 10 | 9 | 字节（网页10/面灵9） | ⬜ 未开始 |
| 5 | [混合检索：BM25 + 向量、RRF 融合、权重](topics-detail.md#ag-hybrid) | 18 | 3 | 3 | 12 | 字节（原题2/网页3/面灵12）、未注明（原题1） | ⬜ 未开始 |
| 6 | [Agent 记忆：短期/长期分层、存储、抽取、冲突、召回](topics-detail.md#ag-memory) | 18 | 3 | 10 | 5 | 字节（原题1/网页10/面灵5）、未注明（原题2） | ⬜ 未开始 |
| 7 | [上下文工程：超长上下文、压缩、滑窗/摘要、超大工具结果](topics-detail.md#ag-context) | 17 | 3 | 9 | 5 | 字节（原题1/网页9/面灵5）、未注明（原题2） | ⬜ 未开始 |
| 8 | [Harness / Agent Runtime：职责、自研 vs 框架](topics-detail.md#ag-harness) | 17 | 1 | 7 | 9 | 字节（原题1/网页7/面灵9） | ⬜ 未开始 |
| 9 | [召回优化：查询改写、元数据过滤、阈值拒答](topics-detail.md#ag-recall-opt) | 16 | 4 | 0 | 12 | 字节（原题2/面灵12）、未注明（原题2） | ⬜ 未开始 |
| 10 | [Agent 评测：指标、评测集、LLM Judge、回归验证](topics-detail.md#ag-eval) | 15 | 1 | 10 | 4 | 字节（网页10/面灵4）、未注明（原题1） | ⬜ 未开始 |
| 11 | [RAG 文档切块：chunk 大小、父子块、重叠、语义完整](topics-detail.md#ag-chunk) | 14 | 2 | 3 | 9 | 字节（原题1/网页3/面灵9）、未注明（原题1） | ⬜ 未开始 |
| 12 | [LLM 基础：下一个词预测、注意力、Prefill/Decode、幻觉、蒸馏](topics-detail.md#ag-llm-basic) | 12 | 0 | 1 | 11 | 字节（网页1/面灵11） | ⬜ 未开始 |
| 13 | [知识库建设：入库流程、增量更新、运维、时效性](topics-detail.md#ag-kb-ingest) | 11 | 2 | 6 | 3 | 字节（原题1/网页6/面灵3）、未注明（原题1） | ⬜ 未开始 |
| 14 | [AI 开放题：最近学的 AI 技术、行业方向、Codex/DeepSeek 等产品原理](topics-detail.md#ag-ai-open) | 10 | 3 | 1 | 6 | 字节（原题1/网页1/面灵6）、未注明（原题2） | ⬜ 未开始 |
| 15 | [Agent 中断恢复：重启、断网、取消、状态持久化](topics-detail.md#ag-recovery) | 10 | 3 | 4 | 3 | 字节（原题1/网页4/面灵3）、未注明（原题2） | ⬜ 未开始 |
| 16 | [多 Agent：必要性、分工、通信、上下文传递](topics-detail.md#ag-multi) | 10 | 2 | 5 | 3 | 字节（原题1/网页5/面灵3）、未注明（原题1） | ⬜ 未开始 |
| 17 | [工具调用机制：谁决定、并行/串行、选错工具、工具多时准确率](topics-detail.md#ag-tool) | 10 | 1 | 3 | 6 | 字节（原题1/网页3/面灵6） | ⬜ 未开始 |
| 18 | [工具调用可靠性：失败、超时、重试、重复执行、多写操作](topics-detail.md#ag-tool-reliability) | 9 | 3 | 3 | 3 | 字节（原题2/网页3/面灵3）、未注明（原题1） | ⬜ 未开始 |
| 19 | [RAG 检索评测：Hit@K、Recall、MRR、评测集代表性](topics-detail.md#ag-rag-eval) | 9 | 1 | 5 | 3 | 字节（网页5/面灵3）、未注明（原题1） | ⬜ 未开始 |
| 20 | [Agent 场景设计：客服、会议纪要、资金操作、风控](topics-detail.md#ag-scenario) | 9 | 0 | 5 | 4 | 字节（网页5/面灵4） | ⬜ 未开始 |
| 21 | [Agent 安全：提示词注入、沙箱、权限隔离](topics-detail.md#ag-security) | 6 | 1 | 3 | 2 | 字节（网页3/面灵2）、未注明（原题1） | ⬜ 未开始 |
| 22 | [Rerank 重排：为什么需要、怎么做](topics-detail.md#ag-rerank) | 5 | 3 | 2 | 0 | 字节（原题3/网页2） | ⬜ 未开始 |
| 23 | [模型调用成本与限流：Token 限额、429、重复计费](topics-detail.md#ag-llm-cost) | 5 | 2 | 2 | 1 | 字节（原题2/网页2/面灵1） | ⬜ 未开始 |
| 24 | [向量检索原理：相似度、HNSW/IVF、Embedding 选型](topics-detail.md#ag-vector) | 5 | 1 | 0 | 4 | 字节（面灵4）、未注明（原题1） | ⬜ 未开始 |
| 25 | [Prompt 设计与结构化输出约束](topics-detail.md#ag-prompt) | 5 | 0 | 2 | 3 | 字节（网页2/面灵3） | ⬜ 未开始 |
| 26 | [RAG 回答错误排查：召回 vs 生成](topics-detail.md#ag-rag-debug) | 5 | 0 | 2 | 3 | 字节（网页2/面灵3） | ⬜ 未开始 |
| 27 | [流式输出：SSE 选型、断线续流、中间过程与最终答案](topics-detail.md#ag-stream) | 5 | 0 | 3 | 2 | 字节（网页3/面灵2） | ⬜ 未开始 |
| 28 | [知识图谱 / GraphRAG：实体去重、多跳](topics-detail.md#ag-graphrag) | 4 | 0 | 1 | 3 | 字节（网页1/面灵3） | ⬜ 未开始 |
| 29 | [Agent 链路追踪与可观测性：字段、存储、索引](topics-detail.md#ag-observability) | 3 | 2 | 1 | 0 | 字节（原题2/网页1） | ⬜ 未开始 |
| 30 | [LangChain vs LangGraph 等框架选型](topics-detail.md#ag-framework) | 3 | 0 | 1 | 2 | 字节（网页1/面灵2） | ⬜ 未开始 |
| 31 | [Agent 端到端延迟优化](topics-detail.md#ag-perf) | 2 | 1 | 0 | 1 | 字节（原题1/面灵1） | ⬜ 未开始 |
| 32 | [工具返回动态 UI / 结构化输出失败兜底](topics-detail.md#ag-genui) | 2 | 0 | 2 | 0 | 字节（网页2） | ⬜ 未开始 |
| 33 | [Python GIL 对 Agent 并发的影响](topics-detail.md#ag-concurrency) | 1 | 0 | 1 | 0 | 字节（网页1） | ⬜ 未开始 |
| 34 | [强化学习优化 Agent：过程奖励、轨迹采样](topics-detail.md#ag-rl) | 1 | 1 | 0 | 0 | 未注明（原题1） | ⬜ 未开始 |

### 项目

| # | 知识点 | 合计 | 原题场次 | 网页篇数 | 面灵题次 | 涉及公司 | 状态 |
|---:|---|---:|---:|---:|---:|---|---|
| 1 | [项目 / 实习介绍：背景、目标、做了什么](topics-detail.md#pj-intro) | 63 | 7 | 2 | 54 | 字节（原题3/网页2/面灵54）、未注明（原题4） | ⬜ 未开始 |
| 2 | [项目难点与解决过程](topics-detail.md#pj-difficulty) | 47 | 7 | 1 | 39 | 字节（原题3/网页1/面灵39）、未注明（原题4） | ⬜ 未开始 |
| 3 | [技术选型：为什么选 A 不选 B](topics-detail.md#pj-choice) | 40 | 10 | 7 | 23 | 字节（原题7/网页7/面灵23）、未注明（原题3） | ⬜ 未开始 |
| 4 | [个人职责、独立/协作、项目真实性](topics-detail.md#pj-role) | 36 | 5 | 2 | 29 | 字节（原题2/网页2/面灵29）、未注明（原题3） | ⬜ 未开始 |
| 5 | [指标口径、基线、测试条件](topics-detail.md#pj-metrics) | 36 | 3 | 12 | 21 | 字节（原题1/网页12/面灵21）、未注明（原题2） | ⬜ 未开始 |
| 6 | [简历名词具体怎么实现（细到字段/协议）](topics-detail.md#pj-impl) | 34 | 6 | 5 | 23 | 字节（原题4/网页5/面灵23）、未注明（原题2） | ⬜ 未开始 |
| 7 | [项目整体架构 / 按一次请求讲完整链路](topics-detail.md#pj-arch) | 26 | 1 | 4 | 21 | 字节（网页4/面灵21）、未注明（原题1） | ⬜ 未开始 |
| 8 | [数据存储、表设计、数据规模](topics-detail.md#pj-data) | 17 | 1 | 1 | 15 | 字节（网页1/面灵15）、未注明（原题1） | ⬜ 未开始 |
| 9 | [项目里缓存/线程池/锁/MQ 的作用与前后对比](topics-detail.md#pj-middleware) | 14 | 0 | 0 | 14 | 字节（面灵14） | ⬜ 未开始 |
| 10 | [异常、失败与边界场景兜底](topics-detail.md#pj-fallback) | 12 | 1 | 0 | 11 | 字节（面灵11）、未注明（原题1） | ⬜ 未开始 |
| 11 | [优化点、重做会怎么改、方案演进](topics-detail.md#pj-improve) | 11 | 3 | 0 | 8 | 字节（原题2/面灵8）、未注明（原题1） | ⬜ 未开始 |
| 12 | [是否上线、真实用户与业务收益](topics-detail.md#pj-landing) | 11 | 2 | 0 | 9 | 字节（原题1/面灵9）、未注明（原题1） | ⬜ 未开始 |
| 13 | [项目动机、商业化、与竞品/通用 AI 对比](topics-detail.md#pj-why) | 11 | 1 | 0 | 10 | 字节（原题1/面灵10） | ⬜ 未开始 |
| 14 | [项目里的并发、一致性、幂等怎么保证](topics-detail.md#pj-consistency) | 6 | 0 | 0 | 6 | 字节（面灵6） | ⬜ 未开始 |
| 15 | [测试与上线质量保障](topics-detail.md#pj-test) | 2 | 1 | 1 | 0 | 字节（网页1）、未注明（原题1） | ⬜ 未开始 |
| 16 | [基于原项目约束做场景扩展](topics-detail.md#pj-scene-extend) | 1 | 0 | 1 | 0 | 字节（网页1） | ⬜ 未开始 |

### 算法

| # | 知识点 | 合计 | 原题场次 | 网页篇数 | 面灵题次 | 涉及公司 | 状态 |
|---:|---|---:|---:|---:|---:|---|---|
| 1 | [数据结构基础：数组/链表、栈/队列、二叉树、复杂度、BFS/DFS](topics-detail.md#al-ds-basic) | 12 | 2 | 0 | 10 | 字节（原题2/面灵10） | ⬜ 未开始 |
| 2 | [LRU 缓存（含 TTL、线程安全）](topics-detail.md#al-lru) | 11 | 1 | 2 | 8 | 字节（网页2/面灵8）、腾讯（原题1） | ⬜ 未开始 |
| 3 | [滑动窗口：无重复最长子串及变体](topics-detail.md#al-window) | 11 | 0 | 2 | 9 | 字节（网页2/面灵9） | ⬜ 未开始 |
| 4 | [K 个一组翻转链表（LC 25）](topics-detail.md#al-reverse-k) | 9 | 1 | 1 | 7 | 字节（原题1/网页1/面灵7） | ⬜ 未开始 |
| 5 | [链表基础：判环、倒数第 K 个、相交、设计链表](topics-detail.md#al-linkedlist) | 9 | 0 | 2 | 7 | 字节（网页2/面灵7） | ⬜ 未开始 |
| 6 | [二叉树层序遍历 / 右视图](topics-detail.md#al-levelorder) | 7 | 1 | 1 | 5 | 字节（原题1/网页1/面灵5） | ⬜ 未开始 |
| 7 | [最大子数组和 / 乘积最大子数组（LC 53 / 152）](topics-detail.md#al-maxsub) | 7 | 1 | 1 | 5 | 字节（网页1/面灵5）、未注明（原题1） | ⬜ 未开始 |
| 8 | [Top K / 第 K 大 / 前 K 高频](topics-detail.md#al-topk) | 6 | 1 | 3 | 2 | 字节（网页3/面灵2）、腾讯（原题1） | ⬜ 未开始 |
| 9 | [LC 200 岛屿数量](topics-detail.md#al-island) | 6 | 0 | 0 | 6 | 字节（面灵6） | ⬜ 未开始 |
| 10 | [题目未公开的现场算法题](topics-detail.md#al-unknown) | 6 | 0 | 0 | 6 | 字节（面灵6） | ⬜ 未开始 |
| 11 | [最长公共子序列 / 子串（输出具体序列）](topics-detail.md#al-lcs) | 5 | 0 | 2 | 3 | 字节（网页2/面灵3） | ⬜ 未开始 |
| 12 | [用给定数字组成 ≤ n 的最大数（类 LC 902）](topics-detail.md#al-maxnum) | 5 | 0 | 1 | 4 | 字节（网页1/面灵4） | ⬜ 未开始 |
| 13 | [用栈实现队列 / 最小(大)栈](topics-detail.md#al-stack-queue) | 5 | 0 | 0 | 5 | 字节（面灵5） | ⬜ 未开始 |
| 14 | [买卖股票系列（LC 121 / 123 / 188）](topics-detail.md#al-stock) | 5 | 0 | 2 | 3 | 字节（网页2/面灵3） | ⬜ 未开始 |
| 15 | [LC 198 打家劫舍](topics-detail.md#al-rob) | 4 | 1 | 0 | 3 | 字节（面灵3）、未注明（原题1） | ⬜ 未开始 |
| 16 | [全排列 / 第 k 个排列 / 分割回文串（回溯）](topics-detail.md#al-permutation) | 4 | 0 | 1 | 3 | 字节（网页1/面灵3） | ⬜ 未开始 |
| 17 | [红黑树：规则、复杂度、与哈希表/AVL 的取舍](topics-detail.md#al-rbtree) | 3 | 1 | 0 | 2 | 字节（面灵2）、腾讯（原题1） | ⬜ 未开始 |
| 18 | [括号类：有效括号 / 最长有效括号 / 括号生成](topics-detail.md#al-bracket) | 3 | 1 | 0 | 2 | 字节（原题1/面灵2） | ⬜ 未开始 |
| 19 | [LC 206 反转链表（递归 + 迭代）](topics-detail.md#al-reverse-list) | 3 | 1 | 0 | 2 | 字节（面灵2）、未注明（原题1） | ⬜ 未开始 |
| 20 | [树的子结构（剑指 26）](topics-detail.md#al-subtree) | 3 | 1 | 1 | 1 | 字节（原题1/网页1/面灵1） | ⬜ 未开始 |
| 21 | [LC 2 / 445 两数相加](topics-detail.md#al-addtwo) | 3 | 0 | 0 | 3 | 字节（面灵3） | ⬜ 未开始 |
| 22 | [有向图判环 / 服务循环依赖检测](topics-detail.md#al-graph) | 3 | 0 | 1 | 2 | 字节（网页1/面灵2） | ⬜ 未开始 |
| 23 | [超运算 / 大数字符串模拟](topics-detail.md#al-hyperop) | 3 | 0 | 1 | 2 | 字节（网页1/面灵2） | ⬜ 未开始 |
| 24 | [LC 236 二叉树最近公共祖先](topics-detail.md#al-lca) | 3 | 0 | 0 | 3 | 字节（面灵3） | ⬜ 未开始 |
| 25 | [LC 300 最长递增子序列](topics-detail.md#al-lis) | 3 | 0 | 0 | 3 | 字节（面灵3） | ⬜ 未开始 |
| 26 | [日志 / 数组频次统计（O(n)）](topics-detail.md#al-logcount) | 3 | 0 | 1 | 2 | 字节（网页1/面灵2） | ⬜ 未开始 |
| 27 | [合并有序链表（LC 21 / 23）](topics-detail.md#al-merge-list) | 3 | 0 | 1 | 2 | 字节（网页1/面灵2） | ⬜ 未开始 |
| 28 | [数字与字符串互转（符号、小数）](topics-detail.md#al-num2str) | 3 | 0 | 1 | 2 | 字节（网页1/面灵2） | ⬜ 未开始 |
| 29 | [LC 31 下一个排列](topics-detail.md#al-other-ml-byte-q284) | 3 | 0 | 0 | 3 | 字节（面灵3） | ⬜ 未开始 |
| 30 | [排序算法与快排](topics-detail.md#al-sort) | 3 | 0 | 0 | 3 | 字节（面灵3） | ⬜ 未开始 |
| 31 | [LC 169 多数元素](topics-detail.md#al-majority) | 2 | 1 | 0 | 1 | 字节（面灵1）、未注明（原题1） | ⬜ 未开始 |
| 32 | [旋转排序数组二分（LC 33 / 153）](topics-detail.md#al-binsearch) | 2 | 0 | 0 | 2 | 字节（面灵2） | ⬜ 未开始 |
| 33 | [网格路径计数（LC 62 不同路径）](topics-detail.md#al-dp-grid) | 2 | 0 | 1 | 1 | 字节（网页1/面灵1） | ⬜ 未开始 |
| 34 | [两个降序数组找第 K 大（LC 4 变体）](topics-detail.md#al-kth) | 2 | 0 | 1 | 1 | 字节（网页1/面灵1） | ⬜ 未开始 |
| 35 | [质数：LC 204 计数质数 / 求第 n 个素数](topics-detail.md#al-other-ml-byte-q287) | 2 | 0 | 0 | 2 | 字节（面灵2） | ⬜ 未开始 |
| 36 | [LC 437 路径总和 III](topics-detail.md#al-other-ml-byte-q296) | 2 | 0 | 0 | 2 | 字节（面灵2） | ⬜ 未开始 |
| 37 | [不调库实现洗牌（Fisher-Yates）](topics-detail.md#al-shuffle) | 2 | 0 | 1 | 1 | 字节（网页1/面灵1） | ⬜ 未开始 |
| 38 | [LC 88 合并两个有序数组](topics-detail.md#al-merge-array) | 1 | 1 | 0 | 0 | 字节（原题1） | ⬜ 未开始 |
| 39 | [一个非 hot100 哈希表相关的](topics-detail.md#al-other-exp-009-q25) | 1 | 1 | 0 | 0 | 字节（原题1） | ⬜ 未开始 |
| 40 | [LC 3195 包含所有 1 的最小面积矩形](topics-detail.md#al-other-ml-byte-q298) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 41 | [LC 108 有序数组转高度平衡 BST](topics-detail.md#al-other-ml-byte-q299) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 42 | [LC 543 二叉树的直径](topics-detail.md#al-other-ml-byte-q300) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 43 | [LC 45 跳跃游戏 II](topics-detail.md#al-other-ml-byte-q301) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 44 | [LC 253 会议室 II](topics-detail.md#al-other-ml-byte-q309) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 45 | [LC 867 矩阵转置](topics-detail.md#al-other-ml-byte-q310) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 46 | [LC 5 变形：输出所有最长回文子串](topics-detail.md#al-other-ml-byte-q312) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 47 | [LC 127 单词接龙](topics-detail.md#al-other-ml-byte-q313) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 48 | [LC 287 寻找重复数](topics-detail.md#al-other-ml-byte-q314) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 49 | [求二叉树的第二大节点](topics-detail.md#al-other-ml-byte-q318) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 50 | [LC 221 最大正方形](topics-detail.md#al-other-ml-byte-q319) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 51 | [十六进制大数相乘](topics-detail.md#al-other-ml-byte-q320) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 52 | [LC 739 每日温度 / 下一个更大元素（单调栈）](topics-detail.md#al-other-ml-byte-q325) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 53 | [用 rand10 实现 rand7（类 LC 470）](topics-detail.md#al-other-ml-byte-q331) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 54 | [嵌套 JSON 合并时，如何定义冲突与列表处理规则？](topics-detail.md#al-other-web-byte-038-q02) | 1 | 0 | 1 | 0 | 字节（网页1） | ⬜ 未开始 |
| 55 | [嵌套重复串展开后再压缩，应怎样定义两阶段算法？](topics-detail.md#al-other-web-byte-183-q01) | 1 | 0 | 1 | 0 | 字节（网页1） | ⬜ 未开始 |
| 56 | [LC 42 接雨水](topics-detail.md#al-trap) | 1 | 0 | 1 | 0 | 字节（网页1） | ⬜ 未开始 |
| 57 | [前缀树（LC 208）](topics-detail.md#al-trie) | 1 | 0 | 1 | 0 | 字节（网页1） | ⬜ 未开始 |

### 其他

| # | 知识点 | 合计 | 原题场次 | 网页篇数 | 面灵题次 | 涉及公司 | 状态 |
|---:|---|---:|---:|---:|---:|---|---|
| 1 | [HR / 行为面：背景、到岗、语言、求职动机、自我评价](topics-detail.md#ot-hr) | 86 | 2 | 2 | 82 | 字节（原题1/网页2/面灵82）、未注明（原题1） | ⬜ 未开始 |
| 2 | [Go 八股：GMP、GC、channel、slice、context、pprof](topics-detail.md#ot-go) | 18 | 1 | 6 | 11 | 字节（网页6/面灵11）、未注明（原题1） | ⬜ 未开始 |
| 3 | [C++ 八股](topics-detail.md#ot-cpp) | 18 | 0 | 2 | 16 | 字节（网页2/面灵16） | ⬜ 未开始 |
| 4 | [学习方法：怎么学新技术、最近在学什么](topics-detail.md#ot-learning) | 13 | 2 | 0 | 11 | 字节（面灵11）、未注明（原题2） | ⬜ 未开始 |
| 5 | [自我介绍](topics-detail.md#ot-intro) | 6 | 6 | 0 | 0 | 字节（原题3）、未注明（原题3） | ⬜ 未开始 |
| 6 | [实时数据链路 / ClickHouse / 时序数据库](topics-detail.md#ot-olap) | 5 | 0 | 2 | 3 | 字节（网页2/面灵3） | ⬜ 未开始 |
| 7 | [反问](topics-detail.md#ot-reverse) | 4 | 4 | 0 | 0 | 字节（原题2）、未注明（原题2） | ⬜ 未开始 |
| 8 | [智力 / 概率题](topics-detail.md#ot-brain) | 4 | 1 | 0 | 3 | 字节（原题1/面灵3） | ⬜ 未开始 |
| 9 | [现场代码审查 / 重构](topics-detail.md#ot-cr) | 3 | 0 | 1 | 2 | 字节（网页1/面灵2） | ⬜ 未开始 |
| 10 | [Git 与 CI/CD](topics-detail.md#ot-git) | 2 | 0 | 0 | 2 | 字节（面灵2） | ⬜ 未开始 |
| 11 | [SOLID 原则](topics-detail.md#ot-solid) | 2 | 0 | 1 | 1 | 字节（网页1/面灵1） | ⬜ 未开始 |
| 12 | [Spark 数据倾斜](topics-detail.md#ot-spark) | 2 | 0 | 1 | 1 | 字节（网页1/面灵1） | ⬜ 未开始 |
| 13 | [英语水平](topics-detail.md#ot-english) | 1 | 1 | 0 | 0 | 字节（原题1） | ⬜ 未开始 |
| 14 | [APScheduler 是什么](topics-detail.md#ot-misc-ml-byte-q264) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 15 | [了解编译原理吗](topics-detail.md#ot-misc-ml-byte-q266) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 16 | [JVM 了解吗（原文作“JEV”）](topics-detail.md#ot-misc-ml-byte-q273) | 1 | 0 | 0 | 1 | 字节（面灵1） | ⬜ 未开始 |
| 17 | [资源访问鉴权（越权校验）](topics-detail.md#ot-security) | 1 | 0 | 1 | 0 | 字节（网页1） | ⬜ 未开始 |

## 按公司看

字节的数据量远大于其他公司，下面分开列，方便看非字节面经问了什么。

### 腾讯（EXP-005，腾讯 IEG 后端一面，22 题）

| 知识点 | 分类 | 该公司原题场次 | 全库合计 |
|---|---|---:|---:|
| [隔离级别、并发问题、RR 与幻读](topics-detail.md#db-isolation) | MySQL | 1 | 29 |
| [索引底层：为什么用 B+ 树（vs B 树/哈希/二叉树/跳表）](topics-detail.md#db-bplus) | MySQL | 1 | 22 |
| [事务 ACID 及实现（undo/redo/锁/MVCC）](topics-detail.md#db-acid) | MySQL | 1 | 22 |
| [联合索引与最左前缀（含范围/排序场景）](topics-detail.md#db-composite) | MySQL | 1 | 14 |
| [进程 / 线程 / 协程，内核线程与用户线程](topics-detail.md#os-proc-thread) | OS | 1 | 14 |
| [主从复制、哨兵、Cluster、槽迁移](topics-detail.md#rd-cluster) | Redis | 1 | 13 |
| [Redis 数据结构底层（SDS、Hash、Set、GEO）](topics-detail.md#rd-ds) | Redis | 1 | 12 |
| [LRU 缓存（含 TTL、线程安全）](topics-detail.md#al-lru) | 算法 | 1 | 11 |
| [TCP 三次握手：状态、标志位、为什么不能两次](topics-detail.md#nw-handshake) | 网络 | 1 | 10 |
| [虚拟线程：原理、Pinning、适用场景](topics-detail.md#cc-vthread) | 并发 | 1 | 8 |
| [虚拟内存、进程地址空间、栈与堆](topics-detail.md#os-vm) | OS | 1 | 7 |
| [CAP、强一致 vs 最终一致、Redis 是 CP 还是 AP](topics-detail.md#ds-cap) | 分布式 | 1 | 6 |
| [Top K / 第 K 大 / 前 K 高频](topics-detail.md#al-topk) | 算法 | 1 | 6 |
| [死锁：必要条件、避免、检测](topics-detail.md#os-deadlock) | OS | 1 | 6 |
| [IO 模型与多路复用：select / poll / epoll、ET/LT](topics-detail.md#os-io) | OS | 1 | 6 |
| [红黑树：规则、复杂度、与哈希表/AVL 的取舍](topics-detail.md#al-rbtree) | 算法 | 1 | 3 |
| [值传递 vs 引用传递](topics-detail.md#jb-pass) | Java基础 | 1 | 2 |

### 公司未注明（EXP-001/002/004/010/012，共 149 题）

| 知识点 | 分类 | 该公司原题场次 | 全库合计 |
|---|---|---:|---:|
| [项目 / 实习介绍：背景、目标、做了什么](topics-detail.md#pj-intro) | 项目 | 4 | 63 |
| [项目难点与解决过程](topics-detail.md#pj-difficulty) | 项目 | 4 | 47 |
| [技术选型：为什么选 A 不选 B](topics-detail.md#pj-choice) | 项目 | 3 | 40 |
| [个人职责、独立/协作、项目真实性](topics-detail.md#pj-role) | 项目 | 3 | 36 |
| [自我介绍](topics-detail.md#ot-intro) | 其他 | 3 | 6 |
| [指标口径、基线、测试条件](topics-detail.md#pj-metrics) | 项目 | 2 | 36 |
| [简历名词具体怎么实现（细到字段/协议）](topics-detail.md#pj-impl) | 项目 | 2 | 34 |
| [索引底层：为什么用 B+ 树（vs B 树/哈希/二叉树/跳表）](topics-detail.md#db-bplus) | MySQL | 2 | 22 |
| [Agent 记忆：短期/长期分层、存储、抽取、冲突、召回](topics-detail.md#ag-memory) | AI Agent | 2 | 18 |
| [上下文工程：超长上下文、压缩、滑窗/摘要、超大工具结果](topics-detail.md#ag-context) | AI Agent | 2 | 17 |
| [召回优化：查询改写、元数据过滤、阈值拒答](topics-detail.md#ag-recall-opt) | AI Agent | 2 | 16 |
| [MVCC 与 ReadView、快照读 vs 当前读](topics-detail.md#db-mvcc) | MySQL | 2 | 14 |
| [学习方法：怎么学新技术、最近在学什么](topics-detail.md#ot-learning) | 其他 | 2 | 13 |
| [AI 开放题：最近学的 AI 技术、行业方向、Codex/DeepSeek 等产品原理](topics-detail.md#ag-ai-open) | AI Agent | 2 | 10 |
| [Agent 中断恢复：重启、断网、取消、状态持久化](topics-detail.md#ag-recovery) | AI Agent | 2 | 10 |
| [反问](topics-detail.md#ot-reverse) | 其他 | 2 | 4 |
| [HR / 行为面：背景、到岗、语言、求职动机、自我评价](topics-detail.md#ot-hr) | 其他 | 1 | 86 |
| [AI Coding 实践：工具、流程、人工介入、利弊](topics-detail.md#ag-ai-coding) | AI Agent | 1 | 31 |
| [隔离级别、并发问题、RR 与幻读](topics-detail.md#db-isolation) | MySQL | 1 | 29 |
| [MQ 作用、选型、Kafka 架构与高性能](topics-detail.md#ds-mq-basic) | 分布式 | 1 | 29 |
| [项目整体架构 / 按一次请求讲完整链路](topics-detail.md#pj-arch) | 项目 | 1 | 26 |
| [限流 / 熔断 / 降级（令牌桶、滑动窗口、分布式限流）](topics-detail.md#ds-ratelimit) | 分布式 | 1 | 24 |
| [秒杀：防超卖、一人一单、Redis 预扣与补偿](topics-detail.md#ds-seckill) | 分布式 | 1 | 23 |
| [RAG 全链路：解决什么问题、一次请求从输入到输出](topics-detail.md#ag-rag-pipeline) | AI Agent | 1 | 22 |
| [HashMap 底层：结构、冲突、扩容、树化、2 的幂](topics-detail.md#jb-hashmap) | Java基础 | 1 | 21 |
| [缓存穿透 / 击穿 / 雪崩、布隆过滤器](topics-detail.md#rd-cache-problems) | Redis | 1 | 21 |
| [混合检索：BM25 + 向量、RRF 融合、权重](topics-detail.md#ag-hybrid) | AI Agent | 1 | 18 |
| [Go 八股：GMP、GC、channel、slice、context、pprof](topics-detail.md#ot-go) | 其他 | 1 | 18 |
| [MySQL 锁：行/表/页锁、共享/排他、间隙锁/临键锁](topics-detail.md#db-locks) | MySQL | 1 | 17 |
| [性能指标、RT 升高排查、监控、压测（P99）](topics-detail.md#ds-perf-monitor) | 分布式 | 1 | 17 |
| [数据存储、表设计、数据规模](topics-detail.md#pj-data) | 项目 | 1 | 17 |
| [Agent 评测：指标、评测集、LLM Judge、回归验证](topics-detail.md#ag-eval) | AI Agent | 1 | 15 |
| [海量数据：Top K、超内存排序/统计、去重](topics-detail.md#ds-massive) | 分布式 | 1 | 15 |
| [RAG 文档切块：chunk 大小、父子块、重叠、语义完整](topics-detail.md#ag-chunk) | AI Agent | 1 | 14 |
| [GC：对象存活判定、回收算法、收集器（G1/CMS/ZGC）、STW](topics-detail.md#jvm-gc) | JVM | 1 | 14 |
| [主从复制、哨兵、Cluster、槽迁移](topics-detail.md#rd-cluster) | Redis | 1 | 13 |
| [大 Key / 热 Key 发现与治理](topics-detail.md#rd-bigkey) | Redis | 1 | 13 |
| [ZSet 与跳表](topics-detail.md#rd-zset) | Redis | 1 | 13 |
| [Redis 数据结构底层（SDS、Hash、Set、GEO）](topics-detail.md#rd-ds) | Redis | 1 | 12 |
| [聚簇索引 / 二级索引 / 回表 / 覆盖索引](topics-detail.md#db-cluster) | MySQL | 1 | 12 |
| [ConcurrentHashMap 线程安全实现（JDK7/8）](topics-detail.md#jb-chm) | Java基础 | 1 | 12 |
| [重复消费与消费幂等](topics-detail.md#ds-mq-dup) | 分布式 | 1 | 12 |
| [异常、失败与边界场景兜底](topics-detail.md#pj-fallback) | 项目 | 1 | 12 |
| [Redis 为什么快 / 线程模型 / IO 线程](topics-detail.md#rd-perf) | Redis | 1 | 12 |
| [数据库乐观锁 vs 悲观锁（版本号/CAS）](topics-detail.md#db-optimistic) | MySQL | 1 | 11 |
| [消息不丢 / 可靠投递](topics-detail.md#ds-mq-reliable) | 分布式 | 1 | 11 |
| [优化点、重做会怎么改、方案演进](topics-detail.md#pj-improve) | 项目 | 1 | 11 |
| [知识库建设：入库流程、增量更新、运维、时效性](topics-detail.md#ag-kb-ingest) | AI Agent | 1 | 11 |
| [是否上线、真实用户与业务收益](topics-detail.md#pj-landing) | 项目 | 1 | 11 |
| [TCP 三次握手：状态、标志位、为什么不能两次](topics-detail.md#nw-handshake) | 网络 | 1 | 10 |
| [CAS 原理、ABA、与加锁对比](topics-detail.md#cc-cas) | 并发 | 1 | 10 |
| [多 Agent：必要性、分工、通信、上下文传递](topics-detail.md#ag-multi) | AI Agent | 1 | 10 |
| [持久化 RDB vs AOF](topics-detail.md#rd-persist) | Redis | 1 | 10 |
| [工具调用可靠性：失败、超时、重试、重复执行、多写操作](topics-detail.md#ag-tool-reliability) | AI Agent | 1 | 9 |
| [RAG 检索评测：Hit@K、Recall、MRR、评测集代表性](topics-detail.md#ag-rag-eval) | AI Agent | 1 | 9 |
| [Lua 脚本原子性](topics-detail.md#rd-lua) | Redis | 1 | 8 |
| [存储引擎：InnoDB 特性、MyISAM、LSM、Server 层](topics-detail.md#db-engine) | MySQL | 1 | 8 |
| [稳定性设计：资损防护、故障隔离、流量突增](topics-detail.md#ds-stability) | 分布式 | 1 | 8 |
| [TCP vs UDP、UDP 场景、UDP 上做可靠](topics-detail.md#nw-tcp-udp) | 网络 | 1 | 8 |
| [最大子数组和 / 乘积最大子数组（LC 53 / 152）](topics-detail.md#al-maxsub) | 算法 | 1 | 7 |
| [synchronized 原理、锁升级、与 ReentrantLock 对比](topics-detail.md#cc-sync) | 并发 | 1 | 7 |
| [顺序消费](topics-detail.md#ds-mq-order) | 分布式 | 1 | 7 |
| [多级缓存 / 本地缓存 / TTL 与命中率](topics-detail.md#rd-multilevel) | Redis | 1 | 7 |
| [CAP、强一致 vs 最终一致、Redis 是 CP 还是 AP](topics-detail.md#ds-cap) | 分布式 | 1 | 6 |
| [Agent 安全：提示词注入、沙箱、权限隔离](topics-detail.md#ag-security) | AI Agent | 1 | 6 |
| [向量检索原理：相似度、HNSW/IVF、Embedding 选型](topics-detail.md#ag-vector) | AI Agent | 1 | 5 |
| [Linux 命令、文件系统、软硬链接、CPU 100% 排查](topics-detail.md#os-linux) | OS | 1 | 5 |
| [Bean 生命周期与扩展点](topics-detail.md#sp-bean) | Spring | 1 | 5 |
| [LC 198 打家劫舍](topics-detail.md#al-rob) | 算法 | 1 | 4 |
| [面向对象：三大特性、抽象类与接口、重载与重写](topics-detail.md#jb-oop) | Java基础 | 1 | 4 |
| [String / StringBuilder / StringBuffer](topics-detail.md#jb-string) | Java基础 | 1 | 4 |
| [IoC / DI、三层架构协作](topics-detail.md#sp-ioc) | Spring | 1 | 4 |
| [LC 206 反转链表（递归 + 迭代）](topics-detail.md#al-reverse-list) | 算法 | 1 | 3 |
| [Elasticsearch 原理与 MySQL 对比 / 读写分离](topics-detail.md#db-es) | MySQL | 1 | 3 |
| [分库分表与跨片查询/分页](topics-detail.md#db-sharding) | MySQL | 1 | 3 |
| [值传递 vs 引用传递](topics-detail.md#jb-pass) | Java基础 | 1 | 2 |
| [LC 169 多数元素](topics-detail.md#al-majority) | 算法 | 1 | 2 |
| [Linux 容器：Docker 隔离、文件共享、K8s](topics-detail.md#os-container) | OS | 1 | 2 |
| [测试与上线质量保障](topics-detail.md#pj-test) | 项目 | 1 | 2 |
| [强化学习优化 Agent：过程奖励、轨迹采样](topics-detail.md#ag-rl) | AI Agent | 1 | 1 |
| [Java 并发编程方式 / 创建线程的方式](topics-detail.md#cc-ways) | 并发 | 1 | 1 |
| [短链系统设计](topics-detail.md#ds-shortlink) | 分布式 | 1 | 1 |
| [深拷贝 vs 浅拷贝](topics-detail.md#jb-copy) | Java基础 | 1 | 1 |

### 字节：原题场次 ≥ 2 的知识点

字节原题共 8 套（EXP-003/006/007/008/009/011/013/014）。

| 知识点 | 分类 | 字节原题场次 | 网页篇数 | 面灵题次 |
|---|---|---:|---:|---:|
| [技术选型：为什么选 A 不选 B](topics-detail.md#pj-choice) | 项目 | 7 | 7 | 23 |
| [简历名词具体怎么实现（细到字段/协议）](topics-detail.md#pj-impl) | 项目 | 4 | 5 | 23 |
| [项目 / 实习介绍：背景、目标、做了什么](topics-detail.md#pj-intro) | 项目 | 3 | 2 | 54 |
| [项目难点与解决过程](topics-detail.md#pj-difficulty) | 项目 | 3 | 1 | 39 |
| [索引底层：为什么用 B+ 树（vs B 树/哈希/二叉树/跳表）](topics-detail.md#db-bplus) | MySQL | 3 | 2 | 14 |
| [事务 ACID 及实现（undo/redo/锁/MVCC）](topics-detail.md#db-acid) | MySQL | 3 | 2 | 16 |
| [何时引入 Redis、缓存与数据库职责边界](topics-detail.md#rd-why) | Redis | 3 | 1 | 10 |
| [WebSocket / SSE / 长轮询 / 直接用 TCP 的取舍](topics-detail.md#nw-ws-sse) | 网络 | 3 | 2 | 4 |
| [自我介绍](topics-detail.md#ot-intro) | 其他 | 3 | 0 | 0 |
| [Rerank 重排：为什么需要、怎么做](topics-detail.md#ag-rerank) | AI Agent | 3 | 2 | 0 |
| [个人职责、独立/协作、项目真实性](topics-detail.md#pj-role) | 项目 | 2 | 2 | 29 |
| [AI Coding 实践：工具、流程、人工介入、利弊](topics-detail.md#ag-ai-coding) | AI Agent | 2 | 3 | 25 |
| [缓存与数据库一致性：更新顺序、删除失败补偿](topics-detail.md#rd-consistency) | Redis | 2 | 7 | 14 |
| [RAG 全链路：解决什么问题、一次请求从输入到输出](topics-detail.md#ag-rag-pipeline) | AI Agent | 2 | 1 | 18 |
| [混合检索：BM25 + 向量、RRF 融合、权重](topics-detail.md#ag-hybrid) | AI Agent | 2 | 3 | 12 |
| [召回优化：查询改写、元数据过滤、阈值拒答](topics-detail.md#ag-recall-opt) | AI Agent | 2 | 0 | 12 |
| [索引设计原则、成本与验证（EXPLAIN、ICP）](topics-detail.md#db-index-design) | MySQL | 2 | 3 | 10 |
| [聚簇索引 / 二级索引 / 回表 / 覆盖索引](topics-detail.md#db-cluster) | MySQL | 2 | 0 | 9 |
| [数据结构基础：数组/链表、栈/队列、二叉树、复杂度、BFS/DFS](topics-detail.md#al-ds-basic) | 算法 | 2 | 0 | 10 |
| [数据库乐观锁 vs 悲观锁（版本号/CAS）](topics-detail.md#db-optimistic) | MySQL | 2 | 1 | 7 |
| [消息不丢 / 可靠投递](topics-detail.md#ds-mq-reliable) | 分布式 | 2 | 1 | 7 |
| [优化点、重做会怎么改、方案演进](topics-detail.md#pj-improve) | 项目 | 2 | 0 | 8 |
| [CAS 原理、ABA、与加锁对比](topics-detail.md#cc-cas) | 并发 | 2 | 0 | 7 |
| [工具调用可靠性：失败、超时、重试、重复执行、多写操作](topics-detail.md#ag-tool-reliability) | AI Agent | 2 | 3 | 3 |
| [volatile、可见性、JMM、happens-before](topics-detail.md#cc-volatile) | 并发 | 2 | 1 | 5 |
| [并发度控制：信号量、会话内串行/会话间并行、异步调度器](topics-detail.md#cc-limit) | 并发 | 2 | 2 | 2 |
| [模型调用成本与限流：Token 限额、429、重复计费](topics-detail.md#ag-llm-cost) | AI Agent | 2 | 2 | 1 |
| [反问](topics-detail.md#ot-reverse) | 其他 | 2 | 0 | 0 |
| [Agent 链路追踪与可观测性：字段、存储、索引](topics-detail.md#ag-observability) | AI Agent | 2 | 1 | 0 |

