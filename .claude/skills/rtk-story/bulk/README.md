# Bulk tooling for the cast primitives

Scripts behind `mr-t-stories.md` and `spiderman-stories.md`, the bulk-generated candidates for every kanji in which Mr. T plays ⺅ (see `person.md`) or Spiderman plays 糸 (see `thread.md`). The single-shot `/rtk-story` skill does not use these. Run everything with `uv run --python 3.14 <script>` from anywhere; paths are resolved relative to the repo. They import `ground.py` from the parent skill folder, which is also where the casts are defined (`CASTS`).

Every script takes `--cast person` (the default) or `--cast thread` to choose which casting sheet and stories file it works on.

| script | what it does |
|---|---|
| `dossier.py` | Grounding dossier for every frame of the cast (or the frames given as arguments): Heisig primitives and text from `~/git/rtk-frames/rtk1-frames.json`, deck card, owning card and notes for each primitive. Written before drafting stories. |
| `check.py` | Validates the stories file: frame coverage against the casting sheet, three stories per block, length, bolding, marked components. For the "Spiderman or thread" rows it checks that each story marks one of the two, never both, and that the block offers both. |
| `clash.py` | Flags candidates sharing content words with a deck story on the same component, then measures sameness across the file: a count of each of the character's props (chains and "pity the fool" for Mr. T; web, costume, Aunt May and so on for Spiderman, with a cap of 10 stories per prop), words that are outside the toolkit or collide with deck primitives, the share of stories opening with his name, and content words recurring in five or more blocks. |
| `score.py` | Writes the `score: 0.74 (J 6)` line under every candidate. J is the judged quality rating (0–10), read from the existing score lines or from an optional ratings file. |
| `replace.py` | Given a `<frame>|<J>|<story>` candidates file, swaps the best new line into each block whose top score is below a threshold, if it beats the block's weakest. Run `score.py` afterwards. It knows nothing about the "Spiderman or thread" blocks, so run `check.py` after it too. |
| `fit.py` | Refits `coef.json`, the surface prior, from a `data.json` produced by `extract.py`. |
| `extract.py` | From the 2026-10-26 analysis session: matches every story offered in the Claude session transcripts against the deck to label it kept, edited or rejected, and writes `data.json`. Needs the transcripts under `~/.claude/projects/`. |
| `_common.py` | Paths, the feature extractor, the scoring function and the block parser. |

## The score

`score = min(1, (0.02 + 0.006·J²) × prior(story) / 0.18 / 0.45)`

- **J** (0–10) is a judged quality rating: does the link force the keyword, are the components literal, is it one plain beat, does the image click, does Mr. T or Spiderman sit naturally. It is assigned by the model when the stories are written and stored in the score line so the number is reproducible.
- **prior** is P(kept) from surface features only, a logistic regression (`coef.json`) over the 885 candidates offered in sessions up to 2026-10-26 and whether each survived into the deck. It rewards 13–18 words and penalises a second sentence, a colon, a question, a quote and a parenthesis. 0.18 is the base rate.
- 0.45 is the cap: score 1.0 means a likelihood of about 45%, score 0.5 about 22%.

A story needs J 6 at 13–18 words, or J 7 otherwise, to reach 0.7.
