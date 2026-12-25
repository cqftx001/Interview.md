# MQ 作用与选型、Kafka 架构与高性能、顺序消费

- 对应知识点：`index/topics.md` 分布式 #1「MQ 作用、选型、Kafka 架构与高性能」，分布式 #18「顺序消费」
- 频率：MQ 作用与 Kafka 合计 46 / 原题场次 2（字节面灵 25、腾讯 12、百度 5）；顺序消费合计 10 / 原题场次 1
- 最后更新：2026-12-25（接回项目改为 StreamHub）
- 适用版本：Kafka 4.x（2025-03 发布 4.0；StreamHub 用的镜像是 `apache/kafka:4.1.0`）；RabbitMQ 4.x
- 和 [消息队列.md](消息队列.md) 的分工：那篇讲可靠投递、幂等、死信、积压（Q1–Q7），这篇补它没展开的"为什么用 MQ、Kafka 内部、顺序"

---

## 面试题与回答

### 1. 消息队列解决什么问题？会带来什么问题？（字节 8 篇、腾讯 3 篇）

**30 秒版：** 三个作用：**解耦**（上游不用知道有哪些下游）、**异步**（把慢操作挪到请求链路外面，缩短响应时间）、**削峰**（流量突增时先堆在队列里，下游按自己的速度消费）。代价也是三个：系统多了一个要运维的组件，可用性要求更高；数据从强一致变成最终一致；要额外处理消息丢失、重复和顺序问题。

**什么时候用同步调用，什么时候用 MQ？（字节 1 篇）**
- 调用方必须马上拿到结果才能继续，比如下单前查库存、登录校验：用同步调用。
- 调用方不关心结果，或者结果可以晚一点到，比如发通知、写日志、更新搜索索引、统计：用 MQ。
- 下游比上游慢很多，或者下游偶尔不可用但不能丢数据：用 MQ 缓冲。

### 2. MQ 怎么选型？RabbitMQ 和 Kafka 有什么区别？（字节 6 篇、百度 3 篇、腾讯 2 篇）

| | RabbitMQ | Kafka | RocketMQ |
|---|---|---|---|
| 模型 | 交换机 + 队列，消息被确认后删除 | 分区日志，消息按保留时间留存，消费者自己记位置（offset） | Topic + 队列，介于两者之间 |
| 强项 | 路由灵活（direct/topic/fanout）、延迟低、自带死信和 TTL | 吞吐极高、可以按 offset 回放、生态（流处理、数据同步） | 事务消息、定时消息、顺序消息，适合电商交易 |
| 吞吐 | 单机万到十万级 | 单机十万到百万级 | 十万级 |
| 适合 | 业务消息、任务分发、需要复杂路由 | 日志采集、埋点、数据管道、事件流 | 交易链路 |

**选型要考虑什么：** 吞吐量和延迟要求；要不要回放历史消息；要不要事务消息、延迟消息；消息可靠性要求；团队熟悉程度和运维成本。这里的吞吐量级是业界常见说法，具体要看机器和配置。

### 3. Kafka 的架构是什么样的？topic、partition、消费组怎么对应？（字节 3 篇、腾讯 1 篇、百度 1 篇）

- **Broker**：一台 Kafka 服务器。
- **Topic**：一类消息的逻辑名字。
- **Partition**：一个 Topic 分成多个分区，每个分区是一个只能追加写的有序日志，是**并行和有序的最小单位**。消息在分区里有一个递增的 offset。
- **Replica**：每个分区有多个副本，其中一个是 Leader，负责读写；其余是 Follower，从 Leader 拉数据。和 Leader 保持同步的副本集合叫 **ISR**。
- **Consumer Group**：同一个组里，**一个分区同一时间只会分给一个消费者**；一个消费者可以消费多个分区。所以组内消费者数量超过分区数时，多出来的消费者是闲着的。不同的组之间互不影响，各自都能消费全量消息。
- **元数据管理**：Kafka 4.0 起完全去掉了 ZooKeeper，只用 KRaft（Kafka 自己基于 Raft 管理元数据）。面经里问"ZooKeeper 在 Kafka 里干什么"时，要说明这是老版本的架构。

### 4. Kafka 为什么性能高？（字节 2 篇、腾讯 3 篇）

**30 秒版：** 顺序写磁盘、利用操作系统的页缓存、零拷贝发送、批量加压缩、分区并行。

