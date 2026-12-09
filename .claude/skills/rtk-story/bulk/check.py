"""Validate a stories file (mr-t-stories.md or spiderman-stories.md): every cast
frame in the casting sheet present, three stories per candidate block, <=24 words,
keyword bolded, the cast character and every component marked. Where the sheet
says "<name> or <plain>" (the textile keywords in thread.md) each story marks one
of the two, never both, and the block must offer at least one of each.
The component check is a loose stem match, so plurals like `rules` for `rule` can
show as false positives; read the flagged line before acting on it.

usage: uv run --python 3.14 check.py [--cast person|thread]
"""
import re
from _common import CAST, SHEET, STORIES, blocks
import ground as g

rows, _ = g.parse_person(SHEET)
want = {r["frame"] for r in rows if r["use"] != CAST.key}
either = {r["frame"] for r in rows if " or " in r["use"]}
name_rx = re.compile(r"_" + re.escape(CAST.name) + r"(?:'s)?_")
plain_rx = re.compile(rf"_{CAST.key}s?_")
plain_word = re.compile(rf"\b{CAST.key}s?\b", re.I)
seen, problems = set(), 0
for frame, kanji, kw, meta, stories in blocks(STORIES.read_text(encoding="utf-8")):
    seen.add(frame)
    comps = [c.strip() for c in re.sub(r"\(.*?\)", "", meta["components"]).split(",")]
    if meta["status"] == "candidates" and len(stories) != 3:
        print(f"{frame} {kanji}: {len(stories)} stories"); problems += 1
    kinds = set()
    for s, _, _ in stories:
        plain = re.sub(r'[*_"]', "", s); n = len(plain.split()); issues = []
        if n > 24: issues.append(f"{n} words")
        if not re.search(r"\*\*[^*]*" + re.escape(kw.split()[0][:3]), s, re.I): issues.append("keyword not bolded")
        for c in comps:
            if c.startswith(CAST.name):
                if CAST.mention.search(plain):
                    kinds.add("name")
                    marked = re.search(r"_" + re.escape(c.split("/")[0]) + r"(?:'s)?_", s) or name_rx.search(s)
                    if not marked: issues.append(f"{CAST.name} unmarked")
                    if plain_word.search(plain): issues.append(f"plain '{CAST.key}' beside {CAST.name}")
                elif frame in either and plain_rx.search(s):
                    kinds.add("plain")
                else:
                    issues.append(f"{CAST.name} missing" + (f" and no _{CAST.key}_" if frame in either else ""))
                continue
            ok = False
            for a in c.split("/"):
                stems = [g.stem(w) for w in a.lower().split()]
                for span in re.findall(r"_([^_]+)_", s):
                    sw = [g.stem(w) for w in span.lower().split()]
                    if all(any(st.startswith(x[:4]) for st in sw) for x in stems): ok = True
            if not ok: issues.append(f"component {c!r} not marked")
        if issues:
            print(f"{frame} {kanji} [{kw}]: {'; '.join(issues)}\n    {s}"); problems += 1
    if frame in either and meta["status"] == "candidates" and kinds != {"name", "plain"}:
        print(f"{frame} {kanji} [{kw}]: sheet says either, block offers only {sorted(kinds)}"); problems += 1
print("missing frames:", sorted(want - seen, key=int), "extra:", sorted(seen - want, key=int))
print("blocks", len(seen), "problems", problems)
