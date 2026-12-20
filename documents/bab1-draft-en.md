# Chapter 1 — Introduction (English working draft)

*The Association of Cross-Site Team Composition with the Correlation and Consistency of Effort Estimates in a Digital Wallet Company*

> Working draft for the author. It follows the points agreed in the review session: one root cause, an RCA mind map whose first branches come from Pasuksmit et al. (2024), negative-tone problem nodes, a 5 Whys check, and the terms *deviation* and *missed*. Section 1.1 does not follow the current manuscript's literature-first opening. It runs case-first: symptom → where the plan comes from → the puzzle of two readings → candidate factor → known and unknown → what this study does. The bold run-in labels mark those steps for review only and are dropped in the manuscript. The manuscript itself is in Indonesian; this text is a structural and argumentative draft to translate from. Items marked **[TODO]** need a number or a source the author must supply.

---

This chapter sets out the background, problem formulation, research questions, objectives, significance, scope and limitations, and the structure of the report.

## 1.1 Background

**A plan that looked feasible.** In the second quarter of 2025, the teams managed by one Project Manager at Company XYZ, a digital wallet company (a pseudonym), released only about half of their planned features on schedule, against a management target of more than 80% (Appendix 1, N1-17). Many top-priority (P0) projects were left unfinished "even though, at planning, they seemed feasible" (N1-17). The unfinished work was carried over into the next quarter and added to the backlog (N1-18), and teams worked in excess of their budgeted capacity to catch up (N1-19). This account covers one Project Manager's teams in one quarter, so it signals a problem rather than measuring it; the PMP data described below give a wider view.

**Where the plan comes from.** XYZ organizes development work into quarterly OKR (objectives and key results) projects. Before a quarter starts, the Tech Lead and the QA Lead estimate each OKR project in person-days by expert judgment (Jørgensen, 2004), and the estimate is locked at the OKR Alignment meeting. This locked estimate, referred to here as the OKR project estimate, is the basis for the quarter's staffing allocation, and the company expects it to match what projects actually need (N1-20) without revision mid-quarter (N1-21). Process documents describe two later estimates, at the feasibility study and at task scheduling, but only the first is locked for allocation. XYZ's teams work in Indonesia, Singapore, and China, and the work of one project may be split across sites; for example, the back end may be built in China and the front end in Indonesia (N1-09). Project work and assignees are recorded in Jira, and PMP, an internal project management system built on Jira, records each project's estimate and actual effort.

**Two readings of the same plan.** Whether these plans are accurate depends on the level at which they are read. At team level they look nearly right: the Project Manager reports that average manpower usage ran above plan by more than 6% (N1-19), and in PMP the total actual effort of seven of the 12 teams with at least 10 projects stays within 25% of their total estimate. At project level the picture reverses. Here the *actual* of a project is the Actual Effort field in PMP, the effort scheduled on the project's Epics; XYZ keeps no timesheets, so this field is a proxy for consumed effort rather than a measure of it, a limitation examined before any analysis (Chapter 3). The *deviation* of a project is its actual relative to its estimate: positive when the actual exceeds the estimate (underestimation) and negative when it falls below (overestimation). A project *missed* its estimate when the deviation is 25% or more in either direction, the level at which estimation error becomes potentially problematic (Usman et al., 2015). Of the 1,398 completed OKR projects with complete records and at least two assignees between the third quarter of 2024 and the second quarter of 2026,¹ three in four missed their estimates, and more fell above their estimates (43.1%) than below them (32.3%). **[TODO: recompute on the 1,690 completed projects passing S1–S3, or keep the filter; and state the share of missed projects in the seven teams above.]** Overruns and underruns cancel out in team totals, and because XYZ monitors team averages (N1-19), project-level misses stay invisible. This is consistent with plans that look feasible at planning and are not delivered, although this study does not test the link between misses and release rate.

¹ Projects with a single assignee can only be single-site, so they cannot provide a basis for a comparison between single-site and cross-site projects (Herbsleb et al., 2001).

**Which projects miss?** The data do not yet say which projects miss or why, because estimates have never been compared with actuals at project level. In this setting one candidate stands out: cross-site team composition, meaning that a project is worked on by people from two or more sites. It is common, covering 445 of the 1,398 projects (31.8%) **[TODO: confirm or replace with the population-level share]**, almost all of which involve China, the site that also hosts most single-site projects. The Project Manager, who has about five years of experience managing cross-site projects (N1-01, N1-03), attributes the difficulty of calculating manpower partly to work spanning countries (N1-15) and recalls a project delayed by several days by communication problems (N1-08). The literature points the same way. Cross-site work takes longer and involves more people than comparable single-site work (Herbsleb et al., 2001), its coordination challenges bear directly on effort estimation (Britto et al., 2014), and communication overhead in distributed teams is one of the reasons for inaccurate estimates that should be accounted for in the estimate itself (Pasuksmit et al., 2024).

