# Literature notes, cluster C: teams, culture, leadership and collaboration

Thesis lens: a mixed-methods case study at ShopeePay on the gap between estimated and actual effort per task and epic. The engineering teams sit in Indonesia, Singapore and Shenzhen, and the methodology is a hybrid (neither Scrum nor full waterfall). The data are an export of estimated vs actual effort plus interviews with Tech Leads, Senior Engineers, PMs and Product Managers.

Source folder: `/Users/condro/Personal/School/thesis/references/md/unclassified/`. All files were read in full. Page numbers are given only where the converted text prints them. "DOI not in converted text" means that no DOI for the paper itself appears in the Markdown. DOIs in the reference lists were ignored.

Papers are ordered from most to least relevant.

---

## 1. Wang, Wu and Gao (2025): Embarking on cross-cultural team endeavors: unveiling challenges and coordination mechanisms

- **Citation:** Wang, Y., Wu, R. and Gao, L. (2025). "Embarking on cross-cultural team endeavors: unveiling challenges and coordination mechanisms." *Nankai Business Review International*, Vol. 16 No. 2, pp. 265-283 (Emerald). The DOI is not in the converted text.
- **Type & method:** Qualitative multi-case study. The authors call it grounded theory (Corbin & Strauss) and analyse it with a theme-analysis approach (Owens & Hekman). They interviewed 15 cross-cultural teams, plus 2 extra teams to check saturation. In each team they spoke to the leader and one other member. Interviews ran 20 to 50 minutes (average about 35), and 90% were recorded and transcribed verbatim. Coding was done in ATLAS.ti, with 85% agreement between two coders. The result was 19 challenge sub-themes and 27 coordination sub-themes, whose frequencies were then counted.
- **Context:** Foreign-owned companies and joint ventures in Shanghai, China. All 15 teams are bicultural, Chinese plus one other culture: 6 Japanese-Chinese, 5 French-Chinese, and one each of American, Korean, German and Italian. There are 4 top-management teams, 5 functional teams and 6 project teams, ranging from 4 to 37 members. The teams are co-located or mixed rather than strictly virtual, and none are software teams.
- **Key findings:**
  - Challenges fall into three groups: cultural differences (54%), task-related (28%) and management-related (18%). Cultural sub-codes include direct vs indirect communication, attitudes toward hierarchy, face, language, "different attitudes toward finishing work on time", attitudes toward detail, and active vs passive action (Table 2).
  - Explicit coordination made up 64% of the strategies mentioned. It has two dimensions: Planning (goal setting, task arrangement, early norm setting, job logging, training) and Communication (face-to-face meetings, timely communication, third-party coordination). Implicit coordination has two dimensions: Anticipation (knowing others' needs, providing information, asking for and offering help, sharing workload, recognising expertise) and Adjustment (spontaneous learning, mutual respect, listen and obey, changing oneself) (Table 3).
  - Larger teams (10 or more members) relied more on explicit coordination (78%). Project teams used explicit coordination 84% of the time, functional teams 57%, and top-management teams 50% (sections 4.3.2 and 4.3.4).
  - Adaptive coordination model (Figure 3, section 4.4): teams with short tenure, large size, low cultural intelligence (CQ) or technical tasks lean on explicit coordination. Task-related challenges are handled mainly by explicit coordination, and cultural-difference challenges mainly by implicit coordination.
  - CQ, with four dimensions (metacognition, cognition, motivation, behaviour), was associated with more implicit coordination. Because explicit coordination costs time and effort, the authors recommend hiring for high CQ.
  - Authors' limitation: interviews under-capture implicit coordination. They expected implicit coordination to dominate, but it was mentioned less often.
- **Relevance to plan-vs-actual effort discrepancy:** Strong. This paper is the closest in the cluster to a ready-made coding frame for interview data on why tasks overrun across cultures. Two Table 2 examples map directly onto estimation failure: "They don't mind if the deadline is coming, just say 'I know' when asked" (nominal commitment without real agreement), and "Japanese do not give specific answers, but Chinese are more direct" (indirect versus direct signalling of risk). Its claim that explicit coordination (meetings, reports) is effort-intensive suggests that coordination overhead is itself unestimated effort. The model also predicts more explicit coordination, and so more overhead, in large technical project teams with short tenure. That describes many cross-site epics. Limitations: the teams are Chinese plus Western, Japanese or Korean, with no Indonesian or Singaporean members and no software work.
- **Usable constructs/factors:**
  - Challenge taxonomy (section 4.1, Table 2) as a priori interview codes: cultural differences (hierarchy and authority, language, face, decision-making conflict norms, direct vs indirect communication, attitude toward detail, active vs passive action, attitude toward finishing on time, serious vs casual attitude), task-related (task difficulty, task conflict), and management-related (task specificity, process conflict, leadership style, system disagreements, performance-assessment attitudes, empowerment, team structure).
  - Coordination codes (section 4.2, Table 3): explicit, split into Planning and Communication, and implicit, split into Anticipation and Adjustment.
  - Context moderators (section 4.3): team tenure, team size, CQ and task type (technical vs conceptual).
- **Methodological precedent:** A two-interviewee design per team (leader plus one member), with extra cases to check saturation. The paper uses open questions Q1 to Q4 in section 3.1, which can be adapted to ask about estimation. It also reports dual coding with an agreement percentage, and counts code frequencies to turn qualitative codes into rough proportions. This counting suits a mixed-methods thesis that wants to set interview themes beside effort-deviation statistics. The authors' future-research list explicitly calls for combining methods (section 5.4).
- **Quotable lines:**
  - "Shared mental models (implicit coordination) are crucial in fast-paced teams like sports or medical emergency teams but less so in asynchronous or distributed work like software development or management (Espinosa et al., 2000)." (2.2 Team coordination)
  - "Given that explicit coordination (e.g. formal meetings, report writing) is time and effort-intensive, cross-cultural teams benefit more from members with high CQ." (5.1 Team context factors and adaptive coordination)
  - "They don't mind if the deadline is coming, just say 'I know' when asked" (interview example, Table 2, section 4.1)
- **Conversion quality:** Good. Tables 2 and 3 are slightly misaligned, so some example quotes sit in the wrong row, but they remain readable.
- **Relevance score: 5/5.** It offers a directly reusable interview coding frame (challenges and coordination) and a qualitative-method precedent, and it explicitly names deadline attitudes and indirect communication. **Chapter:** Bab 2 theory (coordination framework), Bab 3 method (interview and coding procedure), Bab 4/5 discussion.

---

## 2. Sutanto, Kankanhalli and Tan (2011): Deriving IT-mediated task coordination portfolios for global virtual teams

- **Citation:** Sutanto, J., Kankanhalli, A. and Tan, B. C. Y. (2011). "Deriving IT-Mediated Task Coordination Portfolios for Global Virtual Teams." The journal name is not in the converted text. It is IEEE-formatted ("Index Terms", "Manuscript received July 29, 2009 ... Date of current version May 25, 2011"), and the authors are at ETH Zurich and the National University of Singapore. Verify the venue against the PDF. No DOI in converted text.
- **Type & method:** An exploratory, positivist multiple-case study following Dubé & Paré guidance. The unit of analysis is the task: 13 tasks across 3 global virtual teams (GVTs). Data were collected over 5 months: email logs (374, 437 and 249 emails per team), teleconference and ICQ transcripts, meeting minutes, bulletin-board postings (54, 19 and 94), project documents and members' lessons-learned papers. Analysis combined template coding (a priori categories, Tables III a/b, extended in Table IV) with axial coding. Intercoder agreement was 0.75. The authors then ran a cross-case comparison (Table V).
- **Context:** Organisation-sponsored GVTs of master's students (each with at least 2 years of work experience) spread across Asia, North America and Europe. Team A had 7 members on 2 continents with a 7-hour common time frame. Teams B (11 members) and C (9 members) spanned 3 continents with a 1-hour common time frame. Sponsors were a global computer company, a consulting company and a telecoms company. The tasks were business analysis and market research, not software. Each team was overseen by a sponsor project manager.
- **Key findings:**
  - Coordination is effective when the coordination portfolio fits three things: (1) task dependence, typed as pooled, sequential, reciprocal or team (Fig. 1), (2) members' common time frame, and (3) perceived time constraint. A second fit is needed between each coordination mechanism and the IT that carries it.
  - Ineffective coordination was coded when there was "extra work, unnecessary duplicate work, or some parts of a task not done" (Table III). Observed failures included two members interviewing the same person, members misreading an emailed plan and holding redundant discussions, and members deleting the plan email and redoing work.
  - Pooled and sequential tasks: written standards and plans are not enough when members have not interacted before. They need to be backed by vertical communication, with the PM acting as boundary spanner. Calling team meetings for low-dependence tasks led to disputes and refusals to attend ("overcoordination").
  - Team-dependence tasks: with a high common time frame, standards, plans, vertical and horizontal communication plus team meetings work. With a low common time frame, *structured* team meetings are needed: an agenda posted beforehand and minutes posted afterwards as the work plan.
  - Under high perceived time pressure, members skipped coordination meetings to "work on the actual task". The result was a misunderstanding that produced duplicate work (Task A-2).
  - IT: plans belong in a repository rather than only in email. Teleconferencing was preferred to ICQ because it was less ambiguous, and preferred to video because video was less available and its "physiological arousal" distracted from the task.
- **Relevance to plan-vs-actual effort discrepancy:** Strong in concept, though the sample is weak. The paper explicitly frames poor coordination as "process losses" in which actual productivity falls below expectation, and it operationalises those losses as extra, duplicate or undone work. That is a direct bridge from coordination to effort overrun. The thesis can classify each ShopeePay task or epic by its cross-site dependence type and test whether the effort deviation differs by type, and interviews can probe whether the coordination portfolio fitted. One caution of my own, not from the paper: Indonesia (UTC+7), Singapore (UTC+8) and Shenzhen (UTC+8) share almost all working hours. The paper's "common time frame" mechanism is therefore probably *not* a major driver at ShopeePay, and dependence type, plan interpretation and time pressure are better candidates.
- **Usable constructs/factors:**
  - Task dependence typology: pooled, sequential, reciprocal, team (Task Coordination Theory in Co-located Teams; Fig. 1; Table III a).
  - Coordination mechanisms: predetermined standards and plans, vertical communication, horizontal communication, team meetings, structured team meetings (Table III b; Results and Discussions).
  - Contextual factors: perceived time constraint, common time frame (Table IV).
  - IT-mediation factors: IT availability, cognitive effort, ease of information storage and retrieval, communication ambiguity, physiological arousal (Table IV; Media Naturalness Theory).
  - Outcome construct: task coordination effectiveness, coded as no extra work, no duplicate work and no undone parts (Table III a). This can be adapted to code rework in Jira histories.
- **Methodological precedent:** The task-as-unit-of-analysis design with replication logic transfers well, because the thesis export is also task-level. The paper triangulates objective communication logs (the ShopeePay equivalents would be Jira or Confluence histories and chat logs) against participant reflections. Its template coding starts from theory-driven codes and lets new codes emerge, and it reports intercoder agreement. It also shows how to derive a fit table from cross-case comparison (Tables V to VII).
- **Quotable lines:**
  - "Poor task coordination could result in "process losses," where the GVT's actual productivity is less than what is expected." (introduction, before CONCEPTUAL BACKGROUND)
  - "In certain cases, an entire work overhaul may be required, which significantly adds to the total amount of time needed to deliver the project [7]." (introduction)
  - "Such overcoordination is time consuming and costly and might negate some of the savings possible through GVT." (IMPLICATIONS AND CONTRIBUTIONS, Implications for Practice)
- **Conversion quality:** Mostly fine. Table V (cross-case results) and Table VII (optimal portfolios) are badly garbled, with columns shifted. Use Table VI and the prose instead, or check the PDF. Part of the Limitations section is interleaved with the reference list.
- **Relevance score: 4/5.** It gives the most direct mechanism in the cluster linking coordination misfit to extra or duplicate work, at task level. The marks off are for a student sample, non-software tasks, and a 2011 IT context (ICQ, bulletin boards). **Chapter:** Bab 2 theory (task dependence and coordination fit), Bab 2 related work (GVT coordination), Bab 3 method (task-level case design, template coding).

---

## 3. Zhang, Li, Yu and Tang (2022): Task interdependence and Moqi in virtual teams in China

- **Citation:** Zhang, Y., Li, T., Yu, X. and Tang, Y. (2022). "Task interdependence and Moqi in virtual teams in China: the mediating role of virtual collaboration and the moderating role of distributive justice climate." *Chinese Management Studies*, Vol. 16 No. 1, pp. 1-25 (Emerald). No DOI in converted text.
- **Type & method:** A three-wave, time-lagged survey over 4 months. The final sample was 87 virtual teams with 349 individuals (from 155 teams invited). Items used 7-point Likert scales with translation and expert review. Analysis covered CFA, rwg/ICC aggregation to team level, hierarchical regression (Baron & Kenny), a 5,000-sample bootstrap, and PROCESS Model 7 for moderated mediation.
- **Context:** Virtual teams from various Chinese companies doing knowledge-based, interdependent project work during COVID-era telecommuting. Teams were recruited through MBA students and HR managers, and averaged 4.0 members. The teams are not cross-national.
- **Key findings:**
  - Task interdependence predicts team members' Moqi (b = 0.490, p < 0.001).
  - Virtual collaboration partly mediates this link: task interdependence predicts virtual collaboration (b = 0.425), virtual collaboration predicts Moqi (b = 0.598), and the effect of task interdependence falls to 0.287 once collaboration is controlled. The bootstrap indirect effect is 0.234, 95% CI [0.118, 0.386].
  - Distributive justice climate moderates the link from task interdependence to virtual collaboration (interaction b = 0.242). The link is not significant when justice climate is low (b = -0.059) and significant when it is high (b = 0.167).
  - Moderated mediation index = 0.233, 95% CI [0.073, 0.446]. The indirect effect is significant only at high justice climate (+1 SD).
  - Moqi is defined as "a tacit understanding, implicit consent and coordinated action in the absence of explicit verbal communication" (Introduction). The authors extend it from supervisor-subordinate ("vertical") relationships to peers ("horizontal").
- **Relevance to plan-vs-actual effort discrepancy:** Moderate. Moqi is a culturally grounded Chinese name for implicit coordination. It suggests that Shenzhen engineers may rely on tacit shared understanding that Indonesian or Singaporean colleagues, or newly formed cross-site teams, do not yet share. The likely consequences are unstated requirements, rework and coordination effort missing from the estimate. The justice-climate finding adds a second mechanism. If workload allocation across sites feels unfair, collaboration on interdependent work drops, and people may also pad or under-commit estimates (my extrapolation; the paper does not study estimates). The paper itself never measures effort or performance; its outcome is Moqi.
- **Usable constructs/factors:**
  - Team members' Moqi: 8 items adapted from Zheng et al. (2019), e.g. "Without explicit verbal communication or overt cues from my team members, I can understand their task requirements at work." (section 3.2; Appendix). This works as an interview probe ("how much do you have to spell out to the other site?").
  - Virtual collaboration: 10 items, Hill & Bartol (2016), e.g. "we take steps to avoid misunderstandings when communicating virtually..." (Appendix).
  - Task interdependence: 5 items (section 3.2 attributes them to Bachrach et al. 2007; the Appendix heading says Van der Vegt & Janssen 2003, which is an inconsistency inside the paper).
  - Distributive justice climate: 5 items, Niehoff & Moorman (1993), including "I consider my workload to be quite fair." (Appendix).
  - Theoretical lenses: input-process-output model, social information processing theory, equity theory (section 2).
- **Methodological precedent:** Mainly quantitative, so it offers little for the case-study design. The item wordings are useful for building interview probes or a short supplementary questionnaire. The rwg/ICC aggregation procedure (section 4.2) is relevant only if the thesis surveys several team members.
- **Quotable lines:**
  - "As poor communication is an important factor hindering the successful operation of virtual teams, if team members can achieve a state of being familiar with each other's work requests and expectations and can understand each other without saying much, the operational efficiency of virtual teams is likely to be improved." (1. Introduction)
  - "Fairness in the distribution of workloads and rewards will greatly affect this task-oriented cooperative relationship." (5.2 Practical implications)
- **Conversion quality:** The text is good. Table 3 (correlations) and Table 4 (regressions) are garbled, but the key coefficients are restated in the prose of section 4.3.
- **Relevance score: 3/5.** It supplies the Chinese-specific tacit-understanding construct (Moqi) and a justice and workload-fairness angle. However, the teams are domestic Chinese and no effort or performance outcome is measured. **Chapter:** Bab 2 theory (implicit coordination and Moqi as a cultural lens on the Shenzhen side), Bab 4/5 discussion.

---

## 4. Zhang, Zhao and Yu (2022): Enhancing virtual team performance via high-quality interpersonal relationships: effects of authentic leadership

- **Citation:** Zhang, Y., Zhao, R. and Yu, X. (2022). "Enhancing virtual team performance via high-quality interpersonal relationships: effects of authentic leadership." *International Journal of Manpower*, Vol. 43 No. 4 (page markers 982 to 1000 appear in the converted file; Emerald). No DOI in converted text.
- **Type & method:** A three-wave, time-lagged survey with waves about one month apart and two sources: members rated leadership, relationship quality and interdependence, and leaders rated team performance. The final sample was 90 virtual teams with 388 members and 90 leaders. Items used 7-point scales with back-translation. Analysis used CFA, rwg/ICC aggregation, hierarchical multiple regression, and PROCESS Model 14 with a 5,000-sample bootstrap.
- **Context:** Virtual teams in China (geographically dispersed, knowledge-based projects). Co-located teams that merely use online tools were excluded. Participants came through part-time MBA students, friends and relatives. Teams averaged 5.21 members (range 4 to 11).
- **Key findings:**
  - Authentic leadership predicts virtual team performance (β = 0.330) and high-quality interpersonal relationships (HQIRs) (β = 0.501). HQIRs predict performance (β = 0.430).
  - HQIRs fully mediate the effect: authentic leadership becomes non-significant (β = 0.150) once HQIRs are entered, with an indirect-effect CI of [0.078, 0.556].
  - Task interdependence moderates the HQIR-to-performance link (interaction β = 0.298). The link is β = 0.452 when interdependence is high and β = 0.072 (non-significant) when it is low.
  - Moderated mediation: the indirect effect is 0.448, CI [0.238, 0.781], at high interdependence and non-significant at low. Internal inconsistency: the text calls the index of moderated mediation "insignificant" although its reported CI [0.179, 0.787] excludes zero.
  - Performance is the leader's subjective rating (4 items), and the authors flag social-desirability bias.
- **Relevance to plan-vs-actual effort discrepancy:** Weak to moderate. It supports the view that relationship quality, not just process, drives performance in dispersed teams, especially when work is interdependent (cross-site epics). Interview themes could include whether a lead's style (transparency, rapport) shapes how honestly estimates and risks are surfaced. The paper does not measure estimates, effort or schedule, and its outcome is a subjective rating.
- **Usable constructs/factors:**
  - Authentic leadership: 17 items, Tate (2008) (section 3.2; items in Table 2).
  - High-quality interpersonal relationships: 20 items, Abraham et al. (2009), using a referent-shift approach. Examples are "we are not afraid to express unpleasant feelings at work" and "we cope well with the pressures experienced at work." Some items relate to psychological safety and could support interview codes on raising bad news about estimates.
  - Team performance: 4 items, Gonzalez-Mule et al. (2014).
  - Task interdependence: 5 items, Bachrach et al. (2007).
  - Lenses: path-goal theory, social learning theory, IPO framework (sections 1 and 2).
- **Methodological precedent:** Limited. It shows multi-source data (member vs leader ratings) as a defence against common-method bias. In the thesis, the analogue is triangulating PM and Tech Lead accounts against the effort export.
- **Quotable lines:**
  - "Task interdependence requires active communication among team members during the work process so as to avoid mistakes, redundant work and time delay problems (Loch and Terwiesch, 1998)." (2.4 The moderating role of task interdependence)
  - "Since virtual team members cannot work face-to-face, resulting in a lack of supervision among them, someone may work slowly on purpose, delaying the entire team process." (2.2 Authentic leadership and virtual team performance)
  - "In addition, our sample virtual teams are from China, where the interpersonal relationship is more important under Confucian culture." (5.3 Limitations and future research directions)
- **Conversion quality:** Prose is fine. Tables 2 to 4 are heavily garbled (item text is scattered across rows), and the conclusion text is truncated near the end.
- **Relevance score: 2/5.** A clean leadership-relationship-performance model for virtual teams, but it is domestic Chinese, has no effort outcome, and leadership is not the thesis's focal variable. **Chapter:** Bab 2 related work (one paragraph on leadership and relationship factors in virtual teams), and possibly Bab 4/5 if interviews surface leadership themes.

---

## 5. Jin and Wei (2025): Relationship between team-level abusive supervision and team performance: a mediated moderation model

- **Citation:** Jin, M. and Wei, W. (2025). "Relationship between team-level abusive supervision and team performance: a mediated moderation model." *International Journal of Conflict Management* (Emerald; received 2 March 2025, accepted 1 August 2025). Volume, pages and DOI are not in the converted text.
- **Type & method:** A three-wave survey with one-month intervals (March to May 2023), from two sources. Members rated abusive supervision and task interdependence at T1 and cohesion at T2, and leaders rated team performance at T3. The sample was 117 teams with 402 members and 117 leaders. Items used 5-point scales with back-translation. Analysis used CFA, rwg/ICC aggregation, path analysis in Mplus 8.3, and a 5,000-sample bias-corrected bootstrap.
- **Context:** China, recruited by convenience through part-time MBA students who are junior managers. The teams are in various industries (finance, construction and technology are named), with 3 to 8 members and an average of 4.53. They are not virtual and not cross-cultural.
- **Key findings:**
  - Task interdependence buffers the negative effect of team-level abusive supervision on team performance (interaction b = 0.79). The slope is b = -0.59 when interdependence is low and b = 0.03 (non-significant) when it is high.
  - The same buffering appears for team cohesion (interaction b = 0.89). The slope is b = -0.60 at low interdependence and 0.09 (non-significant) at high.
  - Cohesion predicts performance (b = 0.38). Cohesion carries the interaction: the indirect effect is -0.23, CI [-0.48, -0.07], at low interdependence and non-significant at high.
  - The base rate of perceived abuse was low (mean 1.65 on a 5-point scale).
  - The authors speculate that China's high power distance makes people more tolerant of leader mistreatment and call for comparisons between high and low power-distance cultures. They do not test this.
- **Relevance to plan-vs-actual effort discrepancy:** Weak. Destructive leadership is unlikely to be a central or ethically easy interview theme. The only usable thread is power distance: in high power-distance settings, subordinates may not push back on top-down deadlines or estimates. That claim comes from the paper's limitations and practical-implications sections, with citations to Hofstede and Lian et al.; it is not a finding. Cite the original power-distance sources instead.
- **Usable constructs/factors:**
  - Team-level abusive supervision: 5 items, Mitchell & Ambrose (2007) (Measures).
  - Task interdependence: 3 items, Campion et al. (1993) (Measures).
  - Team cohesion: 4 items, Seashore (1954) and O'Reilly et al. (1989) (Measures).
  - Team performance: 4 items, Edmondson (1999) (Measures).
  - Lens: social information processing theory (Introduction; Literature review).
- **Methodological precedent:** Little for a case study. Its practical implications mention "transparent project management tools", which echoes the role of tooling in visibility.
- **Quotable lines:**
  - "Particularly, China has a high-power distance culture, in which respect for authority is acceptable (Hofsted, 2001) and people are more tolerant of unfair treatment by leaders (Lian et al., 2012)." (Limitations and future research directions; note the paper's own misspelling "Hofsted")
  - "The use of transparent project management tools and collaborative platforms can clarify individual contributions, ensure real-time access to project information and foster a shared sense of accountability, ultimately strengthening team cohesion and collective performance (e.g. Breuer, Hüffmeier and Hertel, 2016; Duque, Bravo, and Ortega, 2013)." (Practical implications)
- **Conversion quality:** Good. Tables 1 to 3 are intact.
- **Relevance score: 1/5.** Well executed, but the construct (abusive supervision) and context (co-located Chinese teams, subjective performance) are far from effort estimation. Keep it only if Bab 2 needs one sentence on power distance, and prefer primary sources for that. **Chapter:** not relevant, or at most a footnote in Bab 2.

---

## 6. Bu, Emmitt and Adeyeye (2025): Mapping minds: geometry of cognitive distance in interdisciplinary design teams

- **Citation:** Bu, J., Emmitt, S. and Adeyeye, K. (2025). "Mapping minds: geometry of cognitive distance in interdisciplinary design teams." *Architectural Engineering and Design Management* (Taylor & Francis), published online 18 Oct 2025. DOI: 10.1080/17452007.2025.2561167.
- **Type & method:** A computational case study using natural-language processing. Design-workshop discussions were audio-recorded and transcribed with Google Speech-to-Text plus manual checking, then split into sentence-level "cognitive units". The units were embedded and clustered with a tuned BERTopic pipeline (all-mpnet-base-v2, UMAP, HDBSCAN, with a hyperparameter grid search; Appendix Table A1). Six group-level geometric metrics follow: breadth (number of leaf nodes, Shannon entropy, inter-cluster distance) and depth (maximum hierarchy depth, mean and variance of parent-child distance).
- **Context:** The University of Bath, UK, March to May 2021. The participants were 28 MSc students in 4 interdisciplinary groups (modern building design, historic conservation, environmental design, structural engineering), from 56 students in 7 groups; only the consenting groups were included. The task was a 3-month built-environment redesign project. These are student teams, co-located and interdisciplinary, not cross-cultural.
- **Key findings:**
  - Groups differ in their discussion structure. Group A had 38 leaf topics, entropy 4.93 and depth 11 ("exploratory, idea-driven"). Group D had 16 leaves, entropy 2.49 and depth 7 ("tightly controlled, outcome-focused") (Table 3).
  - The authors argue that cognitive distance is multi-dimensional, with breadth of conceptual diversity and depth of thinking complexity, and that visualising it can help facilitate interdisciplinary collaboration.
  - They recommend high entropy (divergence) in early ideation and lower entropy in execution phases (Discussion, citing others).
  - Note that the metrics describe the *topic structure of each group's discussion*. They do not measure pairwise distance between members, and they are not linked to any performance or outcome measure in the results.
  - The authors acknowledge NLP limits: it misses deeper contextual nuance and risks cultural or algorithmic bias in cross-cultural settings.
- **Relevance to plan-vs-actual effort discrepancy:** Weak. "Cognitive distance" between roles (PM, Product Manager, Tech Lead) or sites could explain divergent understandings of scope, and so estimate errors, but the paper does not show this. Its main transferable idea is methodological: topic modelling of transcripts or ticket text. The thesis could, for example, cluster task descriptions to see which kinds of work overrun most. That is a stretch for an MTI thesis and needs justification.
- **Usable constructs/factors:**
  - Cognitive distance (Nooteboom), cognitive proximity, and tacit knowledge (Background literature sections).
  - Breadth and depth metrics (Methods: "Breadth metrics" and "Depth metrics").
  - "Trading zones" and boundary objects (Background literature, "Cognitive process and tacit knowledge in the design").
- **Methodological precedent:** A BERTopic pipeline with documented hyperparameter tuning (Appendix), useful if the thesis wants an exploratory text-mining step on ticket titles or descriptions. It does not set a precedent for interviews; the authors argue interviews miss tacit knowledge.
- **Quotable lines:**
  - "While diversity in knowledge fosters innovation, excessive cognitive distance may hinder effective communication and result in misaligned strategies and operational inefficiencies." (Methods, Theoretical background of method)
  - "This approach is crucial because traditional methods, such as surveys or interviews, often fail to capture the spontaneous and intuitive nature of tacit knowledge (Ni et al., 2022; Sporsem, Hatling, Tkalich, & Stol, 2023)." (Methods, Data collection: capturing tacit knowledge in design discussions)
  - "However, it may struggle to capture deeper contextual nuances, especially abstract design concepts (Kousis & Tjortjis, 2024)." (Discussion, Measure cognitive distance with advantage of NLP techniques)
- **Conversion quality:** Good overall. The example transcript in Figure 1 is garbled, but that reflects speech-recognition errors in the original, which the paper itself acknowledges. Many publisher-banner images were converted as stray image links.
- **Relevance score: 2/5.** An interesting tacit-knowledge and cognitive-distance lens plus an NLP method, but it involves student design teams, no estimation or performance outcome, and only group-level topic metrics. **Chapter:** at most Bab 2 theory (one line on cognitive distance and tacit knowledge) or Bab 3 if a text-mining step is added. Otherwise not relevant.

---

## 7. Wang, Jin and Lam (2025): Quality of Collaborative Learning Discovered by Data Mining and Visualization

- **Citation:** Wang, Y., Jin, N. and Lam, H.-P. (2025). "Quality of collaborative learning discovered by data mining and visualization." The venue is not stated in the converted text; IEEE-style formatting ("Index Terms") and a 6-page length suggest a conference paper, so verify. Authors are at Xi'an Jiaotong-Liverpool University, Suzhou. No DOI in converted text.
- **Type & method:** An educational data-mining study. It uses Pearson correlations between three assignment scores, hierarchical clustering of students' grades, histograms of scores by team-formation method, word clouds of survey responses, and bar charts of survey items on collaboration and leadership. No significance tests between formation methods are reported.
- **Context:** A third-year undergraduate "Software Engineering Group Project" module in China, taught in English and using Scrum (product backlog items, Scrum reflection). Teams had 8 to 9 students: 45 self-selected, 4 staff-assigned (randomly) and 9 mixed. The total number of students is not stated.
- **Key findings:**
  - Assignment scores correlate positively (0.606, 0.739 and 0.714).
  - Three grade clusters emerged. The lowest cluster (mean 0 / 13.25 / 0) came entirely from staff-assigned teams. My interpretation is that the zeros suggest non-submission rather than low ability. The highest cluster (about 73 to 74) is 97.6% self-selected (Tables II and III).
  - Within-group correlations between assignments: self-selected 0.119 / 0.323 / 0.345, mixed -0.282 / 0.257 / -0.206, staff-assigned 0.749 / 0.909 / 0.851 (Tables IV to VI).
  - Survey results: 70.8% of self-selected teams had a strong leader, and 75% of staff-assigned teams split work into subgroups (Fig. 5).
  - The authors flag the small numbers of staff-assigned (n = 4) and mixed (n = 9) teams.
- **Relevance to plan-vs-actual effort discrepancy:** Weak. It is software-engineering teamwork, but among students, with grades rather than effort, and with weak inference. Its only useful pointer is to Hoegl & Gemuenden's (2001) Teamwork Quality model, which the thesis should cite directly if it wants a team-process frame.
- **Usable constructs/factors:**
  - Teamwork Quality (TWQ), Hoegl & Gemuenden (2001): communication, coordination, balanced member contributions, mutual (peer) support, effort, cohesion (II. Related Work; III. Methodology).
  - Team formation method: self-selected, assigned or mixed (IV. Experimental Setup).
- **Methodological precedent:** Clustering on outcome scores, then cross-tabulating clusters with team attributes (Tables II and III). This is loosely analogous to clustering ShopeePay tasks by effort-deviation ratio and then profiling the clusters by site, team or task type.
- **Quotable lines:**
  - "In the field of software development, teamwork is one of the key factors for project success." (I. Introduction)
  - "Hoegl [5] presented six main parts of Teamwork Quality (TWQ): Communication, coordination, balanced contributions of members, peer support, effort, and cohesion." (II. Related Work)
  - "While our findings highlight the advantages of self-selected teams, the small sample sizes of staff-assigned teams (n=4) and mixed teams (n=9) may limit the generalizability of the results." (V. Conclusion)
- **Conversion quality: partly garbled.** The abstract is truncated mid-sentence ("cultivating teamwork skills is crucial for ... investigates the impact..."), and the third author's affiliation block is displaced into the Introduction. Two problems are in the paper itself rather than the conversion. Related Work attributes a "70.8% of such teams naturally select leaders" finding to reference [1], which is identical to the paper's own Fig. 5 result and looks like a citation error. Staff-assigned teams are described both as "randomly assigned" and as assigned "based on specific criteria".
- **Relevance score: 2/5.** It is software teamwork with the TWQ construct, but the student sample, grades as the outcome and weak analysis make it poor evidence. Cite Hoegl & Gemuenden (2001) instead. **Chapter:** demote. At most one Bab 2 related-work sentence, otherwise not relevant.

---

## Group synthesis

### What this cluster contributes to the thesis
- **A coordination lens on effort deviation.** Two papers give the thesis a mechanism-level explanation of why actual effort departs from plan in distributed, cross-cultural teams: coordination misfit leads to extra, duplicate or undone work, and explicit coordination itself consumes effort that is rarely estimated. Sutanto et al. (2011) frame this at task level with the "process losses" idea, and Wang et al. (2025, NBRI) at team level.
- **A ready interview coding frame.** Wang et al.'s challenge taxonomy (cultural, task-related, management-related) and coordination taxonomy (explicit planning and communication; implicit anticipation and adjustment) can seed a priori codes. Sutanto's task-dependence typology (pooled, sequential, reciprocal, team) can be coded per task or epic in the quantitative export, as a cross-site dependence type.
- **A Chinese-context cultural construct.** Moqi (Zhang et al., 2022, CMS), tacit understanding without explicit communication, is a culturally specific lens for the Shenzhen side and for why requirements may go unstated across sites.
- **Leadership and relationship factors** in virtual teams (authentic leadership leading to relationship quality and then performance), as secondary context.

### Recurring constructs across papers
- **Task interdependence or dependence** appears in 4 papers: Sutanto (typology), the Moqi paper (antecedent), Zhang AL (moderator) and Jin & Wei (buffer). It is the strongest cross-paper construct and can be operationalised from the export as cross-site or cross-team dependencies per epic.
- **Explicit vs implicit coordination:** Sutanto, Wang NBRI, and Moqi as a cultural form of implicit coordination. Both Sutanto and Wang say implicit coordination needs familiarity or tenure, and Wang's source (Espinosa) notes it matters less in distributed software work.
- **Input-process-output framing:** Moqi, Zhang AL and Wang NBRI.
- **Cohesion and relationship quality:** Jin & Wei (cohesion), Zhang AL (HQIRs), Wang QCL (TWQ cohesion).
- **Culture dimensions:** power distance (Jin & Wei, Wang NBRI), individualism and collectivism (Wang NBRI), face (Moqi, Wang NBRI), direct vs indirect communication (Wang NBRI).
- **Time pressure:** Sutanto (perceived time constraint causing skipped coordination and duplicate work) and Wang NBRI (deadline attitudes).
- **Workload fairness:** Moqi (distributive justice climate).

### Which papers to demote
- **Demote to a single sentence or drop:** Jin & Wei 2025 (abusive supervision; for power distance, cite Hofstede directly), Wang/Jin/Lam 2025 QCL (weak student study; cite Hoegl & Gemuenden 2001 directly) and Bu et al. 2025 (keep only if a text-mining step is added).
- **Keep as secondary:** Zhang/Zhao/Yu 2022 (authentic leadership).
- **Keep as core:** Wang/Wu/Gao 2025 (NBRI), Sutanto et al. 2011, Zhang/Li/Yu/Tang 2022 (Moqi).

### What the thesis still needs
- **Effort-estimation theory.** No paper in this cluster measures estimates, effort or schedule deviation; all outcomes are subjective ratings, grades or coordination effectiveness. The thesis needs estimation literature (expert judgement, anchoring and optimism, planning fallacy). The same folder holds *Jorgensen 2014* and *Usman & Britto 2016* (estimation in co-located vs distributed agile); their content was not reviewed here.
- **Indonesian and Singaporean evidence.** No paper samples Indonesian engineers, and none studies Singapore work culture. Every cultural finding is Chinese-centric or China-vs-West.
- **Software-specific GSD coordination.** The core papers involve business, consulting or management teams. Software-specific GSD coordination studies are needed; candidates in the folder by title include *Beecham et al. 2014*, *Zahedi et al. 2016*, *Khan et al. 2021 (Chinese GSD)* and *Jolak et al. 2018*.
- **Hybrid (non-agile, non-waterfall) project management.** Nothing in this cluster covers it. *Zwikael et al. 2022 (PM practices across borders)* is a candidate by title.
- **Language as a factor.** The cluster only touches it (Wang NBRI). *Zhang et al. 2024 (Shenzhen language policy)* may help by title.
- **A method bridge.** No paper here links coordination or culture codes to a quantitative deviation measure. The thesis must design that linkage itself, for example by coding the dependence type and site configuration per epic and comparing deviation ratios, then explaining outliers through interviews.
- **A time-zone caveat** (my observation, not from the papers): ID, SG and Shenzhen differ by at most one hour. Sutanto's common-time-frame mechanism is therefore unlikely to explain deviations, which shifts the explanatory weight to culture, language, dependence and plan interpretation.
