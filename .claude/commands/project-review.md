---
description: 审查项目代码里面试官可能攻击的设计问题（先不改代码）
argument-hint: <HarborDesk | Video-Clip-Agent>
---

项目：$ARGUMENTS（代码位置见 `projects/README.md`）

审查 $ARGUMENTS 的代码，找出面试官可能攻击的设计问题
（事务边界、并发安全、幂等、异常处理、安全性等）。
按严重程度排序，每条说明：问题是什么、面试官会怎么问、我可以怎么答，
或者我应该先改代码。先别改代码。

补充要求：
- 每条标代码位置（文件路径:行号）。
- "面试官会怎么问"写中英对照。
- 优先看简历（`projects/README.md`）里写到的点，例如数字背后的实验条件、"结果未知转人工"这类兜底是否真的实现。
- 结果写进 `projects/$ARGUMENTS/review.md`，并更新 `PROGRESS.md`。