**What is known and what is not.** Estimates can be compared with actuals through two properties, correlation and consistency, once the proxy used for the actual has been checked (Tawosi et al., 2022), and such comparisons have been made on issue-level data from open-source projects (Ahmed, 2026; Tawosi et al., 2022). Expert estimators also need feedback on their accuracy to improve (Jørgensen, 2004). What is not known is how cross-site team composition relates to the observed deviation between estimates and actuals. The systematic review in Chapter 2 found no study published between 2021 and 2026 that measured it. Earlier evidence is thin: Herbsleb et al. (2001) measured duration rather than estimates, Britto et al. (2014) found that most studies of estimation in global software development did not report accuracy, and the larger underestimation that Usman et al. (2018) observed in multi-site work rested on six of 60 tasks and was not significant. The practical gap at XYZ and the gap in the literature are therefore the same gap.

**What this study does.** This study considers the association of cross-site team composition with the correlation and consistency of OKR project estimates at XYZ, at the project level where estimates are locked. *Correlation* indicates whether projects estimated as larger also turn out larger, which matters when estimates are used to rank and prioritize work. *Consistency* indicates how close actuals are to their estimates and in which direction they deviate, which matters when estimates are used to allocate capacity. The two are measured separately because different accuracy statistics capture different aspects of accuracy and can disagree (Kitchenham et al., 2001). The findings are then turned into feedback for OKR Alignment, where the estimates are made.

## 1.2 Problem Formulation

The problem was formulated from PMP data and from a problem-identification interview with a Project Manager (N1), whose transcript is given in Appendix 1. The formulation proceeds in three steps: the core problem (Section 1.2.1), its root cause (Section 1.2.2), and the resulting problem statement (Section 1.2.3).

### 1.2.1 Core Problem

Table 1.1 contrasts what XYZ expects from its estimates with what the data and the interview show.

**Table 1.1 Problem formulation**

| Expectation | Reality | Problem |
|---|---|---|
| The staffing allocation locked at quarterly planning matches what projects actually need (N1-20), without mid-quarter revision (N1-21). | Three in four OKR projects missed their estimates (PMP data), while team-level monitoring shows an average overrun of more than 6% (N1-19). P0 projects judged feasible at planning were not finished, and the release rate fell to about 50% against a target above 80% (N1-17). | OKR project estimates are inaccurate. |

### 1.2.2 Root Cause Analysis

The causes of the core problem were mapped with a mind map (Figure 1.1). Its first-level branches follow the themes of reasons for inaccurate effort estimates identified by Pasuksmit et al. (2024); each lower-level branch is a problem observed at XYZ, phrased as a problem and supported by interview or data evidence. Four of the five themes are used: information quality, team factors, estimation practice, and project management. The fifth theme, business influence, covers pressure to win bids and deadline pressure; the interview contains no evidence of either, and the release-rate target is a performance goal rather than pressure on the estimates themselves.

**Figure 1.1 Root cause analysis** (mind map; rendered from `karya-akhir/diagrams/analisis-akar-masalah.yaml`)

- **Core problem: OKR project estimates are inaccurate**
  - **Information quality** (Pasuksmit et al., 2024)
    - Projects are not yet mature when they enter the quarter (N1-15)
    - Changes to requirement documents are not always communicated (N1-10)
  - **Team factors** (Pasuksmit et al., 2024)
    - Knowledge is held by only one team or one person (N1-11)
    - Distance between sites reduces team cohesion (N1-13)
  - **Estimation practice** (Pasuksmit et al., 2024)
    - The figures locked at planning are too optimistic (N1-22)
      - Projects that miss their estimates are not visible (PMP data)
        - Monitoring relies only on average team manpower usage (N1-19)
  - **Project management** (Pasuksmit et al., 2024)
    - The manpower needs of cross-site projects are hard to calculate (N1-15)
      - The work of one project is split across several sites (N1-09)
        - Communication between sites is obstructed, delaying a project by several days (N1-08)
          - Technical discussions are dominated by Mandarin, so part of the context is lost (N1-06)
      - Cross-site coordination effort is not accounted for when estimates are locked
        - **Root cause: the deviation of actuals from estimates in cross-site projects has never been measured**

