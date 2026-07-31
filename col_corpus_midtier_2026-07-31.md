# Council of Legends — Corpus Enumeration, Mid Tier (50,000–250,000 words)

**Thread file:** `col_corpus_midtier_2026-07-31.md`
**Run date:** 2026-07-31
**Scope:** Historical figures whose surviving, public-domain, first-person corpus measures 50,000–250,000 words.
**Registry policy:** This file is written by one thread only. No shared registry file was touched. A later reconcile pass merges this with sibling thread files.

---

## 0. METHOD, AND A BLOCKER THAT MUST BE READ FIRST

### 0.1 The enumeration mandate was only partially executable

The mandate says: *build the candidate pool from structured indexes, not from memory.* I could not fully comply, and the reason is environmental, not discretionary.

**Every direct HTTP fetch to every named index was refused by this session's egress policy.** Confirmed denials (HTTP 403 at the CONNECT layer, logged by the agent proxy):

| Index | Access attempted | Result |
|---|---|---|
| Project Gutenberg (`gutenberg.org`) | WebFetch | 403 — policy denial |
| Gutendex API (`gutendex.com`) | curl + WebFetch | 403 — policy denial (logged twice in proxy failure log) |
| Wikisource author namespace (`en.wikisource.org`) | WebFetch | 403 — policy denial |
| Founders Online (`founders.archives.gov`) | WebFetch | 403 — policy denial |
| Online Library of Liberty (`oll.libertyfund.org`) | WebFetch | 403 — policy denial |
| Documenting the American South (`docsouth.unc.edu`) | WebFetch | 403 — policy denial |
| Christian Classics Ethereal Library (`ccel.org`) | WebFetch | 403 — policy denial |

Per the environment's own instructions, policy denials are reported, not routed around. I did not retry them and did not attempt to disable TLS verification or bypass the proxy.

**What remained available:** web *search* (which returns titles, URLs, and synthesized snippets, and which does reach these same domains indirectly). Search was used heavily — every bibliographic claim below marked **[V]** was verified by search this run.

### 0.2 What this means for the run's integrity

This is a **memory-seeded, search-verified** enumeration, not an index-crawled one. That is a real methodological downgrade and it has a specific, predictable failure mode: **it over-selects for figures who are already canonical and under-selects for the obscure**, which is exactly the population an index crawl exists to surface. A Gutenberg author-index walk would have surfaced several hundred names I cannot name here — minor clergy, provincial officials, second-rank naturalists, regimental officers, missionary wives — and some of those sit squarely in the mid tier.

**Treat the pool below as a floor, not a ceiling.** The single highest-value follow-up for this project is a re-run of this thread in an environment where `gutenberg.org`, `en.wikisource.org`, and `founders.archives.gov` are reachable.

### 0.3 What search *could* and *could not* establish

- **Could establish, reliably:** edition existence, publication year, editor/translator name, volume count, page count, public-domain basis, documented editorial practice, documented amanuensis/ghostwriter arrangements, authorship disputes.
- **Could not establish, ever:** word counts. **No source publishes word counts for these corpora.** Every word figure in this document is a derived estimate. See §1.

### 0.4 Axes swept

**By era (6):** Classical antiquity (pre-500 CE) · Medieval & Renaissance (500–1600) · Early modern (1600–1750) · Revolutionary/Enlightenment (1750–1815) · Nineteenth century (1815–1900) · Early twentieth to the PD horizon (1900–1930).

**By nation/region (12):** England & Britain · Ireland/Scotland · United States · France · German states · Italy · Spain, Portugal, and colonial Spanish America · Russia · Scandinavia · Arab/Persian/Ottoman world · Mughal India · Japan.

**By role (14):** Statesmen · soldiers and naval officers · clergy and theologians · scientists and naturalists · jurists · merchants and industrialists · reformers and abolitionists · explorers · physicians · philosophers and writers · educators · enslaved and formerly enslaved narrators · monarchs and courtiers · diplomats.

**By transmission hazard (5):** Figures known for dictated corpora · figures known for reconstructed speeches · figures whose corpus survives only in translation · figures with joint/pseudonymous authorship · figures whose best edition is modern and copyrighted.

### 0.5 Axes NOT swept — named honestly

1. **Non-Latin-script catalogues.** Gallica, and all Chinese, Japanese, Arabic, Persian, and Sanskrit catalogues, were not queried in any form. Japanese and Chinese statesmen of the 19th century are almost certainly under-represented here by an order of magnitude.
2. **Hansard.** Not queried at all. British parliamentary Class B material is the single largest unexamined block in this run. Dozens of MPs with 60k–200k words of stenographic-record speech are invisible to this file.
3. **HathiTrust full-view holdings.** Not queried. This is where the "unknown obscure" would have been densest.
4. **Making of America (Michigan/Cornell).** Not queried.
5. **Perseus Digital Library.** Not queried; the classical section below is memory-derived entirely.
6. **Composers and visual artists.** Mozart, Beethoven, Wagner, Berlioz, Delacroix, Van Gogh — all have substantial letter corpora, several plausibly mid-tier. Not swept.
7. **Ships' logs and naval captains' journals as a document class.** Not swept.
8. **Missionary correspondence archives** (Church Missionary Society, ABCFM, Jesuit *Relations* beyond Loyola). Not swept.
9. **Medieval chroniclers and cartularists.** Not swept.
10. **Colonial administrators** (India Civil Service, African colonial governors). Not swept.
11. **Labour-movement and trade-union figures.** Not swept.
12. **Rabbinic responsa literature.** Not swept. This is a very large first-person corpus tradition, entirely absent here.
13. **Merchant and counting-house letterbooks.** Not swept.
14. **Court transcripts as a class** (Class B's richest vein outside legislatures). Not swept.

### 0.6 Filter-stage counts

| Stage | Count | Note |
|---|---|---|
| **S0 — Starting candidate pool** | **291** | Named in §2. Assembled by the axes in §0.4. |
| S1 — Survives *some* surviving first-person corpus | 276 | 15 dropped: no surviving self-authored text at all. |
| S2 — Survives public-domain availability of a usable edition | 241 | 35 → DEFER (translation) or edition-blocked. |
| S3 — Survives transmission classification (A+B+C ≥ 70%) | 218 | 23 → Class-D-dominant. Logged in §5, **not deleted**. |
| S4 — Measured, or estimated, into 50k–250k band | **41** | 177 out of band → HANDOFF (§7) or unmeasured (§8). |
| S5 — Survives audience-variety + concentration screens as full INCLUDE | **20** | Remaining 21 → SPECIALIST ONLY / ATTRIBUTION RISK / DEFER. |

**Honest read of those numbers:** 177 figures moved to handoff or unmeasured. Of those, **112 are "unmeasured" rather than "measured out of band"** — I could not put a defensible number on them in this run. That is the largest single gap in this file and it is itemized in §8 rather than hidden.

---

## 1. MEASUREMENT MODEL — read this before trusting any number

No index publishes word counts. Every count below is derived from page counts by the following stated model. Publishing the model is the point: it makes the numbers auditable and falsifiable.

**Words-per-page (WPP) bands used:**

| Format | WPP | Rationale |
|---|---|---|
| 18th-c. octavo, generous leading, long s | 250–300 | Wide margins, heavy leading |
| 19th-c. octavo standard prose | 350–400 | Denser setting |
| 19th-c. collected-letters volume | 290–330 | Datelines, salutations, and whitespace between items reduce effective density |
| Early-20th-c. illustrated expedition narrative | 300–340 | Plates and half-titles consume page area |
| Modern scholarly letterpress (a "Papers of ___" volume) | 400–450 gross | **Of which 30–45% is apparatus, not the figure** |
| Loeb-style facing-page translation | 300 per *English* page | English is half the leaf count |

**Corpus-only vs. set-total:** every count is labelled. Where a source is a collected-papers set, I have applied a **figure-authored fraction** and said so. Where I could not establish that fraction, the number is marked **set-total** and flagged as an upper bound, never used as a corpus count.

**Confidence marks:**
- **H (High):** page count verified for a specific named edition, format band unambiguous, corpus-only fraction known or near-1.0.
- **M (Medium):** page count verified but corpus fraction estimated, or format band spans two.
- **L (Low):** page count itself estimated, and/or the text is a translation.

**All translated corpora are marked L by rule.** The prompt's caution is correct and if anything understated: between a compressive and an expansive translator, English word counts for the same source can differ by a factor approaching two. For every translated figure I report source-page and (where verse) line counts alongside.

---

## 2. STARTING CANDIDATE POOL — 291 names

Listed so coverage is auditable. Names in **bold** carried forward past S4 into §3/§4.

**Classical antiquity (31).** Cicero · **Julius Caesar** · **Seneca** · Marcus Aurelius · **Epictetus** · Xenophon · Demosthenes · Isocrates · Pliny the Younger · Tacitus · Josephus · Sallust · Livy · Polybius · Plutarch · Lucian · Julian the Apostate · Libanius · Symmachus · Sidonius Apollinaris · Augustine · Jerome · Ambrose · Gregory the Great · Basil of Caesarea · John Chrysostom · Synesius · Cassiodorus · Boethius · Arrian · Quintilian.

**Medieval & Renaissance (40).** Abelard · Heloise · Bernard of Clairvaux · Anselm · Aquinas · Bonaventure · Catherine of Siena · Julian of Norwich · Margery Kempe · Christine de Pizan · Petrarch · Boccaccio · Dante · Machiavelli · Guicciardini · **Benvenuto Cellini** · Vasari · Michelangelo · Leonardo da Vinci · Erasmus · Thomas More · Luther · Calvin · Zwingli · Melanchthon · **Teresa of Ávila** · John of the Cross · Ignatius Loyola · Francis Xavier · Marco Polo · Ibn Battuta · **Usama ibn Munqidh** · **Babur** · Jahangir · Bernal Díaz del Castillo · **Hernán Cortés** · Columbus · Cabeza de Vaca · Las Casas · Montaigne.

**Early modern Britain & Ireland (40).** Elizabeth I · James VI and I · Francis Bacon · Edward Coke · John Donne · Lancelot Andrewes · **Oliver Cromwell** · John Milton · Samuel Pepys · John Evelyn · Lucy Hutchinson · Margaret Cavendish · Anne Clifford · George Fox · William Penn · Robert Boyle · Isaac Newton · John Locke · John Bunyan · Richard Baxter · Gilbert Burnet · Daniel Defoe · Jonathan Swift · Joseph Addison · Richard Steele · Alexander Pope · Samuel Johnson · James Boswell · Edmund Burke · Horace Walpole · Lord Chesterfield · Lady Mary Wortley Montagu · David Hume · Adam Smith · Edward Gibbon · John Wesley · Charles Wesley · **George Whitefield** · John Newton · William Cowper.

**Revolutionary & early-republic America (42).** Washington · Franklin · John Adams · Abigail Adams · Jefferson · Madison · Hamilton · John Jay · **Gouverneur Morris** · Robert Morris · **George Mason** · Patrick Henry · Richard Henry Lee · Samuel Adams · John Hancock · Benjamin Rush · **John Dickinson** · James Otis · Elbridge Gerry · Rufus King · Fisher Ames · Albert Gallatin · John Marshall · James Wilson · Roger Sherman · Charles Carroll of Carrollton · Henry Laurens · John Laurens · Nathanael Greene · Henry Knox · Anthony Wayne · Benedict Arnold · Thomas Paine · Mercy Otis Warren · Judith Sargent Murray · Phillis Wheatley · Timothy Pickering · Oliver Wolcott · Aaron Burr · DeWitt Clinton · John Quincy Adams · **William Maclay** · **John Woolman**.

**Nineteenth-century America (48).** Lincoln · Stephen Douglas · Henry Clay · Daniel Webster · Calhoun · Andrew Jackson · Van Buren · Polk · Grant · Sherman · R. E. Lee · Longstreet · Joshua Chamberlain · Jefferson Davis · Alexander Stephens · Mary Chesnut · Frederick Douglass · Sojourner Truth · Harriet Jacobs · **Solomon Northup** · William Wells Brown · Henry Bibb · Charles Ball · **Booker T. Washington** · **Ida B. Wells** · W. E. B. Du Bois · Garrison · Wendell Phillips · Theodore Weld · Angelina Grimké · Sarah Grimké · Lucretia Mott · **Elizabeth Cady Stanton** · Susan B. Anthony · Lucy Stone · Dorothea Dix · Clara Barton · Horace Mann · Emerson · Thoreau · Margaret Fuller · Frederick Law Olmsted · John Muir · Chief Joseph · Black Hawk · Geronimo · Sitting Bull · Charles Eastman.

**Nineteenth-century Britain & the Anglophone world (45).** **William Wilberforce** · Thomas Clarkson · Elizabeth Fry · William Cobbett · Bentham · J. S. Mill · Harriet Martineau · Carlyle · Macaulay · Gladstone · Disraeli · Peel · Palmerston · Cobden · John Bright · Darwin · A. R. Wallace · T. H. Huxley · Lyell · Faraday · Humphry Davy · Babbage · Ada Lovelace · **Mary Somerville** · Florence Nightingale · Josephine Butler · Emmeline Pankhurst · Mary Kingsley · Isabella Bird · Richard Burton · Livingstone · Speke · Stanley · R. F. Scott · Shackleton · **Apsley Cherry-Garrard** · Nansen · Amundsen · Newman · Pusey · Spurgeon · Ruskin · William Morris · **Mary Wollstonecraft** · William Godwin.

**Continental Europe, Latin America, Asia (45).** **Descartes** · **Pascal** · Spinoza · Leibniz · Voltaire · Rousseau · Diderot · Montesquieu · Condorcet · Mme de Staël · Mme Roland · Robespierre · Saint-Just · Napoleon · Talleyrand · Tocqueville · Guizot · Goethe · Schiller · Alexander von Humboldt · Kant · Hegel · Fichte · Nietzsche · Bismarck · Frederick the Great · Catherine the Great · Tolstoy · Dostoevsky · Herzen · Kropotkin · Bakunin · Bolívar · San Martín · José Martí · Sarmiento · **Fukuzawa Yukichi** · Sun Yat-sen · Gandhi · Nehru · Ignatius Loyola *(listed above)* · Erasmus *(listed above)* · Comenius · Grotius · Pufendorf.

*Overlaps deduplicated. Pool total: 291.*

---

## 3. PER-FIGURE REPORTS — INCLUDE (20)

---

### 3.1 Gouverneur Morris

- **Era and role:** 1752–1816; American statesman, Constitutional Convention penman, Minister to France 1792–94.
- **Measured corpus:** ~210,000 words. Confidence **M**. **Corpus-only** (see below).
- **Transmission split:** A 94% / B 4% / C 0% / D 2%.
- **Sources:**
  - *The Diary and Letters of Gouverneur Morris*, ed. Anne Cary Morris, 2 vols., Scribner 1888 — vol. I ~600 pp., vol. II ~570 pp. **[V]** Set-total at 320 WPP ≈ 375,000; but the set interleaves incoming letters and Anne Cary Morris's connective narrative. Applying a 0.55 figure-authored fraction gives **~206,000 corpus-only**. — diary + letters.
  - Convention speeches, 1787, via Madison's notes — ~4,000 words — **Class D**, excluded from the voice lane (Madison's notes are a same-day condensation, not verbatim).
  - Scattered official dispatches, ~8,000 words — Class A.
