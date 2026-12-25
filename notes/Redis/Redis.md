# 三、Redis（StreamHub 重度使用，Redis 7 Cluster 3 主 3 从：视频详情缓存 + 布隆、点赞分片 Set、关注流收件箱/发件箱 ZSet、热榜和新作池 ZSet、曝光去重布隆、登录会话、登录/点赞限流、Pub/Sub 删本地缓存、Redisson 锁；Polaris V1 没用 Redis）

> 来源：`4_八股_按面经高频.md`（2026-12 版）第「三、Redis」节，原样拆出；2026-12-25 起 🔗 行的项目举例已换成 StreamHub / Polaris，其余未改。
> 题号（如 N1、M11）沿用原文件，简历技能栏→题号的对照见 [notes/README.md](../README.md)。

**R1. 缓存穿透、击穿、雪崩**　`QB-BYTE-025 · 89.3`　`EXP-012-Q13`
<details><summary>答案</summary>

- **穿透**：查不存在的数据，每次打到 DB → 缓存空值（短 TTL）、**布隆过滤器**、参数校验。
- **击穿**：热点 key 过期瞬间大量请求 → **互斥锁重建**、逻辑过期（异步刷新）、热点不过期。
- **雪崩**：大量 key 同时过期或 Redis 宕机 → **TTL 加随机值**、多级缓存、限流降级、Redis 集群高可用。
- 🔗 StreamHub 视频详情三种都做了（`streamhub-video` 的 `cache/` 包）：
  - 穿透：Redisson 布隆过滤器 `bf:video`（容量 1000 万、误判率 0.1%，`VideoBloom`）先挡，再缓存空值 60 秒。布隆里放了一个哨兵 id 0，每分钟检查一次，丢了就重建。
  - 击穿：冷 key 用 Redisson 锁按 key 互斥重建，抢不到的等锁后再读缓存；热榜前 1000 的视频用逻辑过期（60 秒），过期了先返回旧值，后台线程池刷新（`VideoCache`）。
  - 雪崩：TTL 1800 秒加 0–300 秒随机值（`VideoCacheStore.write`）；前面还有一层 Caffeine 本地缓存 15 秒。
  - 实测：5000 个不存在的 id，详情 SQL 0 次；两级都空时 100 并发，详情 SQL 1 次。**短板**：点赞数查询没防击穿，同一测试里跑了 46 次。
</details>

**R2. 数据类型与底层结构**　`QB-BYTE-026 · 88.9`　`EXP-004-Q25/Q26` `EXP-005-Q19`
<details><summary>答案</summary>

| 类型 | 底层 | 场景 |
|---|---|---|
| String | SDS（int / embstr / raw） | 缓存、计数器、分布式锁 |
| List | quicklist（listpack 节点的双向链表） | 消息队列、最新列表 |
| Hash | listpack（小）/ hashtable | 对象 |
| Set | intset / listpack / hashtable | 去重、共同好友 |
| ZSet | listpack（小）/ **skiplist + hashtable** | 排行榜、**滑动窗口限流**、延迟队列 |
| 其他 | Bitmap、HyperLogLog、GEO、**Stream** | 签到、UV、位置、消息流 |
- SDS 优点：O(1) 取长度、二进制安全、预分配减少重分配。
- 🔗 StreamHub 用到的类型（key 全在 `streamhub-common` 的 `RedisKeys`）：
  - String：登录会话 `auth:session:{id}` 存“账号:当前 access token id”；登录失败计数 `INCR`。
  - Hash：视频详情缓存，Redisson 的 `RMap`，锁也挂在同一个 key 上。
  - Set：点赞关系，每个视频 16 个分片 `like:{videoId:shard}`，点赞数 = 16 个分片的 `SCARD` 之和，没有单独的计数器。
  - ZSet：关注流收件箱 `inbox:`、作者发件箱 `outbox:`（score = 发布时间，各保留 1000 条）、热榜 `rank:hot`、48 小时新作池 `pool:new`、点赞滑动窗口限流。
  - 布隆过滤器（Redisson，底层是 String 位图）：视频是否存在、每用户每天的曝光去重。
</details>

**R3. 分布式锁：加锁、续期、释放**　`QB-BYTE-027 · 87.2`
<details><summary>答案</summary>

- 加锁：`SET key uuid NX PX 30000`（原子设置值和过期）。
- 释放：**Lua 先比较 value 是自己的再 DEL**，防误删别人的锁。
- 续期：Redisson **看门狗**，默认 30 秒，每 10 秒续一次；指定了 leaseTime 就不续。
- 可重入：Redisson 用 Hash 存（线程标识 → 重入次数）。
- 主从切换丢锁 → Redlock（多数派），但有时钟问题；**真正的正确性要靠 fencing token**。
- 🔗 StreamHub 只在一处用 Redisson 锁：视频详情缓存重建和删缓存（`VideoCacheStore.lock`，锁挂在详情的 `RMap` 上）。API 可能多实例，JVM 锁只管一台。冷读时 `tryLock`，抢到的批量一条 SQL 查库；抢不到的再逐个 `lock()` 等，并且不在持有别的视频锁时等。没传 leaseTime，靠看门狗续期。业务互斥（关注、refresh token）都靠 MySQL `for update`，因为要保护的就是库里的行，还能和写入在同一个事务里。转码任务用 MySQL 的 `lease_token / lease_until` 列做租约，不用 Redis 锁（`TranscodeMapper.claim`）。
</details>

**R4. 缓存与数据库一致性**　`QB-BYTE-028 · 84.8`　`EXP-003-Q09` `EXP-009-Q11/Q12`
<details><summary>答案</summary>

