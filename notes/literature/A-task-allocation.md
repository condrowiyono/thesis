# Literature notes, Cluster A: Task allocation in GSD / distributed agile

Thesis lens: why actual effort departs from estimated effort on tasks and epics at ShopeePay. The setting is global software development (Indonesia, Singapore, Shenzhen) under a hybrid process that is neither Scrum nor pure waterfall. The data are an estimated-vs-actual effort export plus interviews with Tech Leads, Senior Engineers, Project Managers and Product Managers.

Source files: `/Users/condro/Personal/School/thesis/references/md/unclassified/` (Docling conversions, 2026-10-25).

Conventions:
- I report only what each paper says.
- A venue or DOI marked "not in file" means the converted Markdown does not state it.
- Where another paper in this cluster gives the bibliographic detail, I say which one.
- Section names are the headings as they appear in the converted file.

---

## 1. Alajrami, Gallina & Romanovsky (2018): Enabling GSD Task Allocation via Cloud-Based Software Processes

**Citation:** Alajrami, S., Gallina, B., Romanovsky, A. (2018). *Enabling GSD Task Allocation via Cloud-Based Software Processes.* Venue: not in file. The author block uses "(✉)" and the references are in Springer style, so it looks like a book chapter, but this is not stated. DOI: not in file.

**Conversion quality:** Mostly good, with three defects:
- In §3.1 the numbered list of the three extensions is scrambled ("1. Extending the process models Fig. 5 where…"; "3. Visualizing…" followed by "2. Once the GDM…").
- The figure order is shuffled.
- The text references a Fig. 6 that has no caption in the file.

**Earlier version:** A near-identical 2017 version (same abstract, sections, Table 1, demonstration example and conclusion) was removed from the workspace. Cite this 2018 version once its venue is confirmed from the PDF.

**Type & method:** Position/design paper that proposes a model and tool extension. It extends the authors' SDaaS cloud architecture and the EXE-SPEM process-modelling language so that the Global Distance Metric (GDM, from Noll & Beecham 2016) can be calculated semi-automatically. It is demonstrated on a single example process. There is no empirical evaluation.

**Context:**
- Demonstration: a safety-argument generation process split between a UK site and an India site.
- GDM example: Germany, Spain and UK (taken from Noll & Beecham).
- Process: model-driven, executable software processes (SPEM 2.0 based). Not agile-specific and not tied to any industry.

**Key findings:**
- In practice, task allocation to sites is "unsystematic" and rests on PMs' personal experience. Wrong allocations raise risk because "tasks have dependencies that are inherited by the distributed sites" (Abstract).
- Distance has three dimensions: geographic, temporal and cultural. The global distance is computed as D_global = √(D_geo² + D_temp² + D_cult²). Each dimension is the sum of practitioner-surveyed impact values (Table 1, §2.4).
- Table 1 impact values:
  - Temporal: 5-hour overlap = 0; 3–4 hours overlap = 3; 1–2 hours overlap = 4; no overlap = 4.
  - Cultural: uneven language skills = 3; East/West divide = 3; different national culture = 2; different organizational culture = 3.
  - Geographic: 1 (different building on the same campus) up to 4 (transcontinental or intercontinental flight).
- Geographic and temporal distance can be computed automatically from site data. Cultural distance is subjective, so each site must rate the others. Having a team member of the same nationality at another site can raise perceived trust and lower perceived language barriers (§2.4, §3.1).
- The PM's allocation decision trades off labour cost, availability, expertise and GDM. One response is to "reduce dependencies between two teams with high GDM value" (§3.1).
- In Related Work and Conclusion, the paper points to Lamersdorf & Münch's three-model approach (risk, optimisation and **effort overhead model**) as future integration.

**Relevance to plan-vs-actual effort discrepancy:** Indirect. The paper does not measure effort. It does give a construct (distance) that the literature links to communication and coordination overhead, and that overhead is a plausible source of effort not anticipated in an estimate. A thesis-side observation, not a claim of the paper: the ID, SG and Shenzhen sites have almost full time-zone overlap, so temporal distance in the GDM scheme would be low and cultural/language distance would dominate. Table 1 has no category for an overlap larger than 5 hours.

**Usable constructs/factors:**
- GDM's three dimensions and the factor list with impact values (§2.4, Table 1).
- The four cultural-distance items are usable as interview codes or a short per-site perception instrument: uneven language skills, East/West divide, different national culture, different organizational culture.
- Nearshoring and distance-minimisation tactics (§2.3).

**Methodological precedent:** The GDM's cultural component is collected by asking each site to rate its perceived distance toward every other site (§3.1, item 2). The perception is asymmetric. A pair-wise, per-site perception question could sit in the interview guide.

**Quotable lines:**
- "Wrong allocation decisions increase the project's risks as tasks have dependencies that are inherited by the distributed sites." (Abstract)
- "The larger the number, the larger the distance and consequently, the larger the differences and risks." (§3.1 The SDaaS Architecture Extension)

**Relevance score: 2/5.** It gives a citable distance construct and nothing empirical on effort. **Chapter:** Bab 2 theory (GSD distance dimensions).

---

## 2. Lamersdorf, Münch & Rombach (2009): A Survey on the State of the Practice in Distributed Software Development: Criteria for Task Allocation

