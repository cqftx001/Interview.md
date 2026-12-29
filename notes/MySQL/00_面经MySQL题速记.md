# 面经里的 MySQL 题速记（合计 ≥ 3 次的知识点全覆盖）

- 对应知识点：`index/topics.md` MySQL 分类里合计 ≥ 3 次的全部 19 个知识点，清单见 [00_知识点清单.md](00_知识点清单.md)
- 写法：每个知识点下，把面经里的不同问法按意思合并成几道题，每道题给 30 秒版。来源 ID 可以在 `index/topics-detail.md` 里查原文
- 最后更新：2026-12-20
- 适用版本：MySQL 8.0 / InnoDB。StreamHub 用的就是 MySQL 8（MyBatis-Plus + Flyway，建表在各模块 `src/main/resources/db/migration/`，隔离级别没改，用默认的可重复读）；Polaris 用 PostgreSQL 16，差别见 13.4

> 用法：先看第 0 节的表，按合计从高往低背。每题的 30 秒版就是面试时的第一段回答，追问再展开。想看更细的推导，看同目录的 `数据库.md`（M1–M11）。
>
> 说明：`EXP` 开头的是原题；`WEB-BYTE`、`ML-*`、`QB-BYTE` 是网页改写题，不是面试官原话。"篇数"是面灵统计的出现篇数。

---

## 0. 先看这张表

| # | 知识点 | 合计 | 本篇 | 一句话抓手 |
|---:|---|---:|---|---|
| 1 | 隔离级别、并发问题、RR 与幻读 | 48 | 1 | 四个级别挡三种读异常；RR 下快照读靠 MVCC、当前读靠临键锁 |
| 2 | 索引为什么用 B+ 树 | 42 | 2 | 矮胖少 IO、叶子链表利于范围查 |
| 3 | 事务 ACID 及实现 | 33 | 3 | A 靠 undo、D 靠 redo、I 靠锁+MVCC、C 是目标 |
| 4 | 慢查询定位与优化 | 33 | 4 | 慢日志 → EXPLAIN → 改索引/改写 → 压测验证 |
| 5 | redo / undo / binlog 与两阶段提交 | 28 | 5 | redo 管崩溃恢复、undo 管回滚和 MVCC、binlog 管复制和恢复 |
| 6 | 聚簇索引 / 二级索引 / 回表 / 覆盖索引 | 27 | 6 | 二级索引叶子存主键，拿主键再查一次就是回表 |
| 7 | MVCC 与 ReadView | 27 | 7 | 版本链 + ReadView 判可见；RC 每次读新建，RR 首次读建 |
| 8 | 索引设计原则 | 23 | 8 | 先看查询再建索引，区分度、最左前缀、覆盖、写入成本 |
| 9 | MySQL 锁 | 21 | 9 | 锁加在索引上；记录锁、间隙锁、临键锁 |
| 10 | 联合索引与最左前缀 | 20 | 10 | 按 (a,b,c) 排好序，遇到范围后面的列就不能再用来定位 |
| 11 | 乐观锁 vs 悲观锁 | 19 | 11 | 冲突少用版本号，冲突多用 `FOR UPDATE` |
| 12 | 索引失效 | 17 | 12 | 破坏了"有序"这个前提就失效 |
| 13 | 存储引擎与架构 | 16 | 13 | Server 层 + 引擎层；InnoDB vs MyISAM；B+ 树 vs LSM |
| 14 | 手写 SQL | 15 | 14 | GROUP BY + HAVING、窗口函数 TopN |
| 15 | 索引类型 | 14 | 15 | 按结构、按物理存储、按逻辑分三种分法 |
| 16 | 分库分表 | 11 | 16 | 先优化、再读写分离、最后分片；分片键决定一切 |
| 17 | 深分页 | 10 | 17 | 游标代替 OFFSET，排序键要唯一 |
| 18 | Elasticsearch 与 MySQL | 8 | 18 | 倒排索引做全文检索，MySQL 做事务真相源 |
| 19 | 数据类型 | 5 | 19 | CHAR 定长、VARCHAR 变长；INT 4 字节、BIGINT 8 字节 |

---

<a id="db-isolation"></a><!-- topic: db-isolation -->
## 1. 隔离级别、并发问题、RR 与幻读（合计 48）

### 1.1 并发事务会有哪些问题？隔离级别有哪些，分别解决什么？InnoDB 默认哪个？
来源：`EXP-005-Q18`（腾讯原题）、`EXP-010-Q25`、`ML-TX-Q013`（7 篇）、`ML-BD-Q016`（6 篇）、`QB-BYTE-034`（16 篇）、`WEB-BYTE-157-Q02`

**30 秒版：** 三种读异常：脏读是读到别人没提交的数据；不可重复读是同一行前后读两次值变了（别人 update 并提交）；幻读是同一个范围前后查两次行数变了（别人 insert 了）。四个级别：读未提交三种都挡不住；读已提交挡脏读；可重复读再挡不可重复读；串行化全挡。InnoDB 默认可重复读（RR），而且在 RR 下用 MVCC + 临键锁把大部分幻读也挡住了。PostgreSQL、Oracle 默认读已提交。

**追问：为什么 MySQL 默认 RR？** 历史原因：早期 binlog 只有 statement 格式，RC 下主从按语句重放可能结果不一致，RR 加间隙锁能保证顺序一致。现在用 row 格式 binlog，很多公司把线上改成 RC 来减少间隙锁和死锁。

### 1.2 可重复读是否完全解决了幻读？要彻底解决要设成什么级别？
来源：`EXP-014-Q05`（字节原题）、`EXP-010-Q26`、`ML-BYTE-Q015`（7 篇）、`ML-TX-Q014`、`ML-BD-Q020`

**30 秒版：** 没有完全解决。RR 下分两种读：普通 `SELECT` 是快照读，靠 MVCC 只看事务开始时的版本，看不到别人新插的行；`SELECT ... FOR UPDATE`、`UPDATE`、`DELETE` 是当前读，靠临键锁（记录锁 + 间隙锁）锁住范围，别人插不进来。漏洞在混用：事务 A 先快照读查不到 id=5，事务 B 插入 id=5 并提交，A 再 `UPDATE ... WHERE id=5` 当前读能改到这行，之后 A 再快照读就看到了它，这就是幻读。要彻底挡住，要么在第一次读就用 `FOR UPDATE` 加锁，要么设成串行化。

### 1.3 RR 隔离、间隙锁和联合索引怎么共同影响一条查询？
来源：`WEB-BYTE-143-Q02`、`WEB-BYTE-027-Q02`、`WEB-BYTE-173-Q02`

**30 秒版：** 锁是加在索引上的，所以用哪个索引决定锁多大范围。RR 下当前读会对扫描到的索引记录加临键锁，唯一索引等值命中退化成记录锁；如果条件用不上索引变成全表扫描，就等于把整张表的记录和间隙都锁了。所以联合索引设计得好，扫描行少，锁的范围也小；B+ 树是让查询快，隔离级别和锁是让并发读写结果正确，两者解决的问题不同。

<a id="db-bplus"></a><!-- topic: db-bplus -->
## 2. 索引为什么用 B+ 树（合计 42）

