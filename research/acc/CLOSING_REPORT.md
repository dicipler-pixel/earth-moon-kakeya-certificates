# ACC closing report — 24 November 2026

**Author:** Jeromie Beasley (Mad Hatters, ACC01-T00051). Work done in this session by the
assistant, under his direction, from his own corpus.
**Question this answers:** can any scoring line for the SAIR Andrews–Curtis Challenge Discovery
track be produced from the accumulated Mad Hatters corpus, or by the methods enumerated below,
before the 30 November deadline?
**Answer:** no. **0 beats, 0 new ties, nothing sent.** Every method that stays within reach of a
road we already hold is closed here with an exact scope. Construction remains open and unfinished.

**Status.** `REFUTED` for the goal as stated, from the siege ledger in `ledger.md`.
`ledger.py gate research/acc` returns:

> REFUTED #16. The argument was read only by the model that wrote it.
> self: PASS … compute: PASS …

That last clause is the honest limitation: no model other than the one that wrote this has read
the argument end to end. Every constituent entry carries its own check (#11–#15: four
recomputations and one reported enumeration), but the *aggregation* in #16 has only a self-read
and a recomputation behind it.

The judging rule throughout: a line counts only if `research/acc/sair` at pin `a0fd6e6` returns
`ok: true` for it at the claimed length. Nothing in this report is a claim about the AC conjecture;
it is a claim about the Discovery board.

---

## 1. What the corpus is

| item | count |
|---|---:|
| presentations on each board | 10,115 |
| rows with a road the official verifier accepts | 3,331 |
| distinct (row, move-list) pairs harvested | 13,004 |
| rows at the live record | 1,037 |
| rows exactly one move off | 159 (86 AC, 73 Stable) |
| rows where our verified road ties an uncredited record | **0** |

Sources merged: the 11.7 MB master workbook split into 52 CSVs, `OUR_BEST_ROADS_20261015.txt`,
the 14 Oct kit's **Roads** sheet (7,378 roads — this alone gave **1,121 shorter roads and 220 rows
we had nothing on**), the 276-line baseline, the Sept-20 part-1 texts, and the Nov-16 handoff.

Live board: `live/export/`, pulled 24 Nov 02:05Z by the team's own client. We hold 526 AC rows
(0.0895 pts) and 536 Stable rows (0.2526 pts). Rank-17 AC, rank-13 Stable at the last live reading
on 19 Oct.

## 2. Every method, and how it was closed

Each line states the method, the instrument, and exactly what is excluded. "Exact" means the scope
was enumerated exhaustively; "heuristic" means a miss proves nothing.

| # | method | instrument | outcome |
|---|---|---|---|
| 1 | Re-price the whole corpus | official verifier, row by row | **0 beats, 0 new ties** |
| 2 | Lost-line audit | all 13,004 pairs vs our submission log | **0** scoring lines; 347 rows shorter than anything we have evidence of sending, none reaching a record |
| 3 | One-move window minimisation, 16 rows | `acc_window` RA=6 RB=7 WGAP=14, caps = peak…peak+6 | **64 scopes, all complete, none shortened** (exact) |
| 4 | Window surgery on 03714 | same | Windows ≤14 at caps 30/34/38: no shortening (exact) |
| 5 | Bridge search on 03714, gaps 2–10 | `bluepug_bridge_v2` | **778 scopes, 0 incomplete, 0 hits** (exact) |
| 6 | Bridge search on 00989, gaps 7–14 | same, 1.5 M nodes | **no hit, every scope complete** (exact) |
| 7 | Multi-road splicing on 03714 | 20–72 lineages, all pairs | **minimum 51, and the minimiser is our existing 51-road** (exact) |
| 8 | Cross-half splicing + deep bridges | packed exact two-sided meet | **zero** ≤50 at depths ≤12, caps 28/30/44 (exact) |
| 9 | Symmetry transport | 32-element group over all 20,230 rows | 411 verified roads, **0.0000 value** (exact) |
| 10 | `(y,x)` finish hunting | 738 roads ending at `(y,x)` | **0** scoring Stable lines (exact) |
| 11 | Global web, membership test | 168,361 states from 3,330 roads | 3,744 row starts on the web, **0 score** (exact) |
| 12 | Global web, as a meet target | two boards' costs kept separately | no hit (heuristic) |
| 13 | Automorphism / family transfer | **all 904** Nielsen automorphisms with \|ψ(x)\|+\|ψ(y)\| ≤ 6 | cheapest body exceeds the record on **every** target (exact for the enumeration) |
| 14 | One-move beams, matrix term off | `acc_search --wrow 0`, 127 rows | no hit (heuristic) |
| 15 | Fixpoint shortening | validated rules | **247 roads officially verified shorter**; best row 99 → 92, still 6 over |
| 16 | Construction (BS doubling, kill-one-relator, twists, Nielsen identities) | three swarm members | one verified construction at 99 vs a record of 86; **no record reached** |

