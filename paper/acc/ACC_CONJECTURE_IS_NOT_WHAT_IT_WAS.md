# A conjecture is not a proposition

## Andrews–Curtis 1965 and the SAIR challenge 2026, with Kakeya as the control case

**Jeromie Beasley** · 30 November 2026

---

### Abstract

Mathematical conjectures are usually discussed as propositions: statements that are true or
false, awaiting proof. They are not used that way. A live conjecture is an institution, and it
has four separable parts — a **statement**, an **evaluation protocol** that makes the statement
decidable on instances, a **community** with incentives, and a **record** of what has been
achieved. These drift independently and at different rates. The result is that the object
carrying the name at any moment need not resemble the object that bore it at birth, and a claim
about "the conjecture" can be true of one component and false of another.

Two cases make this concrete. **Andrews–Curtis** was posed in 1965 as an existence question
about balanced presentations of the trivial group. The 2026 SAIR Discovery challenge
operationalises a *related but different* problem: 10,115 fixed presentations, a shorter-is-better
objective, a rank cap, a work budget, and a scoring rule that pays `2^(1−k)` to each of `k` tied
teams. On the same presentations, the two scored boards differ systematically — Stable records sit
15–20 moves below AC records — because rank 3 is a different problem, not a refinement of rank 2.
Measured during the challenge, the board itself moved by more than 500 points in a day.

**Kakeya** supplies the control. The figure "α < 3/2 is impossible for this method", repeated as a
barrier, is not a bound on the Kakeya exponent at all: it is Katz–Tao's own lower bound for the
*fixed* four-projection set {0,1,2,∞}. With the projection set and the multiplicity free, none of
Katz–Tao, Lemm, or Green–Ruzsa proves any numerical lower bound, and the exponent is known to
**decrease** as the projection set grows (11/6 → 7/4 → ≈1.67513). The live window is (1, 1.675],
not (3/2, 1.675].

The conclusion is methodological. Every quantitative claim about a conjecture should name which
component it is about, and every "barrier" should be restated with its fixed parameters made
explicit, because a barrier at fixed parameters is a statement about a method, not about a problem.

---

### 1. Four components, not one

Take any named open problem and write down what is actually being discussed. There are four
distinct objects:

1. **The statement.** A precise mathematical assertion, ideally with quantifiers frozen. For
   Andrews–Curtis: *every balanced presentation of the trivial group can be transformed into the
   standard presentation by Andrews–Curtis moves.*
2. **The evaluation protocol.** How the statement is decided on finite instances: which class of
   instances, what counts as a witness, what resource bounds apply, how ties are broken.
3. **The community.** Who works on it, what counts as a contribution, what is rewarded.
4. **The record.** The best-known values, which are facts about who published what by when — not
   theorems.

In ordinary mathematical writing only (1) appears. In practice (2)–(4) determine almost everything
about what gets done, and each drifts on its own schedule. When someone says "the conjecture
remains open" or "there is a barrier at X", they are usually quoting a component without naming it,
and the resulting sentence may be perfectly true of one component and false of another.

### 2. Andrews–Curtis: what was posed, and what is being scored

The conjecture is an **existence** claim. It says nothing about length. It is insensitive to
whether a trivialising sequence has 40 moves or 40,000; it does not care which of the two relators
you move first, and it has no notion of a tie.

The 2026 Discovery challenge scores something else. Its stated properties, from the official rules
and its verifier, are:

| component | challenge value |
|---|---|
| instances | 10,115 fixed presentations, `ac-00001`–`ac-10115` |
| AC move set | 14 moves, ids 0–13, rank 2 only |
| Stable AC move set | 257 moves, ids 0–256, rank ≤ 8 |
| AC target | exactly the ordered pair `(x, y)` |
| Stable target | the empty presentation |
| objective | **shortest** verified sequence; ties split the point |
| scoring | each of `k` tied teams earns `2^(1−k)` |
| budgets | 100,000 moves; work ≤ 5,000,000; ≤ 500 lines per file; 40 files per team per day |

Four drifts follow, and each one changes the problem.

