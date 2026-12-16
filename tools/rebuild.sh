#!/usr/bin/env bash
# 从 raw/面经.md 重新生成 index/topics.md、index/topics-detail.md、index/project-questions.md
# 归类规则在 tools/map/（题目 ID → 知识点），新增面经后先补 map，再跑本脚本。
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$ROOT/tools/.build"
python3 -I "$ROOT/tools/extract.py" "$ROOT/raw/面经.md" "$ROOT/tools/.build/items.json"
python3 -I "$ROOT/tools/qb.py" "$ROOT/raw/面经.md" "$ROOT/tools/.build/qb.json" > /dev/null
python3 -I "$ROOT/tools/build.py" "$ROOT" > /dev/null
python3 -I "$ROOT/tools/build_pq.py" "$ROOT" > /dev/null
echo "index 已重新生成"