## 3. Three findings worth keeping

1. **The library is entirely absorbed.** Every verified road is either already credited at the
   live record or longer than it. 1,037 rows sit exactly at the record and are credited. There is
   no free tie hiding in our own data — this is the single most important negative, because it is
   the one that would have paid instantly.
2. **The window programme was a known dead end, and now it is a measured one.** The kit's
   *Does Not Work* sheet says a tie needs a route leaving every held road by 5+ moves. The 64
   exact scopes reproduce that from the other side. Both agree.
3. **Greedy Whitehead descent is badly non-minimal.** BFS found a transferred body of 156 where
   greedy descent gave 226 for the same pair. The `steps` and canonical keys in
   `whitehead_min_20261014.json.gz` are greedy artefacts. Same key still groups a family; the step
   counts cannot be trusted, and any earlier family claim built on them inherits the error.

## 4. What is genuinely untried

1. **Construction with a real endgame.** The one construction built here reached 99 against a
   record of 86. The team's own record beats (ac-05698 110, ac-06792 117) came from construction
   plus fixpoint shortening, at hours per row. That is the only method in the ledger with a
   verified record beat behind it, and it has not been given a proper run.
2. **The shared-middle carry.** Bluepug's documented route — improve the middle once, carry it to
   every disguised copy, 11–13 moves each — needs two roads in one family aligned up to the
   disguise. No member completed the alignment.
3. **Bigger endgame tables.** The team's T9 table is 4.48 GB; the largest ball built here is 151 MB
   (13.7 M states, depth 7 from eight signed goals). Rows of this shape want the bigger table.

## 5. What this report does not say

It does not say the rows are unsolvable, or that a 50-move road for `ac-03714` does not exist — only
that no road ≤50 exists with a window of ≤14 moves changed, and none arises from splicing our
lineages, within the stated caps. Heuristic misses exclude nothing. The AC conjecture itself is
untouched: this is a report about a scoring board.

## 6. What is left as the record

The work described here was done in a working tree that held the corpus
(`build/verified_best.json`, 3,331 rows), the two webs, the tools (`acclib.py`, `shorten.py`,
`acc_search`, `acc_climb`, `acc_meet`, `goalball`, `acc_window`, the bluepug bridge), the findings
ledger (`FINDINGS.md` §1–§7h), the live export and its re-pricing (`LIVE_PRICING.md`), the family
analysis (`FAMILIES.md`) and the swarm member directories under `.ultramath/`.

**None of that is in this repository.** The public tree carries this report and nothing else from
the campaign: the corpus, the tools, the ledger and the member reports are working material and
were not published. The numbers below are therefore not reproducible from this repository, only
checkable against the board pulls they name. Nothing was sent, pushed or published to SAIR.

## 7. Addendum, 30 November — two corrections to my own referee note

The last swarm (`smx3bi6zd`) closed two rows with exact negatives and both were accepted. One
verdict — mine, on m1 for `sac-00989` — contains two errors of my own, corrected here because the
swarm had already ended when I found them and its board accepts no further verdicts.

1. **A defect that was not there.** I wrote that m1's receipt quotes the 24 November `k=2`. It
   does not. `NOTES.md` lines 301–310 record the 24 November figure as the *brief's premise* and
   then the fresh pull, `live/export/LIVE_EXPORT_20261130T1336Z/rows_stable.csv:990`,
   `sac-00989,solved,37,6,38,1,0,0.015625,1`, and line 344 states the negative against record 37,
   k=6. The receipt is the pattern the brief should have asked for: every pull, with the tie value
   from the newest. The k=2 error was in the brief, and the member corrected it. My error came
   from judging a 906-byte report preview instead of reading the notes behind it — the failure
   this project has recorded before, and a referee defect that is not there is worse than none.
2. **A garbled figure.** The same verdict says "~497,781 comparisons per pair". The correct value
   is 1,541.3: 238,651,590 cut comparisons over 154,842 ordered pairs.

Neither changes a result. m1's negative on `sac-00989` stands as accepted: 394 new roads (343 at
length 38, 51 at length 40), best splice 38, zero strictly under 38, against record 37 at k=6, so
neither a beat (≤36) nor a tie (37). m8's negative on `ac-07337` also stands; its receipt quotes
both pulls correctly (24 November k=4, 13:36Z k=8), and its counts are mutually consistent
(glue histogram sum = state matches = 837,241,731,320; matches + non-matches = 50,778,498,359,866
cuts; ordered pairs = 164,510² − 164,510).

Still: 0 beats, 0 new ties, nothing sent.