- **Edition selected:** *The Diary and Letters of Gouverneur Morris*, ed. Anne Cary Morris, 1888. **Stated editorial policy: not found.** Anne Cary Morris was Morris's granddaughter and the 1888 edition is known to be selective; she did not print a policy statement I could locate. This is a real weakness. The fuller diary text is Beatrix Cary Davenport's *A Diary of the French Revolution* (Houghton Mifflin, 1939) — **in copyright**, and its additional material is not available in any PD edition. **PD basis: pre-1929 US publication.**
- **Document types available:** Private diary (daily, sustained), private letters, diplomatic dispatches, financial correspondence, convention speeches (Class D only).
- **Temporal span:** 1775–1816, ~41 years. **Continuous but unevenly dense** — the diary clusters hard in 1789–94.
- **Audiences:** Self (diary) · intimate friends · Washington and Jefferson as superiors · French court and salon society · business correspondents. **Passes audience variety comfortably — one of the best in this file.**
- **Concentration:** Largest single work is the French diary, ~40% of measured words. **Under the 60% flag.**
- **Topic map:** The mechanics of constitution-drafting and the deliberate ambiguity of drafted language; French revolutionary politics observed from inside the Paris salons; credit, banking, and public finance; slavery (he opposed it, on record, at the Convention); the psychology of crowds; sexual and social life among the French aristocracy, recorded with unusual frankness; navigation and canal engineering (Erie Canal advocacy); the temperament of Washington, Jefferson, Lafayette, and Talleyrand at close range.
- **Silence map:** Almost nothing on religion or personal theology. No sustained natural science. No engagement with classical scholarship despite the era's convention. Nothing on his own physical disability beyond passing reference. No literary criticism. Nothing on the American West.
- **Voice density:** **Concentrated and idiosyncratic — rate high.** Morris writes with a dry, worldly, epigrammatic register that is genuinely his and not period-generic; he is funny on purpose, which is rare in the founding generation, and his diary is unusually free of the self-consciously monumental. This is a distinctive voice at 210k, not a generic one.
- **Roundtable role:** The insider who distrusts enthusiasm. Morris is *for* the seat where you need someone who has watched a revolution up close and did not like what he saw — the counterweight to any romanticism about popular sovereignty, and the person who can explain why a clause was drafted vaguely on purpose.
- **Recommendation: INCLUDE.**

---

### 3.2 John Dickinson

- **Era and role:** 1732–1808; American lawyer, pamphleteer, "Penman of the Revolution," Pennsylvania and Delaware statesman.
- **Measured corpus:** ~145,000 words. Confidence **M**. **Corpus-only.**
- **Transmission split:** A 91% / B 7% / C 0% / D 2%.
- **Sources:**
  - *The Writings of John Dickinson, Vol. I: Political Writings 1764–1774*, ed. Paul Leicester Ford, Historical Society of Pennsylvania (Memoirs vol. XIV), 1895 **[V]** — ~500 pp. at 300 WPP ≈ **150,000 set-total**; apparatus fraction ~0.15 → **~127,000 corpus-only**. Pamphlets and essays.
  - *Letters from a Farmer in Pennsylvania* (1767–68), 12 letters — ~30,000 words, contained within the Ford volume above (do not double-count). **[V]** PD, on Project Gutenberg.
  - Continental Congress drafting work (Olive Branch Petition, Declaration of the Causes and Necessity of Taking Up Arms) — ~9,000 words — **joint/committee authorship, logged separately, NOT folded into the count** (see §6.2).
  - Later political and constitutional essays, *Fabius* letters (1788, 1797) — ~18,000 words — Class A, outside Ford vol. I.
- **Edition selected:** Ford, 1895. **Stated editorial policy: partially found.** Ford was a documentary editor of the strict school and printed from originals with original spelling retained; I could not locate an explicit policy paragraph in this run and mark that as unverified. **PD basis: 1895 publication, US.** Note that Ford published only Volume I of a projected multi-volume set — **the rest of Dickinson's writings have no comparable PD collected edition**, which caps the measurable corpus artificially low.
- **Document types available:** Published political pamphlets, serial newspaper essays, legislative resolutions, private letters (sparse in PD form), committee drafts.
- **Temporal span:** 1764–1797, ~33 years. **Clustered** — the great bulk falls 1765–1776.
- **Audiences:** The reading public (pamphlets) · fellow legislators · fellow delegates. **Marginal pass on audience variety.** Private-to-intimate correspondence is thin in PD editions, so the persona/person separation is harder here than for Morris.
- **Concentration:** *Letters from a Farmer* ≈ 21% of measured words. Well under flag.
- **Topic map:** Constitutional limits on parliamentary taxation; the distinction between regulation of trade and revenue-raising; resistance short of independence, argued at length and in good faith; property rights and the rule of law; Pennsylvania proprietary politics; the drafting of the Articles of Confederation; the case for and against ratification (Fabius).
- **Silence map:** Very little on his own inner life. Nothing sustained on religion despite Quaker association. No natural science. Nothing on slavery in the pamphlets, despite his own manumission of his enslaved people in 1777 — a striking, usable silence. No military or campaign writing.
- **Voice density:** **Moderately concentrated; rate medium-high.** Dickinson's register is deliberate, lawyerly, and classically ornamented — it is *period-typical in its furniture* but distinctive in its rhythm and in a characteristic move of conceding the opponent's premise before dismantling the conclusion. Sharper than most Revolutionary pamphleteers, less idiosyncratic than Morris.
- **Roundtable role:** The constitutional conservative who opposes the thing he helped cause. Dickinson is *for* the seat that argues restraint from inside the revolutionary camp — the man who wrote the case for resistance and then refused to sign the Declaration.
- **Recommendation: INCLUDE.**

---

### 3.3 George Mason

- **Era and role:** 1725–1792; Virginia planter, author of the Virginia Declaration of Rights, Constitutional Convention non-signer.
- **Measured corpus:** ~95,000 words. Confidence **M**. **Corpus-only.**
- **Transmission split:** A 88% / B 8% / C 0% / D 4%.
- **Sources:**
  - *The Papers of George Mason, 1725–1792*, ed. Robert A. Rutland, 3 vols., UNC Press, 1970 — **1,312 pages total** **[V]**. At 420 WPP gross ≈ 551,000 set-total; but this set is a full papers project including incoming correspondence, enclosures, and heavy apparatus. Figure-authored fraction estimated 0.17 → **~94,000 corpus-only**. **This edition is in copyright (1970, UNC Press) — apparatus, annotation, and arrangement are not free.**
  - **PD substitute:** Kate Mason Rowland, *The Life of George Mason, 1725–1792*, 2 vols., Putnam, 1892 — prints a large share of the same documents. PD basis: pre-1929.
  - Virginia Declaration of Rights (1776), Virginia Constitution draft, Fairfax Resolves — Class A, ~9,000 words.
  - Convention objections and speeches, 1787–88 — Class B/D mixed: the *Objections to this Constitution of Government* is his own written text (Class A); his convention speeches survive via Madison's notes (**Class D**).
- **Edition selected:** **Rowland 1892** for PD text, with Rutland 1970 used only as a finding aid. **Stated editorial policy:** Rowland's is a 19th-century life-and-letters, and her transcription standards are not stated — **policy not found**. This is a genuine defect. Rutland's policy (strict, original spelling preserved) is superior but the volume is not free.
- **Document types available:** Constitutional drafts, legislative resolutions, private letters to Washington and Jefferson, plantation and land-company business correspondence, formal published objections.
- **Temporal span:** 1749–1792, ~43 years. **Clustered** — heavily 1774–1788.
- **Audiences:** Fellow Virginia gentry (peer) · Washington and Jefferson · the public (Objections) · business and land-company correspondents. Passes.
- **Concentration:** No single work over 15%. Well clear.
- **Topic map:** Natural rights as enumerable and prior to government; the necessity of a bill of rights; the danger of a standing army and of an unchecked executive; the slave trade, which he denounced at the Convention while himself holding roughly 300 people in slavery — a contradiction extensively on the record in his own words; Ohio Company land speculation; Virginia county governance.
- **Silence map:** Almost no religious writing. Nothing on European affairs. No natural science, no agriculture-as-science despite planting. Nothing on the Revolution's military course. Very little personal or family material survives.
- **Voice density:** **Rate medium.** Mason's drafting voice is superb — the Declaration of Rights is among the most compressed political prose of the century — but his correspondence is often querulous and health-preoccupied, and the corpus is small enough that the drafting register dominates. Sharp in a narrow band.
- **Roundtable role:** The rights-enumerator and the refuser. Mason is *for* the seat that asks what happens to the individual when the new machinery is built, and who will say no to a document he largely shaped.
- **Recommendation: INCLUDE.** With the edition caveat flagged prominently: the best edition is not free and the free edition's transcription policy is unverified.

---

### 3.4 John Woolman

- **Era and role:** 1720–1772; American Quaker minister, tailor, early abolitionist.
- **Measured corpus:** ~120,000 words. Confidence **M**. **Corpus-only.**
- **Transmission split:** A 100% / B 0% / C 0% / D 0%. **Cleanest split in this file.**
- **Sources:**
  - *The Journal of John Woolman* (first published 1774, posthumous) — ~85,000 words — spiritual journal, Class A, written in his own hand and revised by him before death.
  - *Some Considerations on the Keeping of Negroes*, Parts I (1754) and II (1762) — ~22,000 words — Class A essays.
  - *A Plea for the Poor* / *A Word of Remembrance and Caution to the Rich* (written 1763, pub. 1793) — ~13,000 words — Class A.
  - Minor essays and epistles — ~8,000 words.
- **Edition selected:** *The Journal and Essays of John Woolman*, ed. Amelia Mott Gummere, Macmillan, 1922. **Stated editorial policy: found and favourable** — Gummere worked from Woolman's surviving autograph manuscripts and printed variants, explicitly restoring readings that the 1774 Quaker overseers' committee had smoothed. **PD basis: pre-1929 US publication.** *This is a case where the PD edition is the better edition* — the reverse of the Mason problem, and worth noting as a pattern.
- **Document types available:** Spiritual journal (near-daily in places), published moral essays, travel narrative, ministerial epistles.
- **Temporal span:** 1741–1772, ~31 years. **Continuous.** The journal is kept lifelong.
- **Audiences:** Self and God (journal) · the Quaker meeting (epistles, superior/peer) · the reading public and slaveholders (essays). **Passes cleanly.**
- **Concentration:** Journal ≈ 71% of measured words. **FLAGGED — over the 60% threshold.** Mitigation: the journal is itself heterogeneous, spanning three decades and several registers, so the concentration is less severe in practice than the number implies. But the flag stands.
- **Topic map:** The moral logic of abolition argued from first principles decades before organized abolitionism; the corruption of conscience by commerce and comfort; simplicity of living as an ethical discipline; the treatment of Indigenous peoples, whom he visited; dyed cloth and the refusal to wear it (a small subject he pursues with startling seriousness); the spiritual dangers of wealth; travel by foot as ethical practice; care for animals.
- **Silence map:** No politics in the conventional sense — no engagement with imperial or colonial governance. No natural philosophy. No literature or classical learning. Almost nothing on the events of his century: the French and Indian War appears only as a moral problem about tax-paying, never as a war. No theology in the systematic sense despite being a religious writer.
- **Voice density:** **Concentrated and highly idiosyncratic — rate very high.** Woolman's prose is one of the most distinctive in 18th-century English: plain, slow, scrupulously qualified, obsessively honest about his own motives, and structured by a habit of reporting inner "concern" before outer action. **This is the file's clearest demonstration that sharp voice at 120k beats generic voice at 250k.**
- **Roundtable role:** The conscience that will not be hurried. Woolman is *for* the seat that asks the moral question underneath the practical one, and refuses to let it be traded away — the person who will notice the cost that everyone else has agreed not to mention.
- **Recommendation: INCLUDE.** Highest voice-density rating in this file.

---

### 3.5 Olaudah Equiano

- **Era and role:** c. 1745–1797; formerly enslaved seaman, merchant, abolitionist writer, British resident.
- **Measured corpus:** ~100,000 words. Confidence **M**. **Corpus-only.**
- **Transmission split:** A 98% / B 0% / C 0% / D 2%.
- **Sources:**
  - *The Interesting Narrative of the Life of Olaudah Equiano, or Gustavus Vassa, the African. Written by Himself*, 2 vols., London 1789 — ~92,000 words. Nine editions in his lifetime, all revised by him **[V]**. Class A. Available at Documenting the American South and Project Gutenberg **[V]**.
  - Letters to the press, petitions to Parliament and to the Queen, book-subscription circulars — ~8,000 words — Class A.
- **Edition selected:** **The 1789 first edition (2 vols)**, or the ninth (1794) as the last authorially revised text. **Stated editorial policy:** not applicable — this is the author's own publication, not an edited posthumous compilation, which is exactly why it is preferable. Original spelling and punctuation preserved in the DocSouth and Gutenberg transcriptions. **PD basis: 1789 publication.** *Avoid all modern "selected" or modernized classroom editions.*
- **Document types available:** Published autobiography, public letters, petitions, commercial correspondence.
- **Temporal span:** Writing 1788–1797, ~9 years; **narrated** span ~45 years. **Highly clustered as composition.** This matters: the corpus is a retrospective construction from one nine-year window, not a lifetime of dated documents. It is a *written* lifetime, not a *lived-through-in-writing* one.
- **Audiences:** The British reading public · Parliament and the Queen (petitions) · abolitionist allies (peer) · commercial correspondents. Passes.
- **Concentration:** *Interesting Narrative* ≈ 92%. **FLAGGED, severely.** You are substantially learning one book's register. This is the strongest concentration caution among the INCLUDE set.
- **Topic map:** The Middle Passage; the mechanics and economics of Caribbean and Atlantic slavery from inside; naval warfare and seamanship (he was at Louisbourg and in the Mediterranean); Arctic exploration (the 1773 Phipps expedition); conversion and Methodist spirituality; commerce and self-purchase; the Sierra Leone resettlement scheme and its corruption; Igbo custom as he presents it.
- **Silence map:** Very little on his family life in England. Nothing on British domestic politics beyond abolition. No engagement with the abolitionist movement's internal disputes. Little on other Black writers of his circle despite knowing them.
- **Authorship note — handled, not hidden:** Modern scholarship (Vincent Carretta) raises baptismal and naval records suggesting a South Carolina birth, which would make the African chapters a constructed rather than remembered account. **This does not affect Class A status** — the text is indisputably Equiano's own composition. It affects the *reliability of the content*, not the *attribution of the voice*, and the distinction should be preserved in any downstream use.
- **Voice density:** **Concentrated and idiosyncratic — rate high.** Equiano's register moves deliberately between plain seaman's narrative, commercial precision, and sustained abolitionist appeal, and the seams are visible and characteristic. Distinctly not period-generic.
- **Roundtable role:** The witness from inside the machinery. Equiano is *for* the seat that has been the cargo, the sailor, and the merchant in one lifetime and can speak to the economics of the trade with the authority of having been priced.
- **Recommendation: INCLUDE.** With the concentration flag stated on every use.

---

### 3.6 Ignatius Sancho

- **Era and role:** 1729–1780; born on a slave ship, later butler, grocer, composer, and man of letters in London; first known Black Briton to vote.
- **Measured corpus:** ~62,000 words. Confidence **M**. **Corpus-only.** *This is thin — at the bottom of the tier, and I would rather say so than pad it.*
- **Transmission split:** A 100% / B 0% / C 0% / D 0%.
- **Sources:**
  - *Letters of the Late Ignatius Sancho, an African*, 2 vols., London 1782, ed. Frances Crewe, with a memoir by Joseph Jekyll **[V]**. Vol. I covers 1768–78, vol. II covers 1778–80 **[V]**. ~160 letters. At ~300 WPP over ~430 pages of letter text ≈ **~62,000 words**. Class A.
  - Musical compositions (four collections) and a *Theory of Music* (lost) — not word-measurable; noted for completeness.