### 2.1 MySQL 索引为什么用 B+ 树，不用哈希、二叉树、红黑树、B 树、跳表？
来源：`EXP-001-Q28`、`EXP-005-Q15`（腾讯原题）、`EXP-009-Q21`、`EXP-014-Q09`（字节原题）、`ML-TX-Q001`（10 篇）、`ML-BD-Q003`、`QB-BYTE-037`（14 篇）

**30 秒版：** 数据在磁盘上，瓶颈是磁盘 IO 次数，所以要让树又矮又胖。InnoDB 一个节点就是一个 16 KB 的页，非叶子节点只存键和指针，一页能放上千个分叉，三层就能放千万级数据，一次查找只要 2–3 次 IO。和别的比：
- 哈希：等值快，但不支持范围、排序、最左前缀。
- 二叉树 / 红黑树：每个节点只有两个分叉，几百万数据要二三十层，IO 太多；二叉搜索树还可能退化成链表。
- B 树：非叶子节点也存数据，一页放的键少，树更高；范围查询要在树里来回中序遍历。
- 跳表：层数是概率决定的，层数比 B+ 树多，节点分散在内存里，不适合按页读磁盘。Redis 的 ZSet 用跳表是因为数据全在内存，而且实现简单。

**追问：三层大约能存多少行？** 估算：主键 BIGINT 8 字节 + 页指针 6 字节，一页非叶子约 16 KB / 14 B ≈ 1170 个分叉；叶子按每行 1 KB 放 16 行，三层 ≈ 1170 × 1170 × 16 ≈ 2000 万行。这是常见估算，实际取决于行大小。

### 2.2 B+ 树索引有什么特点？叶子和非叶子存什么？物理结构和逻辑结构？
来源：`EXP-011-Q27`、`EXP-011-Q28`（字节原题）、`ML-BD-Q006`、`EXP-001-Q27`、`EXP-009-Q20`

**30 秒版：** 逻辑上是一棵多路平衡树：非叶子节点只存索引键和子页指针，所有数据都在叶子节点，叶子之间用双向链表串起来，所以范围查询找到起点后顺着链表扫就行。物理上每个节点是一个页（16 KB），页内记录按键有序、用单向链表连起来，并有页目录（槽）做二分查找。聚簇索引叶子存整行，二级索引叶子存"索引列 + 主键"。单值查询从根页二分找子页，一路到叶子页，再在页内用页目录二分定位到记录。

### 2.3 B+ 树增删改的复杂度？页分裂是什么？并发访问怎么加锁？
来源：`ML-TX-Q004`（腾讯 3 篇）

**30 秒版：** 查、插、删都是 O(log n)，n 是行数，底数是分叉数，所以实际就是 2–4 次页访问。插入时页满了就页分裂：把一半记录挪到新页，再往父节点插一个指针，可能一路向上分裂；删除让页太空时会合并。主键用自增，新数据总是追加到最右边的页，几乎不分裂；用 UUID 这类随机主键会频繁分裂、页利用率低。并发上 InnoDB 对页加 latch（短期的读写闩），自上而下加锁、确认子页安全就放开父页（latch coupling），这和事务锁（行锁）是两回事。

### 2.4 B+ 树的结构特点怎么影响 SQL 调优？
来源：`WEB-BYTE-028-Q01`

**30 秒版：** 三点：一是有序，所以最左前缀、范围后的列失效、`ORDER BY` 能否免排序都由它决定；二是二级索引叶子只有主键，所以要控制回表，能覆盖就覆盖；三是主键决定物理顺序，主键要短、单调递增，避免页分裂和二级索引变大。

<a id="db-acid"></a><!-- topic: db-acid -->
## 3. 事务 ACID 及实现（合计 33）

### 3.1 什么是事务？ACID 分别是什么？MySQL 怎么实现的？
来源：`EXP-005-Q17`（腾讯原题）、`EXP-007-Q04`、`EXP-007-Q05`、`EXP-009-Q22`、`EXP-009-Q23`、`EXP-011-Q20`～`Q22`（字节原题）、`ML-TX-Q015`、`ML-BD-Q017`、`QB-BYTE-039`（12 篇）

**30 秒版：** 事务是一组要么全做、要么全不做的操作。
- 原子性：靠 undo log。每次改数据前先记反向操作，回滚时按 undo 撤销。
- 持久性：靠 redo log。提交时先把 redo 刷盘（WAL，先写日志再写数据页），宕机后用 redo 重做没刷进数据页的修改。
- 隔离性：靠锁 + MVCC。写写冲突用行锁，读写不冲突靠 MVCC 读历史版本。
- 一致性：是目的，靠上面三个加上数据库约束（主键、唯一、外键）和应用逻辑共同保证。

### 3.2 事务回滚时内部发生了什么？
来源：`ML-BYTE-Q016`（字节 4 篇）

**30 秒版：** InnoDB 每改一行，会把旧值写进 undo log，并在行上记录这次事务的 ID 和指向 undo 的回滚指针。回滚时沿着本事务写的 undo 记录倒着执行：insert 就删掉，delete 就恢复（其实是清掉删除标记），update 就把旧值写回。undo 本身的修改也会写 redo，所以回滚到一半宕机也能恢复。

### 3.3 MySQL 事务和 Redis 事务有什么区别？
来源：`ML-TX-Q043`（腾讯 1 篇）

**30 秒版：** Redis 的 `MULTI/EXEC` 只是把命令打包按顺序执行，中途不会被别的命令插队，但某条命令运行时出错不会回滚前面的，也没有隔离级别；要"检查再修改"得配合 `WATCH` 做乐观锁，或者用 Lua 脚本。MySQL 事务有真正的回滚、隔离级别和持久化保证。

### 3.4 虚拟线程的适用边界和事务原子性怎么分别说明？
来源：`WEB-BYTE-077-Q01`

**30 秒版：** 两件事不要混：虚拟线程解决的是"大量阻塞 IO 等待时线程不够用"，不改变事务语义；事务原子性由数据库的 undo 保证，和用什么线程跑无关。要注意的是：Spring 的事务上下文绑在 ThreadLocal 上，一个事务必须在同一个线程里完成；虚拟线程在 `synchronized` 里阻塞会钉住载体线程（JDK 24 起已改善），连接池大小仍然是数据库并发的上限。

<a id="db-slow"></a><!-- topic: db-slow -->
## 4. 慢查询定位与优化（合计 33）

### 4.1 慢查询怎么定位和优化？EXPLAIN 看哪些字段？
来源：`ML-TX-Q008`（腾讯 11 篇）、`ML-BD-Q010`、`QB-BYTE-036`（11 篇）、`WEB-BYTE-183-Q02`、`WEB-BYTE-135-Q02`

**30 秒版：** 先找到慢 SQL：开慢查询日志（`long_query_time`），或者看监控和 `performance_schema`。再 `EXPLAIN` 看执行计划：`type`（从好到差 const、eq_ref、ref、range、index、ALL），`key`（实际用了哪个索引），`rows`（估算扫描行数），`Extra`（`Using index` 是覆盖索引，`Using filesort` 是额外排序，`Using temporary` 是临时表）。常见优化：补索引或调整联合索引顺序、让查询走覆盖索引、改写 SQL（去函数、避免隐式转换、深分页改游标）、拆大查询。最后压测对比 P95/P99，用数据确认变快了。MySQL 8.0.18 起可以用 `EXPLAIN ANALYZE` 看真实执行时间。

