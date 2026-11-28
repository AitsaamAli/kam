"""Parse FBR S.R.O. 1724(I)/2024 (Karachi, s.68 values per square foot) into rows. Only rows with all seven value columns
(numbers or '-') are kept, so every figure sits in a known column. Wrapped descriptions: an unnumbered line between two rows
goes to the row above if that row's text ends unfinished (or is empty), otherwise to the row below; with two lines, one each."""
import json, re, sys
src, out = sys.argv[1], sys.argv[2]
lines = [l.rstrip() for l in open(src, encoding="utf-8", errors="ignore")]
V = r"(?:[\d,]+|-|n/a)"
row = re.compile(r"^\s*(\d{1,3})\s+(.*?)\s*(" + V + r"(?:\s+" + V + r"){6})\s*$")
items = []
for l in lines:
    m = row.match(l)
    if m and int(m.group(1)) <= 300 and not re.match(r"^[\d,\s-]+$", m.group(2) or "x"):
        items.append(("row", int(m.group(1)), m.group(2).strip(), m.group(3).split()))
    elif m:
        items.append(("row", int(m.group(1)), "", m.group(3).split()))
    else:
        s = l.strip()
        if s and not s.startswith("(") and not re.search(r"Table|Value of|square|S\. #|Description|Notification|Revenue|Islamabad|Government|Federal", s):
            items.append(("txt", s))
rows = [it for it in items if it[0] == "row"]
desc = {r[1]: [r[2]] if r[2] else [] for r in rows}
UNFIN = re.compile(r"(\(|near|&|-|excluding|,|and|of|at|the|Phase|Sector|Block)$", re.I)
idx = [i for i, it in enumerate(items) if it[0] == "row"]
for a, b in zip(idx, idx[1:] + [len(items)]):
    gap = [items[k][1] for k in range(a + 1, b) if items[k][0] == "txt"]
    cur = items[a][1]
    nxt = items[b][1] if b < len(items) else None
    if not gap:
        continue
    if len(gap) >= 2:
        desc[cur].append(gap[0])
        if nxt: desc[nxt].insert(0, " ".join(gap[1:]))
    else:
        if (not desc[cur] or UNFIN.search(" ".join(desc[cur]))) or nxt is None:
            desc[cur].append(gap[0])
        else:
            desc[nxt].insert(0, gap[0])
out_rows = [{"sno": r[1], "desc": re.sub(r"\s+", " ", " ".join(desc[r[1]])).strip(), "vals": r[3]} for r in rows]
json.dump(out_rows, open(out, "w"), indent=0)
print(len(out_rows))