**展开：**
1. **顺序追加写**：每个分区只在文件末尾追加，磁盘顺序写比随机写快得多。
2. **页缓存**：读写都先走操作系统的页缓存，不在 JVM 堆里自己缓存，所以也没有 GC 压力。刚写进去的消息通常还在缓存里，消费者读的时候直接命中内存。
3. **零拷贝**：消费者拉消息时，broker 用 `sendfile`（Java 里是 `FileChannel.transferTo`），数据从页缓存直接交给网卡，不需要先拷贝到用户态再拷回内核。注意开了 TLS 加密以后用不了零拷贝，因为数据必须在用户态加密。
4. **批量 + 压缩**：生产者把同一分区的多条消息攒成一批发送、整批压缩，broker 原样存储，消费者整批拉取，减少网络往返次数和传输字节数。
5. **分区并行**：一个 Topic 的多个分区可以分布在不同 broker 上，生产和消费都能水平扩展。
6. **稀疏索引**：每个分区按段存储，每段有 offset 索引和时间索引，按 offset 查消息时先二分查找索引，再顺序扫一小段。

### 5. Kafka 怎么保证高可用、不丢消息？ACK 机制是什么？（字节 1 篇、腾讯 3 篇）

- **副本**：每个分区多副本分布在不同 broker 上。Leader 挂了，从 ISR 里选一个新 Leader。
- **生产者 `acks`**：
  - `0`：发出去就算成功，不等 broker 回复，最快但可能丢。
  - `1`：Leader 写成功就算成功，Leader 刚写完就挂、Follower 还没同步时会丢。
  - `all`（`-1`）：ISR 里所有副本都写成功才算成功，配合 broker 的 `min.insync.replicas`（比如 2）才真正可靠：ISR 少于这个数时直接拒绝写入，而不是假装成功。
- **默认值**：Kafka 3.0 起，生产者默认 `acks=all` 且 `enable.idempotence=true`（KIP-679）。老文章里写的"默认 acks=1"已经过时了。
- **不要让不同步的副本当 Leader**：`unclean.leader.election.enable=false`，宁可暂时不可用，也不选一个落后的副本导致丢数据。
- **消费端**：处理完再提交 offset。先提交后处理，处理失败就丢了；先处理后提交，可能重复，所以消费要做幂等（见 [消息队列.md](消息队列.md) Q4）。

### 6. 消费组 rebalance 是什么？有什么问题？

- 组里消费者增加、减少或者被判定为挂了的时候，分区要重新分配，这就是 rebalance。
- 老的协议在 rebalance 期间整个组都要停下来，叫"stop-the-world"。消费者处理一批消息太慢、超过 `max.poll.interval.ms`，也会被踢出组触发 rebalance，然后反复重平衡、越来越慢。
- 缓解办法：控制每批拉取的数量、加快处理速度、用增量的协作式重平衡。Kafka 4.0 正式推出了新的消费组协议（KIP-848），服务端默认开启，消费者要设置 `group.protocol=consumer` 才会用，目的就是减少全组停顿。

### 7. 怎么保证顺序消费？分区键怎么选？（字节 4 篇、腾讯 2 篇、百度 1 篇）

**30 秒版：** Kafka 只保证**单个分区内**有序，不保证整个 Topic 有序。所以要把需要保持顺序的消息发到同一个分区：用业务主键做分区键（比如订单号），同一个订单的消息就一定进同一个分区。然后生产端和消费端都不能把顺序打乱。

**三段都要保证：**
1. **生产端**：同一个 key 进同一个分区。重试可能导致乱序：第一批失败重试时，第二批已经先写进去了。开了幂等以后，只要 `max.in.flight.requests.per.connection` 不超过 5，Kafka 仍能保证分区内有序（broker 对每个生产者最多保留 5 个批次的序号用来去重排序）。默认值就是幂等开启、在途请求 5。
2. **Broker**：分区内本来就是追加写，天然有序。
3. **消费端**：一个分区只被一个消费者读，但如果消费者拿到消息后丢给多线程并发处理，顺序又乱了。做法是按 key 再哈希到固定的内存队列或线程，同一个 key 始终由同一个线程处理。

**分区键怎么选：** 选"需要保证顺序的最小范围"，比如订单号、用户 ID、会话 ID。不要用全局唯一的一个 key，会让所有消息挤进一个分区，失去并行能力；也要避开分布极不均匀的 key（比如大客户 ID），否则会出现热点分区。

**追问：扩分区会影响顺序吗？** 会。分区数变了以后，同一个 key 哈希到的分区可能变化，扩容那一刻新旧消息可能在两个分区里，短时间内不保证有序。需要严格有序的话，扩分区前先停写或者等积压消费完。

**追问：要求全局有序怎么办？** 只能用一个分区，吞吐就上不去。实际业务里几乎都只需要"同一个实体内有序"，先和面试官确认需求。

**另一种思路：不依赖消息顺序。** 消息里带版本号或时间戳，消费端只接受比当前版本新的消息，旧消息直接丢弃。这种做法对乱序和重复都能兜住，比强行保序更稳。