**Drift 1 — rank.** The conjecture is about rank 2. The Stable board permits rank 8 and 257 move
types, because stabilisation and destabilisation are legal. This is not a convenience. The
challenge's own rule — an AC solution plus `[16,15]` gives a Stable solution two moves longer —
guarantees the Stable optimum is at most the AC optimum plus two, so the recorded lengths fall into
two regimes. On many rows the Stable record is **exactly two above** the AC record: the extension
rule, nothing learned. On others it is **14 to 17 moves below** (86→69, 89→74, 88→73, 80→66 on four
family rows), which is impossible for a rank-2 road at all and means the record holder used the
extra rank essentially. The bimodality is the tell: a row in the second regime is no longer the
same problem.

**Drift 2 — objective.** Existence becomes minimisation. A method that produces a trivialising
sequence of any length settles the conjecture on that instance and scores **zero**. This is the
single most consequential drift, because it inverts the value of the most natural technique:
constructive trivialisation. A construction proves the theorem and loses the game.

**Drift 3 — scoring.** `2^(1−k)` means a row held by twenty teams pays one part in 524,288 per
team, while a row held by one team pays the whole point and a row held by two pays a half. The scoreboard therefore rewards **finding an
uncontested row**, not proving a stronger theorem. A team can improve its standing by solving an
easier row nobody else bothered with, and two teams tied on a hard row both do worse than each
alone on two easy ones. Nothing about this is hidden; it is simply not the conjecture.

**Drift 4 — the record moves.** Records are facts about submissions. During this challenge, over a
single day, the leading team's AC score fell from 1,472 to 910 while a previously unlisted team
appeared at 828. Every record cited in a paper is a timestamp. A "gap of one move" is a gap against
a particular board at a particular hour.

### 3. What a day of measurement shows about the drifted object

The challenge, as scored, has a shape that the conjecture does not predict. Measured across
roughly forty independent methods during the final days:

- **The corpus reaches a fixed point.** Every state on every verified road we held — 22,534 roads,
  472,541 distinct states — was indexed with its exact distance to the goal. For five of our eight
  best targets this yields a road at or above what we already hold; for the other three it yields
  **nothing at all**: no state within five moves of the start appears anywhere in the corpus.
  Those rows are *isolated*. They are not harder versions of the others; they are disconnected from
  everything we own.
- **Shortening is structurally capped.** A tie on a near-miss row requires a route that departs
  from every held road by five or more moves somewhere in the middle. Window replacement, universal
  move identities, prefix/suffix splicing and exact checkpoint joins all preserve nearby states.
  They are the wrong instrument for the last move, which is why the same "one short" result recurs
  across methods: 3.74 million states of exact shortcut search on one row found none.
- **Volume does not convert.** 57,953 verified archived road lines, five independent web engines,
  four hundred million states of rank-3 search — and not one road at a record. The bottleneck is
  not supply.

None of this is a statement about Andrews–Curtis. All of it is a statement about the scored object.

### 4. Kakeya: the same drift, with a number attached

Kakeya is the cleaner case because the drift produced a *number* that is now quoted as a barrier.

The Kakeya conjecture asks for the dimension of a set containing a unit line segment in every
direction. It has been reformulated repeatedly — Besicovitch's construction, the Hausdorff and
Minkowski versions, the finite-field version settled by Dvir in 2009, and the arithmetic setting in
which the exponent is a function of a parameter range. Each reformulation is legitimate. The
problem is what happens to a bound when the reformulation is forgotten.

The FrontierMath problem statement about arithmetic Kakeya says: *"There are limits known to this
method: it cannot work for α < 3/2."* No citation is given. Reading the three papers usually
implicated:

- **Katz–Tao** (arXiv:math/9906097) prove `α ≥ 3/2` — but as their own lower bound for the **fixed**
  four-projection set `{0,1,2,∞}`, presented as a "converse direction, a simple variant of an
  example in [5]". It is a statement about that fixed set.
- **Lemm** (arXiv:1404.3745) proves `1.77898` and `1.61226` for other fixed projection sets.
- **Green–Ruzsa** (arXiv:1712.02108) prove equivalences, not numerical bounds.