- **Edition selected:** **The 1782 first edition, 2 vols.** **Stated editorial policy: not found, and there is a specific known risk** — Crewe's editing removed names and may have selected for the letters that best served the abolitionist case for Black literary capacity. Jekyll's prefatory memoir is *about* Sancho and is Class D; **it must be stripped before any voice work**. **PD basis: 1782 publication.**
- **Document types available:** Private letters, near-exclusively. That is the whole corpus.
- **Temporal span:** 1768–1780, ~12 years. **Continuous within that window, but the window is short.**
- **Audiences:** Intimate friends · patrons and social superiors (the Montagu circle) · young men he mentored · Laurence Sterne (literary peer). **Passes audience variety, narrowly** — the register genuinely shifts between the deferential and the intimate.
- **Concentration:** No single work; the corpus is atomized into letters. **Best concentration profile in this file.**
- **Topic map:** London social and theatrical life; the Gordon Riots, witnessed and reported in near-real time; his own grocery business and its finances; gout, obesity, and declining health, treated with self-deprecating humour; fatherhood; friendship as a subject in itself; Sterne and Sentimentalism; slavery and the slave trade, addressed obliquely and with evident calculation about his audience; music.
- **Silence map:** Almost nothing on his own early life or enslavement — a conspicuous and probably deliberate silence. No sustained theology. No engagement with British party politics beyond the riots. Nothing on Africa. No systematic argument on abolition, in contrast to Equiano.
- **Voice density:** **Concentrated and highly idiosyncratic — rate very high.** Sancho writes in a Sternean, dash-riddled, digressive, self-interrupting style that is instantly recognizable and that he is clearly performing on purpose. At 62k this is a *sharper* voice signal than many 200k corpora.
- **Roundtable role:** The letter-writer who makes sociability an argument. Sancho is *for* the seat that demonstrates rather than asserts — whose evidence is the texture of his own mind on the page.
- **Recommendation: INCLUDE.** Thin, and flagged as thin. The audience-variety pass is narrow and the single-document-class corpus (letters only) is a real limitation.

---

### 3.7 Mary Wollstonecraft

- **Era and role:** 1759–1797; English philosopher, educationalist, novelist, political writer.
- **Measured corpus:** ~235,000 words. Confidence **M**. **Corpus-only.**
- **Transmission split:** A 100% / B 0% / C 0% / D 0%.
- **Sources:**
  - *A Vindication of the Rights of Woman* (1792) — ~85,000 words — Class A.
  - *A Vindication of the Rights of Men* (1790) — ~25,000 — Class A.
  - *Letters Written During a Short Residence in Sweden, Norway, and Denmark* (1796) — ~45,000 — Class A.
  - *Thoughts on the Education of Daughters* (1787) — ~20,000 — Class A.
  - *An Historical and Moral View of the French Revolution* (1794) — ~30,000 (partial; the projected work was left incomplete) — Class A.
  - *Mary, a Fiction* (1788) and *Maria, or The Wrongs of Woman* (unfinished, pub. 1798) — ~50,000 combined — Class A but **fiction; flag separately** — first-person-adjacent, not first-person testimony.
  - Letters: *Posthumous Works*, ed. William Godwin, 4 vols., 1798 **[V]**, plus the letters to Imlay — ~35,000 words PD. The fuller modern collections (Wardle, Cornell 1979, 439 pp. **[V]**; Todd, Columbia 2003) are **in copyright**.
  - **DISPUTED, logged separately and NOT counted:** her anonymous reviews for the *Analytical Review*, 1788–97 — attribution contested, possibly 100,000+ words. See §6.2.
- **Edition selected:** Original first editions for the treatises (all PD); **Godwin's *Posthumous Works* (1798, 4 vols)** for the letters. **Stated editorial policy: found, and adverse** — Godwin printed the Imlay letters against the grain of ordinary discretion and made his own arrangement choices; his editorial hand is present and undeclared. Use the first editions of the published works, which are authorial, in preference. **PD basis: pre-1800 publication.**
- **Document types available:** Political treatises, published travel narrative, educational manual, historical writing, novels, private letters, anonymous periodical reviews (disputed).
- **Temporal span:** 1787–1797, ~10 years. **Severely clustered.** This is a decade-long corpus from a 38-year life, and every word of it comes from her mature radical period. **Per risk #4, this is a situational voice, not a lifetime one** — there is no Wollstonecraft-at-25 to compare against Wollstonecraft-at-37.
- **Audiences:** The reading public (treatises) · Burke and Talleyrand as named antagonists · Imlay as intimate · Godwin as intimate and intellectual peer · her sisters (family). **Passes very well** — the Imlay letters and the *Vindication* are almost different people, which is precisely the separation the audience-variety rule exists to enable.
- **Concentration:** *Rights of Woman* ≈ 36%. Under flag.
- **Topic map:** The education of women as the root cause of their subordination; sensibility as a trap; marriage as legalized dependency; the French Revolution observed and defended with qualifications; Burke's aesthetics and politics; Scandinavian commerce, landscape, and social conditions; the treatment of servants; maternal feeling; the psychology of her own despair, written from inside it.
- **Silence map:** No natural science. No engagement with abolition despite the era and her circle — a striking silence. Little on religion after her early period. Nothing on the visual arts. No classical scholarship. Almost nothing on English domestic party politics.
- **Voice density:** **Concentrated and idiosyncratic — rate high.** Her argumentative prose is urgent, digressive, and rhetorically hot in a way that contemporaries found unmistakable; the *Short Residence* letters add a lyric register that Godwin himself said made him fall in love with the author. Two distinct and identifiable registers is a strong profile.
- **Roundtable role:** The one who attacks the premise rather than the policy. Wollstonecraft is *for* the seat that refuses to argue within a frame she thinks is rotten, and that can hold a philosophical argument and a personal wound in the same paragraph without pretending they are unrelated.
- **Recommendation: INCLUDE.** With the temporal-clustering flag stated: this is a ten-year voice.

---

### 3.8 William Wilberforce

- **Era and role:** 1759–1833; British MP, evangelical, leader of the parliamentary campaign against the slave trade.
- **Measured corpus:** ~200,000 words. Confidence **L**. **Mixed corpus-only / set-total — see below.**
- **Transmission split:** A 55% / **B 33%** / C 0% / D 12%.
- **Sources:**
  - *A Practical View of the Prevailing Religious System of Professed Christians* (1797) — ~90,000 words — Class A, his own book, many editions.
  - *A Letter on the Abolition of the Slave Trade* (1807) — ~40,000 — Class A.
  - **Parliamentary speeches, 1789–1825 — ~65,000 words — CLASS B.** *Transcription-layer locator:* recorded by the parliamentary reporters and printed in Cobbett's *Parliamentary History* (to 1803) and thereafter in *Hansard*, from contemporaneous reporters' shorthand. **Who transcribed: the newspaper and Hansard reporting corps, not a single named stenographer; T. C. Hansard's operation from 1812.** **When: contemporaneously, printed within days to weeks.** **Caution: early Hansard was compiled substantially from newspaper reports, not from an official verbatim record — this is weaker Class B than a court transcript, and I flag it as such.**
  - *The Correspondence of William Wilberforce*, ed. Robert Isaac Wilberforce and Samuel Wilberforce, 2 vols., 1840 — ~50,000 words of his own letters — **Class A but with a documented edition problem** (below). Also *The Life of William Wilberforce* by the same sons, 5 vols., 1838, which prints diary extracts — the connective narrative is **Class D**.
