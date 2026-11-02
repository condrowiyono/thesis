# Plan: Gate 3 keselarasan (cross-chapter alignment), 2026-11-03

Status: plan only. Nothing existing is edited. A draft checker exists as a new, unwired file:
`karya-akhir/gates/check_alignment_draft.py`. Until the author approves `karya-akhir/gates/alignment.yaml`,
the checker reads its map from **the first `yaml` block of this file** (section 2.3), so this plan and the
trial run use the same data.

Author's requirement: Bab 1, 2 and 3 must align. Every theory in Bab 2 must be used in Bab 3. Every
problem in Bab 1 must be resolved by theory in Bab 2 and addressed by a method in Bab 3.

Numbering:

- **M1–M6** are taken from `plan-bab1.md` section 5:
  1. symptom
  2. root cause (no feedback)
  3. process order
  4. GSD factors not converted
  5. measurement
  6. knowledge gap
- **PP1, PP2** with **Tujuan 1, 2**: concept lists are the "must contain" lists in `plan-bab1.md`
  section 2.
- **E1–E26** are taken from `plan-bab3.md` section 6. That plan's label rename `sec:modelAnalisis` →
  `sec:rancanganAnalisis` is used here.
- plan-bab2.md did not exist when this plan was finished, so this plan defines the rest for it to
  adopt:
  - **T1..** theories and concepts (Bab 2)
  - **C1..** candidate mechanisms (Bab 2 kerangka)
  - **P1, P2** propositions (Bab 2 kerangka)
  - **R1..** results (Bab 4)
  - **S1..** conclusions (Bab 5)

If a chapter plan renumbers an item or names another label, change only the YAML map. The checker has
no IDs hard-coded.

---

## 1. Alignment model

```
M (masalah, Bab 1) ──pp──▶ PP_i ⇄ Tujuan_i (Bab 1)
   │ resolved_by                │
   ▼                            ▼
T / C (teori, mekanisme, Bab 2) ──derived_from──▶ P1, P2 (kerangka, Bab 2) ──pp──▶ PP1
   │ uses                                           │ tests
   ▼                                                ▼
E (elemen metode, Bab 3: operasionalisasi, uji, instrumen/probe, validitas) ──addresses──▶ M ; ──pp──▶ PP
   │ (later)
   ▼
R (hasil per proposisi / PP2, Bab 4) ──answers──▶ P / PP ;  S (simpulan, Bab 5) ──answers──▶ PP
```

| Link | Meaning | Counts as satisfied when (machine) | Human check |
|---|---|---|---|
| M → PP | the problem is the reason this PP is asked | M lists `pp`; each PP has at least one M | the PP would be pointless without the M |
| M → T/C (**resolved**) | Bab 2 gives the concept that explains the problem, or the means to answer it | M lists `resolved_by`; the T text uses at least one of M's `terms` (warn otherwise) | reading T, one can say why M happens or how to measure it |
| T/C → E (**used**) | a method element in Bab 3 operationalises, tests, probes or measures with that theory | some E lists the T in `uses`; E's section cites one of T's `keys` or uses one of its `terms` (warn otherwise) | removing T would leave the E without a justification |
| T/C → P | the proposition is derived from the theory | P lists `derived_from` | the direction of P follows from T |
| P → E (**tested**) | an analysis step decides P | some E lists P in `tests` and its text names "P1"/"P2" | the decision rule for P is stated |
| E → PP | the method element answers a PP | E lists `pp` (or `context_ok` for problem identification only) | — |
| E → M (**addressed**) | the method produces evidence about the problem | some E lists M in `addresses` | — |
| PP_i ⇄ Tujuan_i | same concepts, same order, one tujuan per PP | every regex in `concepts` of PP_i matches both PP_i and Tujuan i | wording mirrors |
| P → R, PP → S | Bab 4 gives one result per proposition (plus one for PP2), Bab 5 one conclusion per PP | `answers` links, status `pending` until Bab 4/5 exist (info only) | — |

Definitions:

- **Theory "used"** means it is used in the prose of Bab 3. A link declared only in the YAML gives a
  warning (`E-T-bukti`), so the map cannot claim more than the manuscript does.
- **Problem "resolved"** means at least one T/C in Bab 2 explains the problem or supplies the concept
  needed to answer it. "**Addressed**" means at least one E in Bab 3 produces evidence on it. The chain
  M → T → E does not have to close through the same T. Each half is checked on its own.
- **Background theory**, for example older GSD works (Herbsleb 2001, Šmite 2014) per context.md
  decision 7, is still a T. It must still feed some E, at least the operationalisation of *komposisi
  tim lintas situs* (E6). A Bab 2 item that feeds no E is an orphan. The author then either cuts it or
  shows where Bab 3 uses it. This is the core of the requirement.
- **Bab 2 is literature only.** T, C and P must live in `bab2.tex`. E must live in `bab3.tex`. The
  checker reports an item found in the wrong chapter (`lingkup-bab`). Gate 2 keeps the word-level
  bans (section 4).

## 2. Making it machine-checkable

### 2.1 Options

| Option | How | Pros | Cons |
|---|---|---|---|
| A. Inline comment markers (`% gate: M1`, `% gate: E7 uses T5 tests P1`) | the chapter files carry the IDs | the ID sits next to the text; no second file | `penulis-naskah` rewrites paragraphs and drops or moves comments silently; Gate 2 strips comments, so markers are invisible to the existing tooling; links are scattered over three files; diffs mix prose and metadata |
| B. YAML map `karya-akhir/gates/alignment.yaml` | each item has `where` (LaTeX label), `anchor` (regex that must match there), `keys`/`terms` (evidence), link fields | one reviewable source; uses labels that already exist (`sec:*`, `tab:*`); prose edits do not break it unless the substance changes; the evidence check guards against stale declarations; same pattern as `consistency.yaml` and the diagram YAMLs | a second file to keep in sync (mitigated: missing label or anchor is an error, so drift is reported, not hidden) |
| C. Hybrid (B plus optional `% gate:` markers) | B; markers only as navigation aids | — | two sources of truth |

**Recommendation: B.** Labels already follow a stable camelCase convention, and the rework will create
new ones anyway. Anchors are short regexes on substance (e.g. `Spearman`, `P1 \(keselarasan`), not on
wording, so a naskah-id polish does not break them, but a change of substance does. When it does,
that is what the gate is for.

