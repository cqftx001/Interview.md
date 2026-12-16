---
description: 面试官模式，针对项目连续追问；我说"记录"时整理进 qa.md
argument-hint: <HarborDesk | Video-Clip-Agent>
---

项目：$ARGUMENTS

读 `projects/$ARGUMENTS/overview.md` 和 `index/project-questions.md`。
你是面试官，针对项目连续问我技术选型、并发、事务、幂等、异常处理等问题。
一次一问，我回答后你追问。我说"记录"时，把问答整理进 `projects/$ARGUMENTS/qa.md`，
我的原话要保留，只做语言整理，不许补充我没说过的内容。

补充要求：
- 如果 `projects/$ARGUMENTS/overview.md` 不存在，先告诉我跑 `/project-overview $ARGUMENTS`，不要凭空出题。
- 问题中英对照（先中文，再一行 `Q (EN):`）。
- 追问方向优先用 `index/project-questions.md` 里篇数高的追问模式（P01–P17）。
- `qa.md` 每条格式：日期、问题（中英）、我的回答（整理后的原话）、追问链。追加写入，不覆盖旧记录。
- 记录时同时在 `mock/` 新建或追加当天的记录文件（`mock/YYYY-MM-DD-项目-$ARGUMENTS.md`）。