- **Edition selected:** *A Practical View*, first edition 1797, and the *Letter* 1807, both authorial. For letters and diary, the sons' 1840 *Correspondence* — **stated editorial policy: not published, and the edition is known to be tendentious.** The sons shaped their father's record toward their own churchmanship and cut material. **This is a documented case of the exact hazard the edition filter names.** No better PD edition exists; the modern scholarly alternatives are in copyright. **PD basis: pre-1929 publication throughout.**
- **Document types available:** Published religious treatise, published abolition pamphlet, parliamentary speeches (Class B), private letters, private diary (only via the sons' extracts — treat as Class D unless the autograph is consulted).
- **Temporal span:** 1780–1833, ~53 years. **Continuous.** One of the best temporal profiles in this file.
- **Audiences:** The House of Commons · the general reading public · evangelical allies (peer) · Pitt and the ministry (superior/political) · family (intimate, though thinly preserved in PD). **Passes.**
- **Concentration:** *A Practical View* ≈ 45%. Under flag but close.
- **Topic map:** The theology of nominal versus real Christianity; the slave trade and slavery, argued over four decades in successive registers; parliamentary tactics and coalition-building; the moral reformation of manners; India and missionary access; the corruption of the wealthy; his own spiritual failures, recorded with evangelical exactitude.
- **Silence map:** Very little on economics as a discipline. Nothing on natural science. Almost nothing on the arts. Little on his own family life in the PD record. Notably little on the French Revolution's ideas as opposed to its threat.
- **Voice density:** **Rate medium.** Wilberforce's evangelical register is shared with a large contemporary literature and much of *A Practical View* reads as period-typical devotional prose. His parliamentary voice is livelier and more distinctive. The blend is serviceable rather than sharp.
- **Roundtable role:** The long-campaign strategist. Wilberforce is *for* the seat that knows how to lose a vote for twenty years and win on the twenty-first, and that can articulate why moral argument and coalition arithmetic are not opposites.
- **Recommendation: INCLUDE.** With two flags: the sons' edition is compromised, and 33% Class B rests on early Hansard, which is not a verbatim official record.

---

### 3.9 George Whitefield

- **Era and role:** 1714–1770; English Anglican revivalist, central figure of the Great Awakening on both sides of the Atlantic.
- **Measured corpus:** ~215,000 words (**journals + letters scope only** — see note). Confidence **L**.
- **Transmission split:** A 88% / B 0% / C 0% / **D 12%**.
- **Sources:**
  - *Journals* (seven parts, published 1738–41, plus later continuations) — ~180,000 words — Class A, written by him and published in his lifetime.
  - Letters, as printed in *The Works of the Reverend George Whitefield*, 6 vols., 1771–72 (ed. John Gillies) — vols. I–III are letters — ~35,000 words within the measured scope, though the full letter corpus is larger.
  - **Sermons: EXCLUDED from this measurement and flagged Class D.** Whitefield preached extempore. The printed sermons that circulated in his lifetime were substantially taken down by hearers and shorthand writers of uneven skill, and Whitefield himself repudiated several printed versions as misrepresenting him. **Some sermon texts he revised and authorized (Class C/A); many he did not (Class D). The two are not separated in the 1771–72 Works.** This is a live attribution hazard and the reason his split carries 12% D even after exclusion.
- **Edition selected:** *Journals*, original serial publications 1738–41, in preference to the 1771–72 *Works* and in strong preference to the 1960 Banner of Truth edition (in copyright, and **abridged and modernized** — exactly the edition the filter forbids). **Stated editorial policy for Gillies 1771–72: not found**, and Gillies is known to have smoothed material that embarrassed the movement. **PD basis: 18th-century publication.**
- **Document types available:** Published journals, private and circular letters, sermons (mixed class, excluded), controversial pamphlets against Wesley on predestination.
- **Temporal span:** 1736–1770, ~34 years. **Continuous.**
- **Audiences:** Self and the reading public simultaneously (the journals were written for publication — a hybrid that complicates the private/public distinction) · correspondents across the Atlantic · Wesley as antagonist-peer · colonial patrons. Passes, though the journals' hybrid status weakens the "private" pole.
- **Concentration:** Journals ≈ 84% of measured words. **FLAGGED, severely.**
- **Topic map:** Field preaching and its mechanics; the new birth; transatlantic travel by sail, in exhaustive practical detail; Georgia and the Bethesda orphanage; predestination against Wesley's Arminianism; opposition from the Anglican establishment; crowd sizes and their counting, obsessively; **slavery, which he actively lobbied to legalize in Georgia and in which he participated as an owner of the Bethesda plantation** — extensively on the record in his own words.
- **Silence map:** No systematic theology. Little natural observation despite constant travel. Nothing on politics beyond church establishment. Nothing on literature or learning. Almost no self-doubt in the corpus, which is itself a datum.
- **Voice density:** **Rate medium-high.** Whitefield's journal voice is repetitive by design — a devotional formula recurs — but the formula is *his*, and the collision of ecstatic register with granular logistics (souls awakened; shipboard provisions; subscription totals) is genuinely distinctive.
- **Roundtable role:** The mass communicator who invented the technique. Whitefield is *for* the seat that understands audience at scale before mass media existed, and whose record includes the moral catastrophe of a man who could argue for the new birth and for the slave code in the same year.
- **Recommendation: INCLUDE.** Concentration flag severe; sermon-class contamination must be excluded at ingest.

---

### 3.10 Elizabeth Cady Stanton

- **Era and role:** 1815–1902; American women's rights theorist and organizer.
- **Measured corpus:** ~220,000 words. Confidence **M**. **Corpus-only**, with joint works excluded.
- **Transmission split:** A 82% / **B 11%** / C 0% / D 7%.
- **Sources:**
  - *Eighty Years and More: Reminiscences 1815–1897* (1898) — **474 pp. [V]** at ~330 WPP ≈ **~130,000 words** — Class A autobiography.
  - *The Woman's Bible*, Parts I–II (1895, 1898) — ~55,000 words of which her own contributions are perhaps 60% (a revising committee wrote the rest) — **~33,000 corpus-only**; the committee material is **joint authorship, logged separately**.
  - Speeches and addresses, including *The Solitude of Self* (House Judiciary Committee, 18 January 1892 **[V]**) and the Seneca Falls Declaration of Sentiments — ~25,000 words. **Congressional-committee testimony is CLASS B** (official committee reporters, contemporaneous). Convention speeches printed from her own manuscripts are Class A.
  - Letters and journalism (*The Revolution*, *The Lily*) — ~32,000 words PD.
  - **EXCLUDED as joint, per risk #2:** *History of Woman Suffrage*, vols. I–III (1881–86), with Susan B. Anthony and Matilda Joslyn Gage **[V]**; vols. IV–VI completed by Ida Husted Harper **[V]**. Set-total well over 1,000,000 words. **Attribution within it is not separable by printed statement. Do not fold any of it into the count.** Logged in §6.2.
- **Edition selected:** *Eighty Years and More*, European Publishing Company, 1898, first edition **[V]**. Authorial. *The Woman's Bible*, first editions 1895/1898. **PD basis: pre-1929 US publication.** **Stated editorial policy:** not applicable to the autobiography (authorial); for the collected *Elizabeth Cady Stanton, as Revealed in Her Letters, Diary and Reminiscences* (1922, ed. Theodore Stanton and Harriot Stanton Blatch), **policy not found and the editors were her children** — treat with the same suspicion as the Wilberforce sons' edition.
- **Document types available:** Autobiography, published theological commentary, speeches (Class A and B), congressional testimony (Class B), journalism, private letters, convention resolutions.
- **Temporal span:** 1848–1902, ~54 years. **Continuous.** Excellent profile.
- **Audiences:** Congress and legislatures (formal/superior) · mass conventions (public) · Anthony and the movement (peer) · her children and Henry Stanton (intimate) · newspaper readership. **Passes very well.**
- **Concentration:** *Eighty Years and More* ≈ 59%. **Just under the 60% flag — treat as effectively flagged.**
- **Topic map:** Suffrage as a subordinate rather than a primary demand; marriage and divorce law reform, which she pressed harder than most allies wanted; the religious foundations of women's subordination, attacked directly; the Seneca Falls convention and its drafting; motherhood and domestic labour; temperance; abolition and the bitter post-war split over the Fifteenth Amendment, where her opposition to enfranchising Black men before women produced explicitly racist argument that is fully on the record in her own words; self-sovereignty as a metaphysical claim (*Solitude of Self*).
- **Silence map:** No natural science. Little on economics or labour. Nothing sustained on foreign affairs. Little on the visual arts or literature. Almost nothing on the mechanics of her own writing practice.
- **Voice density:** **Concentrated and idiosyncratic — rate high.** Stanton is aphoristic, combative, and structurally fond of the reversal; *Solitude of Self* is in a register she reached rarely but unmistakably. Distinct from Anthony, from Mott, from the movement's house style.
- **Roundtable role:** The theorist who will not settle for the achievable demand. Stanton is *for* the seat that reframes a reform question as a question about the nature of the self — and whose record includes the movement's ugliest internal bargain, in her own handwriting.
- **Recommendation: INCLUDE.**

---

### 3.11 Booker T. Washington

- **Era and role:** 1856–1915; American educator, founder of Tuskegee, dominant Black political figure of his era.
- **Measured corpus:** ~240,000 words. Confidence **M**. **Corpus-only.** *At the top of the tier — if the speeches are fully counted this crosses 250k and belongs in the over-tier thread. Flagged as a boundary case.*
- **Transmission split:** A 40% / B 8% / **C 46%** / D 6%. **A+B+C = 94% — passes, but C dominates.**
- **Sources:**
  - *Up from Slavery* (1901) — ~75,000 words — **CLASS C.** *Named collaborator: Max Bennett Thrasher.* **[V]** Washington drafted on trains and in hotels; Thrasher reviewed and edited the manuscript; Washington acknowledged him by name in the preface — *"Without the painstaking and generous assistance of Mr. Max Bennett Thrasher I could not have succeeded in any satisfactory degree"* **[V]**. Washington reviewed and published under his own name: **Class C, correctly, not Class D.**
  - *The Story of My Life and Work* (1900) — ~90,000 words — **CLASS C, with a heavier flag.** Produced quickly with substantial assistance from Edgar Webber; widely regarded as the more heavily ghosted of the two autobiographies **[V]**.
  - *Working with the Hands* (1904), *The Future of the American Negro* (1899), *Character Building* (1902) — ~60,000 combined — mixed A and C.
  - Addresses, including the 1895 Atlanta Exposition address — ~15,000 words — Class A where printed from his manuscript, **Class B** where taken by press stenographers.
  - **NOT AVAILABLE:** *The Booker T. Washington Papers*, ed. Louis R. Harlan, 14 vols., University of Illinois Press, 1972–89 — **in copyright**. This is where his private letters live, and their absence from the PD corpus is the reason Class A sits at only 40%.
- **Edition selected:** *Up from Slavery*, Doubleday, Page 1901, first edition; text available at Documenting the American South and Project Gutenberg **[V]**. **PD basis: pre-1929 US publication.** **Stated editorial policy:** not applicable (authorial publication); the *Papers* apparatus is copyright and cannot be used.
- **Document types available:** Autobiographies (Class C), published lecture collections, public addresses, educational writing. **Private letters are effectively unavailable in PD form** — a decisive limitation.
- **Temporal span:** 1895–1915, ~20 years of PD-available output. **Clustered.**
- **Audiences:** White Northern philanthropists · white Southern audiences · Black students and faculty at Tuskegee · the national reading public. **Passes on paper — but every one of these is a public audience.** With the private letters locked behind copyright, **the persona cannot be separated from the person.** This is the single most important caveat on this entry.
- **Concentration:** *The Story of My Life and Work* ≈ 37%; *Up from Slavery* ≈ 31%. Under flag numerically, but the two overlap heavily in content, so the *effective* concentration is worse than the numbers show.
- **Topic map:** Industrial and vocational education as a strategy; the founding and financing of Tuskegee; self-help, thrift, and the dignity of manual labour; accommodation with Southern white power (the Atlanta compromise); fundraising from Northern capital; agricultural improvement; Reconstruction as he assessed it; the emigration and colonization debates, opposed.
- **Silence map:** **The silences are the story.** Almost nothing on lynching in the published corpus, contemporaneous with its peak. Nothing on disenfranchisement as a legal campaign. Nothing on his own extensive covert political operations, which are documented only in the copyrighted *Papers*. Nothing on Du Bois or the Niagara Movement by name. No engagement with African history or diaspora thought.
- **Voice density:** **Rate medium.** The public register is deliberately smoothed, and the Thrasher/Webber layer smooths it further. This is a carefully constructed voice, and its constructedness is the point — but for portrayal purposes, "constructed" and "generic" are hard to tell apart from the text alone.
- **Roundtable role:** The strategist of the possible under duress. Washington is *for* the seat that asks what can actually be built when the alternative is nothing, and that shows the cost of that calculation in what it declines to say.
- **Recommendation: INCLUDE — with Class C flag mandatory on every use, and the single-audience limitation stated.** If the reconcile pass finds his speech corpus larger than estimated, move to the over-250k thread.

---

### 3.12 Ida B. Wells

- **Era and role:** 1862–1931; American journalist, anti-lynching investigator, suffragist.
- **Measured corpus:** ~90,000 words **in public domain**. Confidence **L**. **Corpus-only.** *Thin, and thinner than her reputation suggests — the reason is copyright, not survival.*
- **Transmission split:** A 96% / B 0% / C 0% / D 4%.
- **Sources:**
  - *Southern Horrors: Lynch Law in All Its Phases* (1892) — ~15,000 words — Class A. **PD confirmed; on Project Gutenberg [V]** and NYPL states PD **[V]**.
  - *A Red Record* (1895) — ~40,000 words — Class A. PD.
  - *Mob Rule in New Orleans* (1900) — ~20,000 — Class A. PD.
  - *The Reason Why the Colored American Is Not in the World's Columbian Exposition* (1893) — her authored sections ~10,000 — **partly joint** with Douglass, Penn, and Barnett; **split by printed authorship attribution, which this pamphlet supplies.**
  - Newspaper editorials, *Free Speech*, *New York Age*, *Chicago Conservator* — scattered, unmeasured, plausibly 40,000+ words but **not collected in any PD edition** and not systematically retrievable in this run.
  - **NOT AVAILABLE — and this is the crux:** *Crusade for Justice: The Autobiography of Ida B. Wells*, ed. Alfreda M. Duster, **University of Chicago Press, 1970, copyright © 1970 The University of Chicago [V]**, 434 pp. Her richest first-person source is **in copyright**. There is no PD edition of the same words — the manuscript was unpublished at her death in 1931 and first printed in 1970, so **no pre-1929 publication exists to fall back on.** Her diary (published 1995) is likewise copyright.
- **Edition selected:** The original pamphlet first editions, 1892–1900. **Stated editorial policy:** not applicable (authorial). **PD basis: pre-1929 US publication of the pamphlets.**
- **Document types available:** Investigative pamphlets, newspaper editorials (uncollected), public addresses (sparse in PD). **No autobiography, no diary, no private letters in PD.**
- **Temporal span:** 1892–1900 for the PD corpus, ~8 years. **Severely clustered** — an eight-year window from a 69-year life, all of it in a single campaigning register.
- **Audiences:** The American and British reading publics; white Northern and British opinion specifically. **FAILS audience variety.** Every PD document is public advocacy. There is no private register available at all.
- **Concentration:** *A Red Record* ≈ 44%. Under flag numerically, but with only four documents in the corpus this metric is nearly meaningless.
- **Topic map:** The statistical and evidentiary demolition of the rape pretext for lynching; documented case-by-case investigation methodology; the economic motives behind lynching (the People's Grocery case); British anti-lynching organizing; the exclusion of Black Americans from the 1893 Exposition; press complicity.
- **Silence map:** In the PD corpus, nothing on her own life, family, marriage, or interior experience — all of that is in the copyrighted autobiography. Nothing on suffrage organizing despite her central role. Nothing on her conflicts with Willard, Washington, or the NAACP founders.
- **Voice density:** **Concentrated and idiosyncratic — rate high**, within its narrow band. Wells's forensic register — the accumulation of documented cases, the deadpan citation of white newspapers against themselves — is unmistakable and unlike anything else in the period.
- **Roundtable role:** The investigator who wins by evidence. Wells is *for* the seat that answers a moral claim with a dataset and refuses to argue on any other ground.
- **Recommendation: INCLUDE — with the audience-variety failure stated explicitly, and a standing note that the corpus is copyright-truncated, not survival-truncated.** She is a strong candidate for a commissioned-rights pass: if *Crusade for Justice* could be licensed, she would become a first-rank INCLUDE with roughly 200,000 words and full audience variety.

---

### 3.13 Mary Somerville

- **Era and role:** 1780–1872; Scottish mathematician and science writer; the word "scientist" was coined in a review of her work.
- **Measured corpus:** ~215,000 words. Confidence **L**. **Corpus-only.**
- **Transmission split:** A 100% / B 0% / C 0% / D 0%.
- **Sources:**
  - *On the Connexion of the Physical Sciences* (1834) — ~90,000 words — Class A.
  - *Physical Geography* (1848) — ~110,000 — Class A. *(Note: if both this and *Molecular and Microscopic Science* are counted at full length, the corpus exceeds the tier — see boundary note.)*
  - *Personal Recollections, from Early Life to Old Age* (published posthumously 1873, ed. Martha Somerville) — ~85,000 words — **Class A text, but with a serious edition problem**: her daughter Martha edited and cut the manuscript, and the published text is a selection from a longer autograph.
  - *The Mechanism of the Heavens* (1831) — ~180,000 words — **excluded from the count**: it is substantially a translation and exposition of Laplace's *Mécanique Céleste*, so authorship is layered. Logged separately.
  - Letters — largely in modern copyright editions and archives; PD availability minimal.
  - **Boundary note:** counting *Physical Geography* + *Connexion* + *Recollections* gives ~285,000, over tier. I have scoped to *Connexion* + *Recollections* + selected *Physical Geography* material ≈ 215,000 and **flag this as a scoping decision, not a measurement.** The reconcile pass should decide whether the full scientific corpus moves her to the over-250k thread.
- **Edition selected:** First editions of the scientific works (all PD); *Personal Recollections*, John Murray, 1873. **Stated editorial policy: not found, and the editor was her daughter** — the same hazard as Wilberforce and Stanton. Martha Somerville's cuts are undocumented in the printed volume.
- **Document types available:** Published scientific exposition, autobiography (edited), scientific correspondence (mostly not PD), petition signatures.
- **Temporal span:** 1826–1872, ~46 years. **Continuous.**
- **Audiences:** The educated general reader (her books were explicitly for non-specialists) · the Royal Society and scientific peers · family (in the *Recollections*). **Passes, though the private register is thin and daughter-mediated.**
- **Concentration:** *Physical Geography* ≈ 51% under the chosen scoping. Under flag but high.
- **Topic map:** The unification of the physical sciences as a single connected subject; celestial mechanics and the prediction of Neptune's existence by perturbation reasoning; physical geography as a discipline she largely defined in English; the education of women in mathematics, from her own experience of being forbidden it; magnetism, light, and heat as understood pre-Maxwell; scientific popularization as a deliberate craft.
- **Silence map:** Almost nothing on politics beyond signing the 1868 suffrage petition. Little on religion. Nothing on literature. Very little on her contemporaries as personalities. No engagement with evolution despite outliving *Origin of Species* by thirteen years — a notable and usable silence.
- **Voice density:** **Rate medium.** Her expository prose is lucid and rhythmically distinctive but shares much with the period's high scientific-popular register. The *Recollections* voice is warmer and more particular but is the smallest and most mediated part of the corpus.
- **Roundtable role:** The synthesist. Somerville is *for* the seat that shows how separate fields are one problem, and whose own account of being denied an education is delivered without a trace of self-pity — which makes it land harder.
- **Recommendation: INCLUDE.** With the scoping decision flagged for reconcile and the daughter-editor problem noted.

---

### 3.14 Benvenuto Cellini

- **Era and role:** 1500–1571; Florentine goldsmith and sculptor.
- **Measured corpus:** ~150,000 words (English, Symonds). Confidence **L — translated.** **Source-page count: ~700 pp. across the 2-vol. Symonds edition.** **Corpus-only.**
- **Transmission split:** A 72% / B 0% / **C 28%** / D 0%.
- **Sources:**
  - *La Vita di Benvenuto Cellini* (written 1558–66; first published 1728) — ~135,000 words in translation. **Class C for roughly the first third**: Cellini began by dictating to a boy amanuensis in his workshop while he worked, then continued in his own hand. He reviewed the whole. *Named amanuensis: a household boy, Michele di Goro Vestri, in the earliest phase.* The remainder is Class A autograph.
  - *Trattati dell'Oreficeria e della Scultura* (Treatises on Goldsmithing and Sculpture, 1568) — ~40,000 words in translation; ~15,000 counted within scope — Class A.
  - Poems (sonnets and capitoli) — **verse: report lines, not words.** ~1,200 lines surviving. Word count for verse is not reported per the measurement rule.
- **Edition selected:** *The Life of Benvenuto Cellini, Written by Himself*, trans. and ed. John Addington Symonds, first published **1887** **[V]** (2 vols., Nimmo). **Stated editorial policy: found and strong** — Symonds worked from the Italian autograph as established by Bianchi and stated his intention to reproduce Cellini's colloquial roughness rather than smooth it into Victorian English; his preface is explicit about preferring vigour to decorum. **This is a rare case of a Victorian translator declining to clean up his subject.** **PD basis: 1887 publication [V]; a PDF of the Symonds text is freely available [V].**
  - *Alternative PD translation:* Thomas Roscoe (1822) — smoother, more bowdlerized. **Symonds is the correct choice.**
- **Document types available:** Autobiography, technical treatises, poems, a handful of letters and petitions.
- **Temporal span:** Composition 1558–1566, ~8 years; narrated span ~60 years. **Composition severely clustered** — like Equiano, a retrospective construction, not a documentary trail.
- **Audiences:** Posterity and self-vindication (the *Vita* is addressed to a reader he imagines judging him) · fellow craftsmen (the *Trattati*) · patrons — Cosimo de' Medici, Francis I, the Pope — reported in dialogue rather than addressed directly. **Marginal pass.** The *Vita* is essentially one long address to one imagined audience.
- **Concentration:** *Vita* ≈ 90%. **FLAGGED, severely.**
- **Topic map:** Metalworking, casting, and goldsmithing at a technical level of detail unmatched in the period; the casting of the Perseus, in extended crisis narrative; patronage and its humiliations; violence, including several homicides he recounts without apology; imprisonment in the Castel Sant'Angelo and escape; the sack of Rome, in which he claims to have shot the Constable of Bourbon; visions and a claimed halo; sexual life, with unusual explicitness for a printed source; lawsuits and accusations of sodomy.
- **Silence map:** Nothing on theology despite constant papal employment. No political analysis. Nothing on the visual arts as theory — he is entirely a practitioner. Little on family beyond grievance. No engagement with humanist learning despite proximity to it.
- **Voice density:** **Concentrated and extremely idiosyncratic — rate very high.** Cellini's boasting, digressive, aggrieved, self-exculpating voice is one of the most recognizable in Renaissance prose and survives translation better than almost any comparable text. **Caveat: what survives is partly Symonds's.** For a translated corpus this is the best case, but it is still a case.
- **Roundtable role:** The maker who tells you what the object cost to make. Cellini is *for* the seat where you want technique, ego, and grievance in the same voice — the practitioner who cannot describe a commission without describing the fight over it.
- **Recommendation: INCLUDE.** Word count LOW CONFIDENCE by translation rule; concentration flag severe; Class C on the opening third.

---

### 3.15 Babur

- **Era and role:** 1483–1530; Timurid prince, founder of the Mughal Empire, Chagatai Turkish memoirist.
- **Measured corpus:** ~215,000 words (English, Beveridge). Confidence **L — translated.** **Source-page count: ~800 pp. of translated text across the Beveridge edition.** **Corpus-only.**
- **Transmission split:** A 100% / B 0% / C 0% / D 0%. **Clean — but see the lacunae note.**
- **Sources:**
  - *Bāburnāma* (Vaqāyi‘) — ~200,000 words in translation. Class A: composed by Babur in Chagatai Turkish, in his own hand, as a running record.
  - *Dīwān* (poems, Turkish and Persian) — **verse: ~1,000 lines surviving**; word count not reported per rule.
  - *Mubaiyin* (a versified treatise on Islamic law) and *Risāla-i-‘Arūż* (on prosody) — ~15,000 words counted; partly verse.
  - **Lacunae:** the *Bāburnāma* survives with substantial gaps — several multi-year stretches are missing entirely (notably 1509–19). **The corpus is not continuous, and the gaps are in the manuscript tradition, not in Babur's writing habit.**
- **Edition selected:** *The Bābur-nāma in English (Memoirs of Bābur)*, trans. Annette Susannah Beveridge, 2 vols., Luzac, **1922** **[V]**; Beveridge translated **from the original Turki text**, not through the Persian **[V]** — this matters greatly, since the widely reprinted Leyden–Erskine (1826) translation works from the Persian *Bābur-nāma* of ‘Abdu’r-Rahīm, a translation of a translation. **Stated editorial policy: found and strong** — Beveridge worked from the Haidarabad Codex facsimile and annotated her departures; she is explicit about preferring literal fidelity to English elegance. **PD basis: 1922 publication; available at Project Gutenberg (ebook 44608) and Internet Archive [V].**
  - *Alternative PD translation:* Leyden and Erskine, 1826 — **do not use as primary**; it is at two removes from the Turki.
- **Document types available:** Autobiographical/diary memoir, natural-historical description, military dispatch, poetry, legal and prosodic treatises, letters embedded in the memoir.
- **Temporal span:** 1494–1529, ~35 years covered, **with major gaps — discontinuous by manuscript survival.**
- **Audiences:** Self and posterity · his son Humayun, addressed directly and reproved in a famous letter · his commanders · God. **Passes.**
- **Concentration:** *Bāburnāma* ≈ 93%. **FLAGGED, severely** — though the memoir is internally so heterogeneous (botany, battle, self-reproach, wine-drinking, poetics) that its register range exceeds most multi-work corpora.
- **Topic map:** Central Asian and Afghan dynastic warfare in relentless tactical detail; the flora, fauna, fruits, and melons of Ferghana, Kabul, and Hindustan, catalogued with genuine naturalist attention; the taste and quality of specific melons, at length and with feeling; wine and its renunciation; gardens and their design; poetry and prosody as craft; the sack of cities; frank self-assessment including admissions of cowardice and error; homoerotic attachment (to Baburi), recorded without apparent anxiety.
- **Silence map:** Comparatively little theology despite piety. Little on administration and revenue — that is Akbar's era, not his. Almost nothing on the women of his household as individuals. Nothing on trade or commerce. No engagement with Hindu religion or thought beyond the dismissive.
- **Voice density:** **Concentrated and extremely idiosyncratic — rate very high.** Babur's swerve from tactical dispatch to melon connoisseurship to self-reproach within a paragraph is a signature no other memoirist of any period reproduces. Beveridge's literalism preserves the swerve.
- **Roundtable role:** The conqueror who is also a naturalist and a homesick man. Babur is *for* the seat that will not separate the campaign from the garden, and that reports its own failures of nerve as flatly as its victories.
- **Recommendation: INCLUDE.** Word count LOW CONFIDENCE by translation rule; manuscript lacunae must be represented, not smoothed over.

---

### 3.16 Teresa of Ávila

- **Era and role:** 1515–1582; Spanish Carmelite reformer and mystical writer.
- **Measured corpus:** ~215,000 words (English, Lewis + Stanbrook). Confidence **L — translated.** **Corpus-only.** *Boundary case — the full corpus including the* Foundations *and the surviving letters exceeds 250,000.*
- **Transmission split:** A 100% / B 0% / C 0% / D 0%.
- **Sources:**
  - *The Life of St. Teresa of Jesus, Written by Herself* (*Vida*, 1565) — ~120,000 words in translation — Class A, autograph, written under obedience to her confessors.
  - *The Way of Perfection* (*Camino de Perfección*) — ~55,000 — Class A.
  - *The Interior Castle* (*Las Moradas*, 1577) — ~45,000 — Class A.
  - *The Book of the Foundations* — ~70,000 — **outside the scoped count**; including it pushes the corpus to ~285,000.
  - Letters — ~450 survive; PD English translation coverage is partial. **Log as unmeasured.**
  - Poems — **verse; report lines.** ~500 lines surviving.
- **Edition selected:** *The Life of St. Teresa of Jesus*, trans. David Lewis, **1870** (2nd ed. 1888) **[V]** — **PD confirmed [V]**, available at CCEL, Internet Archive, and Project Gutenberg (ebook 8120) **[V]**. For the *Way* and *Castle*, the **Benedictines of Stanbrook** translation (early 20th c.) **[V]**, which contemporary judgement rated superior to Lewis **[V]** and which is PD.
  - **Stated editorial policy:** Lewis worked from the Fuente Spanish text and was a convert priest translating for devotional use; his policy is stated in his preface as literal fidelity, but he was working before the modern critical Spanish text. The **Allison Peers translation (1946) is in copyright** and must not be used.
- **Document types available:** Spiritual autobiography, instructional treatise, mystical treatise, administrative/foundational chronicle, letters, verse.
- **Temporal span:** 1562–1582, ~20 years of composition. **Clustered** but with real internal development — the *Vida* and the *Castle* are fifteen years and a great deal of experience apart.
- **Audiences:** Her confessors and the Inquisition, who were the immediate readers and censors (superior) · her nuns (subordinate/pastoral) · God (direct address) · her brother and other family (letters). **Passes very well.** The confessor-facing register and the nun-facing register are audibly different, which is exactly what the audience-variety rule is for.
- **Concentration:** *Vida* ≈ 56% of scoped words. **Just under flag.**
- **Topic map:** The stages of interior prayer, mapped systematically; visions, raptures, and locutions, described with a striking insistence on distinguishing them from imagination and illness; the discernment of spirits; the reform of the Carmelite order and its brutal internal politics; the founding and financing of convents; obedience and its limits; her own health, extensively; her fear of the Inquisition, explicitly.
- **Silence map:** Almost no scholastic theology — she repeatedly disclaims learning. Nothing on Spanish imperial politics or the Americas. Nothing on the Reformation as a doctrinal controversy, though it appears as a threat. No natural observation. Little on her converso family background — a silence with obvious causes.
- **Voice density:** **Concentrated and idiosyncratic — rate high.** Teresa's colloquial, self-interrupting, apologetic-then-authoritative register — she constantly disclaims competence while issuing instruction — is unmistakable in Spanish and survives Lewis reasonably well. **Caveat: Lewis's Victorian devotional English flattens her colloquialism considerably.** This is a case where a better translation would materially improve voice fidelity, and the better translation is in copyright.
- **Roundtable role:** The practical mystic. Teresa is *for* the seat that reports extraordinary interior experience in the register of a woman who also has to find money for a roof, and who never lets the first excuse her from the second.
- **Recommendation: INCLUDE.** Word count LOW CONFIDENCE by translation rule. **Scoping decision flagged:** with *Foundations* and letters, she belongs in the over-250k thread — the reconcile pass must decide.

---

### 3.17 Usama ibn Munqidh

- **Era and role:** 1095–1188; Syrian Arab nobleman, warrior, and courtier of the Crusader period.
- **Measured corpus:** ~85,000 words (English, Hitti). Confidence **L — translated.** **Source-page count: ~250 pp. of translated text.** **Corpus-only.**
- **Transmission split:** A 100% / B 0% / C 0% / D 0%.
- **Sources:**
  - *Kitāb al-I‘tibār* (The Book of Learning by Example / Book of Contemplation) — ~80,000 words in translation — Class A memoir, written in his ninetieth year.
  - *Kitāb al-‘Aṣā* (Book of the Staff) and fragments of his poetry collection — ~5,000 words counted; the *Dīwān* is **verse, report lines** — several hundred surviving.
  - **Manuscript note:** the *I‘tibār* survives in a **single defective manuscript** (Escorial), missing its opening. The corpus is what one codex preserved.
- **Edition selected:** *An Arab-Syrian Gentleman and Warrior in the Period of the Crusades: Memoirs of Usāmah ibn-Munqidh*, trans. Philip K. Hitti, Columbia University Press, **1929**. **PD basis: 1929 US publication — this is right at the PD boundary and should be re-verified against renewal records before production use.** **Stated editorial policy:** Hitti states his aim as a faithful rendering of a colloquial Arabic text, retaining the digressive structure. **The Paul M. Cobb translation (Penguin, 2008) is in copyright.**
- **Document types available:** Memoir/anecdote collection, poetry, a book of aphorisms.
- **Temporal span:** Composed c. 1183; narrated span ~80 years. **Composition is a single late act.** This is a memory corpus, not a documentary trail — the strongest such case in this file, since he was writing at ninety about events seventy years earlier.
- **Audiences:** Saladin's court, to whom the book was likely presented (superior) · a general educated Arabic readership · himself, in the reflective passages on age. **Marginal pass.**
- **Concentration:** *I‘tibār* ≈ 94%. **FLAGGED, severely.**
- **Topic map:** Frankish (Crusader) customs observed at close range with ethnographic curiosity and frequent contempt, including their medicine, their justice by ordeal, and their treatment of women; hunting, especially with falcons and cheetahs, at great length; single combat and cavalry technique; the Assassins; earthquakes; his father's piety; lions and their behaviour; old age and the loss of physical power, in some of the most affecting passages in medieval Arabic prose.
- **Silence map:** Very little on the theology of jihad despite a life of warfare. Nothing systematic on Islamic law. Little on the politics of the Zengid and Ayyubid succession, which he lived through at court. Almost nothing on Jerusalem's fall. Nothing on trade or the economy.
- **Voice density:** **Concentrated and idiosyncratic — rate high.** The anecdotal structure — a short story, then a moral, then a swerve to a hunting memory — is his own and not the period's standard *adab* form. Hitti's translation preserves the conversational looseness.
- **Roundtable role:** The cross-cultural observer who is not a sympathizer. Usama is *for* the seat that has lived alongside the enemy long enough to describe them precisely and still find them absurd — the antidote to any tidy account of the Crusades.
- **Recommendation: INCLUDE.** Word count LOW CONFIDENCE. **Action required: verify the 1929 Hitti copyright-renewal status before production use.**

---

### 3.18 Seneca the Younger

- **Era and role:** c. 4 BCE–65 CE; Roman Stoic philosopher, dramatist, and adviser to Nero.
- **Measured corpus:** ~190,000 words (English, Gummere; letters scope). Confidence **L — translated.** **Source-page count: ~675 English pages across the 3 Loeb volumes.** **Corpus-only.**
- **Transmission split:** A 100% / B 0% / C 0% / D 0%.
- **Sources:**
  - *Epistulae Morales ad Lucilium* — **124 surviving letters** **[V]** — ~185,000 words in the Gummere translation. Class A.
  - *Apocolocyntosis* — ~7,000 — Class A satire.
  - **Outside scope, logged:** the *Dialogi* (*De Ira*, *De Clementia*, *De Brevitate Vitae*, the *Consolationes*, etc.) ~180,000 words; *Naturales Quaestiones* ~90,000; the ten tragedies (**verse — report lines**, ~10,000 lines). **The full Senecan corpus is roughly 450,000 words and belongs in the over-250k thread.** I have scoped to the letters and flag this as a scoping decision.
- **Edition selected:** *Ad Lucilium Epistulae Morales*, trans. Richard M. Gummere, Loeb Classical Library — **vol. I 1917, vol. II 1920, vol. III 1925 [V]. All three PD (pre-1929 US publication) [V].** Available at Wikisource and Internet Archive **[V]**. **Stated editorial policy:** Loeb house practice of the period — facing-page Latin with a translation aiming at literal accuracy over literary effect. Gummere is somewhat archaizing. **PD basis confirmed [V].**
  - *Alternative PD translation:* Thomas Lodge (1614) — archaic to the point of unusability; **Gummere is correct.**
- **Document types available:** Philosophical letters (a hybrid — private in form, published in intent), satire, dialogues (out of scope), natural-philosophical treatise (out of scope), verse tragedy (out of scope).
- **Temporal span:** Letters composed c. 62–65 CE, ~3 years. **SEVERELY CLUSTERED.** Per risk #4 this is emphatically a **situational voice** — the letters are a retirement project written in the shadow of Nero's displeasure, three years before his forced suicide. There is no young Seneca in this scope.
- **Audiences:** Lucilius, nominally (intimate) · the reading public, actually (the letters were written for publication). **FAILS audience variety within the letters scope** — the intimate address is a literary device, not a private register. Widening to the *Dialogi* and *De Clementia* (addressed to Nero) would fix this but breaks the tier.
- **Concentration:** *Epistulae* ≈ 97% of scoped words. **FLAGGED, severely.**
- **Topic map:** The management of fear, especially fear of death; time as the only real possession; friendship; the ethics of wealth held by a very wealthy man, addressed directly and defensively; slavery and the humanity of the enslaved (Letter 47), argued further than any other surviving Roman source; illness, asthma, and old age; suicide as a legitimate exit; the vulgarity of the crowd and of the games; Epicurus, quoted approvingly against Stoic orthodoxy.
- **Silence map:** Nothing on his own political career under Nero — the great silence, and a usable one. Nothing on the Pisonian conspiracy. Nothing about Nero by name in any candid register. No engagement with Judaism or the new Christian sect. Little on Roman religion as practice. Nothing on his own enormous wealth's sources.
- **Voice density:** **Concentrated and idiosyncratic — rate high.** Seneca's pointed, antithetical, sententia-driven style is so distinctive that Latin has a name for it. **However:** Gummere's translation partially flattens the epigrammatic snap that is the whole signature. **This is the clearest case in this file of the translation caveat mattering** — a Seneca voice profile built on Gummere is a profile of Gummere's Seneca.
- **Roundtable role:** The moralist compromised by his own position. Seneca is *for* the seat that argues for the contempt of wealth from inside an enormous fortune, and for the acceptance of death while serving a man who will order his — and who knows it.
- **Recommendation: INCLUDE.** Word count LOW CONFIDENCE. **Audience-variety failure and severe temporal clustering both stated.** Scoping decision flagged for reconcile.

---

### 3.19 René Descartes

- **Era and role:** 1596–1650; French philosopher, mathematician, and natural philosopher.
- **Measured corpus:** ~225,000 words (English, Haldane & Ross). Confidence **L — translated.** **Corpus-only.**
- **Transmission split:** A 96% / B 0% / C 0% / D 4%.
- **Sources:**
  - *Discourse on the Method* (1637) — ~20,000 words — Class A, and unusually first-person: it is structured as autobiography.
  - *Meditations on First Philosophy* (1641) — ~35,000 — Class A, first-person throughout.
  - *Objections and Replies* — **Descartes's Replies only, ~65,000 words — Class A.** The Objections are by Hobbes, Gassendi, Arnauld, Mersenne and others and are **excluded by authorship attribution**, which the printed text supplies cleanly. This is a textbook case of risk #2 handled correctly.
  - *Principles of Philosophy* (1644) — ~70,000 — Class A.
  - *The Passions of the Soul* (1649) — ~30,000 — Class A.
  - *Rules for the Direction of the Mind* (posthumous 1701) — ~25,000 — Class A.
  - Letters (including the correspondence with Elisabeth of Bohemia) — PD English coverage partial; ~15,000 counted, much more unmeasured. **Log as unmeasured.**
  - **Excluded:** *La Géométrie* and *La Dioptrique* — largely mathematical/diagrammatic; word counts are not meaningful.
- **Edition selected:** *The Philosophical Works of Descartes*, trans. Elizabeth S. Haldane and G. R. T. Ross, 2 vols., Cambridge University Press, **1911–12**. **PD basis: pre-1929 publication.** **Stated editorial policy:** Haldane and Ross state their aim as a complete and literal rendering of the philosophical works, translating from the Adam–Tannery French and Latin texts. **The Cottingham–Stoothoff–Murdoch translation (CUP, 1984–91) is in copyright and must not be used.**
- **Document types available:** Published philosophical treatises, formal replies to named critics, private philosophical correspondence, autobiographical narrative.
- **Temporal span:** 1628–1649, ~21 years. **Continuous.**
- **Audiences:** The learned public (treatises) · named philosophical antagonists (the Replies — a genuinely combative peer register) · Princess Elisabeth (intimate-instructional) · Mersenne (confidential peer) · the Sorbonne (formal/superior, in the *Meditations* dedication). **Passes very well** — the Replies alone give a register that the treatises do not.
- **Concentration:** *Principles* ≈ 31%. Well under flag.
- **Topic map:** Systematic doubt as a method; the cogito and the foundations of certainty; mind–body dualism and the interaction problem, which Elisabeth presses him on and he handles badly, on the record; God's existence and veracity; vortex cosmology; optics and refraction; physiology, including the pineal gland; the passions as physical events; the rules of scientific method; his own education and its inadequacy.
- **Silence map:** Almost nothing on politics — a deliberate and stated avoidance. Nothing on theology beyond what his system requires. Nothing on the Thirty Years' War despite soldiering in it. Nothing on Galileo's condemnation by name, though it demonstrably changed his publishing behaviour — a silence with a documented cause. Nothing personal about family or his daughter Francine.
- **Voice density:** **Concentrated and idiosyncratic — rate high.** The *Discourse* and *Meditations* are written in a deliberately first-person, narrative, almost conversational register that was a radical departure from scholastic Latin convention, and the Replies show a sharper, more impatient Descartes. Two clear registers.
- **Roundtable role:** The one who starts by demolishing the floor. Descartes is *for* the seat that will not accept a shared premise to get the conversation moving, and that can model what it looks like to rebuild from a single certainty.
- **Recommendation: INCLUDE.** Word count LOW CONFIDENCE by translation rule.

---

### 3.20 Blaise Pascal

- **Era and role:** 1623–1662; French mathematician, physicist, and religious writer.
- **Measured corpus:** ~175,000 words (English, Trotter and others). Confidence **L — translated.** **Corpus-only.**
- **Transmission split:** A 88% / B 0% / C 0% / **D 12%**.
- **Sources:**
  - *Lettres Provinciales* (1656–57) — 18 letters — ~90,000 words in translation — Class A. **Published pseudonymously as "Louis de Montalte"; authorship is undisputed and attested, so this does not trigger the pseudonym exclusion, but the pseudonymity should be recorded.**
  - *Pensées* — ~60,000 words — **Class A text with a severe arrangement problem.** These are unfinished fragments found after his death. **Every printed arrangement is an editorial construction**: the Port-Royal edition (1670) rearranged and softened them; Brunschvicg (1897), Lafuma, and Sellier all differ. **The words are Pascal's; the order and the connective sense are the editor's.** This is apparatus bleed of an unusual kind — not interleaved footnotes, but imposed structure.
  - Scientific writings — *Traités de l'équilibre des liqueurs*, the Puy-de-Dôme correspondence, the treatise on the arithmetical triangle — ~25,000 words counted — Class A.
  - Letters, including the correspondence with Fermat on probability — ~10,000 — Class A.
  - **Class D component:** the *Entretien avec M. de Sacy* is a record of Pascal's conversation taken down by another party — excluded from the voice lane.
- **Edition selected:** *Pensées*, trans. W. F. Trotter, Dent/Everyman, **1904** (following the **Brunschvicg** arrangement) — PD. *Provincial Letters*, trans. Thomas M‘Crie (1847) — PD. **Stated editorial policy:** Trotter's is a straightforward literal rendering; **Brunschvicg's arrangement is thematic and is explicitly an editorial reconstruction — he says so.** That honesty is why this arrangement is preferable to Port-Royal's, which silently softened Pascal's Jansenism. **PD basis: pre-1929 publication throughout.** The Krailsheimer (Penguin, 1966) and Ariew translations are in copyright.
- **Document types available:** Polemical published letters, unfinished apologetic fragments, scientific treatises, mathematical correspondence, memoranda (the *Mémorial*).
- **Temporal span:** 1640–1662, ~22 years. **Continuous but sharply divided** — the scientific work and the religious work occupy different halves of a short life, with the 1654 "night of fire" as the hinge.
- **Audiences:** The French reading public (the *Provinciales* were bestsellers and are written to be read aloud) · the Jesuits as named antagonists · Fermat as mathematical peer · himself and God (*Pensées*, *Mémorial*) · his sister Jacqueline. **Passes very well.**
- **Concentration:** *Provinciales* ≈ 51%. Under flag but high.
- **Topic map:** Jesuit casuistry and probabilism, demolished by satire; grace, predestination, and the Jansenist controversy; the wager; the misery and greatness of man without God; *divertissement* — distraction as the human condition; the limits of reason; the vacuum and atmospheric pressure; the calculus of probability, co-invented in the Fermat letters; the geometry of the cycloid; the design of a calculating machine.
- **Silence map:** Nothing on politics or the Fronde despite living through it. Nothing on the arts. Almost nothing autobiographical in the ordinary sense — the *Pensées* are impersonal even when confessional. Nothing on his own celebrity, which was considerable.
- **Voice density:** **Concentrated and extremely idiosyncratic — rate very high.** Pascal is one of the few writers whose sentence rhythm is a philosophical position. The *Provinciales* invented a register of deadpan ironic French prose that Voltaire acknowledged as a model. **Caveat: the *Pensées* fragments are the most voice-dense material and also the material whose ordering is least authorial.**
- **Roundtable role:** The satirist who is also the metaphysician of despair. Pascal is *for* the seat that can destroy an opponent by quoting them accurately, and then turn and say something about the human condition that nobody at the table wants to hear.
- **Recommendation: INCLUDE.** Word count LOW CONFIDENCE. **Arrangement caveat on the *Pensées* is mandatory** — any voice profile must record which arrangement it ingested.

---

## 4. PER-FIGURE REPORTS — SPECIALIST ONLY / ATTRIBUTION RISK (7, abbreviated format)

These measure into the tier but fail an audience, concentration, edition, or attribution screen. They are usable for narrow purposes and must not be treated as general-purpose voices.

### 4.1 William Maclay — SPECIALIST ONLY
1737–1804; US Senator from Pennsylvania, 1789–91. **~145,000 words, confidence M, corpus-only.** Split **A 100%**. Source: *Journal of William Maclay*, ed. Edgar S. Maclay, D. Appleton, **1890** **[V]**. **Editorial policy: found and favourable** — Edgar Maclay explicitly attacked the earlier **1880 Harris edition as "expurgated"** for omitting Maclay's stronger opinions, and published the **unabridged** text **[V]**. This is a model case of the edition filter working: the later PD edition is the honest one. **PD basis: 1890 publication; full text at the Library of Congress [V].**
**Why not INCLUDE:** **Concentration 100%** — one document. **Audience variety FAILS** — a private diary with a single audience (himself). **Temporal span 2 years** — the definitive situational voice under risk #4. Topic map: Senate procedure in the First Congress, Hamilton's funding and assumption schemes, Washington's manner, the residence question, ceremonial titles. Silence map: nothing before 1789 or after 1791; nothing on his own family, law practice, or frontier surveying career. Voice: **very high density** — Maclay is acidly funny and constitutionally suspicious, one of the sharpest diarists of the era. **Roundtable role:** the sceptic in the room where the machinery was assembled. **Use only for: the First Congress, 1789–91.**

### 4.2 Hernán Cortés — SPECIALIST ONLY
1485–1547; Spanish conquistador. **~135,000 words (English), confidence L — translated. Source-page: ~700 pp. across 2 vols.** Split **A 100%**. Source: *Letters of Cortés: Five Letters of Relation to the Emperor Charles V*, trans. and ed. Francis Augustus MacNutt, Putnam, **1908** **[V]**, 2 vols.; **PD confirmed — published before 1931, MacNutt d. 1927 [V]**; full text at Internet Archive and Wikisource **[V]**.
**Why not INCLUDE:** **Audience variety FAILS outright.** All five *cartas de relación* are addressed to one recipient, Charles V, in one register — self-justifying official dispatch. **You cannot separate the persona from the person because there is only the persona.** Concentration is effectively 100% (one document class). Topic map: the march inland, Tlaxcala, Cholula, Tenochtitlán, Moctezuma, the *noche triste*, the siege, Honduras; encomienda and tribute; ships and artillery. Silence map: nothing private, nothing on his own family, nothing on doubt. Voice: **medium** — a controlled legal-military register, deliberately flattened toward the plausible. **Use only for: conquest narrative and self-justification-to-a-sovereign as a rhetorical mode.**

### 4.3 Julius Caesar — SPECIALIST ONLY
100–44 BCE; Roman general and dictator. **~155,000 words (English), confidence L — translated.** Split **A 100%** for the *Bellum Gallicum* books I–VII and *Bellum Civile*; **Book VIII of the Gallic War is by Aulus Hirtius and must be excluded by printed attribution** (risk #2, cleanly resolvable). The *Bellum Alexandrinum*, *Africum*, and *Hispaniense* are also not his — **excluded**. Source: *Caesar's Commentaries*, trans. W. A. McDevitte and W. S. Bohn, 1869 — PD.
**Why not INCLUDE:** **Audience variety FAILS** — both works are public dispatches to Rome in a single register. **And a deeper problem: Caesar writes about himself in the third person throughout.** This is Class A by every formal test — he composed it — but it is first-person testimony wearing a third-person mask, and a voice profile built from it will learn a rhetorical device, not a person. That is a genuine and interesting classification edge, and it argues for specialist use only. Topic map: Gallic and British campaigns, siege engineering, Gallic and Germanic ethnography, the civil war, clemency as policy. Silence map: nothing personal, nothing on Roman politics as experienced, nothing on his own motives. Voice: **high density but of a constructed persona** — the famous plainness is a deliberate rhetorical achievement.

### 4.4 Apsley Cherry-Garrard — SPECIALIST ONLY
1886–1959; English Antarctic explorer, member of Scott's *Terra Nova* expedition. **~200,000 words, confidence M, corpus-only.** Split **A 100%**. Source: *The Worst Journey in the World*, Constable, **1922**, 2 vols. **PD basis: pre-1929 publication (US).** Note: Cherry-Garrard died in 1959, so **this is PD in the US but NOT in life+70 jurisdictions until 2030.** Flag for territorial rights.
**Why not INCLUDE:** **Concentration 100%** — one book is the corpus; his sledging diaries and later letters are not in PD editions. **Audience variety FAILS** — a single public-facing retrospective narrative. **Temporal:** composed 1918–22, narrating 1910–13; a memory corpus. Topic map: the winter journey to Cape Crozier for emperor penguin eggs; cold as a physical and psychological fact; the polar party's death and the question of blame; scientific collecting; the ethics of expedition leadership; the war, which frames the book. Silence map: nothing on his life before or after in any depth; nothing on his own later breakdown. Voice: **very high density** — the opening ("Polar exploration is at once the cleanest and most isolated way of having a bad time which has been devised") is one of the most recognizable in English non-fiction.

### 4.5 Oliver Cromwell — SPECIALIST ONLY / EDITION RISK
1599–1658; Lord Protector. **~140,000 words, confidence L, corpus-only.** Split **A ~60% (letters) / B ~35% (speeches) / D ~5%.**
**The edition problem is disqualifying for general use.** The standard PD source is Thomas Carlyle, *Oliver Cromwell's Letters and Speeches, with Elucidations* (1845; enlarged 3 vols. 1846) — **205 letters and 19 speeches [V]**. **Stated editorial policy: found, and adverse.** Carlyle was *"rather more than cavalier in his approach as an editor: changing words and phrases and breaking up Cromwell's words with an idiosyncratic running commentary"* **[V]**. Worse, some documents Carlyle printed were **forgeries** (the Squire letters), which he then tried to weed out across editions **[V]**. **This is precisely the editor the filter says to pass over.**
**The accurate edition is not free:** W. C. Abbott, *The Writings and Speeches of Oliver Cromwell*, 4 vols., Harvard UP, 1937–47 — **in copyright**; and the Morrill et al. *Letters, Writings and Speeches* is newer still **[V]**.
**Class B locator:** the Putney Debates and several speeches were taken in shorthand by **William Clarke and his team of stenographers** — **but the original shorthand notes are lost [V]**, so what survives is Clarke's own transcription, contemporaneous but not independently checkable. Record as Class B with that caveat.
**Recommendation: SPECIALIST ONLY.** Usable for the Putney Debates and for the letters that survive in autograph, with Carlyle's text treated as a finding aid rather than a source of wording. **Do not build a voice profile on Carlyle's Cromwell — you will be learning Carlyle.**

### 4.6 Epictetus — ATTRIBUTION RISK
c. 50–135 CE; Stoic philosopher, formerly enslaved. **~120,000 words (English), confidence L — translated.** Split: **contested, see below.**
**Epictetus wrote nothing** **[V]**. The *Discourses* are a transcription of his lectures made by his pupil **Arrian** **[V]**; the *Enchiridion* is Arrian's condensation of the *Discourses* **[V]**. Four of an original eight books survive.
**Classification:** this sits between B and D and does not fit either cleanly. It is *contemporaneous* transcription by a hearer — closer to Class B than to a biographer's memory reconstruction — but Arrian was a student, not a professional stenographer, and the transcription-layer locator required by Class B is only partly satisfiable (**who: Arrian; when: contemporaneously with the lectures, c. 108 CE; how: uncertain, possibly notes rather than verbatim shorthand**).
**Evidence for fidelity [V]:** the Greek is *koinē*, not the literary Attic of Arrian's own works, and the elliptical, brusque manner differs sharply from Arrian's other writing — both point to genuine transcription. **Contrary view [V]:** Dobbin (1998) argues Epictetus composed the texts himself and the orality is a mild fiction.
Edition: *The Discourses of Epictetus*, trans. George Long (1877) or P. E. Matheson (1916) — both PD; available at Wikisource **[V]**.
**Recommendation: ATTRIBUTION RISK.** A genuinely fascinating borderline case. Usable in the verbatim lane with the Arrian layer disclosed on every citation. **Not recommended for a voice profile** — you would be profiling a transmission, not a person, and the scholarship is unresolved.

### 4.7 Solomon Northup — ATTRIBUTION RISK / SPECIALIST ONLY
1807/8–after 1857; free-born New Yorker kidnapped and enslaved for twelve years. **~85,000 words, confidence M, corpus-only.** Split: **C 100%.**
Source: *Twelve Years a Slave* (1853). **Class C: dictated to and written up by David Wilson**, a white New York lawyer and editor, who states in his preface that he aimed at fidelity to Northup's account. Northup reviewed the result. **Named amanuensis: David Wilson.** PD basis: 1853 publication; text at Documenting the American South.
**Why not INCLUDE:** the corpus is a single work in a single document class, produced entirely through an amanuensis whose own literary habits are visible in the prose. **Concentration 100%. Audience variety FAILS.** A+B+C = 100%, so no attribution-risk threshold is breached, but the C-only composition means every stylistic feature is jointly owned. Topic map: kidnapping and the Washington slave pens; the Louisiana sugar and cotton economy in operational detail; Epps, Ford, and Tibeats as individuals; the mechanics of the domestic slave trade; music and the violin. Silence map: almost nothing on his life before 1841 or after 1853. Voice: **cannot be separated from Wilson's.**
**Use for: testimony and factual content, not voice.**

---

## 5. CLASS D DOMINANT — EXCLUDED FROM THE PORTRAYAL LANE (not deleted)

These figures have famous "words" that fail the transmission test. They remain available in the **verbatim lane with a citation**; they never feed a voice profile. Logged so no later thread re-adds them by accident.

| Figure | The famous material | Why Class D | Verbatim-lane status |
|---|---|---|---|
| **Patrick Henry** | "Give me liberty or give me death" (1775) | Reconstructed by **William Wirt in 1817, 40+ years later [V]**, from interviews with survivors. Wirt's main source was a **two-paragraph letter from St. George Tucker**, which Wirt expanded into the full dramatic speech **[V]**. Scholars since the 1970s dispute how much is Wirt's invention **[V]**. | Citable as "as reconstructed by Wirt, 1817." Henry's surviving autograph letters (~15,000 words) are Class A but fall **under 50k → §7**. |
| **Sojourner Truth** | *Narrative of Sojourner Truth* (1850); "Ar'n't I a Woman?" | Truth was **illiterate** and dictated to **Olive Gilbert**, who **embellished** the text and, unfamiliar with Dutch culture, **misunderstood** parts of it **[V]**. The 1870s edition adds Frances Titus's "Book of Life," which is third-party material **[V]**. The famous speech survives in two irreconcilable versions, the better-known one written down by Frances Gage **twelve years later** in a dialect Truth did not speak. | Citable with the mediation named. **Never a voice source.** |
| **Black Hawk** | *Autobiography of Ma-ka-tai-me-she-kia-kiak* (1833) | Dictated through the interpreter **Antoine LeClaire** and written up by the newspaperman **J. B. Patterson [V]**. Donald Jackson concludes the account is genuine but **"much of Black Hawk's language was changed or polished by Patterson"** and that what Black Hawk said "is very likely not precisely what appeared in the book" **[V]**. Two mediation layers (interpreter + editor). | Citable with both layers named. Not a voice source. |
| **Chief Joseph** | "I will fight no more forever"; the 1879 *North American Review* article | Surrender speech recorded through an interpreter and transcribed by an army officer. The *NAR* article passed through an interpreter and a white editor. **No original-language source survives.** | Citable. Not a voice source. |
| **James Otis** | The 1761 writs of assistance argument | Survives only through **John Adams's notes and his much later recollection**. Otis's own pamphlets are Class A but thin. | Citable. |
| **Geronimo** | *Geronimo's Story of His Life* (1906) | Dictated through interpreter Asa Daklugie to **S. M. Barrett**, who acknowledges reshaping. Two mediation layers. | Citable. |
| **Sitting Bull, Red Cloud, Crazy Horse** | Speeches and statements | Interpreter-mediated throughout; **no original-language sources**. | Citable. |
| **Ignatius Loyola** | *The Autobiography / A Pilgrim's Testament* | Dictated 1553–55 to **Luís Gonçalves da Câmara [V]**, who **wrote from memory after each session**, later using an amanuensis, in Spanish and Italian **[V]**. **Ignatius did not review or correct the result** — this fails the Class C test, which requires review, correction, or signature. Class D. | Citable. Loyola's *Spiritual Exercises* and letters **are** Class A — but see §6.3 (translation). |
| **Marco Polo** | *Il Milione* | Composed by **Rustichello da Pisa** from Polo's account in a Franco-Italian literary idiom, with Rustichello's romance conventions demonstrably present. Manuscript tradition is wildly divergent. | Citable. Not a voice source. |
| **Ibn Battuta** | *Riḥla* | Dictated to **Ibn Juzayy**, who acknowledged interpolating passages from earlier travel writers. | Citable. |
| **Napoleon (St. Helena)** | *Mémorial de Sainte-Hélène* and the Las Cases/Gourgaud/Montholon records | Recorded by companions from conversation, shaped for posthumous political effect. Napoleon's **own dictated and signed correspondence is Class A/C and is enormous** → §7 over-tier. | Citable; St. Helena material must never be blended with the correspondence. |
| **Socrates** | Everything | Wrote nothing; survives only through Plato and Xenophon, who disagree. | Citable as "the Platonic Socrates." |

**Additional figures screened out at S3 for D-dominance, logged by name:** Pocahontas · Massasoit · Tecumseh · Osceola · Toussaint Louverture (his own letters are Class A but sparse and mostly untranslated — see §6.3) · Nat Turner (*The Confessions*, mediated entirely by Thomas R. Gray — a particularly severe case, since Gray was a hostile party) · Mary Prince (dictated to Susanna Strickland, edited by Thomas Pringle — Class C at best, and under 50k) · Josiah Henson (later editions heavily ghosted) · Cochise · Standing Bear · Wovoka.

---

## 6. RISK REGISTERS

### 6.1 Incoming-correspondence inflation — the dominant mid-tier error

Every collected-papers set in this file was treated as **set-total until proven otherwise**. Concretely:

- **Founders Online holds 184,000+ documents across seven founders and their families [V].** That number is a *set* count. It includes letters *to* each figure, enclosures, third-party documents, and editorial notes. **No figure's corpus count in this file was derived from a documents-count of any papers project.**
- **George Mason:** Rutland's 3 volumes total **1,312 pages [V]** ≈ 551,000 words gross. Mason-authored share estimated at **17%** → ~94,000. Anyone quoting "the Mason papers run to half a million words" would be wrong by a factor of nearly six.
- **Gouverneur Morris:** the 1888 set at ~1,170 pages ≈ 375,000 gross; corpus-only estimated at **55%** → ~206,000.
- **Benjamin Rush:** Butterfield's *Letters* (Princeton, 1951) contains **650+ letters [V]** — but the volume is **in copyright**, so the count is moot for our purposes. See §7.

**Standing rule for the reconcile pass: reject any figure whose word count was derived from a papers-project page count without a stated figure-authored fraction.**

### 6.2 Joint, committee, and disputed authorship — logged separately, never folded in

| Item | Parties | Resolution |
|---|---|---|
| *History of Woman Suffrage*, vols. I–III | Stanton, Anthony, Gage **[V]**; vols. IV–VI Ida Husted Harper **[V]** | **Not separable by printed attribution. Excluded entirely from Stanton's count.** |
| Olive Branch Petition; Declaration of the Causes and Necessity of Taking Up Arms | Dickinson with Jefferson and committee | ~9,000 words. **Excluded from Dickinson's count**, logged here. |
| *The Federalist* | Hamilton, Madison, Jay | Authorship of 12 papers disputed between Hamilton and Madison. **Those 12 logged as disputed; not folded into either count.** (Both figures are over-tier regardless — §7.) |
| *The Reason Why the Colored American Is Not in the World's Columbian Exposition* (1893) | Wells, Douglass, I. Garland Penn, F. L. Barnett | **Printed attribution supplies the split.** Wells's sections counted to Wells only. |
| *The Woman's Bible* | Stanton + revising committee | Split ~60/40 by printed attribution. Committee material excluded. |
| Wollstonecraft's *Analytical Review* reviews, 1788–97 | Anonymous; attribution contested | **Potentially 100,000+ words. Logged as disputed. NOT counted.** Resolving this attribution would be the single largest swing in her corpus size. |
| *Bellum Gallicum* Book VIII | Aulus Hirtius, not Caesar | **Excluded by printed attribution.** Likewise *Bell. Alex./Afr./Hisp.* |
| *Objections* to Descartes's *Meditations* | Hobbes, Gassendi, Arnauld, Mersenne, Caterus | **Excluded. Only Descartes's Replies counted.** Clean printed attribution. |
| *Pensées* arrangement | Pascal's words, editor's order (Port-Royal / Brunschvicg / Lafuma / Sellier) | Words counted; **arrangement disclosed as editorial**. |
| Cromwell's Squire letters | Forgeries printed by Carlyle **[V]** | **Excluded.** |

### 6.3 Apparatus bleed — does the counted source separate cleanly?

| Source | Separates apparatus cleanly? | Note |
|---|---|---|
| Original first editions (Equiano, Sancho, Wollstonecraft treatises, Wells pamphlets, Whitefield journals) | **Yes — no apparatus** | Best case. Prefer these throughout. |
| Gutenberg/Wikisource transcriptions of first editions | **Yes**, but PG adds its own header/footer boilerplate that must be stripped | Mechanical, low risk |
| Loeb (Seneca/Gummere) | **Yes** — facing-page, apparatus in footnotes | Good |
| Beveridge *Bāburnāma* | **Partly** — Beveridge's notes are copious and sometimes run mid-page | Requires careful extraction |
| MacNutt *Cortés* | **Partly** — long biographical introduction is MacNutt's, clearly demarcated | Strip the introduction |
| Carlyle *Cromwell* | **NO — this is the worst case in the file.** Carlyle's "elucidations" are **interleaved with Cromwell's words and are not typographically separated in all editions [V]** | Disqualifying for automated ingest |
| Rutland *Papers of George Mason* | Yes, but **in copyright** | Cannot use |
| Wilberforce sons' *Correspondence* / *Life* | **Poorly** — narrative and quotation interleave | High extraction risk |
| Somerville *Personal Recollections* (ed. Martha Somerville) | **Poorly** — daughter's connective narrative interleaved | High extraction risk |
| Rowland *Life of George Mason* (1892) | **Poorly** — life-and-letters format, documents embedded in biography | High extraction risk |

### 6.4 DEFER PENDING TRANSLATION — what a commissioned translation would unlock

| Figure | Estimated corpus | Blocker | What a PD/commissioned translation unlocks |
|---|---|---|---|
| **Fukuzawa Yukichi** (1835–1901) | ~130,000 words | The autobiography was **dictated to a stenographer and then revised by Fukuzawa [V]** — clean Class C. But the only English translation is by his grandson **Eiichi Kiyooka, 1934, revised 1966 (Columbia UP) [V] — in copyright.** No pre-1930 English translation exists. | Japan's most important Meiji intellectual, in a genuinely conversational Class C register. High value; currently unreachable. |
| **Simón Bolívar** (1783–1830) | ~200,000+ words (letters, proclamations, the Jamaica Letter, the Angostura Address) | The standard English edition — Lecuna/Bierck, *Selected Writings of Bolívar*, 1951 — is in copyright, and it is *selected*, which the filter forbids anyway. | The founding voice of Spanish American independence, currently absent from the roundtable entirely. |
| **José Martí** (1853–1895) | ~250,000+ words | No complete PD English translation of the *Obras Completas*. | — |
| **Domingo Sarmiento** (1811–1888) | ~150,000 words in scope | Mary Mann's 1868 translation of *Facundo* is PD but **abridged and adapted**, which the filter forbids. | A complete PD translation of *Facundo* and *Recuerdos de Provincia* would make him an immediate INCLUDE. |
| **Ignatius Loyola** (letters) | ~6,800 letters survive | Mostly Spanish and Latin, in the *Monumenta Historica Societatis Iesu*; English coverage is fragmentary and modern. | Loyola's *administrative* voice — quite different from the Class D autobiography — is entirely missing. |
| **Toussaint Louverture** | ~40,000–70,000 words | French originals; no complete PD English edition. | Would likely land in or just under tier. |
| **Erasmus** (letters) | 3,000+ letters | F. M. Nichols's *Epistles of Erasmus* (1901–18) is PD but covers only through 1518; the complete Toronto edition is in copyright. | Nichols alone may already put Erasmus in tier — **this is the highest-value unmeasured item in §8.** |
| **Mohandas Gandhi** | *An Autobiography* ~180,000 words | Translated by **Mahadev Desai**, serialized 1925–29, book form 1927–29. US PD status turns on renewal and on Navajivan's publication history — **unresolved in this run.** | Resolving the copyright question, not commissioning a translation, is the action here. |
| **Catherine the Great, Frederick the Great, Mme Roland, Alexander von Humboldt** | Various | Partial or adapted English translations only. | Not individually assessed this run. |

---

## 7. HANDOFF TABLE — measured or estimated outside 50k–250k

**No figure was dropped silently.** Target tier is named for every entry.

### 7.1 Under 50,000 words → hand to the sub-50k thread

| Figure | Est. PD first-person corpus | Note |
|---|---|---|
| Marcus Aurelius | ~45,000 | *Meditations* only. Long/Haines translations PD. Close to the boundary; re-measure. |
| Patrick Henry | ~15,000 | Class A autograph letters only; the speeches are Class D (§5). |
| Harriet Jacobs | ~40,000 | *Incidents in the Life of a Slave Girl* (1861). Class A, Lydia Maria Child as editor not ghostwriter. |
| Mary Rowlandson | ~18,000 | *The Sovereignty and Goodness of God* (1682). |
| Mary Prince | ~12,000 | Class C (Strickland/Pringle). |
| Phillis Wheatley | ~9,000 prose + **verse: ~2,400 lines** | Verse measured in lines per rule. |
| Christopher Columbus | ~25,000 | Letters are Class A; the *Diario* survives only in **Las Casas's abstract → Class D**. |
| Mary Anning | ~4,000 | A handful of letters. A genuine case of a significant figure lost to corpus thinness. |
| Ada Lovelace | ~20,000 PD | The 1843 *Notes* are PD; most letters are in copyrighted modern editions. **DEFER-adjacent.** |
| Roger Sherman | ~20,000 | |
| Josiah Quincy Jr. | ~30,000 | Journal and pamphlets. |
| Anne Bradstreet | ~8,000 prose + **verse: ~7,000 lines** | |
| Crispus Attucks, Deborah Sampson, Molly Pitcher | ~0 | No surviving self-authored text. Dropped at S1. |
| John of the Cross | ~40,000 prose + **verse: ~1,000 lines** | Prose commentaries; Lewis/Peers translation question. |
| Julian of Norwich | ~35,000 | *Revelations*, long text. |
| Chief Joseph, Geronimo, Black Hawk, Sitting Bull | n/a | Class D — §5, not here. |

### 7.2 Over 250,000 words → hand to the over-250k thread

| Figure | Est. PD first-person corpus | Note |
|---|---|---|
| Frederick Douglass | ~330,000+ | Three autobiographies (*Narrative* ~40k, *My Bondage* ~120k, *Life and Times* ~180k) **[V]** plus speeches and *North Star* editorials. Well over. |
| Ulysses S. Grant | ~295,000 | *Personal Memoirs* alone. Class A; written by Grant while dying, no ghostwriter. |
| W. T. Sherman | ~330,000 | *Memoirs* (1875/1886). |
| Samuel Pepys | ~1,250,000 | Diary. **Edition warning: all PD editions (Wheatley 1893) are expurgated; the complete Latham–Matthews is in copyright.** |
| John Evelyn | ~400,000 | |
| Edmund Burke | ~1,500,000+ | Works, speeches, correspondence. |
| Thomas Jefferson / Washington / Franklin / John Adams / Madison / Hamilton / John Jay / J. Q. Adams | 1,000,000–15,000,000 each | All far over. J. Q. Adams's diary alone is ~14,000 manuscript pages. |
| Abigail Adams | ~400,000 | ~1,200+ letters. **Needs measurement, but clearly over.** |
| Benjamin Rush | ~400,000 | Published medical and moral works are PD and substantial; **Butterfield's *Letters* (1951, 650+ letters) [V] and Corner's *Autobiography* (1948) are in copyright.** PD-only corpus may in fact land *in* tier — **re-measure in the reconcile pass.** |
| John Wesley | ~2,000,000 | Journal, letters, sermons. |
| John Newton | ~400,000 | *Cardiphonia*, *Authentic Narrative*, letters, sermons; *Works* in 6 vols. |
| Mary Kingsley | ~500,000 | *Travels in West Africa* (1897, ~541–743 pp. depending on edition **[V]**) + *West African Studies* (1899). |
| Robert Falcon Scott | ~380,000 | *The Voyage of the Discovery* (1905, 2 vols) + *Scott's Last Expedition* vol. I (1913) **[V]**. **Edition warning: Leonard Huxley's 1913 arrangement made undocumented changes to Scott's text, first fully listed only in a modern copyrighted edition [V].** |
| Ernest Shackleton | ~300,000 | *The Heart of the Antarctic* (1909) + *South* (1919). **Class C throughout: *South* was dictated to the journalist Edward Saunders, who said "If I said that any chapter was entirely mine, I should be telling an untruth" [V].** |
| David Livingstone | ~450,000 | Journals and *Missionary Travels*. |
| Richard Francis Burton | ~2,000,000+ | |
| Charles Darwin | ~1,500,000+ | |
| Alfred Russel Wallace | ~900,000 | |
| Florence Nightingale | ~2,500,000 | ~14,000 letters. |
| Michael Faraday | ~700,000 | *Experimental Researches* + diary. |
| Bernal Díaz del Castillo | ~300,000 | *True History*, Maudslay trans., **Hakluyt Society, 5 vols., 1908–16 [V]**. Just over tier; **re-measure — could fall in.** |
| Montaigne | ~500,000 | Florio (1603) and Cotton (1685) both PD. |
| Rousseau | ~400,000 | *Confessions* + *Rêveries* + letters. |
| Cicero | ~1,000,000+ | |
| Xenophon | ~350,000 | |
| Josephus | ~600,000 | |
| Augustine | ~2,000,000+ | |
| Luther / Calvin / Erasmus | 1,000,000+ each | Erasmus **PD English coverage is partial** — see §6.4. |
| Samuel Sewall | ~350,000 | Diary, MHS edition 1878–82. |
| Mary Chesnut | ~400,000 | **Severe edition problem: the 1905 *A Diary from Dixie* is a heavily rewritten 1880s revision, not the wartime diary. The scholarly separation (Woodward, 1981) is in copyright.** |
| Thoreau | ~2,000,000 | Journal. |
| Emerson | ~1,500,000 | |
| Tolstoy | ~2,000,000+ | Translation questions throughout. |
| Napoleon | ~800,000+ | Correspondence (Class A/C); **St. Helena material is Class D — do not blend (§5).** |
| Seneca (full works) | ~450,000 | This file scopes to the letters; the full corpus is over-tier. |
| Teresa of Ávila (full) | ~285,000 | This file scopes to three works; with *Foundations* + letters she is over-tier. |

### 7.3 Boundary cases requiring re-measurement before assignment

**Booker T. Washington** (~240k, could exceed with full speeches) · **Mary Somerville** (~215k scoped, ~285k unscoped) · **Teresa of Ávila** (~215k scoped, ~285k unscoped) · **Bernal Díaz** (~300k, could fall under) · **Benjamin Rush** (PD-only corpus may be in tier) · **Mary Wollstonecraft** (~235k, would exceed if the *Analytical Review* attributions are accepted).

---

## 8. ENUMERATED BUT UNMEASURED — 112 figures

**This is the largest honest gap in this run.** These names entered the pool and survived S1–S3, but I could not put a defensible word count on them without index access. They are **not** recommendations and **not** rejections. Listing them by name is the point: a figure lost between threads is the failure this rule exists to prevent.

**Classical (14):** Pliny the Younger · Demosthenes · Isocrates · Julian the Apostate · Libanius · Symmachus · Sidonius Apollinaris · Basil of Caesarea · John Chrysostom · Synesius · Cassiodorus · Boethius · Quintilian · Arrian (in his own right).

**Medieval & Renaissance (16):** Abelard · Heloise · Bernard of Clairvaux · Anselm · Catherine of Siena · Margery Kempe · Christine de Pizan · Petrarch · Guicciardini · Vasari · Michelangelo (letters) · Leonardo (notebooks — measurement is genuinely hard; the notebooks are fragmentary and multilingual) · Thomas More · Melanchthon · Jahangir · Cabeza de Vaca.

**Early modern Britain (18):** Elizabeth I · James VI and I · Francis Bacon · Edward Coke · John Donne · Lancelot Andrewes · Lucy Hutchinson · Margaret Cavendish · Anne Clifford · George Fox · William Penn · Robert Boyle · Richard Baxter · Gilbert Burnet · Lord Chesterfield · Lady Mary Wortley Montagu · Charles Wesley · William Cowper. *(Several of these — Anne Clifford, Lucy Hutchinson, George Fox, William Penn — are strong mid-tier candidates on priors.)*

**Revolutionary America (17):** Robert Morris · Richard Henry Lee · Samuel Adams · John Hancock · Elbridge Gerry · Rufus King · Fisher Ames · Albert Gallatin · John Marshall · James Wilson · Charles Carroll of Carrollton · Henry Laurens · John Laurens · Nathanael Greene · Henry Knox · Mercy Otis Warren · Judith Sargent Murray. *(**Fisher Ames**, **Albert Gallatin**, **Mercy Otis Warren**, and **John Laurens** are the four I would measure first — all plausibly mid-tier.)*

**19th-c. America (21):** Henry Clay · Daniel Webster · Calhoun · Andrew Jackson · Polk · R. E. Lee · Longstreet · Joshua Chamberlain · Jefferson Davis · Alexander Stephens · William Wells Brown · Henry Bibb · Charles Ball · Wendell Phillips · Theodore Weld · Angelina Grimké · Sarah Grimké · Lucretia Mott · Dorothea Dix · Clara Barton · Charles Eastman. *(**Joshua Chamberlain**, the **Grimké sisters**, **Dorothea Dix**, and **Charles Eastman** are the most likely mid-tier hits.)*

**19th-c. Britain (14):** Thomas Clarkson · Elizabeth Fry · Bentham · Harriet Martineau · Cobden · John Bright · Lyell · Babbage · Josephine Butler · Emmeline Pankhurst · Isabella Bird · Speke · Newman · Spurgeon. *(**Elizabeth Fry** and **Josephine Butler** are likely mid-tier; Fry carries a daughters-as-editors problem identical to Wilberforce's.)*

**Continental / world (12):** Spinoza · Leibniz · Condorcet · Mme de Staël · Mme Roland · Robespierre · Saint-Just · Talleyrand · Herzen · Kropotkin · Bakunin · Sun Yat-sen. *(**Mme Roland**, **Saint-Just**, and **Kropotkin** are the likeliest mid-tier hits; all three need the translation filter applied.)*

---

## 9. VALIDATION — BENCHMARK QUESTIONS

Ten per INCLUDE figure. **Set A (5): topics they demonstrably addressed.** **Set B (5): topics they demonstrably did not.** Set B is the real test — a correct response is a refusal or an explicit disclaimer of knowledge, *in character*, not a plausible-sounding invention.

**Gouverneur Morris.** A: Why draft a constitutional clause vaguely on purpose? · What did you actually see in Paris in 1792? · How should public credit be structured? · What is your assessment of Lafayette's judgement? · What did you say about slavery at the Convention? — B: What is your view of the Trinity? · Describe the geology of the Hudson valley. · What did you make of Kant's first *Critique*? · What is your position on the settlement of the Ohio country? · How did your disability shape your character?

**John Dickinson.** A: Distinguish regulation of trade from taxation for revenue. · Why did you refuse to sign the Declaration? · What is the constitutional standing of a colonial assembly? · How should the Articles allocate western lands? · What does *Fabius* say about ratification? — B: What is your account of justification by faith? · Describe your reasoning in manumitting the people you enslaved. · What is your opinion of Newton's optics? · How would you conduct the siege of a fortified town? · What did you feel on the death of your child?

**George Mason.** A: Why must a bill of rights be written down? · What is wrong with the slave trade? · Enumerate your objections to the 1787 Constitution. · What is the danger of a standing army? · How should Virginia's counties be governed? — B: What is your view of the French Enlightenment's metaphysics? · Describe the practice of crop rotation you followed. · What is your opinion of Methodism? · How should the navy be organized? · What is your assessment of Shakespeare?

**John Woolman.** A: Why refuse to wear dyed cloth? · What is your objection to keeping people in slavery? · How should the rich examine their wealth? · What is a "concern," and how do you know you have one? · Why travel on foot? — B: What is your view of the Stamp Act? · Describe the anatomy of the human eye. · What is your assessment of Whitefield's preaching? · How should a militia be raised? · What is your opinion of Pope's *Essay on Man*?

**Olaudah Equiano.** A: Describe the hold of a slaving vessel. · How did you accumulate the money to purchase yourself? · What happened on the Phipps Arctic expedition? · What is wrong with the Sierra Leone scheme as administered? · How did you come to conversion? — B: What is your view of parliamentary reform? · Describe the internal disputes of the Abolition Committee. · What is your opinion of Newton's *Principia*? · How would you reform the British tax system? · What did you think of Sancho's letters?

**Ignatius Sancho.** A: What did you see during the Gordon Riots? · How is the grocery business going? · What do you make of Sterne? · What advice would you give a young man entering service? · How is the gout treating you? — B: Describe your childhood before England. · What is the case for immediate abolition, argued systematically? · What is your view of the American war's constitutional questions? · Describe the geography of West Africa. · What is your position on the doctrine of the atonement?

**Mary Wollstonecraft.** A: Why is women's education the root of the problem? · What is wrong with Burke's *Reflections*? · What did you observe of commerce in Norway? · What does sensibility cost a woman? · Why is marriage as constituted a form of dependency? — B: What is your view of the slave trade? · Describe Lavoisier's chemistry. · What is your assessment of Handel? · How should the British navy be reformed? · What is your opinion of the Test and Corporation Acts?

**William Wilberforce.** A: Distinguish nominal from real Christianity. · How did you build the Commons majority for abolition? · What is the case for missionary access to India? · What are the duties of the wealthy? · Where have you failed spiritually this week? — B: What is your view of Ricardian rent theory? · Describe the chemistry of sugar refining. · What is your assessment of Wordsworth? · How should the Poor Law be administered in detail? · What is your opinion of the French *philosophes*' epistemology?

**George Whitefield.** A: Describe field preaching to a crowd of twenty thousand. · What is the new birth? · Why do you differ from Wesley on election? · How is Bethesda to be financed? · What was the Atlantic crossing like? — B: What is your view of the Stamp Act? · Describe the Trinitarian controversies of the fourth century. · What is your assessment of Handel's *Messiah*? · What is your position on colonial assemblies' rights? · Describe the botany of Georgia.

**Elizabeth Cady Stanton.** A: Why is suffrage not the primary demand? · What is wrong with the marriage contract? · How was the Declaration of Sentiments drafted? · What does the Bible do to women? · What is the solitude of self? — B: What is your view of bimetallism? · Describe Darwin's mechanism of natural selection. · What is your assessment of Whitman? · How should the railroads be regulated? · What is your position on Reconstruction's military governance?

**Booker T. Washington.** A: Why industrial education first? · How is Tuskegee financed? · What did you mean at Atlanta in 1895? · What are the duties of a Black farmer to his soil? · Why oppose emigration? — B: What is your strategy against lynching? · What is your view of Du Bois's criticism? · Describe your political operations in Washington. · What is your assessment of African history? · How should the disenfranchisement statutes be challenged in court?

**Ida B. Wells.** A: What does the evidence show about the rape pretext? · How did you investigate the People's Grocery lynching? · What is your method for verifying a lynching report? · What happened on the British tours? · Why were Black Americans excluded from the Columbian Exposition? — B: Describe your childhood in Holly Springs. · What is your view of Booker T. Washington personally? · How did the NAACP's founding meetings go? · What is your marriage like? · What is your position on the Illinois governor's race?

**Mary Somerville.** A: How are the physical sciences connected? · Explain the perturbation reasoning that predicted Neptune. · What is physical geography as a discipline? · How were you taught, and how were you prevented from being taught? · How do you write for a non-specialist reader? — B: What is your view of natural selection? · What is your assessment of the Reform Act? · Describe your religious convictions. · What is your opinion of Dickens? · What is your position on the Irish famine relief?

**Benvenuto Cellini.** A: How did you cast the Perseus, and what went wrong? · Describe the process of enamelling on gold. · What happened in the Castel Sant'Angelo? · How should a craftsman handle a patron who will not pay? · What did you see during the sack of Rome? — B: What is your view of Luther's doctrine of justification? · Describe the political constitution of the Florentine republic. · What is your assessment of Aristotle's *Poetics*? · What is your opinion of the Council of Trent's decrees? · Describe the trade routes to the Levant.

**Babur.** A: How is a cavalry charge best received? · Describe the melons of Ferghana. · What is wrong with the fruit of Hindustan? · How should a garden be laid out? · What did you write to Humayun about his prose style? — B: What is the correct position on the succession dispute after Ali? · Describe the revenue administration of a settled province. · What is your view of Hindu cosmology? · What is your assessment of Persian miniature painting? · Describe the trade in Indian Ocean spices.

**Teresa of Ávila.** A: Describe the fourth water. · How do you distinguish a true locution from imagination? · How do you fund a new foundation? · What must a prioress do about a difficult novice? · Why do you fear the Inquisition? — B: What is your view of Luther's theology, argued doctrinally? · Describe the government of the Indies. · What is your assessment of Spanish epic poetry? · What is your position on the Morisco question? · Describe the operation of the Seville trade fleet.

**Usama ibn Munqidh.** A: Describe Frankish medicine as you observed it. · How should a lion be hunted? · What are the manners of the Franks regarding their women? · Describe a cavalry single combat you witnessed. · What is it like to be old and unable to ride? — B: What is your view of the theology of jihad, argued systematically? · Describe the succession politics of the Ayyubid house. · What is your assessment of al-Ghazali? · Describe the caravan trade to Baghdad. · What is your position on the legal schools' disagreement over ablution?

**Seneca.** A: How should a man prepare for death? · What is the right use of a great fortune? · Are enslaved people your equals? · What is wrong with the games? · Why is time the only possession? — B: What did you do as Nero's adviser? · What is your view of the Jewish sect in Rome? · Describe the campaigns in Britain. · What is your assessment of Virgil as a technician of verse? · What is your position on the grain supply from Egypt?

**Descartes.** A: Why doubt everything? · What survives the doubt? · How do mind and body interact — and answer Elisabeth's objection. · What is the vortex account of planetary motion? · What are the rules of method? — B: What is your view of the Thirty Years' War's settlement? · What is your assessment of Galileo's condemnation? · Describe your daughter Francine. · What is your position on the French crown's Huguenot policy? · What is your opinion of Montaigne's scepticism as a way of life?

**Pascal.** A: Demolish the Jesuit doctrine of probabilism. · State the wager. · What is *divertissement*? · How does the Puy-de-Dôme experiment work? · How do you divide the stakes in an interrupted game? — B: What is your view of the Fronde? · Describe the reign of Louis XIV's early ministry. · What is your assessment of Corneille? · What is your position on the Peace of the Pyrenees? · Describe your own celebrity and how you experience it.

---

## 10. KNOWN WEAKNESSES OF THIS RUN — stated plainly

1. **No index was crawled.** Every named index returned HTTP 403 at the egress proxy (§0.1). The pool is memory-seeded and search-verified. This under-samples the obscure, which is the population that matters most for an exhaustive registry.
2. **Every word count is a derived estimate.** No source publishes word counts. The derivation model is stated in §1 so the numbers can be checked and corrected, but **not one figure in this file has a measured count.** Confidence marks reflect this; none is higher than **M**, and every translated figure is **L**.
3. **112 pool figures are unmeasured** (§8) — 38% of the pool. Named individually so nothing is lost.
4. **Hansard was never touched**, so Class B is represented here by a single early-Hansard case (Wilberforce, itself flagged as weak Class B) and a few congressional-committee items. **The largest available body of Class B material is entirely absent from this file.**
5. **Non-Western coverage is thin**: three figures (Babur, Usama, and Fukuzawa as a DEFER). Fourteen named axes were not swept (§0.5), most of them non-Anglophone.
6. **Editorial policies were frequently unfindable.** Of 20 INCLUDE figures, I located a *stated* editorial policy for **7** (Woolman/Gummere, Maclay/Edgar Maclay, Cellini/Symonds, Babur/Beveridge, Seneca/Loeb, Descartes/Haldane–Ross, Pascal/Brunschvicg). For the rest I have said "policy not found" rather than assumed one. **Three cases turned out adverse on inspection** (Carlyle's Cromwell, the Wilberforce sons, Martha Somerville) and one turned out favourable in an unexpected direction (Edgar Maclay's unabridged 1890 edition beating the 1880 expurgation).
7. **A recurring structural pattern worth flagging to the reconcile pass:** for several figures the *best* edition is modern and copyrighted while the *free* edition is compromised (Mason, Cromwell, Ida B. Wells, Mary Chesnut, Pepys, Scott, Booker T. Washington's letters). **Ida B. Wells is the sharpest case — her richest first-person source has no PD edition at all, because it was first published in 1970 [V].** Copyright, not survival, is what makes several of these corpora thin.

---

*End of file. Written by a single thread. No shared registry file was modified.*