### 4.2 线上 SQL 延迟突然变大，怎么收集证据？怎么区分是索引问题还是别的耗时？
来源：`WEB-BYTE-064-Q02`、`WEB-BYTE-135-Q02`、`WEB-BYTE-111-Q02`

**30 秒版：** 先看是一条 SQL 慢还是所有 SQL 都慢。所有都慢，查数据库整体：CPU、IO、连接数、主从延迟、有没有大事务或 DDL。一条慢，看它的执行计划有没有变（数据量变化、统计信息过期导致换了索引），看是不是在等锁（`SHOW ENGINE INNODB STATUS`、`performance_schema.data_lock_waits`），看扫描行数和返回行数比例。执行计划没变、行数也正常但慢，多半是锁等待或者 IO 抖动；行数暴涨就是索引问题。

### 4.3 给出表结构和 SQL，指出会慢的地方
来源：`EXP-008-Q09`（字节原题）

**30 秒版：** 按顺序扫：WHERE 列有没有索引、是不是对列用了函数或计算、类型是否一致（字符串列传数字）、`LIKE '%x'`、`OR` 两边是否都有索引、联合索引顺序是否符合最左前缀、`SELECT *` 导致回表、`ORDER BY` 列能否用索引、`LIMIT` 大偏移、子查询能不能改 JOIN、JOIN 的被驱动表连接列有没有索引。

### 4.4 作为数据库负责人，怎么分层做性能治理？
来源：`WEB-BYTE-017-Q01`

**30 秒版：** 从上往下：SQL 层（慢 SQL 治理、上线前 SQL 审核）→ 索引层（缺失索引、冗余索引）→ 表结构层（字段类型、大字段拆表、冷热分离）→ 架构层（缓存、读写分离、分库分表）→ 配置和硬件层（buffer pool、刷盘参数、SSD）。原则是越往上成本越低、效果越大，先做上面。

### 4.5 什么是 N+1 查询？怎么优化？
来源：`ML-BYTE-Q008`（字节 1 篇）

**30 秒版：** 先查 1 次拿到 N 条主记录，再对每条各查一次关联数据，共 N+1 次。ORM 懒加载最容易出现。优化：用 JOIN 一次查出来，或者先收集 N 个 ID 再用 `IN` 批量查一次（JPA 用 `JOIN FETCH` / `@EntityGraph`，MyBatis 用批量查询）。

**接回项目：** StreamHub 没做过慢 SQL 优化前后的对比，没有这类数字，不要编。能讲的是怎么避开 N+1：
- 评论列表：先查一页一级评论，再用一条 SQL 取每条评论的前几条回复（`ROW_NUMBER() OVER (PARTITION BY root_id ORDER BY id)`），再用一条 `GROUP BY root_id` 取回复数，不是每条评论各查一次（`CommentMapper.firstReplies` / `replyCounts`，`CommentService`）。
- 视频详情、计数：缓存没命中的 id 收集起来，一次 `IN` 批量查（`VideoDetailMapper.details`、`LikeMapper.counters`）。
- 关注流过滤取关：一页里的作者一次 `followee_id IN (...)` 查完（`FollowMapper.followingAmong`）。

<a id="db-log"></a><!-- topic: db-log -->
## 5. redo / undo / binlog 与两阶段提交（合计 28）

### 5.1 MySQL 有哪些日志？redo、undo、binlog 各做什么？有了 binlog 为什么还要 redo？
来源：`ML-BYTE-Q019`（5 篇）、`ML-TX-Q018`、`ML-BD-Q025`、`WEB-BYTE-154-Q02`

**30 秒版：**
- redo log：InnoDB 引擎层的物理日志，记"某页某处改成什么"，循环写。作用是崩溃恢复，保证持久性：提交时 redo 落盘就行，数据页可以以后慢慢刷。
- undo log：InnoDB 的逻辑日志，记修改前的值。作用是回滚和 MVCC 读历史版本。
- binlog：Server 层的逻辑日志，记所有引擎的变更（row 格式记行的前后值），追加写。作用是主从复制和按时间点恢复。

binlog 不能代替 redo：binlog 不知道哪些修改已经刷进数据页，没法做崩溃恢复；它是事务提交时才整体写入，也做不到 redo 那种按页的物理重做。另外还有慢查询日志、错误日志、relay log（从库用）。

### 5.2 为什么需要两阶段提交？崩溃后怎么恢复？
来源：`ML-BYTE-Q020`（字节 5 篇）、`WEB-BYTE-120-Q01`、`WEB-BYTE-155-Q02`

**30 秒版：** 因为 redo 和 binlog 是两份日志，必须保持一致，否则主库（靠 redo 恢复）和从库（靠 binlog 复制）数据会不一样。流程：先写 redo 并标记 prepare → 写 binlog → 把 redo 标记为 commit。崩溃恢复时看 redo：已 commit 的直接提交；处于 prepare 的，去 binlog 找这个事务的 XID，找到了说明 binlog 已写完，提交；找不到就回滚。

### 5.3 redo log 怎么存？有哪些刷盘策略？
来源：`ML-TX-Q021`（腾讯 1 篇）

**30 秒版：** redo 先写内存里的 log buffer，再刷到磁盘文件，文件是固定大小循环写的，有 write pos 和 checkpoint 两个位置，写满了要等脏页刷盘推进 checkpoint。`innodb_flush_log_at_trx_commit`：1（默认）每次提交都刷盘，最安全；0 每秒刷一次，MySQL 崩了可能丢 1 秒；2 每次提交写到操作系统缓存、每秒刷盘，只有机器掉电才会丢。binlog 对应的参数是 `sync_binlog`，8.0 默认 1。8.0.30 起 redo 容量用 `innodb_redo_log_capacity` 配置。

### 5.4 `UPDATE t SET c=c+1 WHERE id=10` 完整执行过程？
来源：`ML-TX-Q022`（腾讯 1 篇）

**30 秒版：** 连接器校验权限 → 解析器、优化器选主键索引 → 执行器调 InnoDB 读 id=10 这行（不在 buffer pool 就从磁盘读页进来），加行锁 → 执行器算出新值交给 InnoDB → InnoDB 写 undo、改 buffer pool 里的页（变成脏页）、写 redo（prepare）→ Server 层写 binlog → redo 改成 commit → 返回成功。脏页之后由后台线程刷盘。

### 5.5 主从复制怎么工作？binlog 怎么做数据同步？从库延迟怎么定位和避免？
来源：`ML-BD-Q024`（百度 4 篇）、`ML-TX-Q019`、`ML-TX-Q020`

**30 秒版：** 主库提交时写 binlog；从库的 IO 线程连上主库，主库的 dump 线程把 binlog 发过来，从库写进 relay log；从库的 SQL 线程（8.0 是多个并行 worker）重放 relay log。默认是异步复制，主库不等从库；半同步复制要至少一个从库收到才返回。全量同步是先导一份快照（如 mysqldump / xtrabackup）再从快照位点开始追增量 binlog。