Item scope rule: a `sec:`/`bab:` label covers its sectioning unit up to the next unit of the same or
higher level. A `tab:`/`fig:`/`eq:` label covers its float, longtable or equation.

### 2.2 Schema

```
files: {bab1: path, …}                # optional; default karya-akhir/src/01-body/babN.tex
masalah|pp|teori|mekanisme|proposisi|metode|hasil|simpulan:
  ID:
    title / text: short English gloss for the report
    where: label or [labels]           # must exist, in the chapter of its kind
    anchor: regex                      # must match in that scope (on de-macro'd text)
    keys: [bibkeys]                    # T/C: must be in references.bib and cited in scope
    terms: [regex]                     # evidence words for links to this item
    pp | resolved_by | derived_from | uses | tests | probes | addresses | answers: [IDs]
    mixed_only: true                   # E dropped if Bab 3 becomes quantitative only
    no_theory_ok / context_ok: true    # deliberate exceptions, reported in the matrix
    status: pending                    # R, S until Bab 4/5 exist
slr_included: [bibkeys]                # 9 included studies; each must be cited in Bab 2 and belong to a T
bab2_background_keys: [bibkeys]        # cited in Bab 2 but not theory (e.g. SLR method)
bab2_structural_labels: [labels]       # Bab 2 sections that hold no theory (SLR method sections)
```

### 2.3 Target map (first yaml block: read by the draft checker)

Labels marked *(new)* do not exist yet. They are proposals for plan-bab2/plan-bab3, which should
replace them with their own labels. bib keys marked *(new)* must be Crossref-verified and added to
`references.bib` before the run passes (CLAUDE.md rule).