With the projection set and the multiplicity left free, **none of the three proves any numerical
lower bound at all.** And the exponent is known to *decrease* as the set of projections grows:
`11/6` for small sets, `7/4` for the four-vertex family, `≈1.67513` for larger families (the
largest root of `x³ − 4x + 2`). The trend is downward. So the live window at the time of writing is

> `1 < α ≤ 1.6751…`, **not** `3/2 < α ≤ 1.6751…`.

The "3/2 barrier" is a fact about one fixed projection set, promoted to a fact about the problem.
It is exactly Drift 1 of the Andrews–Curtis case — a parameter fixed by the method, then quoted as
a property of the question — with the difference that here it produced a number, and numbers
travel.

*A caveat on sources:* the analysis above follows Katz–Tao in arXiv v3 (2000). The retitled 2002
journal version (J. Anal. Math. 87) has not been checked line by line, and the `1.67513` figure is
carried from Lemm's attribution rather than read off a direct computation. Both should be closed
before this passage is cited as final.

### 5. Three rules for reading a claim about a conjecture

The practical content of all this is a short checklist. It applies to any conjecture, and it is
cheap to run.

1. **Name the component.** Is the sentence about the statement, the protocol, the community, or the
   record? "Andrews–Curtis is open" is about the statement. "No team has solved a new row since
   14 November" is about the community. "The record is 47" is about the record and expires.
2. **Freeze every parameter the method fixed, and say so.** A bound proved for a fixed projection
   set is a bound for that set. A bound proved under a rank cap is a bound under that cap. The
   sentence "there is a barrier at X" is almost always shorthand for "this family of methods
   cannot pass X", which is a theorem about methods.
3. **Distinguish "no method in this family works" from "no method works".** The first is
   measurable and we measured it repeatedly; the second requires an argument no search can supply.
   An exhaustive statement inside a named scope is a real result. It is not a statement about the
   problem, and the honest form always carries the scope.

### 6. What follows for how the work is described

If the two cases are representative — and the whole point is that they are ordinary, not
exceptional — then a paper about a conjecture should open by saying **which version** it is about.
Not as a hedge, but because the versions are different objects with different truth conditions and
different records. A paper that proves a lower bound for a fixed projection set and is read as a
paper about Kakeya has not been misread; it has been mislabelled, and the label did the work.

The same applies in the other direction, and this is the uncomfortable half. A benchmark that
scores the shortest sequence, splits points among ties, and rewards uncontested rows is measuring
something real and useful — it produces thousands of verified witnesses at scale, which no
theoretical programme has — but it is not measuring the conjecture. Confusing the two flatters the
benchmark and diminishes the problem. The honest description is that the challenge is a **large
finite instance of a related search problem**, with its own records, its own fixed points and its
own isolation phenomena, and that its results are evidence about search, not about
Andrews–Curtis.

A conjecture is not a proposition. It is a proposition, a protocol, a community and a record,
moving at four different speeds. Papers that keep those four apart age well. Papers that do not
become citations for something their authors never claimed.

---

### Appendix: verifiable claims in this paper

Every quantitative claim above is reproducible from the challenge's own artefacts.

- Rules, move tables, limits and scoring: `competition/rules/discovery.md` and
  `competition/tools/verifier/` at pin `a0fd6e6f52d82c93ccc06ab91d81e8fa3678256e`, in the SAIR
  Andrews–Curtis repository.
- The AC-to-Stable extension rule, the `(y,x)` finish, and the rank cap: the verifier README's
  "Stable AC moves" and "Reachability" sections.
- Road counts, fixed-point and isolation measurements, the 3.74-million-state shortcut search, and
  the 400-million-state rank-3 total: recorded with exact commands in the working notes for this
  campaign (`FINDINGS.md`, `STATUS_20261130.md`). Those notes are not in this repository, so these
  figures are reported, not reproducible from it.
- Kakeya: Katz–Tao arXiv:math/9906097v3; Lemm arXiv:1404.3745v2, Theorems 2.1 and 2.2;
  Green–Ruzsa arXiv:1712.02108; and the FrontierMath problem statement as quoted, which carries no
  citation for the 3/2 sentence.