延迟定位：`SHOW REPLICA STATUS` 看 `Seconds_Behind_Source`，再看是不是大事务、从库机器弱、单线程重放、从库上有慢查询。避免：拆大事务、开并行复制、从库配置跟上；业务上对"刚写完就要读"的请求强制走主库。

<a id="db-cluster"></a><!-- topic: db-cluster -->
## 6. 聚簇索引 / 二级索引 / 回表 / 覆盖索引（合计 27）

### 6.1 聚簇索引和二级索引有什么区别？二级索引叶子存什么？什么是回表？
来源：`EXP-011-Q29`、`EXP-014-Q08`（字节原题）、`EXP-012-Q09`、`ML-TX-Q002`（6 篇）、`ML-BD-Q001`（7 篇）、`QB-BYTE-035`（9 篇）

**30 秒版：** InnoDB 的表本身就是按主键组织的一棵 B+ 树，叶子存整行，这就是聚簇索引，一张表只有一个。没有主键就用第一个非空唯一索引，都没有就用隐藏的 6 字节 row_id。其他索引是二级索引，叶子只存"索引列 + 主键值"。用二级索引查到主键后，还要回到聚簇索引再查一次拿整行，这就是回表。MyISAM 没有聚簇索引，索引叶子存的是数据文件里的行地址。

### 6.2 覆盖索引是什么？有什么好处？
来源：`ML-TX-Q006`（腾讯 2 篇）、`EXP-014-Q08`

**30 秒版：** 查询要的列都在二级索引里，不需要回表，就是覆盖索引，`EXPLAIN` 的 Extra 显示 `Using index`。好处是少一次 B+ 树查找、少读很多随机页。做法是把常查的列放进联合索引，比如按 `user_id` 查 `name`，建 `(user_id, name)`。代价是索引变大、写入变慢，只对热点查询这样做。

<a id="db-mvcc"></a><!-- topic: db-mvcc -->
## 7. MVCC 与 ReadView（合计 27）

### 7.1 MVCC 是什么？InnoDB 怎么实现的？
来源：`EXP-004-Q24`、`EXP-014-Q04`（字节原题）、`ML-BD-Q018`（5 篇）、`ML-TX-Q014`、`QB-BYTE-040`（10 篇）

**30 秒版：** 多版本并发控制，让读不加锁也能读到一致的数据，读写不互相阻塞。三样东西：
1. 每行有两个隐藏列：`trx_id`（最后修改它的事务 ID）和 `roll_pointer`（指向 undo 里的上一个版本），旧版本串成版本链。
2. ReadView：读的时候拍一张"当前有哪些事务还没提交"的快照，记录活跃事务 ID 列表 `m_ids`、其中最小的 `min_trx_id`、下一个要分配的事务 ID `max_trx_id`、自己的 `creator_trx_id`。
3. 可见性规则：沿版本链从新往旧找第一个可见的版本。`trx_id` 等于自己，可见；小于 `min_trx_id`，说明快照前已提交，可见；大于等于 `max_trx_id`，说明快照后才开始，不可见；在两者之间就看在不在 `m_ids` 里，在就是没提交，不可见。

### 7.2 快照读和当前读有什么区别？
来源：`EXP-004-Q24`

**30 秒版：** 快照读是普通 `SELECT`，按 ReadView 读历史版本，不加锁。当前读是 `SELECT ... FOR SHARE / FOR UPDATE`、`UPDATE`、`DELETE`、`INSERT`，读最新已提交的版本并加锁，因为要在最新数据上改。

### 7.3 ReadView 什么时候生成？RC 和 RR 有什么不同？MVCC 怎么解决脏读和不可重复读？
来源：`EXP-012-Q10`、`ML-BD-Q019`、`ML-BD-Q020`

**30 秒版：** RC 每次 `SELECT` 都新建一个 ReadView，所以能看到别人刚提交的修改，会不可重复读；RR 只在事务里第一次快照读时建，之后一直复用，所以同一行前后读一致。两种级别下没提交的版本都不可见，所以都没有脏读。

### 7.4 分布式锁和 MVCC 分别处理哪些并发冲突？
来源：`WEB-BYTE-134-Q02`

**30 秒版：** MVCC 只在一个数据库里解决"读写冲突"，让读不阻塞写；写写冲突它不管，靠行锁。分布式锁解决的是多个进程或服务对同一个业务资源的互斥，范围可以跨数据库、跨外部调用（比如"同一订单同时只允许一个实例处理"）。能用数据库行锁或唯一约束解决的，就不要上分布式锁。

<a id="db-index-design"></a><!-- topic: db-index-design -->
## 8. 索引设计原则（合计 23）

### 8.1 建索引的判断标准是什么？怎么设计索引？怎么验证生效？
来源：`EXP-014-Q06`（字节原题）、`ML-BYTE-Q001`（9 篇）、`ML-BD-Q007`、`WEB-BYTE-029-Q02`、`WEB-BYTE-052-Q02`

**30 秒版：** 从查询出发，不从表出发。给 WHERE、JOIN、ORDER BY、GROUP BY 里高频出现的列建；区分度高的列放前面，等值条件的列放在范围条件前面；尽量让高频查询走覆盖索引；能扩展已有联合索引就不新建。不建的情况：区分度很低的列（性别）、很少查的列、频繁更新的列、小表。验证用 `EXPLAIN` 看 `key` 和 `rows`，再压测对比。还要算写入成本：每多一个索引，插入和更新都要多维护一棵树，也占空间。

### 8.2 `a<1 AND b>1 AND c=1` 怎么建索引？
来源：`ML-BYTE-Q001` 追问

**30 秒版：** 把等值列放最前面：建 `(c, a)` 或 `(c, b)`，看 a、b 哪个范围过滤掉的行更多。因为联合索引遇到第一个范围条件后，后面的列就不能再用来缩小扫描范围了，两个范围列只能有一个用来定位，另一个靠索引下推过滤。

### 8.3 什么是索引下推（ICP）？
来源：`ML-BYTE-Q004`、`ML-BD-Q008`

**30 秒版：** MySQL 5.6 引入。没有 ICP 时，存储引擎按索引能定位的部分找到记录就回表，把整行交给 Server 层再过滤；有了 ICP，WHERE 里属于这个索引但不能用来定位的列（比如最左前缀断掉后的列），在引擎层先用索引里的值过滤，过滤掉的就不回表了。`EXPLAIN` 里显示 `Using index condition`。

### 8.4 给一张业务表设计表结构和索引（签到表、用户表、关注表、会话/消息表、链路追踪表）
来源：`ML-BD-Q009`（百度 4 篇）、`ML-TX-Q007`、`EXP-007-Q12`（字节原题）

**30 秒版：** 先写出这张表最常见的 2–3 个查询，再为它们建索引。例：
- 签到表：`(user_id, sign_date)` 唯一索引，既防重复签到又支持"查某人某月签到"。
- 关注表：`(follower_id, followee_id)` 唯一，再加 `(followee_id, follower_id)` 查粉丝。
- 消息表：`(conversation_id, created_at, id)` 支持按会话倒序翻页。
- 链路追踪表：`(trace_id)` 查一条链路，`(session_id, created_at)` 查一个会话的时间线。

