# -*- coding: utf-8 -*-
"""核对审校台账里的 65 条次序与 kb.json 的 65 条是否逐名对应。

用法（仓库根目录）：python tools/check_review_order.py
结果写入 .build/order_check.txt（.build/ 不入库），含全序与逐条 review_status。
每次开一个新模块前跑一次，确认台账与库没有漂移。
"""
import json, re, io, sys, unicodedata

LEDGER = "docs/审校/2026-12-09-概念词条逐条复核.md"
KB = "mcai/data/default/data/kb.json"

order = []
module = None
inside = False
for line in io.open(LEDGER, encoding="utf-8"):
    s = line.strip()
    if s.startswith("完整 65 条次序"):
        inside = True
        continue
    if inside and s.startswith("## "):
        inside = False
        continue
    if not inside:
        continue
    m = re.match(r"^\*\*(元意识体系|本体论模型|序生体系|元子社会)（(\d+) 条）\*\*$", s)
    if m:
        module = m.group(1)
        continue
    m = re.match(r"^(\d+)\.\s+(.+?)\s*$", s)
    if m and module:
        order.append((int(m.group(1)), m.group(2), module))

kb = json.load(io.open(KB, encoding="utf-8"))
terms = [c["term"] for c in kb["concepts"]]

out = []
out.append("台账条数: %d" % len(order))
out.append("kb 概念数: %d" % len(terms))
nums = [n for n, _, _ in order]
out.append("编号连续 1..65: %s" % (nums == list(range(1, len(nums) + 1))))
if nums != list(range(1, len(nums) + 1)):
    out.append("缺号: %s" % [i for i in range(1, 66) if i not in nums])
    out.append("重号: %s" % [n for n in set(nums) if nums.count(n) > 1])

names = [t for _, t, _ in order]
out.append("台账内重名: %s" % [n for n in set(names) if names.count(n) > 1])

only_ledger = [n for n in names if n not in terms]
only_kb = [n for n in terms if n not in names]
out.append("只在台账有 (%d): %s" % (len(only_ledger), only_ledger))
out.append("只在 kb 有 (%d): %s" % (len(only_kb), only_kb))

# 模块与 kb 的 category 字段是否一致（忽略空白差异）
from collections import Counter, defaultdict
cat = {c["term"]: c.get("category", "") for c in kb["concepts"]}
bad = []
for n, t, m in order:
    c = cat.get(t)
    if c is not None and c != m:
        bad.append((n, t, m, c))
out.append("模块归属与 kb category 不一致 (%d): %s" % (len(bad), bad[:10]))

# 各模块条数
cnt = Counter(m for _, _, m in order)
out.append("各模块条数: %s" % dict(cnt))

# 当前 review_status 分布，按模块
st = {c["term"]: c.get("review_status", "") for c in kb["concepts"]}
bymod = defaultdict(Counter)
for n, t, m in order:
    bymod[m][st.get(t, "?")] += 1
out.append("按模块的 review_status: %s" % {k: dict(v) for k, v in bymod.items()})

# 全库次序预览
out.append("")
out.append("全序：")
for n, t, m in order:
    out.append("%2d. %-22s [%s] %s" % (n, t, m, st.get(t, "?")))

io.open(".build/order_check.txt", "w", encoding="utf-8").write("\n".join(out))
print("written")
