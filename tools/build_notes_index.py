"""生成 notes/<专题>/00_知识点清单.md：列出该专题合计出现 >= THRESHOLD 次的知识点、频次、状态和笔记覆盖情况。

笔记覆盖靠标记识别：在 notes/ 下任意 .md 里写一行 `<a id="<anchor>"></a><!-- topic: <anchor> -->`（anchor 同 index/topics-detail.md 里的 id，
例如 db-isolation），就算这个知识点有笔记。新面经入库后重跑 tools/rebuild.sh，新过线但还没笔记的知识点会显示"❌ 缺"。
"""
import json, os, re, sys, collections

THRESHOLD = 3
ROOT = sys.argv[1]
W = os.path.join(ROOT, 'tools', '.build')
stats = json.load(open(os.path.join(W, 'stats.json'), encoding='utf-8'))

# 分类 → notes 下的目录；项目类走 projects/，不在这里
FOLDER = {'Java基础': 'Java基础与并发', '并发': 'Java基础与并发', 'JVM': 'JVM', 'Spring': 'Spring',
          'MySQL': 'MySQL', 'Redis': 'Redis', '网络': '网络', 'OS': 'OS', '分布式': '分布式',
          'AI Agent': 'AI-Agent', '算法': '算法', '其他': '其他'}
ORDER = ['Java基础', '并发', 'JVM', 'Spring', 'MySQL', 'Redis', '网络', 'OS', '分布式', 'AI Agent', '算法', '其他']

def anchor(k): return k.lower().replace(':', '-')

# 状态取自 index/topics.md「按分类的完整清单」
status = {}
for line in open(os.path.join(ROOT, 'index', 'topics.md'), encoding='utf-8'):
    m = re.search(r'topics-detail\.md#([^)]+)\).*\|\s*([^|]+?)\s*\|\s*$', line)
    if m and m.group(2)[:1] in '⬜🟡✅🔁':
        status[m.group(1)] = m.group(2)

# 扫描 notes/ 里的覆盖标记
covered = collections.defaultdict(list)
notes_dir = os.path.join(ROOT, 'notes')
skipped = {}
for dp, _, fs in os.walk(notes_dir):
    for f in sorted(fs):
        if not f.endswith('.md') or f == '00_知识点清单.md':
            continue
        p = os.path.join(dp, f)
        rel = os.path.relpath(p, notes_dir)
        for line in open(p, encoding='utf-8'):
            for a in re.findall(r'<!--\s*topic:\s*([a-z0-9:\-]+)\s*-->', line):
                if rel not in covered[a]:
                    covered[a].append(rel)
            # 决定不写的知识点：<!-- topic-skip: <anchor> -->，清单里显示"⏭ 不写"并链到写明理由的位置
            for a in re.findall(r'<!--\s*topic-skip:\s*([a-z0-9:\-]+)\s*-->', line):
                skipped.setdefault(a, rel)

by_folder = collections.defaultdict(list)
for k, v in stats.items():
    if v['cat'] in FOLDER and v['total'] >= THRESHOLD:
        by_folder[FOLDER[v['cat']]].append((k, v))

summary = []
for folder in dict.fromkeys(FOLDER[c] for c in ORDER):
    rows = sorted(by_folder.get(folder, []), key=lambda kv: (-kv[1]['total'], kv[0]))
    cats = [c for c in ORDER if FOLDER[c] == folder]
    out = [f'# {" / ".join(cats)}：知识点清单（合计 ≥ {THRESHOLD} 次）', '',
           '> 由 `tools/rebuild.sh` 自动生成，不要手改。频次口径同 `index/topics.md`；状态在 `index/topics.md` 里改。',
           '> "笔记"一列靠笔记里的 `<!-- topic: … -->` 标记识别；❌ 缺 表示已过线但还没写；⏭ 不写 表示决定不写（`<!-- topic-skip: … -->`，理由在链接处）。', '']
    n_cov = sum(1 for k, _ in rows if covered.get(anchor(k)))
    n_skip = sum(1 for k, _ in rows if not covered.get(anchor(k)) and anchor(k) in skipped)
    skip_txt = f'，决定不写 {n_skip} 个' if n_skip else ''
    out += [f'共 {len(rows)} 个知识点，已写 {n_cov} 个{skip_txt}，缺 {len(rows) - n_cov - n_skip} 个。', '',
            '| # | 知识点 | 分类 | 合计 | 原题场次 | 状态 | 笔记 |', '|---:|---|---|---:|---:|---|---|']
    for i, (k, v) in enumerate(rows, 1):
        a = anchor(k)
        files = covered.get(a, [])
        here = [os.path.relpath(os.path.join(notes_dir, f), os.path.join(notes_dir, folder)) for f in files]
        if here:
            note = '、'.join(f'[{os.path.basename(h)}]({h}#{a})' for h in here)
        elif a in skipped:
            h = os.path.relpath(os.path.join(notes_dir, skipped[a]), os.path.join(notes_dir, folder))
            note = f'⏭ 不写（[理由]({h}#{a})）'
        else:
            note = '❌ 缺'
        out.append(f'| {i} | [{v["name"]}](../../index/topics-detail.md#{a}) | {v["cat"]} | {v["total"]} | {v["exp"]} | {status.get(a, "⬜ 未开始")} | {note} |')
    os.makedirs(os.path.join(notes_dir, folder), exist_ok=True)
    open(os.path.join(notes_dir, folder, '00_知识点清单.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    summary.append((folder, len(rows), n_cov))
print('\n'.join(f'{f}: {c}/{n}' for f, n, c in summary))