主键用自增 BIGINT 或雪花 ID，大字段（正文、原始 JSON）单独放表或对象存储。

<a id="db-locks"></a><!-- topic: db-locks -->
## 9. MySQL 锁（合计 21）

### 9.1 MySQL 有哪些锁？行锁、页锁、表锁区别？共享锁和排他锁区别？
来源：`EXP-011-Q23`～`Q25`（字节原题）、`ML-BYTE-Q017`（6 篇）、`ML-TX-Q016`

**30 秒版：** 按粒度：全局锁（`FLUSH TABLES WITH READ LOCK`，做全库备份）、表锁（`LOCK TABLES`、元数据锁 MDL、意向锁）、行锁（InnoDB）。页锁是 BDB 等引擎的，InnoDB 没有。行锁粒度最小、并发最好、开销最大；表锁反之。按模式：共享锁 S（读锁，`FOR SHARE`），多个事务可以同时持有；排他锁 X（写锁，`FOR UPDATE` 和所有写操作），和任何锁都互斥。意向锁是表级的，表示"表里有行被加了 S/X 锁"，这样加表锁时不用逐行检查。

### 9.2 间隙锁、临键锁是什么？什么语句会触发？RR 下的加锁规则？
来源：`EXP-012-Q11`、`ML-BYTE-Q015`、`ML-BYTE-Q017`、`ML-BD-Q023`

**30 秒版：** 记录锁锁一条索引记录；间隙锁锁两条记录之间的空隙，只防插入，间隙锁之间不冲突；临键锁 = 记录锁 + 它前面的间隙，是 RR 下当前读的默认加锁单位。触发：RR 下的 `SELECT ... FOR UPDATE / FOR SHARE`、`UPDATE`、`DELETE` 做范围扫描或者等值查不到记录时。几条规则：唯一索引等值命中退化成记录锁；等值查不到退化成间隙锁；没走索引会锁住扫描过的所有记录和间隙，相当于锁表。RC 下基本不加间隙锁。

**追问：`UPDATE` 一行会锁多少？** 看条件走的索引：按主键等值命中只锁这一行；按普通二级索引等值，会锁二级索引上命中的记录和前后间隙，再锁对应的主键记录；不走索引就锁全表。

### 9.3 死锁怎么排查？
来源：`ML-BD-Q022`（百度 1 篇）、`ML-BYTE-Q018`

**30 秒版：** InnoDB 会自动检测死锁，回滚代价小的那个事务，报错 1213。排查：`SHOW ENGINE INNODB STATUS` 看 `LATEST DETECTED DEADLOCK`，能看到两个事务各自持有和等待的锁、对应 SQL；开 `innodb_print_all_deadlocks` 把所有死锁记到错误日志。常见原因是两个事务按不同顺序锁同一批行，或者间隙锁互相等插入意向锁。预防：固定加锁顺序、缩短事务、条件走索引、必要时降到 RC。

**接回项目：** StreamHub 里能讲的锁：
- 固定加锁顺序防死锁：A 关注 B 和 B 关注 A 同时发生，都要改两人的 `user_stat` 计数。代码先锁 id 小的那行，再锁 id 大的（`FollowService.lockPair`）。refresh 和 logout 都是先锁会话行再锁 token 行（`AuthServiceImpl`）。
- 共享锁：发回复时对根评论 `FOR SHARE`，和"删除整个楼"互斥，但多条回复之间不互相挡（`CommentMapper.lockThread`）。
- 行锁热点：计数表一个视频一行。热门视频如果每次点赞都同步 `UPDATE` 这一行，请求会排队等锁。所以点赞先写 Redis，Kafka 异步落库，一批消息里同一个视频的变化先合并，只更新一次计数（`LikeWriteService.persist`）。
- 还没解决的热点：被大量关注的作者，每次关注都要锁并更新他那一行 `user_stat`。代码里能看到，没压测过。
- 影响行数的坑：MySQL Connector/J 默认带 `CLIENT_FOUND_ROWS`，`ON DUPLICATE KEY UPDATE` 值没变也返回 1，真的改了返回 2。点赞落库先插入一行"未点赞"占位，再 upsert，只有返回 2 才算状态真的翻转、才改计数（`LikeWriteMapper.seed` / `apply` 的注释）。

<a id="db-composite"></a><!-- topic: db-composite -->
## 10. 联合索引与最左前缀（合计 20）

### 10.1 联合索引为什么要遵循最左前缀？底层怎么存？
来源：`EXP-005-Q16`（腾讯原题）、`ML-BYTE-Q002`、`WEB-BYTE-158-Q01`、`QB-BYTE-043`（8 篇）

**30 秒版：** 联合索引 `(a,b,c)` 是一棵 B+ 树，键按 a 排序，a 相同再按 b，b 相同再按 c，叶子存 a、b、c 和主键。所以只有 a 是全局有序的；b 只在 a 相同时才有序。不给 a，b 就是乱的，没法二分，这就是最左前缀。

### 10.2 `(a,b,c)` 上，`a=1 AND c=3` 能用吗？`a>1 AND b>2` 呢？再加 `ORDER BY b` 呢？
来源：`EXP-014-Q07`（字节原题）、`ML-TX-Q005`、`ML-BD-Q004`

**30 秒版：**
- `a=1 AND c=3`：a 用来定位；c 跳过了 b，不能用来定位，但可以靠索引下推在索引里过滤，减少回表。
- `a>1 AND b>2`：a 是范围，a 用来定位；a 范围内 b 不再有序，b 只能下推过滤。
- `a>1 AND b>2 ORDER BY b`：结果按 a 排，不按 b 排，所以要额外排序，Extra 出现 `Using filesort`。如果是 `a=1 ORDER BY b` 就不用排序。
- 顺序颠倒（`WHERE c=3 AND b=2 AND a=1`）没关系，优化器会调整。
- 注意 8.0.13 起有 skip scan：缺最左列、但最左列区分度很低时，优化器可能按 a 的每个值分别扫，所以"缺最左列一定用不上"不绝对。

<a id="db-optimistic"></a><!-- topic: db-optimistic -->
## 11. 乐观锁 vs 悲观锁（合计 19）

### 11.1 区别和实现？怎么选？和 CAS 什么关系？
来源：`EXP-011-Q26`、`EXP-014-Q12`（字节原题）、`ML-BD-Q021`（4 篇）、`ML-TX-Q017`、`QB-BYTE-042`

**30 秒版：** 悲观锁假设一定会冲突，先加锁再操作：`SELECT ... FOR UPDATE` 锁住行，别人等着。乐观锁假设很少冲突，不加锁，更新时检查有没有被别人改过：表里加 `version` 列，`UPDATE t SET ..., version=version+1 WHERE id=? AND version=?`，影响行数为 0 就说明冲突，重试或报错。乐观锁本质就是数据库层的 CAS（比较版本再交换）。选法：冲突少、读多写少用乐观锁，并发高时重试太多就改悲观锁；冲突多、写多、一致性要求高（扣余额）用悲观锁，或者直接用条件更新 `UPDATE ... SET balance=balance-? WHERE id=? AND balance>=?`。