```yaml
pp_label: sec:pertanyaanPenelitian
tujuan_label: sec:tujuanPenelitian

masalah:                       # M1-M6 as numbered in plan-bab1.md section 5
  M1:
    text: "Symptom: project OKR estimates (basis of capacity planning) are inaccurate in both directions; 43.8% exceed (effort tambahan), aggregate +2.2% hides it"
    where: tab:perumusanMasalah
    anchor: 'tidak akurat'
    terms: ['akura', 'meleset', 'keselarasan|terlalu rendah|underestimation|melampaui']
    pp: [PP1]
    resolved_by: [T1, T5]
  M2:
    text: "Root cause: no estimate-actual feedback at project level"
    where: sec:rumusanMasalah
    anchor: 'umpan balik estimasi–realisasi'
    terms: ['umpan balik']
    pp: [PP2]
    resolved_by: [T2, C6]
  M3:
    text: "Process order: estimate fixed at OKR alignment before task allocation, so cross-site composition is unknown when estimating"
    where: sec:rumusanMasalah
    anchor: 'sebelum tech lead mengalokasikan tugas'
    terms: ['alokasi tugas|lintas situs|lebih dari satu situs']
    pp: [PP1]
    resolved_by: [T3]
  M4:
    text: "Consequence: GSD factors (language, culture, coordination, tribal knowledge) are not converted into the estimate"
    where: sec:latarBelakang
    anchor: 'belum mempertimbangkan aspek budaya'
    terms: ['komunikasi|koordinasi|zona waktu|pengetahuan']
    pp: [PP1]
    resolved_by: [C1, C2, C3, C4, C5, T7]
  M5:
    text: "Measurement: how the estimate-actual gap should be measured at XYZ is undefined; the right measure depends on the estimate type (OKR estimate carries a buffer)"
    where: sec:latarBelakang
    anchor: 'ukuran selisih estimasi–realisasi'
    terms: ['ukuran', 'bias|jenis estimasi']
    pp: [PP2]
    resolved_by: [T4, C8]
  M6:
    text: "Knowledge gap: no 2021-2026 study relates team distribution to the observed gap; older evidence confounded by size and people"
    where: sec:latarBelakang
    anchor: 'kajian empiris|belum ada studi'
    terms: ['celah|belum ada studi|belum ada penelitian|tidak ada studi']
    pp: [PP1]
    resolved_by: [T6, T5, C7]

pp:
  PP1:                         # must-contain lists from plan-bab1.md section 2
    concepts: ['keterkaitan', 'komposisi tim lintas situs', 'keselarasan', 'arah', 'effort tambahan']
  PP2:
    concepts: ['ukuran selisih estimasi–realisasi', 'umpan balik', 'effort estimation', 'perencanaan kapasitas']

teori:
  T1:
    title: "Effort estimation and expert judgment (optimism, under-estimation)"
    where: sec:effortEstimation
    anchor: 'penilaian pakar|expert judgment'
    keys: [jorgensen2004, jorgensen2007]
    terms: ['penilaian pakar|expert judgment', 'estimasi (yang )?terlalu rendah|underestimation']
  T2:
    title: "Estimate-actual feedback as the condition for learning (Jørgensen 2004)"
    where: sec:effortEstimation          # proposal: own subsection sec:umpanBalikEstimasi (new)
    anchor: 'umpan balik'
    keys: [jorgensen2004]
    terms: ['umpan balik']
  T3:
    title: "GSD and cross-site coordination (background theory)"
    where: [sec:gsdTantangan, sec:koordinasiLintasSitus]
    anchor: 'lebih dari satu situs|multi-situs'
    keys: [herbsleb2001, herbslebmoitra2001, cataldo2008, lamersdorf2010, smite2014, ijaz2022]
    terms: ['lintas situs|multi-situs|lebih dari satu situs']
  T4:
    title: "Measuring estimation error and bias: direction, denominator, estimate type, sources of observed error"
    where: sec:ukuranSelisih             # (new) Jørgensen measurement subsection of the new SLR synthesis
    anchor: 'bias'
    keys: [jorgensen2022mmre, jorgensen2023, jorgensen2025]  # all new keys; EMSA jorgensen2022 retired (plan-bab1 section 0)
    terms: ['bias', 'arah', 'realisasi/estimasi|\(realisasi\s*[-–]\s*estimasi\)']
  T5:
    title: "Estimate-actual alignment as rank correlation; size effect (in-depth SLR studies)"
    where: sec:sintesisSlr               # (new)
    anchor: 'Spearman|korelasi peringkat'
    keys: [tawosi2022, ahmed2026]        # (new keys)
    terms: ['Spearman|korelasi peringkat|keselarasan']
  T6:
    title: "SLR result: strand on team distribution vs estimation error is empty (gap); other strand-B findings"
    where: sec:sintesisSlr               # (new)
    anchor: 'celah'
    keys: [jorgensengrov2021, sami2025, alghamdi2025]         # (new keys)
    terms: ['celah']
  T7:
    title: "Success factors of GSD project management (five dimensions, Alqahtani 2024)"
    where: sec:faktorKeberhasilanGsd
    anchor: 'faktor keberhasilan'
    keys: [alqahtani2024]
    terms: ['alqahtani2024', 'lima dimensi']
  T8:
    title: "Expert-estimation family (Delphi, Wideband Delphi, Planning Poker): expert triangulation"
    where: sec:estimasiPakar
    anchor: 'Delphi'
    keys: [dalkey1963]
    terms: ['Delphi', 'triangulasi pakar']

mekanisme:
  C1: {title: "Communication", where: sec:kerangkaTeoretis, anchor: 'komunikasi', terms: ['komunikasi']}
  C2: {title: "Coordination and integration", where: sec:kerangkaTeoretis, anchor: 'koordinasi', terms: ['koordinasi|integrasi']}
  C3: {title: "Time zone", where: sec:kerangkaTeoretis, anchor: 'zona waktu', terms: ['zona waktu']}
  C4: {title: "Knowledge (tribal knowledge, key persons)", where: sec:kerangkaTeoretis, anchor: 'pengetahuan', terms: ['pengetahuan']}
  C5: {title: "Number of people involved", where: sec:kerangkaTeoretis, anchor: 'jumlah orang', terms: ['jumlah orang|jumlah assignee']}
  C6:
    title: "Re-estimation and scope change after the plan (Pasuksmit 2022, Ahmed 2026)"
    where: sec:kerangkaTeoretis
    anchor: 'estimasi ulang|revisi estimasi|perubahan lingkup'
    keys: [pasuksmit2022, ahmed2026]
    terms: ['estimasi ulang|revisi estimasi|perubahan lingkup|direvisi']
  C7:
    title: "Estimate size: larger items under-estimated (Tawosi 2022)"
    where: sec:kerangkaTeoretis
    anchor: 'ukuran (estimasi|tugas)'
    keys: [tawosi2022]
    terms: ['ukuran (estimasi|tugas)|kelas ukuran']
  C8:
    title: "Estimate type: most likely vs target vs budget (Jørgensen 2023)"
    where: sec:kerangkaTeoretis
    anchor: 'anggaran|paling mungkin'
    keys: [jorgensen2023]
    terms: ['anggaran|paling mungkin|target|jenis estimasi']

proposisi:
  P1:
    title: "Alignment between estimate and actual is lower in cross-site projects"
    where: sec:kerangkaTeoretis
    anchor: 'P1 \(keselarasan'
    derived_from: [T3, T5, T1]
    pp: [PP1]
  P2:
    title: "Under-estimation is more frequent and larger in cross-site projects"
    where: sec:kerangkaTeoretis
    anchor: 'P2 \(arah'
    derived_from: [T3, T4, T1]
    pp: [PP1]

metode:                        # E1-E26 as numbered in plan-bab3.md section 6
  E1:
    title: "Case study, explanatory sequential mixed methods, pragmatism"
    where: sec:desainPenelitian
    anchor: 'studi kasus'
    pp: [PP1, PP2]
    no_theory_ok: true
  E2:
    title: "SLR stage (Kitchenham & Charters 2007; 9 studies; strand A empty = gap)"
    where: sec:tahapSlr
    anchor: 'SLR'
    uses: [T6]
    pp: [PP1, PP2]
    addresses: [M6]
  E3:
    title: "Unit = OKR project; main sample I1-I10; sensitivity samples a-e"
    where: sec:dataTiket
    anchor: 'proyek OKR'
    uses: [T5, T4]
    pp: [PP1]
    addresses: [M1]
  E4:
    title: "Baseline = OKR estimate (expert judgment, locked, buffer)"
    where: sec:dataTiket
    anchor: 'penilaian pakar|expert judgment'
    uses: [T1, C8]
    pp: [PP1]
    addresses: [M3, M5]
  E5:
    title: "Actual = scheduled effort (not timesheet)"
    where: sec:dataTiket
    anchor: 'terjadwal'
    uses: [T5, T4]
    pp: [PP1]
    addresses: [M5]
  E6:
    title: "Grouping cross-site vs single-site from assignee sites"
    where: sec:dataKeanggotaan
    anchor: 'komposisi situs'
    uses: [T3]
    pp: [PP1]
    addresses: [M3, M4]
  E7:
    title: "Alignment = Spearman rho per team per group (+ Kendall tau-b)"
    where: sec:rancanganAnalisis
    anchor: 'Spearman'
    uses: [T5]
    tests: [P1]
    pp: [PP1]
    addresses: [M1, M6]
  E8:
    title: "Minimum cell n >= 10 (sens. 5, 20)"
    where: sec:rancanganAnalisis
    anchor: 'sekurang-kurangnya 10|minimum'
    uses: [T5]
    tests: [P1, P2]
    pp: [PP1]
  E9:
    title: "D1 share actual > estimate (= effort tambahan occurs)"
    where: sec:rancanganAnalisis
    anchor: 'realisasi (lebih besar daripada|>) estimasi'
    uses: [T4, T5]
    tests: [P2]
    pp: [PP1]
    addresses: [M1]
  E10:
    title: "D2 median actual/estimate = 1 + median RelEstBias_est"
    where: sec:rancanganAnalisis
    anchor: 'median'
    uses: [T4]
    tests: [P2]
    pp: [PP1]
    addresses: [M1, M5]
  E11:
    title: "Bias-measure choice conditional on estimate type (mapping table)"
    where: sec:rancanganAnalisis
    anchor: 'jenis estimasi'
    uses: [T4, C8]
    pp: [PP1, PP2]
    addresses: [M5]
  E12:
    title: "Exact Wilcoxon signed-rank across teams + r_rb + k of n; low power stated"
    where: sec:teknikPengolahan
    anchor: 'Wilcoxon'
    uses: [T5]
    tests: [P1, P2]
    pp: [PP1]
    addresses: [M6]
  E13:
    title: "Size-class check (estimate terciles)"
    where: sec:rancanganAnalisis
    anchor: 'kelas ukuran'
    uses: [C7]
    pp: [PP1]
    addresses: [M6]
  E14:
    title: "Sensitivity: >= 2 assignees, est >= 1, Kendall, Pratt, LOTO signs, sens samples"
    where: sec:tahapAnalisisStatistik
    anchor: 'sensitivitas'
    uses: [C5, T4]
    pp: [PP1]
  E15:
    title: "Exploratory decomposition: OKR est -> Epic est -> integration/code review"
    where: sec:tahapAnalisisStatistik
    anchor: 'dekomposisi|Integration Effort'
    uses: [C6, C2]
    pp: [PP1, PP2]
    addresses: [M2, M4]
  E16:
    title: "Supplementary regression (notebooks 06-08) disclosed, cannot raise verdict"
    where: sec:tahapAnalisisStatistik
    anchor: 'pelengkap'
    pp: [PP1]
    no_theory_ok: true
  E17:
    title: "Dated decision rule; disclosure of design change"
    where: sec:teknikPengolahan
    anchor: 'kriteria keputusan|Kriteria Keputusan'
    tests: [P1, P2]
    pp: [PP1]
    no_theory_ok: true
  E18:
    title: "Interview guide: confirmation + mechanisms (K1-K6, K8)"
    where: tab:panduanKonfirmasi
    anchor: 'zona waktu'
    uses: [C1, C2, C3, C4, C5, T3, T7]
    probes: [K1, K2, K3, K4, K5, K6, K8]
    pp: [PP1]
    addresses: [M4]
    mixed_only: true
  E19:
    title: "Probe: estimate type (K11)"
    where: tab:panduanKonfirmasi
    anchor: 'paling mungkin|anggaran'
    uses: [C8, T4]
    probes: [K11]
    pp: [PP2]
    addresses: [M5]
    mixed_only: true
  E20:
    title: "Probe: revisions after the OKR plan (K12)"
    where: tab:panduanKonfirmasi
    anchor: 'direvisi|revisi'
    uses: [C6]
    probes: [K12]
    pp: [PP1, PP2]
    addresses: [M2]
    mixed_only: true
  E21:
    title: "Probe: feedback practice (K10 reworked, K7 merged)"
    where: tab:panduanKonfirmasi
    anchor: 'dibandingkan dengan realisasinya'
    uses: [T2, T4]
    probes: [K10, K7]
    pp: [PP2]
    addresses: [M2]
    mixed_only: true
  E22:
    title: "Directed content analysis; triangulation"
    where: sec:tahapTriangulasi
    anchor: 'triangulasi'
    uses: [T8]
    pp: [PP1, PP2]
    mixed_only: true
  E23:
    title: "PP2 synthesis: recommended estimate-actual feedback measure for capacity planning"
    where: sec:tahapKesimpulan
    anchor: 'umpan balik estimasi–realisasi'
    uses: [T2, T4]
    pp: [PP2]
    addresses: [M2, M5]
  E24:
    title: "Validity (Runeson & Host categories) framed by Jorgensen 2025 error sources"
    where: sec:ancamanValiditas
    anchor: 'validitas'
    uses: [T4]
    pp: [PP1, PP2]
    addresses: [M5]
  E25:
    title: "Ethics"
    where: sec:etikaPenelitian
    anchor: '[Ee]tika'
    no_theory_ok: true
    context_ok: true
  E26:
    title: "Schedule; Gambar 3.1"
    where: sec:jadwalPenelitian
    anchor: '[Jj]adwal'
    no_theory_ok: true
    context_ok: true

hasil:
  R1: {answers: [P1], status: pending}
  R2: {answers: [P2], status: pending}
  R3: {answers: [PP2], status: pending}
simpulan:
  S1: {answers: [PP1], status: pending}
  S2: {answers: [PP2], status: pending}

slr_included: [tawosi2022, pasuksmit2022, ahmed2026, jorgensen2022mmre, jorgensen2023, jorgensen2025, jorgensengrov2021, sami2025, alghamdi2025]
bab2_background_keys: [kitchenham2007]
bab2_structural_labels: [bab:2, sec:teoriTerkait, sec:slr, sec:perencanaanSlr, sec:kriteriaSeleksi, sec:hasilSlr, sec:penelitianSebelumnya]
```