The first branch, information quality, covers estimates made on unclear or unstable information. Projects are often not yet mature when they enter the quarter (N1-15), and changes to requirement documents are not always communicated to everyone involved (N1-10). These correspond to the unclear and unstable information described by Pasuksmit et al. (2024).

The second branch, team factors, covers limited knowledge sharing and low cohesion. Some knowledge is held only by one team or one person (N1-11), and the Project Manager observes that distance reduces togetherness and empathy between sites (N1-13).

The third branch, estimation practice, covers how estimates are produced and reviewed. The figures locked at planning are optimistic (N1-22). Optimism persists because projects that miss their estimates are not visible: monitoring relies on average team manpower usage (N1-19), in which project-level misses cancel out (PMP data). Expert judgment does not become more accurate with experience unless estimators receive feedback on their accuracy (Jørgensen, 2004).

The fourth branch, project management, contains the root cause. Pasuksmit et al. (2024) identify communication overhead in distributed teams as a reason for inaccurate estimates and note that this extra communication effort should be taken into account in the estimate. At XYZ, the manpower needs of cross-site projects are hard to calculate (N1-15). The work of one project is split across sites (N1-09), communication obstacles have delayed a project by several days (N1-08), and technical discussions dominated by Mandarin cause part of the context to be lost (N1-06); time-zone differences were mentioned but described as minor (N1-07). This coordination effort is not accounted for when estimates are locked, and it cannot be, because the deviation of actuals from estimates in cross-site projects has never been measured. This is the root cause addressed by this study. It is reinforced by the monitoring problem in the third branch: because only team averages are monitored (N1-19), the deviation specific to cross-site projects never surfaces.

The other causes in Figure 1.1 contribute to the core problem but lie outside the scope of this study, because they concern requirement maturity, requirement communication, and team knowledge rather than how effort is accounted for in estimates. The root cause was chosen because it is supported by both interview and data evidence (N1-15, N1-19, PMP data), it can be measured with the PMP/Jira data the company already holds, and it can be acted on at OKR Alignment, where estimates are locked.

To check that the root cause does not depend on how the mind map is drawn, a 5 Whys analysis was traced from the core problem along a single causal path (Table 1.2).

**Table 1.2 5 Whys analysis**

| Level | Why? | Answer | Evidence |
|---|---|---|---|
| 1 | Why are OKR project estimates inaccurate? | The manpower needs of projects are hard to calculate at planning, especially when the work spans sites. | N1-15 |
| 2 | Why are they hard to calculate for cross-site projects? | The work of one project is split across sites, and communication between sites is obstructed to the point of delaying projects. | N1-09, N1-06, N1-08 |
| 3 | Why is this extra work not captured by the estimate? | Cross-site coordination effort is not accounted for when estimates are locked, and the locked figures are optimistic. | N1-22; Pasuksmit et al. (2024) |
| 4 | Why is that effort not accounted for? | Its size has never been visible, because monitoring relies only on average team manpower usage. | N1-19 |
| 5 | Why does the team average not reveal it? | Deviation has never been measured per project and separated by team composition, so overruns and underruns cancel out when summed per team. | PMP data |

The 5 Whys path reaches the same root cause as the mind map: the deviation of actuals from estimates in cross-site projects has never been measured. The analysis stops at the fifth level because the root cause is supported by evidence, lies within the company's control, and, if addressed, would prevent the problem from recurring. A further question, why deviation has never been measured, would lead to the absence of an evaluation step in the OKR process in general. That cause is broader than the cross-site theme of this study and would need documentary evidence not used here.

### 1.2.3 Problem Statement

OKR project estimates at XYZ are inaccurate, and the deviation of actuals from estimates in cross-site projects has never been measured. As a result, the coordination effort of cross-site work cannot be taken into account when estimates are locked at OKR Alignment, and the misses that follow stay hidden in team-level averages.

## 1.3 Research Questions

The research questions (RQs) are as follows.

1. How is cross-site team composition associated with the correlation and consistency of OKR project estimates at XYZ?
2. What recommendations can be made to improve effort estimation at XYZ based on that association?

RQ1 measures the root cause identified in Section 1.2.2. RQ2 follows up on RQ1 by turning its findings into recommendations for the point at which estimates are locked. The interviewee hoped for advanced prediction tools, including AI in PMP (Appendix 1, around N1-21); RQ2 is deliberately framed around what the RQ1 findings support rather than around a particular tool.

## 1.4 Research Objectives

The objectives of this study are as follows.

1. To analyze the association of cross-site team composition with the correlation and consistency of OKR project estimates, using historical PMP/Jira data.
2. To formulate recommendations for improving effort estimation practice at OKR Alignment, where estimates are made and locked, based on the findings of the first objective and on interviews.

