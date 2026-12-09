"""Flag candidates that share content words with an existing deck story on the same
component (a cheap proxy for re-staging a scene the deck already has), then
measure how samey the file is: how often each of the cast character's props
turns up (with a cap, for the casts that have one), which other content words
recur across many blocks, how many stories open with his name, and any word that
collides with a deck primitive.

usage: uv run --python 3.14 clash.py [--cast person|thread]
"""
import collections
import re
from _common import CAST, STORIES, DECK, blocks
import ground as g

deck = g.parse_deck(DECK)
STOP = set("""a an the and or but so of to in on at by for with from as is was were be been are it its his her he she they them their him my me i you your we our one two
that this these those who what when where which while until after before into out up down off over under than then there here not no nor if just only ever never
every all any some more most much very too still again like has have had do does did done get got gets go goes went come came put puts said says say made make makes
can could would should will own old new first last whole once same other another way thing things man men mr
through back time nothing left pull pulled""".split())
def words(t):
    t = re.sub(r"[*_\"'’,.!?;:()]", " ", t.lower())
    return {g.stem(w) for w in t.split() if w not in STOP and len(w) > 2}
hits, all_stories, per_block = 0, [], []
for frame, kanji, kw, meta, stories in blocks(STORIES.read_text(encoding="utf-8")):
    all_stories += [s for s, _, _ in stories]
    if meta["status"] != "candidates": continue
    comps = [a for c in re.sub(r"\(.*?\)", "", meta["components"]).split(",")
             for a in c.strip().split("/") if not a.strip().startswith(CAST.name) and a.strip() != CAST.key]
    compwords = set().union(*[words(c) for c in comps]) | words(kw)
    per_block.append(set().union(*[words(s) for s, _, _ in stories]) - compwords - words(CAST.name) - words(CAST.key))
    rxs = [g.term_regex(c.strip()) for c in comps]
    related = [c for c in deck if any(rx.search(c.get("Story", "").replace("_", " ")) for rx in rxs)]
    for i, (s, _, _) in enumerate(stories, 1):
        cw = words(s) - compwords
        for c in related:
            shared = cw & (words(c.get("Story", "")) - compwords)
            if len(shared) >= 2:
                hits += 1
                print(f"{frame} {kanji} [{kw}] #{i} ~ {c['Kanji']} [{c['Keyword']}] shares {sorted(shared)}\n    {s}\n    {c['Story']}")
print("pairs flagged:", hits)
TROPES = {
    "person": {"mohawk": r"mohawk", "chains": r"\bchains?\b", "fool": r"\bfools?\b", "pity": r"\bpit(y|ies)\b",
               "van": r"\bvan\b", "flying": r"\b(fly|flying|plane|flies)\b", "milk": r"\bmilk", "jibber": r"jibber",
               "A-Team": r"A-Team", "Clubber/Rocky": r"Clubber|Rocky", "gold": r"\bgold"},
    "thread": {"web": r"\bweb(s|bed|bing)?\b", "swing": r"\bsw[iu]ng", "costume/tights": r"costume|tights",
               "mask": r"\bmask", "climb": r"\bclimb", "skyscraper": r"skyscraper", "spider": r"\bspiders?\b",
               "spider-sense": r"spider[- ]sense|tingl", "bite": r"\b(bite|bitten)\b", "wrists": r"\bwrists?\b",
               "upside down": r"upside down", "wall/ceiling/roof": r"\bwalls?\b|\bceilings?\b|\broofs?\b",
               "Aunt May": r"Aunt May", "Mary Jane": r"Mary Jane",
               "Peter Parker": r"\bPeter\b|\bParker\b", "newspaper/photos": r"newspaper|photo|camera|Bugle",
               "comics/film": r"\bcomics?\b|\bfilm\b", "Green Goblin": r"Goblin", "Doc Ock": r"Doc Ock|Octopus",
               "neighborhood": r"neighbou?rhood", "crooks": r"\bcrooks?\b|\bthie(f|ves)\b|\bgang\b|\bmuggers?\b|\brobbers?\b|pickpocket",
               "police": r"\bpolice\b", "mayor": r"\bmayor\b"},
}
CAP = {"thread": 10}  # most stories any one prop may appear in, of the whole file
# out of the toolkit (the user doesn't know them), or words tightly bound to a deck
# primitive. The second kind is a prompt to look, not a ban: the user accepts the
# occasional leak when it makes a much better story. Generic words (wall, ceiling)
# are counted as props above instead.
AVOID = {"thread": r"Jameson|Venom|great responsibility|Spider-?pig|\bUncle\b"
                   r"|\bglued?\b|\bneedles?\b|\bknots?\b|\bstrings?\b|\byarn\b"}
cap = CAP.get(CAST.key)
print(f"\n{CAST.name} props across {len(all_stories)} stories" + (f" (cap {cap} each):" if cap else ":"))
for k, rx in TROPES[CAST.key].items():
    n = [s for s in all_stories if re.search(rx, s)]
    over = "  OVER CAP" if cap and len(n) > cap else ""
    print(f"{k}: {len(n)}{over}" + "".join("\n    " + s for s in n))
if CAST.key in AVOID:
    bad = [s for s in all_stories if re.search(AVOID[CAST.key], s)]
    print(f"\nout of the toolkit, or tightly bound to a deck primitive (look, don't ban): {len(bad)}" + "".join("\n    " + s for s in bad))
opens = sum(bool(re.match(r"_" + re.escape(CAST.name), s)) for s in all_stories)
print(f"\nopen with _{CAST.name}: {opens} of {len(all_stories)} ({opens / max(len(all_stories), 1):.0%})")
recur = collections.Counter(w for ws in per_block for w in ws)
print("content words recurring in 5+ blocks (not components or keywords): "
      + ", ".join(f"{w} {n}" for w, n in recur.most_common() if n >= 5))