### 11.2 支付和关单时乐观锁怎么用？多个任务竞争改同一个状态怎么办？A 改了 B 再改要失败怎么设计？
来源：`EXP-004-Q21`、`ML-BYTE-Q133`、`ML-BYTE-Q190`、`ML-BD-Q096`

**30 秒版：** 用状态机 + 条件更新：`UPDATE order SET status='PAID' WHERE id=? AND status='UNPAID'`，关单是 `... SET status='CLOSED' WHERE id=? AND status='UNPAID'`。两者谁先执行谁成功，后执行的影响行数为 0，就知道已经被别人改了。拿不到锁或者冲突的一方，按业务决定是重试、返回"状态已变化"，还是转人工。防止旧数据覆盖新数据，就在条件里带上版本号或更新时间。

### 11.3 MQ 已经 exactly once 了，还要乐观锁兜底吗？
来源：`ML-BYTE-Q174`（字节 2 篇）

**30 秒版：** 要。MQ 的 exactly once 通常只在 MQ 内部成立（比如 Kafka 事务只覆盖读 Kafka 写 Kafka），消费端写数据库、调外部接口时仍可能因为重试、重新平衡重复执行；而且同一条数据还可能被别的入口（接口、定时任务）同时修改。数据库的版本号或唯一约束是最后一道防线。

### 11.4 用版本号乐观锁实现库存扣减；文档并发更新怎么防止互相覆盖？
来源：`ML-BD-Q222`、`WEB-BYTE-102-Q02`、`ML-BYTE-Q269`

**30 秒版：** 库存：先查出 `stock` 和 `version`，`UPDATE ... SET stock=stock-1, version=version+1 WHERE id=? AND version=? AND stock>0`，失败就重新读再试，设重试上限。高并发下更简单的是去掉版本号，直接 `WHERE stock>0` 条件扣减。文档：每次保存带上读到的版本号，版本不一致就拒绝并让用户合并，同时保留历史版本表；字段级的 Patch 只改动过的字段，能减少冲突，但同一字段并发改仍要靠版本号判断。

**接回项目：** StreamHub 乐观、悲观两种都有，对比着讲：
- 乐观（条件更新，看影响行数）：视频状态机都是 `UPDATE video_info SET status=... WHERE id=? AND status='UPLOADING'` 这类写法，影响 0 行就说明状态已被别人改了（`VideoMapper.begin`、`TranscodeMapper.publish` / `fail`）。大 V 切拉模式 `WHERE upgrade_requested AND fanout_mode='PUSH'`，只有一个请求能拿到 1（`RelationMapper.completeUpgrade`）。
- 用事件时间当版本号：点赞落库 `ON DUPLICATE KEY UPDATE status = IF(event_at < #{at}, #{status}, status)`，旧消息改不动新状态（`LikeWriteMapper.apply`）。
- 悲观（`FOR UPDATE`）：refresh token 轮换先锁会话行、再锁 token 行，所有写这条链的地方都按这个顺序（`AuthServiceImpl.refresh`、`AuthSessionMapper.selectByIdForUpdate`）。关注 / 取关锁两个用户的 `user_stat` 行，按 id 小的先锁，互关的两个请求不会死锁（`FollowService.lockPair`）。

<a id="db-index-fail"></a><!-- topic: db-index-fail -->
## 12. 索引失效（合计 17）

### 12.1 索引失效有哪些场景？
来源：`ML-TX-Q003`（腾讯 3 篇）、`ML-BD-Q002`（百度 5 篇）、`QB-BYTE-033`（9 篇）

**30 秒版：** 核心一句：凡是让索引上的值"不能按原来的顺序比较"的写法，都会失效。
1. 联合索引不满足最左前缀。
2. 对索引列用函数或运算：`WHERE DATE(create_time)=...`、`WHERE id+1=10`（8.0 可以建函数索引）。
3. 隐式类型转换：字符串列用数字查 `WHERE phone=138...`，MySQL 会把列转成数字，等于对列用了函数。反过来数字列用字符串查不会失效。
4. `LIKE '%abc'` 左模糊。
5. `OR` 的某一边没有索引。
6. 字符集或排序规则不同的列做 JOIN。
7. 优化器估算走索引更慢（区分度低、要回表的行太多）就主动放弃，`!=`、`NOT IN`、`IS NOT NULL` 常因此不走索引，并不是绝对失效。

<a id="db-engine"></a><!-- topic: db-engine -->
## 13. 存储引擎与 MySQL 架构（合计 16）

### 13.1 MySQL 整体架构？Server 层和引擎层怎么分？
来源：`ML-BYTE-Q011`、`ML-TX-Q023`、`ML-BD-Q013`

**30 秒版：** Server 层：连接器（认证、连接管理）、解析器（词法语法分析）、优化器（选索引、定 JOIN 顺序）、执行器（调引擎接口），还有 binlog；8.0 已删除查询缓存。引擎层：插件式，负责存取数据，InnoDB 管 buffer pool、redo/undo、行锁、MVCC。一条 SQL 从上到下走一遍。

### 13.2 有哪些存储引擎？InnoDB 和 MyISAM 区别？InnoDB 有什么特性？
来源：`EXP-001-Q24`～`Q26`、`ML-TX-Q026`、`QB-BYTE-041`

**30 秒版：** 常见的是 InnoDB（默认）、MyISAM、Memory。InnoDB 支持事务、行锁、外键、崩溃恢复，用聚簇索引；MyISAM 不支持事务和外键，只有表锁，崩溃后可能要修表，索引和数据分开存。InnoDB 的几个特性：buffer pool 缓存数据页、change buffer 延迟合并二级索引写入、自适应哈希索引、双写缓冲（doublewrite）防页写坏。

### 13.3 B+ 树和 LSM 树的读写特点？选 LSM 引擎时怎么和 InnoDB 比？
来源：`ML-BYTE-Q012`、`ML-BD-Q014`、`WEB-BYTE-021-Q01`

**30 秒版：** B+ 树原地更新，读快（一次查找就到），写要随机 IO，还有页分裂。LSM 把写先放内存表（memtable），满了顺序刷成有序文件（SSTable），后台再合并（compaction），所以写很快；读可能要查多层文件，靠布隆过滤器减少无效查找，还有写放大和空间放大。写多读少（日志、时序、KV 存储，比如 RocksDB）选 LSM；读多、要事务和范围查询选 InnoDB。

### 13.4 MySQL 和 PostgreSQL 的区别？
来源：`ML-TX-Q024`（腾讯 1 篇）

**30 秒版：** 几个主要差别：PG 的表是堆表，没有聚簇索引，所有索引都指向行的物理位置；MVCC 实现不同，PG 把旧版本直接留在表里，要靠 VACUUM 清理，MySQL 把旧版本放 undo；PG 默认读已提交，MySQL 默认可重复读；PG 的数据类型和扩展更丰富（JSONB、数组、pgvector），SQL 标准支持更完整；MySQL 生态和运维经验在国内更普遍，简单读写场景性能好。