Deliberate exceptions are flagged rather than hidden:

- `no_theory_ok`: E1, E16, E17, E25, E26. These are design, supplementary regression, decision rule,
  ethics and schedule, all method-only literature that plan-bab3 keeps in Bab 3.
- `context_ok`: E25, E26.

## 3. Checks for Gate 3

Recommendation: a separate **Gate 3** script (`check_alignment.py`), not an extension of Gate 2.

- Gate 2 asks a *word* question: same term everywhere.
- Gate 3 asks a *structure* question: does every part have a reason and a consumer?

Keeping them separate keeps both scripts small. Run order: Gate 1 telusur, then Gate 2 konsistensi,
then Gate 3 keselarasan, document-wide, after every revision. Add Gate 3 to `gates/README.md`,
`CLAUDE.md` and the memory note "Two quality gates" once approved.

| # | Rule id(s) | Check | Severity |
|---|---|---|---|
| 1 | `lokasi`, `jangkar`, `lingkup-bab` | every item's label exists, its anchor matches in scope, and it sits in its chapter (M/PP → Bab 1, T/C/P → Bab 2, E → Bab 3, R → Bab 4, S → Bab 5) | error |
| 2 | `kunci-bib` | each T/C key exists in `references.bib` and is cited in the item's scope | warn |
| 3 | `M-PP`, `M-T`, `M-E` | every M has ≥1 PP, ≥1 T/C (`resolved_by`), ≥1 E (`addresses`) | error |
| 3b | `M-T-bukti` | the resolving T uses at least one M term | warn |
| 4 | `T-E` | every T and C is `uses`d by ≥1 E (**the author's rule**) | error |
| 4b | `E-T-bukti` | the E text cites a key or term of each T it claims | warn |
| 4c | `T-M` | a T that neither resolves an M nor derives a P is background only | warn |
| 5 | `E-PP`, `E-T` | every E traces to a PP (`context_ok` exempt); an E with no theory needs `no_theory_ok` | error / warn |
| 6 | `PP-Tujuan`, `PP-konsep`, `PP-M`, `PP-E` | number of PP = number of Tujuan = PPs in the map; each concept regex of PP_i appears in PP_i and in Tujuan i; every PP has an M and an E | error |
| 7 | `P-T`, `P-PP`, `P-E`, `P-E-bukti` | P1/P2: anchored in the Bab 2 kerangka, derived from T, answer PP1, tested by ≥1 E whose text names "P1"/"P2" | error (bukti: warn) |
| 8 | `bab2-tanpa-T`, `bab2-kunci-tanpa-T` | every Bab 2 subsection (except structural SLR-method ones) is claimed by a T/C/P; every key cited in Bab 2 belongs to a T/C or the background list, so a theory cannot hide in Bab 2 outside the map | warn |
| 9 | `slr` | every included SLR study is cited in Bab 2 and belongs to a T/C | error |
| 10 | `K-E` | every K-code in the interview guide is a probe of some E, and every declared probe exists | error / warn |
| 11 | `P-R`, `S-PP`, `tertunda` | Bab 4/5 (pending until written): each P has an R, each PP an S | info → error once Bab 4 exists |
| 12 | `--scenario kuantitatif` | drops `mixed_only` E and re-runs, listing what the quantitative-only design would orphan | info + resulting errors |

Bab 2 literature-only rules remain in Gate 2 (word level). Gate 3 adds the structural part: rule 1
`lingkup-bab` and rule 8 (no unmapped theory).

**Report.** `notes/gates/alignment-YYYY-MM-DD.md` has:

1. M → PP → T → E table
2. T/C × E matrix, with the use count per row (0 is bold)
3. proposition table (PP, derived from, tested by, Bab 4 result)
4. E table (PP, theories, propositions, probes, mixed-only)
5. findings table

The draft already writes this layout (section 6).

**Wiring when approved:**

1. Rename the draft to `check_alignment.py`.
2. Move the map to `alignment.yaml`.
3. Default the output to `notes/gates/`.
4. Remove from Gate 2 the parts Gate 3 now owns:
   - `rq_tujuan_concepts`
   - the "Px not linked to Bab 3" warning

   Gate 2 keeps the P-definition check for codes cited anywhere.

## 4. Required updates to Gate 2 / Gate 1 for the rework

### 4.1 `consistency.yaml`

**Retire or rewrite:**

| Rule | Action | Reason |
|---|---|---|
| `alignment.rq_tujuan_concepts` (`kemunculan`, `besaran`) | remove; concepts move to `alignment.yaml` PP items | two-part framing dropped (context.md decision 3) |
| `syarat-simpulan`, `cluster-robust-se` | keep, add `why`: "only in the supplementary robustness section" | the terms survive only in E16 |
| `entropi` | delete or set to info: plan-bab3 drops `eq:entropySitus` | entropy no longer measured |
| `bab2-literatur-metode` | extend (below) | |
| Gate 2 has no explicit PS1–PS5 rule | the PS numbering lives in `bab2.tex` labels `sec:ps1`–`sec:ps5` and in `traceability/build_workbook.py` (`where="sec:ps5"`) | new rule `ps-lama` below catches leftovers |

**New canonical terms.** The wording follows plan-bab1.md section 2:

- "keselarasan estimasi dan realisasi"
- "arah selisih estimasi--realisasi"
- "ukuran selisih estimasi--realisasi"

The brief's "arah deviasi" becomes a banned variant so that only one family ("selisih") is used. The
author settles each term, then it goes in `why`.

```
  - id: keselarasan
    find: '[Kk]esesuaian (estimasi|peringkat)|[Kk]orelasi estimasi|\\f\{alignment\}(?!.*keselarasan)'
    in: [thesis, bab1, bab3, bab4, bab5, diagrams]
    use: 'keselarasan estimasi dan realisasi (alignment, digloss sekali)'
    why: 'Konstruk P1 (context.md keputusan 3-4): keselarasan = korelasi peringkat Spearman antara estimasi OKR dan realisasi per tim.'
    severity: warn
  - id: arah-selisih
    find: '[Aa]rah (kesalahan|penyimpangan|deviasi) estimasi|[Aa]rah deviasi'
    in: all
    use: 'arah selisih estimasi--realisasi'
    why: 'Konstruk P2 (plan-bab1.md section 2): proporsi proyek dengan realisasi > estimasi dan median realisasi/estimasi; "selisih" sudah dipakai Bab 1.'
    severity: warn
  - id: keselarasan-informasi
    find: '[Kk]eselarasan informasi|[Ii]nformasi tidak selaras'
    in: [bab1, diagrams]
    use: 'konsistensi informasi'
    why: '"keselarasan" dicadangkan untuk keselarasan estimasi dan realisasi (P1); plan-bab1.md section 1.2.'
    severity: error
  - id: jorgensen2022-emsa
    find: 'cite\{[^}]*\bjorgensen2022\b'
    in: all
    use: 'jorgensen2023 (IST) untuk ukuran bias; jorgensen2022mmre untuk MMRE'
    why: 'Versi prosiding EMSA 2022 dikeluarkan SLR sebagai duplikat Jørgensen 2023 (results.md; plan-bab1.md section 0).'
    severity: error
  - id: ukuran-selisih
    find: '[Uu]kuran (deviasi|kesalahan) estimasi--realisasi|[Mm]etrik selisih'
    in: all
    use: 'ukuran selisih estimasi--realisasi'
    why: 'Istilah PP2 (notes/slr-metode/draft-pp-tujuan.md): selaras dengan "umpan balik estimasi--realisasi" di Bab 1.'
    severity: warn
  - id: spearman
    find: '[Kk]orelasi [Rr]ank|[Rr]ank [Cc]orrelation(?!\})|Spearman rho'
    in: all
    use: 'korelasi peringkat Spearman (\f{Spearman rank correlation}, sekali), lalu "koefisien Spearman"'
    why: 'Istilah uji P1.'
    severity: warn
  - id: wilcoxon
    find: '[Ww]ilcoxon [Ss]igned[- ][Rr]ank(?!\})|[Uu]ji Wilcoxon(?! peringkat bertanda)'
    in: all
    allow: ['\\f\{Wilcoxon signed-rank test\}']
    use: 'uji peringkat bertanda Wilcoxon (\f{Wilcoxon signed-rank test}, sekali)'
    why: 'Uji berpasangan antartim yang memiliki kedua jenis proyek (context.md keputusan 3).'
    severity: warn
  - id: estimasi-terlalu-rendah
    find: '[Uu]nder-?estimasi|estimasi kurang\b'
    in: all
    use: 'estimasi terlalu rendah (\f{underestimation})'
    why: 'P2 dirumuskan sebagai estimasi terlalu rendah; sisi realisasi > estimasi adalah effort tambahan.'
    severity: warn
```

**Two-part model retired everywhere except the supplementary section.** A line regex cannot see
sections. Add a small Gate 2 feature: an optional `except_labels: [label]` per term rule, which skips
lines inside those labels' scope (reuse `scope()` from the draft checker).

```
  - id: dua-bagian-pensiun
    find: '[Dd]ua[- ]bagian|two-part|hurdle|[Kk]emunculan dan besaran|[Kk]emunculan \\f\{effort\}|[Bb]esaran \\f\{effort\}|[Bb]agian [12] \(|\bAME\b|efek marginal rata-rata|smearing|[Bb]agian (kemunculan|besaran)|belotti2015'
    in: [settings, thesis, bab1, bab2, bab3, bab4, bab5, diagrams, figtext]
    except_labels: [sec:analisisPelengkap]    # (new) the E16 supplementary paragraph/subsection, if it keeps any jargon
    # simpler alternative without new Gate 2 code (plan-bab3 section 6): allow: ['pemeriksaan pelengkap'] on the same line
    use: 'keselarasan (P1) dan arah selisih (P2)'
    why: 'Penulis (2026-11-03): analisis mengikuti literatur terpilih (Tawosi dkk. 2022; Ahmed 2026), bukan model dua-bagian.'
    severity: error
  - id: ps-lama
    find: '\bPS[1-9]\b|sec:ps[1-9]|sec:studiLuarSlr|[Ss]tudi (terkait utama )?di luar SLR'
    in: all
    use: 'penomoran studi SLR baru (plan-bab2)'
    why: 'SLR lama (PS1-PS5, studi luar SLR) diganti SLR 2021-2026 (context.md keputusan 1).'
    severity: error
```

**Bab 2 ban list (`bab2-literatur-metode`)**: add `hurdle|two-part|dua[- ]bagian|[Kk]emunculan dan
besaran|leave-one-team-out|wild cluster|\bspesifikasi S[1-5]\b|kodebuku|ukuran efek penelitian ini`.
Keep `\bklaster\b`, `\bAME\b`, `efek tetap`, `\buntai\b`. Note that `untai` also bans a translation of
the SLR "strand". plan-bab2 must call strands A/B something else (e.g. "kelompok pertanyaan A/B"), or
the rule gets an allow.

New warn rule `bab2-uji-penelitian-ini`:
`'[Pp]enelitian ini[^.]{0,120}(Spearman|Wilcoxon|menguji|diuji)'` in `[bab2, diagrams-kerangka]`.
Bab 2 may report that Tawosi or Ahmed *used* Spearman. Saying that *this study* tests with it belongs in
Bab 3.

**Diagram.** `kerangka-teoretis.yaml` nodes `kemunculan`/`besaran` ("Bagian 1/2") will be caught by
`dua-bagian-pensiun` through `diagrams`. `alur-penelitian.yaml:84` ("Spesifikasi model dua-bagian") is
caught too. Both must be regenerated with the rework.

### 4.2 `check_traceability.py` (Gate 1)

1. **Tabel 3.15 parser.** The regex `^\s*(K\d+) & .*? & .*? & (.*?) \\\\ \\hline` assumes exactly 4
   columns and `\textcite` only.
   - If plan-bab3 changes columns, for example adding a column "Butir peta (E/T)", make the
     Referensi column index configurable.
   - Accept `\parencite`.
   - New probes K11 (estimate type) and K12 (revision) need workbook rows before 23 Nov
     (context.md decision 8).
2. **Stale workbook rows.** Every `where` label in `traceability/build_workbook.py` (e.g.
   `sec:ps5`) must still exist in the manuscript (new warn rule `workbook-label`).
   - Today `sec:ps5` would go stale as soon as the PS subsections are removed.
   - Rows for references that leave the manuscript (ersoy2024, kasastra2024 as PS) should be removed.
3. **SLR studies.** Each key in `slr_included` (read from `alignment.yaml`) must have full text in
   `references/md/`. This is an error, not a warning, because they are the evidence base. Until then
   the 6 new keys are not in the bib (see section 6 output).
4. **Minor.** `cited_keys` misses `\parencites`/`\textcites` multi-groups with prenotes. Harmless
   today.

## 5. Initial alignment matrix (current manuscript vs target)

Current = `bab1-3.tex` as of 2026-11-03 (pre-rework). Target = this map.

✗ = gap the rework must close. ~ = present but in the old framing.

### 5.1 Masalah

| M | Problem | PP | Resolved by (T/C) | Addressed by (E) | Current state |
|---|---|---|---|---|---|
| M1 | symptom: estimates miss both ways, 43.8% exceed, aggregate hides it | PP1 | T1, T5 | E3, E7, E9, E10 | ~ stated in tab:perumusanMasalah as "melampaui" only; T5 ✗ (no rank-agreement theory yet) |
| M2 | root cause: no estimate-actual feedback | PP2 | T2, C6 | E15, E20, E21, E23 | stated; T2 sits inside sec:effortEstimation; C6, E20 ✗ |
| M3 | process order: estimate locked before allocation | PP1 | T3 | E4, E6 | stated (sec:rumusanMasalah); E6 text does not yet cite T3 (warn `E-T-bukti`) |
| M4 | GSD factors not converted into the estimate | PP1 | C1–C5, T7 | E6, E15, E18 | stated; mechanisms and K-probes exist (Tabel dimensiGsdMekanisme, to be replaced) |
| M5 | measurement undefined; right measure depends on estimate type | PP2 | T4, C8 | E4, E5, E10, E11, E19, E23, E24 | ✗ not stated as a problem yet (anchor "ukuran selisih estimasi–realisasi" fails); T4, C8, E11, E19 ✗ |
| M6 | knowledge gap (SLR strand A empty) | PP1 | T6, T5, C7 | E2, E7, E12, E13 | ~ Bab 1 says "diperlukan kajian empiris"; no SLR-based gap in Bab 2 (T6 ✗) |

### 5.2 PP ⇄ Tujuan

| | Required concepts | Current |
|---|---|---|
| PP1 / Tujuan 1 | keterkaitan; komposisi tim lintas situs; keselarasan; arah; effort tambahan | ✗ "keselarasan" and "arah" are missing; both PP1 and Tujuan 1 still say "kemunculan dan besaran" |
| PP2 / Tujuan 2 | ukuran selisih estimasi–realisasi; umpan balik; effort estimation; perencanaan kapasitas | ✗ "ukuran selisih" and "umpan balik" are missing (plan-bab1 chose draft alt. B) |

### 5.3 Teori / mekanisme × elemen metode (target uses; ✗ = does not exist yet in the text)

| T/C | Bab 2 location now | Used by (target) | Current use in Bab 3 |
|---|---|---|---|
| T1 effort estimation, expert judgment | sec:effortEstimation | E4 | yes (baseline as expert judgment) |
| T2 feedback | inside sec:effortEstimation | E21, E23 | yes (K10, Tahap 9) |
| T3 GSD, cross-site coordination (+ ijaz2022 task allocation) | sec:gsdTantangan, sec:koordinasiLintasSitus | E6, E18 | partly: E6 does not cite it; ijaz2022 not yet in Bab 2 GSD subsections |
| T4 measuring error and bias | ✗ (new `sec:ukuranSelisih`) | E3, E5, E9, E10, E11, E14, E19, E21, E23, E24 | partly: jorgensen2022 (EMSA, to be re-keyed) justifies the denominator in sec:dataTiket |
| T5 rank-correlation alignment (Tawosi, Ahmed) | ✗ (new `sec:sintesisSlr`) | E3, E5, E7, E8, E9, E12 | ✗ |
| T6 SLR gap and other strand-B findings | ✗ (new) | E2 | E2 exists (Tahap 2) but not yet the new SLR |
| T7 GSD CSF (Alqahtani) | sec:faktorKeberhasilanGsd | E18 | yes; **orphan under quantitative only**, unless the problem-identification guide is kept as an E |
| T8 Delphi family | sec:estimasiPakar | E22 | yes (triangulation, Tahap 8); **orphan under quantitative only**; plan-bab3 keeps only hsieh2005 for E22, so plan-bab2 may cut T8 |
| C1 communication, C3 time zone, C4 knowledge | sec:kerangkaTeoretis | E18 (K3, K5, K6) | yes; **orphans under quantitative only** |
| C2 coordination and integration | sec:kerangkaTeoretis | E15, E18 | yes (K2) |
| C5 number of people | sec:kerangkaTeoretis | E14, E18 | yes (K8) |
| C6 re-estimation / scope change | ✗ | E15, E20 (K12 ✗) | ✗ |
| C7 estimate size | ✗ | E13 | ✗ (size is only a control now) |
| C8 estimate type | ✗ | E4, E11, E19 (K11 ✗) | ✗ |
| *Bab 2 items with no T today* | ebert2001, saleem2019, carmel1999, ersoy2024, kasastra2024, khan2021, britto2015, usman2018, kula2021/2022, nguyenduc2015, sierra2018, arnuphaptrairong2021 … | — | each must be mapped to a T (e.g. britto2015 and usman2018 → T1/T3 as background) or cut; the gate lists them (`bab2-kunci-tanpa-T`) |

### 5.4 Proposisi

| P | PP | Derived from | Tested by | Current |
|---|---|---|---|---|
| P1 keselarasan | PP1 | T3, T5, T1 | E7, E8, E12, E17 | ✗ currently "P1 (kemunculan)", tested by logistic part 1 |
| P2 arah | PP1 | T3, T4, T1 | E8, E9, E10, E12, E17 | ✗ currently "P2 (besaran)", tested by OLS part 2 |

### 5.5 Mixed vs quantitative only

`mixed_only` elements: E18–E22 (plan-bab3 also changes E1, E23 and E24 in content, but they remain).

Under quantitative only:

- T7, T8, C1, C3, C4 lose their only consumer. The author must cut them from Bab 2 or give them a
  quantitative-only consumer:
  - T7 → keep the problem-identification guide as an instrument E;
  - C1/C3/C4 → name them as untested explanations in E24 validity (plan-bab3 section 7.4 puts
    them in Bab 5 only, which the gate would not accept as a Bab 3 use).
- C2 and C6 keep E15, C5 keeps E14, and C8 keeps E4/E11.
- PP2 is answered from E23 only.
- Tujuan 2 drops "yang ditafsirkan melalui wawancara konfirmasi" (plan-bab1 section 6).
- `--scenario kuantitatif` reports exactly this list.

## 6. Draft checker and trial run

File: `karya-akhir/gates/check_alignment_draft.py` (new, unwired; reads the map from this file).

The run below is against the **pre-rework** manuscript, so most errors are the rework's to-do list, not
checker bugs.

Commands (repo root):

```sh
.venv/bin/python karya-akhir/gates/check_alignment_draft.py --map notes/rework/plan-gate.md --out <scratch>/align.md --no-fail
.venv/bin/python karya-akhir/gates/check_alignment_draft.py --map notes/rework/plan-gate.md --out <scratch>/align-q.md --scenario kuantitatif --no-fail
```

Summary lines:

```
Gate 3 keselarasan (campuran): 36 error, 62 warn, 5 info
Gate 3 keselarasan (kuantitatif): 48 error, 58 warn, 6 info
```

Exit code without `--no-fail`: 1.

**Errors, mixed-methods scenario.** All are expected rework items: the new PP wording, new labels and
anchors, the new SLR keys in Bab 2, and K9, which plan-bab3 removes.

```
[error] K-E                K9                       pertanyaan wawancara tidak dipetakan ke elemen metode (probe yatim)
[error] PP-konsep          PP1                      PP1 tidak memuat konsep /keselarasan/
[error] PP-konsep          PP1                      Tujuan 1 tidak memuat konsep /keselarasan/
[error] PP-konsep          PP1                      PP1 tidak memuat konsep /arah/
[error] PP-konsep          PP1                      Tujuan 1 tidak memuat konsep /arah/
[error] PP-konsep          PP2                      PP2 tidak memuat konsep /ukuran selisih estimasi–realisasi/
[error] PP-konsep          PP2                      Tujuan 2 tidak memuat konsep /ukuran selisih estimasi–realisasi/
[error] PP-konsep          PP2                      PP2 tidak memuat konsep /umpan balik/
[error] PP-konsep          PP2                      Tujuan 2 tidak memuat konsep /umpan balik/
[error] jangkar            C6                       jangkar /estimasi ulang|revisi estimasi|perubahan lingkup/ tidak ditemukan di sec:kerangkaTeoretis
[error] jangkar            C8                       jangkar /anggaran|paling mungkin/ tidak ditemukan di sec:kerangkaTeoretis
[error] jangkar            E12                      jangkar /Wilcoxon/ tidak ditemukan di sec:teknikPengolahan
[error] jangkar            E16                      jangkar /pelengkap/ tidak ditemukan di sec:tahapAnalisisStatistik
[error] jangkar            E19                      jangkar /paling mungkin|anggaran/ tidak ditemukan di tab:panduanKonfirmasi
[error] jangkar            E20                      jangkar /direvisi|revisi/ tidak ditemukan di tab:panduanKonfirmasi
[error] jangkar            M5                       jangkar /ukuran selisih estimasi–realisasi/ tidak ditemukan di sec:latarBelakang
[error] jangkar            P1                       jangkar /P1 \(keselarasan/ tidak ditemukan di sec:kerangkaTeoretis
[error] jangkar            P2                       jangkar /P2 \(arah/ tidak ditemukan di sec:kerangkaTeoretis
[error] lokasi             E10                      label "sec:rancanganAnalisis" tidak ditemukan di naskah
[error] lokasi             E11                      label "sec:rancanganAnalisis" tidak ditemukan di naskah
[error] lokasi             E13                      label "sec:rancanganAnalisis" tidak ditemukan di naskah
[error] lokasi             E7                       label "sec:rancanganAnalisis" tidak ditemukan di naskah
[error] lokasi             E8                       label "sec:rancanganAnalisis" tidak ditemukan di naskah
[error] lokasi             E9                       label "sec:rancanganAnalisis" tidak ditemukan di naskah
[error] lokasi             T4                       label "sec:ukuranSelisih" tidak ditemukan di naskah
[error] lokasi             T5                       label "sec:sintesisSlr" tidak ditemukan di naskah
[error] lokasi             T6                       label "sec:sintesisSlr" tidak ditemukan di naskah
[error] slr                ahmed2026                studi terpilih SLR tidak dikutip di Bab 2
[error] slr                alghamdi2025             studi terpilih SLR tidak dikutip di Bab 2
[error] slr                jorgensen2022mmre        studi terpilih SLR tidak dikutip di Bab 2
[error] slr                jorgensen2023            studi terpilih SLR tidak dikutip di Bab 2
[error] slr                jorgensen2025            studi terpilih SLR tidak dikutip di Bab 2
[error] slr                jorgensengrov2021        studi terpilih SLR tidak dikutip di Bab 2
[error] slr                pasuksmit2022            studi terpilih SLR tidak dikutip di Bab 2
[error] slr                sami2025                 studi terpilih SLR tidak dikutip di Bab 2
[error] slr                tawosi2022               studi terpilih SLR tidak dikutip di Bab 2
```

**Warnings by rule:** bab2-kunci-tanpa-T 27, kunci-bib 13, E-T-bukti 7, bab2-tanpa-T 7, M-T-bukti 5, K-E 2, T-M 1.

- `bab2-kunci-tanpa-T` lists the 27 Bab 2 keys that belong to no T. These are the old Bab 2
  literature, e.g.:
  - PS1/PS2 ersoy2024, kasastra2024
  - ebert2001, saleem2019, carmel1999, kula2021/2022, nguyenduc2015, sierra2018
  - albrecht1979, boehm1981, mcconnell2006, grenning2002, calefato2021, mateen2023, mauerer2022,
    zahedi2016, souidi2024

  plan-bab2 decides for each one: map it to a T, or cut it.
- `bab2-tanpa-T` lists the old subsections sec:ps1–ps5, sec:studiLuarSlr and sec:sintesis3c2s.
- `kunci-bib` lists the 10 new keys not yet in the bib, plus ijaz2022, which is not yet cited in the
  GSD subsections.
- `E-T-bukti` flags E items whose text does not yet cite their theory, e.g.:
  - E6 → T3
  - E3, E5, E12 → T5
  - E4, E19 → C8
  - E20 → C6
- `T-M` flags T8 (Delphi family): it resolves no problem and derives no proposition, so it is
  background only.

**Extra errors in the quantitative-only scenario:**

```
[error] K-E                K1                       pertanyaan wawancara tidak dipetakan ke elemen metode (probe yatim)
[error] K-E                K10                      pertanyaan wawancara tidak dipetakan ke elemen metode (probe yatim)
[error] K-E                K2                       pertanyaan wawancara tidak dipetakan ke elemen metode (probe yatim)
[error] K-E                K3                       pertanyaan wawancara tidak dipetakan ke elemen metode (probe yatim)
[error] K-E                K4                       pertanyaan wawancara tidak dipetakan ke elemen metode (probe yatim)
[error] K-E                K5                       pertanyaan wawancara tidak dipetakan ke elemen metode (probe yatim)
[error] K-E                K6                       pertanyaan wawancara tidak dipetakan ke elemen metode (probe yatim)
[error] K-E                K7                       pertanyaan wawancara tidak dipetakan ke elemen metode (probe yatim)
[error] K-E                K8                       pertanyaan wawancara tidak dipetakan ke elemen metode (probe yatim)
[error] T-E                C1                       mekanisme Bab 2 tidak dipakai elemen metode Bab 3 mana pun
[error] T-E                C3                       mekanisme Bab 2 tidak dipakai elemen metode Bab 3 mana pun
[error] T-E                C4                       mekanisme Bab 2 tidak dipakai elemen metode Bab 3 mana pun
[error] T-E                T7                       teori Bab 2 tidak dipakai elemen metode Bab 3 mana pun
[error] T-E                T8                       teori Bab 2 tidak dipakai elemen metode Bab 3 mana pun
```

**Known limits of the draft:**

- Scope extraction is line-based. A `\label` must come within a few lines after its `\section`, as
  the house style already does.
- Evidence matching is regex on de-macro'd text.
- PP/Tujuan items are read as the `\item`s after the two labels, the same way Gate 2 reads them.
- The P → R and PP → S checks stay info-level until Bab 4/5 have content.
