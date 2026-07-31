# Corrections carried forward — 2026-07-31

This run halted at Stage 0, so the three tier registries and the unmeasured registry
were not written. The CORRECTIONS block those files would have carried is recorded
here instead, so it is not lost with the failed run. The next run that writes registry
files must carry both items below into their CORRECTIONS blocks.

Both corrections are independent of this run's measurements. They are facts about
prior research files, and they hold whether or not measurement ever succeeds.

---

## Correction 1 — Ida B. Wells, blended verdict

**File corrected:** `col_corpus_midtier_2026-07-31.md`

**What it got wrong:** Ida B. Wells carries one blended verdict across her whole body
of work.

**Correct handling:** a split by document class, not one verdict for the figure.

| Document class | Portrayal class | Public domain status |
|---|---|---|
| Lifetime-published journalism and pamphlets | Class A | Clean public domain |
| *Crusade for Justice* (1970), posthumously edited memoir | Class D | **Outside the public domain** |

These are two separate determinations and they must not be collapsed. The portrayal
classification (Class A vs Class D) and the rights status are independent axes; a
document can be public domain and still be Class D, or in copyright and still be the
figure's own first-person words.

**Cause:** the verdict was applied per figure rather than per document class.

**Generalization — this is the pattern, not the exception:** any figure whose corpus
mixes lifetime-published work with a posthumously edited memoir will produce a wrong
answer under a per-figure verdict. Stage 4's rule that transmission classification is
per document class and never per figure exists to prevent exactly this. A figure is
never disqualified as a whole; classes are excluded and what remains is re-measured.

## Correction 2 — all midtier counts are ESTIMATED

**File corrected:** `col_corpus_midtier_2026-07-31.md`

**What it got wrong:** the counts in that file are ESTIMATED, not measured, and are
not labelled as such throughout.

**Correct handling:** every count in that file is to be read as ESTIMATED until a run
supersedes it with a measured value.

**Cause:** index hosts were unreachable at the proxy.

**Status after this run: NOT SUPERSEDED.** This run intended to replace those
estimates with measured values. It could not: all 18 index hosts refused at the proxy
again, so zero figures were measured. The estimates stand, still labelled ESTIMATED.

This is now the second consecutive run defeated by the same barrier. That fact belongs
in the record: the blocker is host access, and no amount of further token spend on
enumeration strategy changes it.

---

## Note on the referenced prior file

`col_corpus_midtier_2026-07-31.md` is not present in this repository and does not
appear anywhere in its git history. The corrections above are carried forward as
given in the run brief. Whoever holds that file should apply them to it directly;
this note cannot patch a file it cannot see.