**接回项目：** StreamHub 和 Polaris 各用一个，正好对比。StreamHub 用 MySQL 8，默认可重复读。Polaris 用 PostgreSQL 16（默认读已提交），原因：
- RAG 用 pgvector 存向量、用 PostgreSQL 全文检索（jieba 预分词写 tsvector）做关键词路，和业务数据放同一个库，少维护一个向量库；LangGraph 的 checkpointer 也存在同一个库（已做，速记 2.4、8.2）。
- 用到了 PG 特有的功能：advisory lock 保证同一时间只有一个 worker（`core/worker.py`，`pg_try_advisory_lock`）；建 run 时对会话行加 `FOR NO KEY UPDATE`（SQLAlchemy `with_for_update(key_share=True)`），同一会话一次只进一个请求，又不挡外键检查（`core/sessions.py`）。
- 写执行日志前先 `FOR UPDATE` 锁 runs 行，再取下一个 seq，所以 seq 连续（`core/journal.py` `_lock_run`）。

### 13.5 数据页怎么组织？数据碎片是什么、怎么处理？数据库备份怎么做？
来源：`ML-BYTE-Q013`、`ML-BD-Q015`

**30 秒版：** 页是 16 KB，包括页头、最小最大记录、用户记录（按主键单向链表）、空闲空间、页目录（分组的槽，用来二分）。大量删除或随机插入导致页里有空洞、页利用率低，就是碎片，可以用 `OPTIMIZE TABLE`（InnoDB 里相当于重建表）整理。备份：逻辑备份（mysqldump，导出 SQL，慢但可跨版本）和物理备份（xtrabackup，拷数据文件，快），再配合 binlog 做按时间点恢复；集群里一般在从库上做备份。

<a id="db-sql"></a><!-- topic: db-sql -->
## 14. 手写 SQL（合计 15）

### 14.1 分组聚合 / HAVING / TopN / 第 N 高
来源：`ML-BYTE-Q005`（字节 8 篇）、`ML-BD-Q011`、`WEB-BYTE-174-Q02`、`WEB-BYTE-179-Q02`、`ML-TX-Q305`

**30 秒版：** 记住执行顺序：FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT。WHERE 过滤行，HAVING 过滤分组后的结果。几个常考写法：

```sql
-- 查重名用户
SELECT name FROM user GROUP BY name HAVING COUNT(*) > 1;

-- 成绩第二高（没有时返回 NULL）
SELECT (SELECT DISTINCT score FROM sc ORDER BY score DESC LIMIT 1 OFFSET 1) AS second;

-- 每个学生总分前 3 名
SELECT student_id, SUM(score) AS total FROM sc GROUP BY student_id ORDER BY total DESC LIMIT 3;

-- 所有课程都 > 80 分的学生
SELECT student_id FROM sc GROUP BY student_id HAVING MIN(score) > 80;

-- 人数 > 50 的部门
SELECT dept_id FROM emp GROUP BY dept_id HAVING COUNT(*) > 50;

-- 每个部门工资前 3（MySQL 8.0 窗口函数）
SELECT * FROM (
  SELECT e.*, DENSE_RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS rk FROM emp e
) t WHERE rk <= 3;
```

`ROW_NUMBER` 不并列、`RANK` 并列后跳号、`DENSE_RANK` 并列不跳号。

### 14.2 写一个建索引语句；查看表结构用什么 SQL？
来源：`EXP-009-Q24`（字节原题）、`ML-TX-Q012`

**30 秒版：** `CREATE INDEX idx_user_time ON orders(user_id, created_at);` 或 `ALTER TABLE orders ADD INDEX idx_user_time(user_id, created_at);`，唯一索引用 `CREATE UNIQUE INDEX`。看表结构：`DESC orders;`、`SHOW CREATE TABLE orders;`，看索引：`SHOW INDEX FROM orders;`。

<a id="db-index-types"></a><!-- topic: db-index-types -->
## 15. 索引类型（合计 14）

### 15.1 索引有哪些类型？各适合什么查询？项目里用了哪些？
来源：`QB-BYTE-038`（9 篇）、`ML-BYTE-U02`、`ML-BD-Q005`（百度 4 篇）

**30 秒版：** 三种分法：
- 按数据结构：B+ 树索引（默认，等值、范围、排序都行）、哈希索引（Memory 引擎，只能等值；InnoDB 有自适应哈希，自动建）、全文索引（倒排，`MATCH ... AGAINST`）、空间索引（R 树，地理数据）。
- 按物理存储：聚簇索引、二级索引。
- 按逻辑：主键索引、唯一索引、普通索引、联合索引、前缀索引（长字符串只取前 N 个字符）。8.0 还有函数索引和降序索引。

作用是用额外的有序结构换查询速度，代价是空间和写入成本。

**接回项目：** StreamHub 的索引都在 Flyway 脚本里（`streamhub-*/src/main/resources/db/migration/`），挑几个讲：
- 联合主键当唯一约束：点赞明细 `PRIMARY KEY (video_id, user_id)`、关注 `(follower_id, followee_id)`、收藏 `(user_id, video_id)`，重复写靠 `ON DUPLICATE KEY` / `INSERT IGNORE` 变成无操作。
- 唯一索引：`uk_auth_account_email`、`uk_auth_refresh_token_hash`（只存 token 的 SHA-256）。
- 反向查询的二级索引：关注表主键是"我关注了谁"，另建 `idx_followers (followee_id, follower_id)` 查"谁关注了我"，推送粉丝时按 `follower_id > ?` 翻页，索引覆盖不回表。
- 游标翻页的联合索引：`idx_video_author (author_id, status, published_at, id)`、`idx_user_likes (user_id, status, event_at, video_id)`、`idx_comment_video (video_id, root_id, status, id)`。
- 扫描任务的索引：`idx_video_dispatch (status, next_dispatch_at)`、补偿表 `idx_like_retry (next_attempt_at, event_id)`、Outbox `idx_user_event_due (retry_at, id)`。
- 没有全文索引、没有向量索引。

<a id="db-sharding"></a><!-- topic: db-sharding -->
## 16. 分库分表（合计 11）

### 16.1 数据量和并发上来后 MySQL 怎么扛？什么时候分库分表？
来源：`ML-TX-Q009`（腾讯 3 篇）、`ML-BD-Q115`（百度 3 篇）、`ML-BYTE-Q007`

**30 秒版：** 按成本从低到高：SQL 和索引优化 → 加缓存挡读 → 读写分离（主写从读）→ 冷热分离、历史数据归档 → 最后才分库分表。分表解决单表太大（经验上千万级、索引树变高、DDL 慢）；分库解决单库写入和连接数扛不住。用 MQ 削峰把突发写入变平缓。

### 16.2 分库分表怎么做？分片键怎么选？跨片查询、分页、事务怎么处理？迁移怎么不停服？
来源：`EXP-012-Q20`、`ML-BYTE-Q007`、`ML-BD-Q102`

