# 三、Redis（HarborDesk 用在三处：货柜摘要缓存、登录会话、登录失败限流；VCA 没用）

> 来源：`4_八股_按面经高频.md`（2026-12 版）第「三、Redis」节，原样拆出，未改内容。
> 题号（如 N1、M11）沿用原文件，简历技能栏→题号的对照见 [notes/README.md](../README.md)。

**R1. 缓存穿透、击穿、雪崩**　`QB-BYTE-025 · 89.3`　`EXP-012-Q13`
<details><summary>答案</summary>

- **穿透**：查不存在的数据，每次打到 DB → 缓存空值（短 TTL）、**布隆过滤器**、参数校验。
- **击穿**：热点 key 过期瞬间大量请求 → **互斥锁重建**、逻辑过期（异步刷新）、热点不过期。
- **雪崩**：大量 key 同时过期或 Redis 宕机 → **TTL 加随机值**、多级缓存、限流降级、Redis 集群高可用。
- 🔗 HarborDesk 摘要缓存：TTL 30 分钟加 0–5 分钟随机值，防同时过期；Redis 读写失败就直接查库。**没有**缓存空值，也没有互斥重建，因为在处理的货柜只有一两百个，数据库扛得住。被问到要如实说，再讲方案。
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
- 🔗 HarborDesk 全部用 String：摘要存 JSON，登录会话存令牌编号，登录失败次数用 `INCR` 计数，都带 TTL。
</details>

**R3. 分布式锁：加锁、续期、释放**　`QB-BYTE-027 · 87.2`
<details><summary>答案</summary>

- 加锁：`SET key uuid NX PX 30000`（原子设置值和过期）。
- 释放：**Lua 先比较 value 是自己的再 DEL**，防误删别人的锁。
- 续期：Redisson **看门狗**，默认 30 秒，每 10 秒续一次；指定了 leaseTime 就不续。
- 可重入：Redisson 用 Hash 存（线程标识 → 重入次数）。
- 主从切换丢锁 → Redlock（多数派），但有时钟问题；**真正的正确性要靠 fencing token**。
- 🔗 **两个项目都没用分布式锁**。HarborDesk 要保护的是数据库里的一行确认记录，`select … for update` 就能互斥，多实例也有效，还和业务写入在同一个事务里（[H02](../../Downloads/agents_个人信息/Agent与Java后端_双项目深挖手册.md#h02)）。什么时候才需要：临界区跨多个存储，或者要防止多台机器重复跑同一个昂贵任务。
</details>

**R4. 缓存与数据库一致性**　`QB-BYTE-028 · 84.8`　`EXP-003-Q09` `EXP-009-Q11/Q12`
<details><summary>答案</summary>

- **Cache-Aside**：读先缓存，未命中读 DB 回填；写**先更新 DB，再删除缓存**。
- 为什么删而不是更新：并发写时更新缓存容易乱序；删除是懒加载。
- 为什么先 DB 后删缓存：先删缓存的话，另一个读请求会把旧值回填。仍有极小概率不一致 → **延迟双删** / 设置 TTL 兜底。
- 删缓存失败：重试、**消息队列异步删**、订阅 **binlog（Canal）** 删缓存。
- 🔗 HarborDesk 货柜摘要：`@TransactionalEventListener` 在**事务提交后**删缓存，1 秒后再删一次，第二次也失败就再试一次，最后靠 TTL 兜底（[H06](../../Downloads/agents_个人信息/Agent与Java后端_双项目深挖手册.md#h06)、[H07](../../Downloads/agents_个人信息/Agent与Java后端_双项目深挖手册.md#h07)）。为什么提交后才删：提交前删，别的请求会把旧值重新写回缓存；而且事务回滚时不该删。延迟双删**不是强一致**，旧值仍可能短暂出现，所以写操作和状态判断一律读数据库。
</details>

**R5. RDB 与 AOF**　`QB-BYTE-030 · 83.7`
<details><summary>答案</summary>
RDB：**快照**，`bgsave` fork 子进程 + 写时复制，恢复快、可能丢最近数据；AOF：**追加写命令**，`appendfsync always / everysec / no`，丢得少、文件大，有 **AOF 重写**；4.0+ **混合持久化**（重写时前半段 RDB + 后半段 AOF）。
</details>

**R6. Redis 为什么快**　`QB-BYTE-029 · 73.1`
<details><summary>答案</summary>**纯内存**、**单线程执行命令**无锁无上下文切换、**IO 多路复用（epoll）**、高效数据结构；6.0 起网络 IO 多线程，命令执行仍单线程。</details>

**R7. Lua 脚本原子性 / 事务**　`EXP-007-Q03`
<details><summary>答案</summary>脚本执行期间不会插入其他命令（**隔离性**），但中途出错**不会回滚**已执行的命令。MULTI/EXEC 也不回滚。🔗 HarborDesk 两处用 Lua：登录限流把 `INCR` 和首次 `PEXPIRE` 放在一起，避免计数了却没设过期；更新或吊销会话时先核对归属再写入、删除。登录限流是**固定窗口**，窗口交界处可能放过两倍请求，要更平滑就用 ZSET 滑动窗口或令牌桶。</details>

**R8. 主从、哨兵、集群、热 key**　`EXP-005 CH-005-08` `EXP-010 CH-010-08` `EXP-012-Q23`
<details><summary>答案</summary>

- 主从：全量同步（RDB）+ 增量（repl_backlog）；**异步复制**，有延迟和丢数据风险。
- 哨兵：监控、自动故障转移（主观下线 → 客观下线 → 选主）。
- Cluster：**16384 个槽**，CRC16(key) % 16384，去中心化 gossip。
- CAP：Redis 偏 **AP**。
- 热 key：发现（`--hotkeys`、客户端统计）→ 本地缓存 + 多级缓存、key 打散。
</details>

**R9. 过期删除与内存淘汰**　`ML-BYTE-Q027` `ML-BYTE-Q028`
<details><summary>答案</summary>

- 过期 key 不会立刻释放内存：**惰性删除**（访问时发现过期才删）+ **定期删除**（周期性随机抽查一批，过期比例高就继续抽）。
- 内存到 `maxmemory` 后按策略淘汰，共 8 种：`noeviction`（默认，写入报错）；`allkeys-` 和 `volatile-` 两组各有 `lru / lfu / random`；再加 `volatile-ttl`。`volatile-` 只在设了过期时间的 key 里选。
- 选型：纯缓存用 `allkeys-lru`，有明显冷热点用 `allkeys-lfu`；缓存和不能丢的数据放一起时要小心 `allkeys-`。
- Redis 的 LRU 是**近似**的：随机取几个样本，淘汰其中最久没用的；LFU 记访问频率，还会随时间衰减。
- 🔗 HarborDesk 的摘要缓存和登录会话共用一个 Redis。内存不够时若用 `allkeys-lru`，可能把会话淘汰掉，用户会被迫重新登录。改进是分开部署，或用 `volatile-ttl` 并监控内存。
</details>

---