### 8. RabbitMQ 的队列怎么做高可用？普通集群和镜像集群有什么区别？（腾讯 2 篇）

- **普通集群**：多个节点共享元数据（交换机、队列定义），但队列里的消息只存在创建它的那个节点上。那个节点挂了，这个队列就不能用了。
- **镜像队列**：把队列复制到多个节点。但**RabbitMQ 4.0 已经删除了经典队列镜像**，现在的高可用方案是**仲裁队列（Quorum Queue）**，基于 Raft 在多个节点间复制，多数节点确认才算写成功。
- 持久化：交换机、队列声明为 durable，消息设为持久化投递，这样 broker 重启后不会丢。但持久化只防重启，不防磁盘坏，防单机故障要靠复制。

---

## 接回我的项目

- **为什么用 MQ（StreamHub）**：按场景说，不只背"解耦、异步、削峰"。转码一次可能几分钟，HTTP 请求撑不住，所以上传完成后发 `video.uploaded`，转码服务异步做，接口立刻返回"转码中"；推给粉丝要写几千个收件箱，同步做发布耗时会跟粉丝数涨，所以发 `video.published` 交给 worker；点赞落库同步写会让热门视频的计数行互相等锁，所以 Kafka 批量消费，一批消息对一个视频只更新一次计数。登录、查详情这种要马上拿结果的不用 MQ。选 Kafka：一条事件要给多个消费组各消费一次，点赞要按视频 id 分区有序 + 批量拉取，正好对应第 3、7 题；这个规模用 RabbitMQ 也能做。
- **StreamHub 的顺序**：第 7 题两种做法都用了。分区键：事件按业务 id 做 key（点赞、视频事件按 videoId，关注事件按 followerId，`DomainEvent.partitionKey()`）；Outbox 投递时同一个 topic + key 前面没发完就不发后面的，防止"关注"重试时被"取关"超车（`OutboxMapper.due`）。不依赖顺序：点赞落库按事件时间（Redis 改动时间）比较，晚到的旧消息不覆盖新状态（`LikeWriteMapper.apply`）。
- **诚实边界**：StreamHub 的 `docker-compose.yml` 是单 broker（KRaft 单节点），建 topic 的副本数默认 1，没配 `min.insync.replicas`，所以没有做 MQ 本身的高可用，单副本下 `acks=all` 实际只等 leader。兜底在 MySQL：Outbox、视频状态行和补偿表都能在 Kafka 恢复后重发。被问 MQ 高可用时先讲这个兜底，再讲上生产会用 3 副本 + `min.insync.replicas=2`。
- **rebalance（第 6 题）**：转码一个任务可能好几分钟，超过 `max.poll.interval.ms` 就会被踢出组。`TranscodeListener` 设 `max.poll.records=1`，拿到消息先暂停这个分区，交给线程池处理，做完再提交 offset、恢复分区，期间 poll 照常跑，不会被判定为挂了。Polaris 没用 MQ，任务队列是进程内队列 + PostgreSQL 执行日志，单 Worker 部署，重启靠日志恢复。

---

## 出处

- Apache Kafka 4.0.0 发布公告（去掉 ZooKeeper、KRaft 默认、KIP-848 正式可用、Java 版本要求）：https://kafka.apache.org/blog/2025/03/18/apache-kafka-4.0.0-release-announcement/
- KIP-679：生产者默认 `acks=all`、`enable.idempotence=true`，3.0 起：https://cwiki.apache.org/confluence/spaces/KAFKA/pages/165221843/KIP-679+Producer+will+enable+the+strongest+delivery+guarantee+by+default
- `max.in.flight.requests.per.connection` 官方说明（默认 5；开幂等时必须不超过 5，broker 每个生产者最多保留 5 个批次）：转引自 https://kafka-options-explorer.conduktor.io/config/max-in-flight-requests-per-connection/
- RabbitMQ 4.0 删除经典队列镜像、推荐仲裁队列：https://www.cloudamqp.com/blog/rabbitmq-403.html ，迁移指南 https://www.rabbitmq.com/docs/migrate-mcq-to-qq
- StreamHub（main 278965b）：`docker-compose.yml`（`apache/kafka:4.1.0`，`KAFKA_NODE_ID: 1`）、`streamhub-api/src/main/resources/application.yml`（`acks: all`、`enable.idempotence: true`、`replicas: 1`）、`common/event/DomainEvent.java`、`common/event/KafkaTopics.java`、`user/mapper/OutboxMapper.java`、`worker/like/LikeWriteMapper.java`、`transcoder/service/TranscodeListener.java`；选型理由参考 `projects/StreamHub/数字测试与技术选型.md` 第二部分第 1、2 题
- 待核实：各 MQ 吞吐量级只是业界常见说法；Kafka 零拷贝在 TLS 下失效的官方表述