**30 秒版：** 垂直拆分按业务分库、把大字段拆表；水平拆分按分片键（如 `user_id` 取模或按范围）把同一张表分到多个库表，常用 ShardingSphere 这类中间件。分片键选查询最常带的、分布均匀的字段。跨片查询：带分片键的直接路由；不带的要么建一份按另一维度分片的冗余表，要么同步到 ES 查。跨片分页：每片都查前 offset+limit 再合并，越往后越慢，所以业务上改成游标翻页、禁止跳页。跨片事务：尽量让一个事务落在一个分片里，跨片用最终一致（本地消息表、MQ）。不停服迁移：双写新旧库 → 后台迁移历史数据 → 校验对账 → 读切到新库 → 停旧库写。

<a id="db-pagination"></a><!-- topic: db-pagination -->
## 17. 深分页（合计 10）

### 17.1 `LIMIT offset` 为什么越往后越慢？怎么优化？
来源：`ML-BYTE-Q006`（4 篇）、`ML-TX-Q010`、`ML-BD-Q012`、`WEB-BYTE-182-Q01`

**30 秒版：** `LIMIT 1000000, 10` 要先按顺序找出前 100 万零 10 行，再丢掉前 100 万行，如果走二级索引，这 100 万行每行还要回表。两种优化：
1. 游标分页：记住上一页最后一条的排序值，`WHERE id > ? ORDER BY id LIMIT 10`，直接从索引上定位，和翻到第几页无关。缺点是不能跳页。
2. 延迟关联：先在覆盖索引上只查主键 `SELECT id ... LIMIT 1000000, 10`，再用这 10 个 id 回表，省掉大量回表，但仍要扫过前面的索引项。

### 17.2 改成游标后，为什么排序条件必须唯一且稳定？
来源：`WEB-BYTE-128-Q02`

**30 秒版：** 如果按 `created_at` 排序，有很多行时间相同，用 `created_at > 上一页最后时间` 会漏掉同一时间的其他行，用 `>=` 又会重复。所以排序键要加上唯一列做决胜：`ORDER BY created_at, id`，条件写 `(created_at, id) > (?, ?)`，并且建 `(created_at, id)` 联合索引。排序值还不能在翻页过程中变化，否则也会漏或重。

### 17.3 百万条数据要一次全部取出，怎么做？
来源：`ML-TX-Q011`（腾讯 1 篇）

**30 秒版：** 不要一条 SQL 全拉进内存。按主键游标分批取（每批几千行），处理完一批再取下一批；或者用 JDBC 流式结果集（MySQL 驱动设置 `fetchSize=Integer.MIN_VALUE` 或开 `useCursorFetch`），边读边处理。大批量导出可以放到从库或离线任务里。

**接回项目：** StreamHub 所有列表都用游标，没有 OFFSET，就是 17.1 + 17.2 的写法（没有做过 OFFSET 对比，没有数字）：
- 作者主页、我点赞的视频：复合游标，`published_at < ? OR (published_at = ? AND id < ?)`，`ORDER BY published_at DESC, id DESC`，配 `idx_video_author (author_id, status, published_at, id)`（`VideoDetailMapper.byAuthor`、`LikeMapper.likedVideos`）。带上 id 是因为同一毫秒可能有多条。
- 评论、粉丝列表：雪花 id 本身有序，直接 `id < ?` / `follower_id > ?`（`CommentMapper.topLevel`、`FollowMapper.followers`）。
- 关注流在 Redis 里合并收件箱和发件箱，游标是"发布时间:视频 id"，道理一样。
- 17.3 的分批取：粉丝推送按 `follower_id > ?` 每批取一页粉丝再推（`FeedFanoutService`），点赞对账按 `video_id > ?` 每批 500 个视频（`LikeAuditMapper.recent`）。

<a id="db-es"></a><!-- topic: db-es -->
## 18. Elasticsearch 与 MySQL（合计 8）

### 18.1 ES 原理？为什么快？倒排索引为什么叫"倒排"？
来源：`ML-BYTE-Q272`、`ML-TX-Q223`（腾讯 2 篇）、`ML-BD-Q118`

**30 秒版：** 正排是"文档 → 包含哪些词"，倒排是反过来"词 → 出现在哪些文档里"，所以叫倒排。写入时先分词，每个词对应一个文档 ID 列表（posting list），查询时直接按词找到文档，再按 BM25 算相关性打分。快在：倒排索引直接定位、词典用 FST 压缩放内存、数据分片到多个节点并行查。写入先进内存缓冲，默认每 1 秒 refresh 成一个新段才能被搜到，所以是近实时。

### 18.2 MySQL 和 ES 有什么区别？只用一个行不行？两边数据怎么保持一致？
来源：`ML-BYTE-Q009`、`ML-TX-Q025`

**30 秒版：** MySQL 是事务型数据库，B+ 树索引适合精确查找和范围查询，`LIKE '%词%'` 用不上索引；ES 擅长全文检索、相关性排序、多条件聚合，但没有完整事务、近实时。常见做法是 MySQL 做真相源，ES 做搜索副本。同步：业务双写最简单但容易不一致；更稳的是订阅 MySQL binlog（如 Canal）或通过 MQ 异步写 ES，失败重试，再定期对账。

### 18.3 ES 写入和查询分离怎么设计？深分页怎么优化？
来源：`EXP-012-Q22`

**30 秒版：** 写入走 MQ 异步批量（bulk）写入，调大 refresh 间隔减少段合并压力；查询走副本分片，读写可以用不同节点角色。深分页：`from + size` 默认最多 1 万条（`index.max_result_window`），深翻用 `search_after`（带上一页最后的排序值，类似游标），全量导出用 scroll 或 point in time。

<a id="db-types"></a><!-- topic: db-types -->
## 19. 数据类型（合计 5）

### 19.1 CHAR 和 VARCHAR 区别？INT / BIGINT 占几字节？`varchar(20)` 存几个字符？`int(11)` 什么意思？
来源：`ML-BYTE-Q010`、`ML-BYTE-Q014`

**30 秒版：** CHAR(n) 定长，不够右边补空格，读出时去掉尾部空格，适合长度固定的值（手机号、状态码）；VARCHAR(n) 变长，额外用 1–2 字节记长度。`n` 在 MySQL 5.0 以后都是字符数，所以 `varchar(20)` 存 20 个字符，utf8mb4 下最多占 80 字节。INT 4 字节，BIGINT 8 字节，TINYINT 1 字节。`int(11)` 的 11 只是显示宽度，和存储范围无关，8.0.17 起已经不推荐使用。

**追问：CHAR 存字符串 "0" 要注意什么？** 存进去就是字符 '0'，不会变。要注意的是比较：字符串列和数字比较时会把字符串转成数字，'0'、''、'abc' 转成数字都是 0，`WHERE col = 0` 会把它们都查出来，而且索引失效。所以查询时要用字符串 `'0'`。

### 19.2 大文本（如聊天内容）用什么类型？适合放进索引吗？
来源：`ML-BYTE-Q003`（字节 2 篇）

**30 秒版：** 用 TEXT（最大 64 KB）或 MEDIUMTEXT（16 MB），超长内容放对象存储，表里只存地址。不适合直接建普通索引：TEXT 列只能建前缀索引，而且对聊天内容的查询都是"包含某个词"，B+ 树帮不上。要搜内容用全文索引或者同步到 ES。表设计上可以把正文拆到单独的表，主表只放会话 ID、发送人、时间这些常查字段。
