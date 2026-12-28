# 错题本：MySQL

### 2026-12-25｜事务 ACID 及实现（undo/redo/锁/MVCC）
- 题目：热门视频点赞落库加什么锁，瓶颈在哪？
- 来源：mock/2026-12-25-综合-StreamHub-第3轮.md 第 11 题
- 我的回答：行锁，队头阻塞，后续读写都阻塞。
- 问题在哪：读阻塞说错（第 12 题自己改正）。
- 正确要点：
  - 计数行是热点行，写事务排队。
  - 快照读走 MVCC 不等锁。
  - 批量消费把同一视频的增量合并成一次更新。
  - 出处：StreamHub `LikeWriteService`。
- 复习记录：

### 2026-12-27｜联合索引与最左前缀（含范围/排序场景）
- 题目：扫描待重发视频的 SQL 怎么建索引？
- 来源：mock/2026-12-27-综合-StreamHub-第4轮.md 第 13 题
- 我的回答：（状态、租约、重发时间），状态区分度高。
- 问题在哪：答不全：租约条件是范围，不该放中间；状态在前的理由不对。
- 正确要点：
  - 等值条件在前，范围在后。
  - `(status, next_dispatch_at)`，排序也能用上，租约条件回表过滤。
  - `EXPLAIN` 看 `key`、`type=range`、`rows`、有没有 `Using filesort`。
  - 出处：StreamHub `V3001__create_video_tables.sql`、`VideoMapper.stalled`。
- 复习记录：