**Citation:** Lamersdorf, A., Münch, J., Rombach, D. (2009). *A survey on the state of the practice in distributed software development: Criteria for task allocation.* Fourth IEEE International Conference on Global Software Engineering (ICGSE 2009), IEEE, pp. 41–50 (pages per the reference lists of #3 and #4). **DOI: 10.1109/ICGSE.2009.12** (in file, author-version header).

**Conversion quality:** Content is complete, with these defects:
- Many encoding artefacts: "!" line noise, Ò/Ó for quotes, Õ for apostrophes, Ñ/Ð for dashes.
- The table numbering in the text ("Table 2") does not match the labels ("TABLE III").
- The reference list is partly merged.
- Internal inconsistency in the paper itself (§III.B.1): it says "Twelve practitioners from eleven companies" and then "Out of the ten companies".

**Type & method:** Qualitative interview study.
- n = 12 practitioners from 11 companies.
- Interviews were semi-structured with a standardized questionnaire mixing closed and open questions. They were held in person or by phone; for phone interviews the questionnaire was emailed in advance.
- 10 interviews were recorded and transcribed verbatim; 2 were captured as notes.
- Analysis used NVivo and the constant comparison method (open and axial coding, following Seaman).
- It was preceded by a literature study of 26 publications, which produced 15 candidate criteria.

**Context:**
- Interviews took place in the US (9) and India (3). Companies were mostly US-based, plus one in Europe and one in India. All were medium or large (the smallest had about 900 employees).
- Domains: satellite, educational software, software services.
- Respondents were middle or senior managers (project, quality, product manager), plus a chief architect and a process analyst.
- Process model: not specified. The paper classifies GSD into outsourcing, standard (product) software and custom software.

**Key findings:**
- **GSD types change the criteria** (§IV.B):
  - Outsourcing: cost, established relationship, reliability, expertise, proximity to users, personal contacts (Table IV).
  - Standard software: expertise (5 of 5), proximity to market (3), labour cost (3), turnover rate (3), availability (2), strategic planning (2), plus single mentions of maturity, development quality, personal trust, product architecture, time differences, cultural differences, willingness at site (Table V).
  - Custom software: expertise (4), availability (4), proximity to client (4), labour cost (2), strategic, personal and political reasons (Table VI).
- **Availability can override expertise.** In one custom project a site was picked "because they were available". In a standard-software project, tasks went to a non-specialist site because the specialist team was busy and "fulfillment of the schedule had the highest priority" (§IV.B.3–4).
- **Cost** is the main reason to start GSD (9 of 12) but is seldom the dominant criterion inside a project. It acts as a strategic, site-level driver (§IV.C.1).
- **Distributed groups vs individuals.** Separated groups "immediately build stovepipes". Distributed individuals had fewer coordination problems (§IV.A.3).
- **Estimate reliability is itself a criterion.** Reliability "in the predictions and estimates of the contractor" was sometimes more important than cost (§IV.B.2).
- **Hidden extra work.**
  - Different quality standards across sites "caused a lot of extra work" (§IV.A.3).
  - Staff turnover meant new staff could take "several years to become productive" (§IV.B.1).
  - Requirements engineering placed in India failed and people were sent to the US (§IV.C.2).
- Projects failed when allocation rested on a single criterion, often cost, while cultural differences and turnover were neglected (§V).

**Relevance to plan-vs-actual effort discrepancy:** High as mechanism evidence.
- When work is allocated for availability or schedule rather than expertise, the person doing the work may not be the one the estimate assumed. That gives a direct hypothesis for effort overrun.
- Differences in quality standards and in working culture produce rework ("extra work").
- Turnover and onboarding lower productivity.
- The paper treats the reliability of estimates as something managers explicitly value. This supports framing estimate accuracy as a site or team attribute.

**Usable constructs/factors:**
- The full criteria lists in Tables IV–VI (§IV.B) can seed a coding frame.
- Coding categories (§III.C.2): Project management, Criteria for assignment, Problems (communication problems, lack of trust, cultural problems), plus special codes such as "granularity of the allocation".
- GSD type classification (Fig. 1, §IV.B.1). ShopeePay is in-house, closer to standard/product software.

**Methodological precedent:** Strong.
- The three-part questionnaire (§III.B.3) can be adapted:
  1. Respondent background (position, years in distributed development).
  2. Company GSD background (why distributed, why these sites, experiences).
  3. **Reconstruct one concrete allocation decision** ("Please describe the project", "What was your allocation decision?", "Why did you decide so?").
- For the thesis, part (3) maps onto asking interviewees to reconstruct a specific epic with a large estimate–actual gap.
- Also reusable: sending the guide in advance for remote interviews, verbatim transcription, and NVivo open and axial coding.
- Limitations the thesis should anticipate (§IV.D):
  - The meaning of "expertise" was ambiguous between technical skill and general capability.
  - Sampling by convenience.

**Quotable lines:**
- "It was mentioned that reliability in the predictions and estimates of the contractor was often a criterion, which was sometimes more important than costs." (§IV.B.2 Outsourcing)
- "Different quality standards led to misunderstandings and caused a lot of extra work." (§IV.A.3 General Experiences)
- "Many of the interviewed practitioners could also report on experiences of projects having failed because the task allocation focused too much on a single criterion (often the cost rate), while other criteria (e.g., cultural differences, turnover rate) were neglected." (§V Conclusion and Future Work)

**Relevance score: 4/5.** It is the closest methodological analogue (manager interviews about allocation decisions) and names concrete sources of extra work. **Chapter:** Bab 2 related work; Bab 3 method (interview design and coding); Bab 4/5 discussion.

---

## 3. Lamersdorf & Münch (2010): A Multi-Criteria Distribution Model for Global Software Development Projects

**Citation:** Lamersdorf, A., Münch, J. (2010). *A multi-criteria distribution model for global software development projects.* Journal of the Brazilian Computer Society, 16(2), pp. 97–115. The file header says "Original Paper … © The Brazilian Computer Society 2010" (received 18 Dec 2009, accepted 23 Apr 2010). The volume and pages come from Mahmood et al.'s reference list. DOI: not in file.

**Conversion quality:**
- Body text is complete.
- **Table 1** (criteria by type) has its columns jumbled.
- **Table 2** (comparison of 13 approaches against the requirements) is badly scrambled and unreadable.
- **Table 10** (coupling matrix) is scrambled.
- **Fig. 6, the final causal model with weights**, is not in the text and appears to be an image only, so the factor weights cannot be extracted.
- Reference [11] is missing from the list.

**Type & method:** Model and tool paper (TAMRI) with an empirical instantiation.
- The model adapts Bokhari's distributed-systems assignment algorithm, uses Bayesian networks for execution cost (task × site) and transmission cost (task-pair × site-pair), and runs a Monte-Carlo-like simulation to rank assignments.
- The causal model was built from a literature review (26 publications: 8 case studies, 14 empirical studies, 3 other; Table 3) and validated in interviews with 10 of the 12 practitioners from #2. Interviewees commented on each causal link and weighted the factors.
- It is demonstrated on a hypothetical scenario (sites A/B/C) and a replica of the Lucent scenario.

**Context:**
- Interview base as in #2 (US, India, Europe).
- Lucent scenario: Germany, UK, India (Lucent-owned) and India (contractor).
- Process: phase-based tasks (design, development, test, integration), decomposed after architecture definition. Not agile.

**Key findings:**
- **No company had a systematic allocation process.** It "was in all cases done based solely on the expertise and estimations of the involved decision makers". Many factors that cause problems, cultural differences especially, were not considered when allocating (§2.1).
- **Three-layer causal model** (Table 4, §5.1):
  - **Influencing factors**: labour costs, expertise and knowledge, local government, process maturity, IP security, available resources, physical distance, language difference, cultural difference, organizational difference, infrastructure distance, time shift, common working experiences, needed knowledge for task, coupling.
  - **Intermediate factors**: cost overhead, lack of trust, productivity, fit between needed and available knowledge, problems in communication, coordination and control.
  - **Goals**: cost, proximity to customer, time, quality, IP protection, staffing.
- **Distribution overhead is modelled as a percentage increase in task effort.** The transmission-cost BN outputs "relative increases of the execution costs (in percent)". The increase can be negative for follow-the-sun (§4.1).
- Interview corrections to the literature (§5.2):
  - Follow-the-sun only pays off with certain task types and very high process maturity.
  - Travel cost is negligible.
  - Resource utilization is a constraint, not a goal.
  - "Lack of trust" was dropped because interviewees interpreted it differently.
- Effort is treated as a **probability distribution, not a single number**. BNs give "a probabilistic distribution over ranges of values together with a median value" (§3.4).
- In the Lucent case, the evidence shows remote collaboration "significantly increases the amount of time needed for single work packages". Which assignment is "optimal" changes completely once factors beyond communication are added (§6.2).
- Weights were hard to elicit. Practitioners agreed strongly on only a few links; on the others their views varied widely (§5.2).

**Relevance to plan-vs-actual effort discrepancy:** High (theory). This paper gives the clearest causal mechanism in the cluster: allocation factors such as time shift, language, culture and coupling raise communication and coordination problems, which lower productivity, which raises effort and time. It explicitly separates baseline effort (execution cost) from **distribution overhead** (transmission cost as a % uplift). For the thesis, that suggests a decomposition: if estimates are made as if work were co-located, the observed actual − estimate gap may contain an unpriced overhead component. The paper also cites Madachy's COCOMO-II-based distributed cost model and a separate effort-overhead model (Münch & Lamersdorf 2009, ref [72]) as related estimation work.

**Usable constructs/factors:**
- Table 4 three-layer model (influencing, intermediate, goals; §5.1). It can serve directly as an a-priori coding frame and a causal diagram for Bab 2.
- REQ 1–4 requirements for systematic allocation (§2.2), especially REQ 1.4, "distributed overhead".
- Site characteristics (cost factor, proximity, staff capability, process maturity; Table 8) and site-pair dependencies (language difference, cultural difference, common experience, infrastructure link, time shift; Table 9).

**Methodological precedent:**
- **§7.2's nine-step process** maps well onto a mixed-methods case study:
  1. Collect lessons learned "by interviewing project managers or analyzing data from past projects".
  2. Derive causal relationships.
  3. Enhance the causal model in rounds of discussion with practitioners.
  4. Later steps: build the cost model, characterize the project, apply.
- Interview technique (§5.2): show the literature-derived model, then ask interviewees to comment on each relationship, weight the factors, and add or remove factors. This is usable as a member-checking or validation round with Tech Leads and PMs.

**Quotable lines:**
- "No company had a specific or systematic process of allocating work; it was in all cases done based solely on the expertise and estimations of the involved decision makers." (§2.1 Task allocation practices)
- "For the BN modeling the transmission costs, the levels of the output nodes describe relative increases of the execution costs (in percent)." (§4.1 Model overview)
- "They describe the impact of work distribution on the length of work intervals and conclude that remote collaboration significantly increases the amount of time needed for single work packages [70]." (§6.2 The Lucent scenario)

**Relevance score: 4/5.** It is the strongest theoretical bridge from allocation factors to effort overhead. The empirical base is small, and the key figure (Fig. 6) is not in the converted text, so check the PDF. **Chapter:** Bab 2 theory (causal model); Bab 3 method (model-validation interviews); Bab 4/5 discussion.

---

## 4. Lin (2013): Context-Aware Task Allocation for Distributed Agile Team

**Citation:** Lin, J. (2013). *Context-aware task allocation for distributed agile team.* Venue: not in file. The 4-page format, single doctoral author and "My doctoral thesis…" wording indicate a doctoral-symposium paper. Nundlall & Nagowah (#6, ref [4]) cite it as 2013 28th IEEE/ACM International Conference on Automated Software Engineering (ASE), pp. 758–761, doi:10.1109/ASE.2013.6693151 (DOI from #6, not from this file).

**Conversion quality:**
- Prose is complete.
- **Equations (1)–(7) are partly garbled**, with stray words ("mement", "phase", "confid") merged into the LaTeX. Eq. (5) is duplicated and corrupted.
- Fig. 1 (task delay % and confidence variance per team) and Fig. 2 (simulation) are images only, so **no numeric results are in the text**.

**Type & method:**
- Preliminary field study: 20 student teams, 122 students, 8 weeks, 726 tasks.
- Problem formulation as a distributed constraint optimisation problem (DCOP).
- SMART algorithm with a multi-agent simulation: 20–160 agents, 500–5000 tasks over 100 days, 10 repetitions, compared against accept-when-requested (AWR).

**Context:**
- Beihang University, China (author at NTU Singapore). Undergraduate course project. Teams were "distributed" because they had no common venue.
- Process: Scrum with one-week sprints and Planning Poker.

**Key findings:**
- **Task-level estimate and actual data were collected.**
  - Students self-reported per task: difficulty (10-point), confidence index (10-point) and expected days.
  - Timeliness "relative to the expected time" was evaluated at the next sprint planning (§III).
- Teams fell into three allocation strategies by variance of tasks per capita (§III):
  - Type I, equality-based (variance < 1).
  - Type II, mixed (variance 1–5).
  - Type III, competence-based (variance > 5).
- The allocation strategy "has significant implications" for each team's percentage of delayed tasks and produces "significant turbulence" in the team confidence index (§III; Fig. 1). The text gives no statistical test or numbers.
- Agile pull-based allocation "heavily depends on the experience of the users" and does not guarantee efficient use of the team (Abstract).
- Simulation: under AWR, highly competent members build long backlogs while others idle. SMART keeps queues balanced and gives higher global utility across all team sizes and compositions (§VI.B).
- Allocation must weigh quality (give tasks to the most competent) against timeliness (give tasks to the least loaded) (§IV).

**Relevance to plan-vs-actual effort discrepancy:** Direct, but in a student context. This is the only paper in the cluster that links an **allocation pattern to deviation from expected task duration** using task-level estimated-vs-actual data. The mechanism (overloading competent people creates queues, so tasks are delayed against estimate) is a testable hypothesis on the ShopeePay export, for example deviation versus assignee load or concentration.

**Usable constructs/factors:**
- Developer-context variables: morale/confidence M, competence per task type C, effort capacity E_max, task queue Q (§IV).
- Task properties: priority p, utility u, expected effort e (§IV).
- Allocation-strategy typology by variance of tasks per person (§III).

**Methodological precedent:**
- Quantitative design: log the estimate (expected days, difficulty, confidence) at planning, evaluate actual timeliness at the next planning event, then group teams by allocation pattern and compare delay rates (§III).
- The paper plans to triangulate quality via self-report, peer evaluation and product-owner review. The idea of multi-source assessment is reusable.

**Quotable lines:**
- "In the following sprint planning meeting, the timeliness of their completion relative to the expected time is evaluated by the members of each team together." (§III Preliminary Investigation)
- "From the data we can observe that the strategy an agile team uses to allocate tasks has significant implications for its task completion rate, accordingly results in significant turbulence for the team confidence index shown in Fig. 1(b)." (§III Preliminary Investigation)

**Relevance score: 3/5.** It is the only estimate-vs-actual-at-task-level precedent here. The weaknesses are a student sample, Scrum, results not quantified in text, and a 4-page preliminary paper. **Chapter:** Bab 2 related work; Bab 3 method (quantitative operationalisation idea).

---

## 5. Mahmood, Anwer, Niazi, Alshayeb & Richardson (2017): Key Factors that Influence Task Allocation in Global Software Development

**Citation:** Mahmood, S., Anwer, S., Niazi, M., Alshayeb, M., Richardson, I. (2017). *Key factors that influence task allocation in global software development.* Information and Software Technology (Elsevier). Received 27 Apr 2016, accepted 28 Jun 2017, available online 5 Jul 2017. DOI: not in file. The reference links carry Elsevier PII S0950-5849(17)30447-0, which is not a DOI.

**Conversion quality:**
- Main text and Tables 1–16 are complete.
- Appendix E (questionnaire) is OCR-garbled ("Cliest", "Vetskor matarity").
- Appendix F (participants) has merged rows.
- **Internal inconsistencies in the paper itself:**
  - §3.1.2 announces 9 quality criteria but Table 2 lists 8.
  - Table 12's SLR frequencies differ from Table 4 for local government regulations (6 vs 5) and requirements stability (5 vs 2).
  - §4.2.3 claims resource cost, task dependency and task size are significant in the client/vendor test, but Table 9 shows p > 0.05 for those. This looks like a copy error from §4.3.
  - "10 different countries" is claimed but only 7 are listed.
  - Table 15 has no RQ3 row.

**Type & method:** SLR plus questionnaire survey.
- SLR: 1,866 hits → 57 → 31 primary studies after quality assessment (≥50%). Grounded-theory-style coding produced 25 factors, grouped into 12. Inter-rater Kendall's W = 0.87 and 0.82.
- Survey: **n = 62** practitioners with more than 5 years of GSD management experience. 4-point agreement scale, open-ended item, pilot with 5 engineers, snowball sampling via LinkedIn.
- Analysis: frequency analysis, chi-square (client vs vendor; centralized vs decentralized PM structure), independent t-test (SLR vs survey).

**Context:**
- Respondents from Australia, India, Ireland, Malaysia, Saudi Arabia, UK and USA.
- Roles: project managers, team leaders, development managers, requirements managers, development leads.
- Systems: business, data processing, financial, e-governance, telecom, embedded.
- Process model not specified.
- PM structure: **centralized** (team members report to the PM) vs **distributed/decentralized** (team members report to local coordinators, who report to the PM) (§2.1, Figs. 1–2).

**Key findings:**
- **Twelve factors** with SLR frequency out of 31 papers (Table 4):

  | Factor | Papers | % |
  |---|---|---|
  | Site technical expertise | 21 | 68 |
  | Time zone difference | 19 | 61 |
  | Resource cost | 14 | 45 |
  | Task dependency | 13 | 42 |
  | Vendor reliability | 13 | 42 |
  | Task size | 10 | 32 |
  | Vendor maturity | 8 | 26 |
  | Geographic distance | 6 | 19 |
  | Local government regulations | 5 | 16 |
  | Requirements stability | 2 | 6 |
  | Product architecture | 1 | 3 |
  | IP ownership | 1 | 3 |

- **Survey positive agreement** (Table 8): expertise 98%, task dependency 96%, **requirements stability 96%**, time zone 95%, resource cost 93%. Practitioners ranked **task dependency #1** by "strongly agree" (Table 12).
- **Effort mechanisms from the paper** (§4.1):
  - Time shift "increases communication and coordination problems which cause increases in delays and overall effort", and night shifts lower motivation and productivity.
  - Task dependency increases development time and wastes resources while waiting.
  - Requirements change "ultimately impacts overall effort overhead".
- **PM structure matters** (Table 11, §4.3):
  - Resource cost (p = 0.015) and task dependency (p = 0.042) matter more under a centralized structure.
  - Task size (p = 0.025) matters more under a decentralized structure.
- Organisation size (Table 10): large organisations had six significant factors, including task size, time zone and requirements stability.
- Survey respondents tied the factors to three objectives (§4.2.2):
  - Quality: expertise, vendor reliability, maturity, requirements stability, architecture.
  - Cost: resource cost, IP, regulations.
  - Time: time zone, task size, dependency, distance.
- Practical recommendations (§5):
  - Never allocate on a single factor.
  - **Cluster inter-dependent tasks into one site.**
  - Use schedules that can absorb delays.

**Relevance to plan-vs-actual effort discrepancy:** High. Three of the top-ranked factors are explicitly tied by the paper to delay or effort overhead: time zone, task dependency and requirements stability. Requirements stability is especially relevant because Product Managers are among the interviewees. The centralized-vs-decentralized structure split is a useful lens for a hybrid process, since ShopeePay may combine a central PM with local Tech Leads.

**Usable constructs/factors:**
- The 12-factor taxonomy with sub-categories (Table 4; Appendix A), for example vendor reliability = past experience or rating, and site expertise = awareness of site expertise.
- The objective mapping: quality, cost, time (§4.2.2).
- Project-structure typology: centralized vs distributed (§2.1).

**Methodological precedent:**
- Questionnaire design (§3.2, Appendix E): demographics, project structure, a factor list rated on 4 points, and an open "how do factors interact?" question. This could become a short pre-interview survey for the 4 respondent roles.
- Subgroup comparison with chi-square (role, site, or structure).
- Respondent roles closely match the thesis's (PMs, team leads, dev managers, requirements managers).
- Threats-to-validity handling (§5): snowball sampling, pilot, and author availability to clarify items.

**Quotable lines:**
- "On the other hand, time shift between sites increases communication and coordination problems which cause increases in delays and overall effort [31] and also time zone difference may necessitate night shifts which decrease employee motivation and ultimately decrease productivity [37] ." (§4.1 Systematic literature review findings)
- "Lamersdorf et al. [27] discusses it as a "degree of change in the requirements during the project" which ultimately impacts overall effort overhead." (§4.1 Systematic literature review findings)
- "I have seen companies that failed with their GSD adoption due to ignoring dependencies between different work units and only considering low cost as their decision factor. My strategy is to cluster inter-dependent tasks as work packages and assign them to one team or site." (§4.2.1 Results, respondent quote, Team Leader)

**Relevance score: 4/5.** It is the best consolidated factor list with practitioner weighting and explicit effort links. The method is solid but the paper has internal reporting errors (verify against the PDF before citing numbers). **Chapter:** Bab 2 theory/related work; Bab 3 method (instrument and roles); Bab 4/5 discussion.

---

## 6. Nundlall & Nagowah (2022): Task Allocation and Coordination Process in Distributed Agile Software Development: An Ontology Based Approach

**Citation:** Nundlall, C., Nagowah, S. D. (2022). *Task allocation and coordination process in distributed agile software development: an ontology based approach.* Springer Nature journal. The journal name is not in the file. Accepted 9 Apr 2022, published online 10 May 2022. DOI: not in file.

**Conversion quality:**
- Body is complete, with these defects:
- **The survey sub-section heading (3.1.2) is missing.** The survey text is merged into 3.1.1.
- **Survey results (Figs. 3–4) are images only**, so the factor ranking scores are not in the text.
- Table 1 and Table 4 (ORSD) are merged and garbled.
- The SWRL listings have OCR typos.
- Figs. 6, 8, 9, 11, 12 are referenced but have no captions in the file.

**Type & method:** Ontology engineering (NeOn methodology, OWL in Protégé, SWRL rules, SPARQL competency queries, Pellet reasoner).
- The knowledge base comes from the authors' earlier SLR [35] and a **survey of 25 agile practitioners** [36], which ranked factors (weights 6 down to 1, summed) and picked the dependencies they consider.
- Expert evaluation: **n = 10** (product owner, scrum master, lead/senior/junior engineers, developers).
- Size: 62 classes, 41 properties, 62 individuals.

**Context:**
- Global and generic. The motivation scenario "Vinci Ltd." spans France, England, Germany, Russia and India.
- University of Mauritius authors.
- Process: distributed agile (Scrum roles, OntoAgile stages).

**Key findings:**
- **Allocation by the PM alone causes inaccurate estimates.** The paper cites Masood et al. 2020: "Frustration among team members, lack of motivation, low quality and inaccurate estimates are the issues that result from task allocation performed by solely the project manager" (§1).
- **Practice gap.** Practitioners consider only a few of the literature's factors, and "this resulted in project failures, communication and coordination issues and project delays" (§3.1.1, survey paragraph).
- **27 factors** (Table 2), ordered by literature frequency, grouped as people, site, task, project and agile characteristics. Examples: expertise, technical ability, personnel availability, PM maturity, team maturity, task site specificity, labour cost, workload at site, working time, cultural differences, team willingness, communication, coordination, task size, task deadline, **effort**, product architecture, transparency, documentation, language fluency.
- **8 dependencies** (Table 3): people, requirements, activity, task, technical aspects, expertise, resources, sites. They are modelled as knowledge (competence, requirements), process (user stories, activities) and resource (personnel, technical) dependencies (§3.4 B).
- Rework and plan churn (§1):
  - "Lack of documentation in distributed setting can cause rework and waste of time".
  - Poor planning or requirement gathering "gives rise to changes in current plan, increasing backlog, which has to be reprioritized".
  - Waiting for a person, or delayed predecessor activities, delays progress (§3.4 B).
- SWRL Rule 1 assigns a task only if the person's backlog effort plus the required effort stays below maximum productivity, i.e. a capacity check. Rule 3 infers "willingness" from applied effort being below required effort, combined with on-time delivery and reputation (§3.6).

**Relevance to plan-vs-actual effort discrepancy:** Medium-high on mechanism.
- It is the only paper in the cluster that **explicitly links who allocates to estimate accuracy**: PM-only allocation leads to inaccurate estimates (a secondary citation of Masood et al.). This maps onto the thesis's "estimates made by people who don't do the work" hypothesis.
- Requirements, process and resource dependencies, plus missing documentation, are named sources of delay and rework.
- Rules 1 and 3 operationalise applied effort vs required effort, the same contrast as the thesis's export.

**Usable constructs/factors:**
- Table 2 factors and Table 3 dependencies (§3.1.1). Good for a deductive coding scheme.
- The knowledge/process/resource dependency typology (§3.4 B), building on Strode & Huff.
- Data-dictionary definitions (Table 5), for example "Workload at site", "Task deadline", "Effort", "Enough Documentation".

**Methodological precedent:**
- A practitioner survey that ranks literature-derived factors (weighted sum) and asks which dependencies respondents actually consider, i.e. a literature-vs-practice gap check (§3.1.1).
- Expert evaluation with role-diverse respondents (Table 8).
- Competency questions are a useful way to state what the thesis data must be able to answer.

**Quotable lines:**
- "Frustration among team members, lack of motivation, low quality and inaccurate estimates are the issues that result from task allocation performed by solely the project manager [8]." (§1 Introduction)
- "Lack of documentation in distributed setting can cause rework and waste of time [14]." (§1 Introduction)
- "It was found that though literature highlights a number of factors influencing task allocation process in distributed agile environment, organizations considered only a few." (§3.1.1 Literature review, survey paragraph)

**Relevance score: 3/5.** It has useful factor and dependency taxonomies and one direct estimator-vs-doer claim (secondary). The weaknesses: agile-only, an ontology contribution, small samples, and survey numbers that are not in the text. Follow up Masood, Hoda & Blincoe (2020) for the primary evidence. **Chapter:** Bab 2 related work; Bab 4/5 discussion.

---

## 7. Ijaz, Aslam, AlSanad, Aslam, Ullah & ullah (2022): A Critique on Task Allocation Processes in Distributed Agile Software Development

**Citation:** Ijaz, F., Aslam, W., AlSanad, A. A., Aslam, Z., Ullah, I., ullah, F. (2022). *A Critique on Task Allocation Processes in Distributed Agile Software Development.* Scientific Programming (Hindawi), vol. 2022, Article ID 8312253, 19 pp. **DOI: 10.1155/2022/8312253** (in file).

**Conversion quality:**
- Body is complete, with these defects:
- The "Th" ligature was lost throughout (",e", ",is", "eory").
- Some section numbers are lost (2.1.8 and 2.2.9 appear as "eory").
- **Table 1 (evaluation of ~26 works against the process activities) is unreadable.**
- Wiley download banners are interleaved in the text.

**Citation anomaly worth knowing:** refs [31]–[33] in the paper's list are unrelated works (a signcryption scheme, an IoT access-control scheme, trust in renewable energy). Yet the text cites them for virtual-team trust surveys, a grounded theory on tools, and a DSD task allocation strategy (§2.1.7–2.1.9). Cite this paper's secondary claims with care.

**Type & method:** Literature-based critique and classification. No search protocol, so it is not a formal SLR. Prior works are classified by setup (DSD, ASD, DASD) and by type (model, method, framework, algorithm, case study, etc.). The paper then proposes a **three-phase task allocation process** and evaluates prior works against it.

**Context:** Literature-wide. Pakistan, Saudi Arabia and Afghanistan authors. Process focus is distributed agile (Scrum), with DSD and ASD literature included.

**Key findings:**
- **Process model** (§3):
  - Phase 1, high-level: define objectives, identify tasks, capabilities, roles, factors, dependencies, challenges and risks.
  - Phase 2, low-level: task requirements, categories of capabilities, factors and dependencies, resolve dependencies, risks with recommendations.
  - Phase 3: task-to-member allocation.
  - No prior work covers all activities (§4).
- **Eight factor categories** with itemised factors (§3.2.3): project, individual, site, task, agile, team, environment, technology. Examples: task complexity, task novelty, task familiarity, required skills, workload at site, **type of development methodology**, communication and coordination overhead, number of sites.
- **Dependency taxonomy** (§3.2.4):
  - Basic: flow, fit, sharing.
  - Component.
  - Software: syntactic, logical.
  - Work: workflow, coordination-requirements.
  - Inter-task: pooled, sequential, reciprocal, team.
  - Agile: information, process, resource.
  - DSD: geographical, temporal, cultural, technical, knowledge, organizational.
- Coordination and overruns:
  - "DSD teams … may take 2.5 times longer to complete tasks than collocated teams" (§1).
  - "Unsatisfactory coordination between distributed teams is the source of cost and time overruns" (§3.1.5).
- **Challenges directly relevant to estimation** (§3.2.6) include:
  - "inefficient cost and effort estimation", "overly optimistic schedules", "estimating the stories as a team", "unplanned requirements/risks and decreased predictability".
  - "progress being blocked or postponed when waiting for resources and information", "rework due to more risk of misunderstanding", "testing becoming a bottleneck".
  - Late top-level design and incomplete requirements cause "waste of resources and time".
- It notes that a "hybrid approach (with agile and plan driven methods)" to architecture helps manage dependencies (§2.2.6, §3.2.6). This is a rare mention of hybrid process in the cluster.

**Relevance to plan-vs-actual effort discrepancy:** Medium. It is broad rather than deep. It catalogues many mechanisms (coordination overruns, blocked waiting time, misunderstanding-driven rework, decreased predictability, optimistic schedules), and the allocation decision is described as taken "by the project manager or Scrum master". Most claims are secondary.

**Usable constructs/factors:**
- The eight factor categories (§3.2.3) and the dependency taxonomy (§3.2.4). The richest coding vocabulary in the cluster, especially the inter-task dependency types for explaining epic-level overruns.
- Technical and non-technical capability categories (§3.2.2).
- Risks with a direct impact on task allocation (§3.2.6 (4)): lack of transparency in task management, insufficient shared task knowledge, lack of task planning and tracking, unresolved task dependencies, inability to find architectural dependencies.

**Methodological precedent:** Limited. The structured phase model could frame an interview walk-through: "how was this epic decomposed, who identified dependencies, who allocated?" The paper also points to useful primary sources it summarises:
- Smith et al. 2001 on task assignment patterns improving effort-estimation accuracy (ref [79]).
- A DASD effort-estimation model with risk (ref [60]).
- Masood et al. on self-assignment (ref [53]).
- Sablis et al. on team-external coordination (ref [65]).
- Strode's dependency taxonomy (ref [54]).

**Quotable lines:**
- "Normally, DSD teams have coordination issues due to which they may take 2.5 times longer to complete tasks than collocated teams." (§1 Introduction)
- "Unsatisfactory coordination between distributed teams is the source of cost and time overruns as well as reduced quality." (§3.1.5 Dependency Identification)
- "Task allocation is performed based on the ability and availability; that decision is taken by the project manager or Scrum master [7]." (§1 Introduction)

**Relevance score: 3/5.** It has the best taxonomy breadth and pointers to estimation-related primaries. The method is weak and there are citation anomalies, so verify the primary sources before citing claims such as "2.5 times longer". **Chapter:** Bab 2 theory (dependency and factor taxonomies); Bab 4/5 discussion.

---

## 8. Ruano-Mayoral, Colomo-Palacios, Fernández-González & García-Crespo (2011): Towards a Framework for Work Package Allocation for GSD

**Citation:** Ruano-Mayoral, M., Colomo-Palacios, R., Fernández-González, J. M., García-Crespo, Á. (2011). *Towards a framework for work package allocation for GSD.* Venue: not in file. Mahmood et al. (#5, Appendix B, A26) list it as OTM 2011 Workshops, pp. 200–207. A fuller version is cited by #5 (A16) and #7 (ref [20]) as *Methodological framework for the allocation of work packages in global software development*, J. Softw. Evol. Process 26(5), 476–487, 2014. DOI: not in file.

**Conversion quality:** **Partly garbled.** The end of §2 and the start of §3/§3.1 are two-column text merged mid-word, for example "T framework is based on the u a set of standard assessm approach…" and "Phase 1 comprehends th main steps. The first one allocation of resources in G point approach". The gist of §3.1 can be reconstructed, but some sentences are unreliable. The rest is clean.

**Type & method:** Work-in-progress framework proposal, with no results yet.
- **Phase 1**:
  - Step 1 defines factors through a literature study, then a **focus group** of experts, then a final factor list.
  - Step 2 sets one metric per factor through a literature study and then a **Delphi study**.
- **Phase 2** customises the framework per project: factors are weighted through **interviews** with the participants, measured, and the WP-Locate tool ranks the possible allocations.

**Context:**
- Spain (EgeoIT, Universidad Carlos III de Madrid).
- Testing environment: the Eureka E! 6244 PROPS-Tour project (tourism ICT platform), with four partners from two European countries and possible subcontracting.
- Process: **ESA PSS-05-0 standard**, i.e. a plan-driven, tasks-into-work-packages structure. Not agile.

**Key findings:**
- Task allocation was "traditionally driven by resource competency and availability". GSD adds time-zone, cost and cultural complexity (Abstract, §2).
- Initial factor list, adopted from Lamersdorf et al. 2009 (§3.2): cost, time, temporal distance, geographic distance, cultural distance, size, economic situation, customer proximity, collaboration history, strategic considerations, software development maturity, HR management maturity, trust, competency.
- Proposes assessing **competency at both individual and organisational level** and matching required to available competences per work package (§3.2).
- Proposes **Hofstede's five dimensions** for cultural difference: power distance, individualism/collectivism, masculinity/femininity, uncertainty avoidance, long/short-term orientation. The authors argue cultural factors "are not properly included in decision making processes" (§3.2).
- WP-Locate stores project requisites (for example, round-the-clock need), work-package competency needs and interactions, and partners' competency levels (§3.1).

**Relevance to plan-vs-actual effort discrepancy:** Low to indirect. There is no effort data. The competency-match idea (required vs available competence per work package) is a plausible variable for explaining overruns, and the setting is plan-driven, which is closer to ShopeePay's non-Scrum process than the agile papers.

**Usable constructs/factors:**
- The 14-factor list (§3.2).
- Hofstede's five dimensions (§3.2), relevant for ID–SG–CN differences. The paper only proposes them; it does not apply them.
- Individual vs organisational competency (§3.2).

**Methodological precedent:**
- Literature, then focus group, then Delphi to derive and operationalise factors (§3.1).
- **Per-project factor weighting through interviews** (Phase 2, Step 1).

**Quotable lines:**
- "Task allocation was traditionally driven by resource competency and availability but GSD introduces new complexities to this process including time-zones differences, costs and cultural differences." (Abstract)
- "In complex projects where many partners and work-packages are involved, different configurations cannot be handled without the help of an automated tool." (§3.1 Framework Construction Process)

**Relevance score: 2/5.** An early proposal with no findings, but it is plan-driven and contributes the Hofstede suggestion. If needed, cite the 2014 journal version instead. **Chapter:** Bab 2 related work (brief).

---

## Group synthesis

### What this cluster contributes to the thesis

1. **A vocabulary and causal logic linking "how work is distributed across sites" to "extra effort".**
   - The strongest pieces are Lamersdorf & Münch's three-layer model (#3): influencing factors, then intermediate factors (communication/coordination problems, productivity, cost overhead), then goals (time, cost, quality).
   - That model treats distribution overhead as a **percentage uplift on baseline effort**.
   - Mahmood et al. (#5) give the empirical backing. Time-zone difference, task dependency and requirements instability are each explicitly tied to delay or effort overhead.
   - For Bab 2, this frame says actual − estimate can contain a GSD overhead component that co-located estimating would not price in.
2. **Evidence that allocation (and estimation) is informal and decided by managers.**
   - #1: allocation rests on PMs' personal experience.
   - #2/#3: "based solely on the expertise and estimations of the involved decision makers".
   - #7: allocation decided by the PM or Scrum master.
   - #6: PM-only allocation leads to inaccurate estimates (secondary citation of Masood et al. 2020).
   - Together these support an interview theme on *who estimates vs who executes*.
3. **Concrete mechanisms that are good interview probes:**
   - allocation by availability or schedule rather than expertise (#2)
   - differing quality standards causing "extra work" (#2)
   - turnover and onboarding productivity (#2)
   - overloading competent people, creating queues and delays (#4)
   - waiting on dependencies, people or information (#6, #7)
   - misunderstanding-driven rework and missing documentation (#6, #7)
   - requirements churn (#5, #6)
4. **Method precedents for the mixed-methods design:**
   - Interview design: #2's "reconstruct one concrete allocation decision" interview, and #3's model-validation interviews and nine-step organisation-specific process (§7.2).
   - Questionnaire and roles: #5's factor-rating questionnaire, subgroup chi-square, and respondent roles (PM, team lead, dev manager, requirements manager).
   - Quantitative operationalisation: #4's task-level design (record expected days at planning, judge actual timeliness at the next planning, compare by allocation pattern).
5. **Ready-made coding frames:**
   - #5 Table 4 (12 factors)
   - #3 Table 4 (15 influencing and 6 intermediate factors)
   - #6 Tables 2–3 (27 factors, 8 dependencies)
   - #7 §3.2.3–3.2.4 (8 factor categories, dependency taxonomy)
   - #1 Table 1 (GDM distance items)
   - #8 (Hofstede dimensions)

### Recurring factors across papers (frequency count)

My coding, counting the 8 works. A factor counts when the paper names it as an allocation criterion or influencing factor. Mentions only in passing or in related work are excluded.

| Factor | Count (of 8) | Papers |
|---|---|---|
| Expertise / skills / competence | 8 | #1, #2, #3, #4, #5, #6, #7, #8 |
| Labour / resource cost | 7 | #1, #2, #3, #5, #6, #7, #8 |
| Time-zone / temporal distance (working time) | 7 | #1, #2, #3, #5, #6, #7, #8 |
| Availability / workload / capacity | 7 | #1, #2, #3, #4, #6, #7, #8 |
| Geographic distance / site location / region | 6 | #1, #3, #5, #6, #7, #8 |
| Reliability / trust / collaboration history | 6 | #2, #3 (common experience), #5, #6 (teamwork reputation), #7, #8 |
| Task dependency / coupling / product architecture | 6 | #1, #2, #3, #5, #6, #7 |
| Cultural differences | 6 | #1, #2, #3, #6, #7, #8 |
| Site / process / team / PM maturity | 6 | #2, #3, #5, #6, #7, #8 |
| Language difference / fluency | 4 | #1, #3, #6, #7 |
| Proximity to customer / market | 5 | #2, #3, #6, #7, #8 |
| Task size / effort | 5 | #4, #5, #6, #7, #8 |
| Requirements stability / documentation | 3 | #5, #6, #7 |
| Turnover | 1 as a criterion | #2 |

Communication/coordination overhead is named as the *mechanism* through which these factors hurt outcomes in 6 of 8 works (#1, #2, #3, #5, #6, #7). It never appears as an allocation criterion in its own right.

### What the cluster does NOT cover that the thesis needs

1. **Industrial plan-vs-actual effort data.**
   - No paper analyses estimated vs actual effort from a real company.
   - #4 has task-level expected vs actual, but for students and with no numbers in the text.
   - #3 models overhead hypothetically.
   - None treats the *estimate* as the dependent variable, or examines estimation bias, the estimation technique, or who produced the estimate.
   - Pair this cluster with effort-estimation literature. Jørgensen 2014 and Usman & Britto 2016 are in the same folder.
2. **Hybrid process.** The papers are either process-agnostic or plan-driven GSD (#1–#3, #5, #8) or agile/Scrum (#4, #6, #7). None studies a hybrid PM/development model. Only #7 mentions a hybrid architecture approach in passing, and #5's centralized vs decentralized PM structure is the closest lens.
3. **Intra-Asia, captive, fintech context.**
   - Most samples are US/Europe–India, often client–vendor or outsourcing. #5 includes Malaysia but does not analyse it separately.
   - Nothing covers in-house sites within one corporate group (ID–SG–CN), Chinese and Indonesian working cultures, or a fintech/e-wallet domain with regulatory constraints. #5's "local government regulations" factor is a generic hook.
4. **Small time-zone gaps.** The literature's temporal-distance argument (follow-the-sun, night shifts, overlap bands) assumes large offsets. With 0–1 hour difference, language, culture and organisational factors are likely the live distance dimensions. No paper studies this.
5. **Granularity and roll-up.** There is no treatment of task vs epic level, how deviations aggregate from tasks to epics, re-estimation, scope change during an epic, or how the PM vs Product Manager roles shape estimates. #2 has only a "granularity of the allocation" code.
6. **Organisational history.** Nothing on a business unit separating from a parent (ShopeePay from Shopee) and inheriting sites, teams or processes. #2's "historically driven" site establishment is the only touchpoint.
7. **Rework measurement.** Rework is asserted (#2, #6, #7) but never measured or separated from the original estimate.