- **Cache-Aside**：读先缓存，未命中读 DB 回填；写**先更新 DB，再删除缓存**。
- 为什么删而不是更新：并发写时更新缓存容易乱序；删除是懒加载。
- 为什么先 DB 后删缓存：先删缓存的话，另一个读请求会把旧值回填。仍有极小概率不一致 → **延迟双删** / 设置 TTL 兜底。
- 删缓存失败：重试、**消息队列异步删**、订阅 **binlog（Canal）** 删缓存。
- 🔗 StreamHub 视频详情：`@TransactionalEventListener(AFTER_COMMIT)` 在**事务提交后**删缓存：先删本地 Caffeine，再拿重建用的同一把锁删 Redis，然后 Pub/Sub 发到 `cache:invalidate`，各实例删自己的本地缓存；500 ms 后再删一次（延迟双删）。删失败就按 500 ms 起翻倍重试，总共最多试 5 次，最后靠 TTL 兜底（`VideoCache.invalidate`）。为什么提交后才删：提交前删，别的请求会把旧值重新写回缓存；而且事务回滚时不该删。延迟双删**不是强一致**，本地缓存最多旧 15 秒。
</details>

**R5. RDB 与 AOF**　`QB-BYTE-030 · 83.7`
<details><summary>答案</summary>
RDB：**快照**，`bgsave` fork 子进程 + 写时复制，恢复快、可能丢最近数据；AOF：**追加写命令**，`appendfsync always / everysec / no`，丢得少、文件大，有 **AOF 重写**；4.0+ **混合持久化**（重写时前半段 RDB + 后半段 AOF）。
🔗 StreamHub 的集群节点开了 `appendonly yes`、`appendfsync everysec`（`docker/redis-cluster/start-cluster.sh`），最多丢约 1 秒。点赞关系 Redis 是主、MySQL 是异步备份，丢了的部分靠对账从 MySQL 修。
</details>

**R6. Redis 为什么快**　`QB-BYTE-029 · 73.1`
<details><summary>答案</summary>**纯内存**、**单线程执行命令**无锁无上下文切换、**IO 多路复用（epoll）**、高效数据结构；6.0 起网络 IO 多线程，命令执行仍单线程。</details>

**R7. Lua 脚本原子性 / 事务**　`EXP-007-Q03`
<details><summary>答案</summary>脚本执行期间不会插入其他命令（**隔离性**），但中途出错**不会回滚**已执行的命令。MULTI/EXEC 也不回滚。🔗 StreamHub 几处 Lua：点赞 `SADD/SREM` + 续 TTL + 用 Redis `TIME` 取事件时间，一次完成，并返回“是否真的变了”（`LikeSets`）；登录失败计数把 `INCR` 和首次 `PEXPIRE` 放在一起，避免计数了却没设过期（`LoginAttemptLimiter`，**固定窗口**）；点赞限流是 ZSet **滑动窗口**，每用户每分钟默认 120 次（`LikeService`）；详情缓存 `HSET + EXPIRE` 一起写。Cluster 下 Lua 只能碰同一个槽的 key，所以每个脚本只碰一个 key；点赞分片用 hash tag `like:{videoId:shard}`。</details>

**R8. 主从、哨兵、集群、热 key**　`EXP-005 CH-005-08` `EXP-010 CH-010-08` `EXP-012-Q23`
<details><summary>答案</summary>

- 主从：全量同步（RDB）+ 增量（repl_backlog）；**异步复制**，有延迟和丢数据风险。
- 哨兵：监控、自动故障转移（主观下线 → 客观下线 → 选主）。
- Cluster：**16384 个槽**，CRC16(key) % 16384，去中心化 gossip。
- CAP：Redis 偏 **AP**。
- 热 key：发现（`--hotkeys`、客户端统计）→ 本地缓存 + 多级缓存、key 打散。
- 🔗 StreamHub 用 Redis Cluster 3 主 3 从（`docker/redis-cluster/start-cluster.sh`，为了本机演示 6 个节点在一个容器里）。热 key 两种处理：视频详情前面加 Caffeine 本地缓存；热门视频的点赞关系按用户 id 打散成 16 片，花括号里带分片号，16 片落在不同槽，分散到不同节点（`RedisKeys.likeSet`）。分片前先把雪花 id 做一次 SplitMix64 混合，否则低流量时 `userId % 16` 几乎都落到 0 号片。
</details>

**R9. 过期删除与内存淘汰**　`ML-BYTE-Q027` `ML-BYTE-Q028`
<details><summary>答案</summary>

- 过期 key 不会立刻释放内存：**惰性删除**（访问时发现过期才删）+ **定期删除**（周期性随机抽查一批，过期比例高就继续抽）。
- 内存到 `maxmemory` 后按策略淘汰，共 8 种：`noeviction`（默认，写入报错）；`allkeys-` 和 `volatile-` 两组各有 `lru / lfu / random`；再加 `volatile-ttl`。`volatile-` 只在设了过期时间的 key 里选。
- 选型：纯缓存用 `allkeys-lru`，有明显冷热点用 `allkeys-lfu`；缓存和不能丢的数据放一起时要小心 `allkeys-`。
- Redis 的 LRU 是**近似**的：随机取几个样本，淘汰其中最久没用的；LFU 记访问频率，还会随时间衰减。
- 🔗 StreamHub 没配 `maxmemory`，用的是默认的 `noeviction`。缓存、登录会话、点赞关系共用一个集群。如果改成 `allkeys-lru`，可能把会话或点赞分片淘汰掉：会话没了，用户要重新登录（会话校验失败即拒绝）；点赞分片没了会从 MySQL 回填。布隆过滤器被淘汰靠哨兵 id 发现并重建。改进是缓存和会话分开部署，或只给缓存设 TTL、用 `volatile-` 策略并监控内存。
</details>

---