## 1.5 Significance

**Theoretical.** The study provides industrial, project-level evidence on how cross-site team composition is associated with the correlation and consistency of effort estimates. Recent studies that compare estimates with actuals work at the level of individual issues in open-source projects and do not examine site composition (Ahmed, 2026; Tawosi et al., 2022).

**Practical.** The study produces recommendations for effort estimation practice at OKR Alignment, in the form of per-project feedback on estimates and actuals. The intended users are the Tech Leads and QA Leads who make and lock the estimates, and the Project Managers who allocate staff from them.

## 1.6 Scope and Limitations

The scope and limitations of this study are as follows.

1. The object of study is OKR projects at XYZ from the third quarter of 2024 to the second quarter of 2026, a single company.
2. Only the estimate locked at OKR Alignment is analyzed; the later estimates made at the feasibility study and at task scheduling are not.
3. Estimates and actuals cover developer and tester roles only; product and business roles are excluded because the actuals do not record them.
4. The actual is the Actual Effort field in PMP, a proxy for consumed effort, because the company keeps no timesheets.
5. Only completed projects with complete records and at least two assignees are analyzed.
6. Each person's site is their current team membership site, so moves between sites during the period are not observed. Most projects involve teams in China, so the comparison mainly reflects China-only projects versus projects that also involve another site.
7. The results describe associations, not cause and effect.
8. The problem was identified from a single interview whose original focus was global software development. Evidence on cross-site work is therefore richer than evidence on other causes; PMP data are used to corroborate the interview where possible.

## 1.7 Structure of the Report

This report consists of five chapters.

1. Chapter 1, Introduction, presents the background, problem formulation, research questions, objectives, significance, and scope and limitations.
2. Chapter 2, Literature Review, presents related theory, the systematic literature review, previous studies, and the theoretical framework.
3. Chapter 3, Research Methodology, presents the research design, research stages, and data collection and analysis methods.
4. Chapter 4, Results and Discussion, presents the analysis results and their discussion.
5. Chapter 5, Conclusions and Recommendations, answers the research questions and gives recommendations.

---

## Notes for the author (not part of the chapter)

1. **Numbers in Bab 1 come from the analysis sample.** The 1,398 projects, the 43.1%/32.3% split, and the 445 cross-site projects are from the sample after S1–S5. That is acceptable for descriptive figures, but a penguji may ask why Bab 1 uses a filter defined in Bab 3. Recomputing on the 1,690 projects that pass S1–S3 avoids the question.
2. **"Never measured" is now the root cause.** Its evidence is N1-19 and the PMP aggregation pattern. If the OKR process documents show no step that compares estimates with actuals, cite them as well; that is the strongest independent support.
3. **No Bab 4 results appear here.** The draft deliberately avoids P1/P2 findings, the Epic re-estimation results, and the assignee-count analysis, to keep the problem formulation independent of the results.
4. **Figure 1.1 depth.** The mind map has up to five levels under the project management branch. `build_diagrams.py` currently supports four (root, branch, group, leaf), so either extend the generator or collapse "communication obstructed" and "Mandarin" into one leaf.
5. **Terms to register in `consistency.yaml`:** deviation (deviasi), missed (meleset, ≥25%), underestimation/overestimation (estimasi terlalu rendah/tinggi, English in italics at first mention only).
6. **Removed from the current Bab 1:** the long opening on expert judgment, the morale/turnover consequences (N1-14, N1-16), the three identical rows of Table 1.1, the neutral nodes ("work is divided across sites", "estimates are expert judgment"), and the interview item in the scope.
7. **Why the background is case-first.** The current Bab 1 opens with general literature on effort estimation and expert judgment, then reaches the case. This draft opens with the symptom at XYZ and builds a puzzle (team averages say the plan is nearly right; project-level data say three in four projects miss) before bringing in literature. The literature then enters where it does work: to justify the candidate factor and to state the knowledge gap. Expert judgment keeps one citation in the paragraph on how plans are made; its detail stays in Bab 2. Check this against `gaya-ka-mti`: if the MTI pattern requires a general opening paragraph, add one or two sentences before "A plan that looked feasible", not more.
8. **Hedges kept on purpose.** The release-rate evidence is one PM's teams in one quarter, and the study does not test whether misses cause the low release rate. The background says so in two short clauses. Removing them would overstate the problem.
9. **Translation.** The Indonesian manuscript text should be produced from this draft through `penulis-naskah` (with `naskah-id` and `gaya-ka-mti`), and Figure 1.1 and Subbab 1.2 must change together so that Gate 2 passes.
