# Literature notes, cluster B: GSD, agile and project-management factors

Thesis lens: plan-vs-actual effort discrepancy on tasks and epics at ShopeePay (GSD across Indonesia, Singapore and Shenzhen; hybrid, non-Scrum process; mixed methods: effort export plus interviews with TLs, Senior Engineers, PMs and Product Managers).

Source files: `/Users/condro/Personal/School/thesis/references/md/unclassified/`. Section names below are the headings in the converted Markdown. Unicode note: several IEEE files show `�` in place of the "fi"/"fl" ligatures; quotes below restore the ligature and change nothing else.

---

## 1. Akbar et al. (2021), Prioritization-based taxonomy of GSD challenges (FAHP)

- **Citation:** Akbar, M. A., Alsanad, A., Mahmood, S., & Alothaim, A. (2021). Prioritization-Based Taxonomy of Global Software Development Challenges: A FAHP Based Analysis. *IEEE Access*. DOI: 10.1109/ACCESS.2021.3063116.
- **Type & method:** An informal literature review produced 20 GSD project-management challenges. These were mapped to the SPI-manifesto categories (People, Business, Change), with inter-rater Kendall's W = 0.94. A questionnaire survey followed (snowball sampling, Oct to Dec 2020, 84 responses, 79 valid, five-point Likert, frequency analysis). FAHP pairwise comparisons came from 25 of those experts (Chang's extent analysis, CR < 0.1).
- **Context:** Global practitioners recruited through Facebook, LinkedIn, ResearchGate and email. Roles ranged "from project manager to software developer". The authors are based in Finland and Saudi Arabia, and pilot experts came from Pakistan, India, the UK, Hong Kong and Saudi Arabia. Process type is not specified. The focus is GSD *project management* in general.
- **Key findings:**
  - Two of the 20 challenges concern estimation directly: **Ch18 Cost and effort estimation** and **Ch19 Lack of accurate effort estimation** (Table 1).
  - FAHP global ranking puts Ch19 first (GW 2.207). The top five are Ch19, Ch16 (Identification of Roles and Responsibilities), Ch2 (Change management activities), Ch14 (Lack of control at overseas sites) and Ch4 (Integration and interface issues) (Table 14; VII Conclusion).
  - Survey agreement: Ch8 Lack of co-ordination had the highest positive agreement (94%), followed by Ch11 Lack of team awareness (92%), Ch13 Lack of KM/transfer (91%) and Ch5 Knowledge levels/transfer (90%). Ch19 had 78% and Ch18 65% (Table 4).
  - Time-zone difference (Ch1) ranks first *locally* in the People category (LW 0.420) but only 16th globally (IV.C.3, Fig. 9).
  - Category weights: Change 0.379, People 0.276, Business 0.149 (Table 9). Table 13 prints People 0.379 and Change 0.276, which contradicts Table 9.
- **Relevance to plan-vs-actual effort discrepancy:** Strong. This is the only paper in the cluster that names inaccurate effort estimation as a *GSD* management challenge, and practitioners rank it as the most critical one. Other challenges plausibly create hidden effort: integration and interface issues, change management, unclear roles, coordination, and knowledge transfer. Together they give a ready-made list of candidate explanations for why actuals exceed estimates in a multi-site setting.
- **Usable constructs/factors:** The 20-challenge list (Table 1, "List of investigated challenges") grouped into People, Business and Change (II.A "Mapping of investigated GSD challenge into SPI manifesto"; Fig. 3). It can serve as an a-priori code list for interviews, for example Ch2, Ch4, Ch5, Ch7, Ch8, Ch11, Ch15, Ch16, Ch18, Ch19 and Ch20.
- **Methodological precedent:** Questionnaire design with Likert scales plus open-ended items for new challenges, a pilot test, and snowball sampling (III.A). An inter-rater check with Kendall's W before categorising. FAHP for small expert samples (n = 25). A FAHP round could rank interview-derived causes of deviation with the same TL/PM pool.
- **Quotable lines:**
  - "One of main reasons for GSD project failures is lack of project management readiness in geographically distributed environment [10]." (I. Introduction)
  - "The results of FAHP analysis shows that Ch19 (Lack of accurate effort estimation), Ch16 (Identification of Roles and Responsibilities), Ch2 (Change management activities), Ch14 (Lack of control at overseas sites) and Ch4 (Integration and interface issues) are declared as the top five most critical challenges for GSD environment." (VII. Conclusion and Future Directions)
- **Conversion / quality flags:** Several Table 4 and Table 13 cells are empty in the conversion. Table 13 also looks internally inconsistent in the paper itself. Global weights exceed 1 and do not equal LW × CW, even though the text says they do (Ch19 has LW 0.063 yet GW 2.207, rank 1). Some text is carried over from another paper ("organizational management is the most significant category ... of the success factors", IV.D.1). Cite the *list* of challenges and the stated top-5 conclusion. Avoid relying on the numeric weights.
- **Relevance score: 4/5.** It names inaccurate effort estimation as a top GSD challenge and supplies a codable challenge list. It is weakened by survey-only evidence and inconsistent tables. **Chapter:** Bab 2 theory (GSD challenge taxonomy), Bab 2 related work, Bab 4/5 discussion.

---

## 2. Beecham, Noll & Richardson (2014), Using Agile Practices to Solve GSD Problems: A Case Study

- **Citation:** Beecham, S., Noll, J., & Richardson, I. (2014). Using Agile practices to solve Global Software Development problems: A Case Study. Lero, University of Limerick. The converted file does not state the venue or DOI.
- **Type & method:** Single-company qualitative case study. 24 semi-structured interviews (May 2010 to Mar 2011), each 1 to 2 hours, held in person or by Skype/telephone, recorded and transcribed. Documents were also examined (templates, project artifacts, process documentation). Two projects were studied, one completed and one in progress. Analysis was qualitative content analysis (Krippendorff), categorising responses as challenge or solution. The issues were then mapped to Agile practices from the literature.
- **Context:** "Financial Services Corporation" (FS Corp), a medium-sized financial services software company. Head office is in the British Isles/Central Europe, with sites in Eastern Europe, the USA, Africa (South Africa) and Australia. The process is **plan-driven/waterfall**, but staff disagreed: "Most people interviewed stated that FS Corp followed a waterfall type process; some thought it was more of an iterative process, and a few described the process as being Agile type development." Some PMs ran Scrum "under cover". Interviewee roles: Technical and Business Consultants, QA, Project Managers, Solution Architects, Senior Managers.
- **Key findings:**
  - Temporal and geographic distance cause delays; for example, an email round trip loses a day. Only South Africa and Europe had significant overlap with Head Office (IV.A.1).
  - The customer's decision-making culture caused severe schedule slip: "supposed to be a ten month project, but now it's over two years" (IV.A.1).
  - Organisational issues: HR allocated "based on expedience rather than fit" (experts joined after their phase ended), unclear roles, and unsustainable hours. On-site staff worked long hours to cover the time-zone gap (IV.A.2).
  - No defined company-wide deployment/integration process. Inexperienced teams lost time "trying to figure out what to do". Requirements were gathered "through trial and error", which caused project creep (IV.A.4).
  - Overall, 16 (later 17) issues were found, and Agile practices addressed 12 (later 13). Lack of time overlap, excessive travel, lack of training and limited career path were *not* addressed (Table III; V).
  - The proposal document served as both sales tool and requirements document, so documents gave a false sense of progress (IV.A.4).
- **Relevance to plan-vs-actual effort discrepancy:** Very direct. This is a non-agile, plan-driven GSD case in financial services that shows mechanisms that inflate actual effort over plan: asynchronous wait time, requirements gathered by trial and error that continue through the lifecycle, late arrival of the right skills, role ambiguity, and process ambiguity across sites. It also shows **unrecorded overtime** ("I work long hours... they said you just have to do it"). This matters for the thesis because logged actual effort may *understate* true effort.
- **Usable constructs/factors:** Table I "Common issues stemming from GSD": Geographic/Temporal/Cultural distance, Organization, Management, Process, Infrastructure, Fear and Trust. The four issue groups in IV.A are Global Distance, Organization, Motivation and Process. Table III gives issues directly, partially or not addressed by Agile. Useful codes include "role–skills mismatch", "vague/missing requirements", "unpredictable customer expectations", "lack of defined process" and "lack of time overlap".
- **Methodological precedent:** Strongest template in the cluster for the qualitative strand. It uses the same semi-structured question set for all interviews, a role mix close to the thesis's (PMs, architects, consultants, managers), interviews spread over sites, document review, two contrasting projects, and content analysis. Example direct questions: "was your project a success or highly challenged?", "how do you define project success?". Indirect questions covered day-to-day problems in virtual teams (III.A Setting).
- **Quotable lines:**
  - "So you lose, essentially a day, you send a mail and get a response the next day." (IV. Results, A.1 Global Distance)
  - "Excessive time was dedicated to the requirements process, that continued throughout the project life-cycle." (IV.A.4 Process)
  - ". . . it was supposed to be a ten month project, but now it's over two years." (IV.A.1 Global Distance)
- **Conversion / quality flags:** Table I and Table III cells are merged in the conversion, so issue and practice pairs must be read from the prose. The paper itself says 16 issues/12 addressed in I and IV.B, but 17/13 in V. The venue is not in the file; verify before citing.
- **Relevance score: 5/5.** It is the closest analogue: a plan-driven, financial-services, multi-site interview case study with schedule-slip mechanisms and a reusable interview design. **Chapter:** Bab 2 related work, Bab 3 method (case-study and interview precedent), Bab 4/5 discussion.

---

## 3. Bogopa & Marnewick (2022), Critical success factors in software development projects

- **Citation:** Bogopa, M. E., & Marnewick, C. (2022). Critical success factors in software development projects. *South African Computer Journal*, 34(1), 1–34. DOI: 10.18489/sacj.v34i1.820.
- **Type & method:** Positivist quantitative survey. 750 invited, 212 completed (28%). Structured questionnaire piloted with 10 practitioners. Two Likert scales: project outcome frequency (budget, time, three quality items) and agreement on 26 CSFs adopted from Nasir & Sahibuddin (2011). Cronbach's alpha (0.747 to 0.941), descriptive statistics, Pearson correlation in SPSS 25.
- **Context:** South African software industry. Not GSD. The study is deliberately not method-specific ("not based on any specific software development method"). Respondents were 52% developers, 8.5% BAs, 7.1% PMs, 6.1% data scientists, 5.2% senior managers.
- **Key findings:**
  - Top five CSFs by mean: committed and motivated team (4.52), user/client involvement (4.41), clear requirements and specifications (4.37), clear objectives and goals (4.36), good leadership (4.35) (Table 8; 4.1).
  - "Realistic schedule" had a mean of 4.07 (process rank 11). "Frozen requirement" had the lowest mean (3.38). Only three factors fell below 4: monitoring and control, end-user training, frozen requirements (3.2; Table 8).
  - **Time is the weakest success dimension:** "completed on time or earlier" mean 3.33 (66%), budget 3.57 (71.4%), quality about 4.08 (Table 11; 4.2).
  - People, process and technical constructs correlate only weakly with outcome (r = 0.235, 0.275, 0.219; p < 0.01) (Table 9).
  - The literature review notes that organisations combine Waterfall and Agile, and that "a hybrid project management approach was introduced to the software industry" (Lalic et al., 2022) (2 Literature Review).
- **Relevance to plan-vs-actual effort discrepancy:** Moderate and indirect. Time and schedule adherence is the dimension practitioners most often miss, which supports the thesis's phenomenon. The CSF list contains several *process* factors that map onto estimate-vs-actual drivers: clear requirements, realistic schedule, proper planning, frozen requirements, change and configuration management, up-to-date progress reporting, monitoring and control. There is no GSD angle.
- **Usable constructs/factors:** Nasir & Sahibuddin's 26 CSFs in three categories, People (7), Process (16) and Technical (3) (2.2.1–2.2.3; Table 8). The technical factor "Complexity, project size, duration, and number of organisations involved" is a natural covariate for the quantitative strand. Table 10 compares rankings from this study, Nasir & Sahibuddin, CHAOS and the Prosperus Report. Iron-triangle success criteria are in Table 4.
- **Methodological precedent:** Instrument reuse (adopting an established factor list as Likert items), a pilot with 10 practitioners, and reliability testing with Cronbach's alpha. Useful if the thesis adds a short practitioner questionnaire to triangulate interview themes.
- **Quotable lines:**
  - "Organisations are prone to combine the Waterfall and Agile methods (C. Marnewick & Marnewick, 2019)." (2 Literature Review)
  - "However, it is noteworthy that the organisations performed poorly on the "the project was completed on time or earlier" indicator." (4.2 State of software project success)
- **Conversion / quality flags:** Table 3 is badly garbled in the conversion (factors misaligned across categories). Use Table 8 or the 2.2.x lists instead. The paper's own interpretation of Table 9 is contradictory: it says "no significant correlation" and then says all three are significant at p < 0.01.
- **Relevance score: 3/5.** It offers a solid CSF framework and evidence that schedule is the weakest outcome, but it is not GSD and does not measure estimation. **Chapter:** Bab 2 theory (CSF and project-success framing), minor Bab 4/5.

---

## 4. Bundhun & Sungkur (2021), Framework to overcome communication challenges in agile distributed teams (Mauritius case)

- **Citation:** Bundhun, K., & Sungkur, R. K. (2021). Developing a framework to overcome communication challenges in agile distributed teams: Case study of a Mauritian-based IT service delivery centre. *Global Transitions Proceedings* (KeAi/ScienceDirect; peer review under TESConf 2019; available online 12 Aug 2021). The converted file has no DOI.
- **Type & method:** Mixed-methods case study in three stages: (1) SLR of communication challenges; (2) semi-structured interviews (convenience sampling) plus **participant observation over one 4-week sprint** by an employee-researcher, with selective coding against five a-priori core variables; (3) the proposed framework evaluated by survey (n = 157 against a calculated sample of 154), five-point Likert plus open questions, Cronbach's alpha 0.769 to 0.918, median/mode analysis.
- **Context:** IT service delivery centre in Mauritius (more than 3,000 employees). The observed project ran between Mauritius and France. **Scrum**: sprint planning, daily scrum, review and retrospective held virtually. Tools: MS Teams, Outlook, Jira, Azure DevOps.
- **Key findings:**
  - Core codes: communication process, communication tools, language barriers, time-zone differences, teamwork/trusted relationships (Table 2).
  - Teams held a *second* daily meeting for clarifications, which "should not occur" and signals poor communication with onshore (4.1).
  - Language barriers lead to misinterpretation, which causes rework or the wrong solution and then project delays (4.3).
  - Time-zone issues: unavailability to answer queries, work outside normal hours, night shifts, missed meetings, dependency on asynchronous information (4.4).
  - Trust issues: hesitation to communicate, a few members carrying most communication, limited information exchange, conflicts (4.5).
  - 69.4% rated the framework components effective or very effective (51.3% effective, 18.1% very effective) (6; Table 4).
- **Relevance to plan-vs-actual effort discrepancy:** Moderate. The paper explicitly links poor distributed communication to **rework**, **delays** and **extra meetings**, all of which are effort not usually in an estimate. It also repeats the claim that distributed development "takes 2.5 times more effort" than co-located development (no source given in the text). The setting is Scrum, so transfer to a hybrid process is partial.
- **Usable constructs/factors:** The five core variables (4. Schematic Analysis, Table 2) and the sub-issue bullet lists under 4.3 to 4.5. The framework components named in the text: communication standards (rules of responsiveness, communication media, norms of behaviour), communication tools, and solutions and guidelines for language barriers, time-zone differences and trusted relationships (5.1; Table 3). The full framework is only in Fig. 2 (image, not in the text).
- **Methodological precedent:** An explicit "mixed-method case study" label, close to the thesis design. Shows insider participant observation across one iteration cycle, selective coding with predefined core variables, and a quantitative follow-up survey with reliability testing (3.2 to 3.6). This is a precedent for an insider-researcher stance, if that applies to the student.
- **Quotable lines:**
  - "It has even been reported that software development by DSD takes 2.5 times more effort than if it was developed by co-located teams." (1. Introduction; no citation attached in the text)
  - "Misinterpretations of exchanged information leading to rework or developing the wrong solution, eventually leading to project delays" (4.3 Language barriers)
  - "This second meeting usually should not occur, and this shows the lack of communication with onshore team members." (4.1 Communication practice in organisation)
- **Conversion / quality flags:** In the conversion, Section 4 text is interleaved out of order and Table 1 cells spill across columns. The framework figure is not in the text. The number of interviewees is not stated (only P5 and P8 are named). In the paper itself, several references ([30], [31], [33], [34], [36], [37]: IoT, image encryption, hybrid vehicles) are unrelated to the claims they support, so treat it as a lower-rigour source.
- **Relevance score: 3/5.** It is a useful mixed-methods case-study precedent and links communication problems to rework and delay. It is Scrum-based and methodologically weak. **Chapter:** Bab 2 related work, Bab 3 method (mixed-methods case-study precedent).

---

## 5. Jolak, Wortmann, Chaudron & Rumpe (2018), Does Distance Still Matter? Revisiting Collaborative Distributed Software Design

- **Citation:** Jolak, R., Wortmann, A., Chaudron, M., & Rumpe, B. (2018). Does Distance Still Matter? Revisiting Collaborative Distributed Software Design. The converted file does not name the venue or DOI. The "FOCUS: Collaborative Modeling" headers and sidebar layout suggest *IEEE Software*, which should be verified.
- **Type & method:** Exploratory multiple-case study. Three co-located pairs (C1 to C3, from an earlier study) and three distributed pairs (D1 to D3, Aachen to Gothenburg) worked on the same design task (a traffic-signal simulator) with the same timing. Distributed pairs used OctoUML on smart whiteboards with videoconferencing. About 10 hours of sessions and more than 2,000 discussion events were coded manually with the McManus & Aiken conversation-skill taxonomy and Weinreich et al.'s design-decision taxonomy. A post-session questionnaire was also used.
- **Context:** Germany and Sweden. Six professional designers with 3 to 7 years' experience (automotive, networking, traffic technology). Only the design activity is covered. No PM process is involved.
- **Key findings:**
  - Distributed pairs made fewer *problem-domain* design decisions, mostly assumptions. Distance obstructs establishing mutual understanding, so remote partners tacitly assume shared understanding (How Distance Affects Design Decisions).
  - Distributed pairs had fewer creative-conflict (argue/mediate) discussions but *more* conversation (maintenance, task, acknowledge). The authors attribute this to coordination overhead and lack of awareness (How Distance Affects Collaborative Communication).
  - Distributed pairs gave fewer "Inform" statements, so they discussed decision rationale less.
  - Reported challenges: technological (connection instability, CPU overload, voice quality) and social (lack of awareness of body language and gestures, lack of trust because partners had not met).
  - Recommendations: build trust before sessions, establish common ground, add explicit triggers for creative conflict.
- **Relevance to plan-vs-actual effort discrepancy:** Indirect. It gives a micro-level mechanism: distance adds coordination and maintenance talk (overhead) and lets unverified assumptions about the problem domain pass. Those assumptions can surface later as rework. This may help explain why cross-site epics, especially design-heavy or requirement-ambiguous ones, overrun. The evidence is small-scale and limited to design.
- **Usable constructs/factors:** Technological vs social challenges (Olson & Olson framing, intro). The design-activity triad of modelling, reasoning and communication. Awareness, trust and common ground (The Challenges of Distributed Design). The conversation-skill and design-decision classification (Fig. 4, image only).
- **Methodological precedent:** Comparing co-located and distributed conditions on the same task. This suggests a quantitative analysis for the thesis: compare estimate deviation for single-site vs cross-site tasks/epics in the effort export. It also shows fine-grained coding of interaction events.
- **Quotable lines:**
  - "Distant collaboration requires more management overhead and discussion about work coordination." (How Distance Affects Collaborative Communication)
  - "Indeed, the distributed designer making an assumption often implicitly considered that the remote partner understood it, thus producing fewer problem domain design decisions." (How Distance Affects Design Decisions)
- **Conversion / quality flags:** All quantitative results are in figures (images), so there are no counts in the text. Reference 14 is split across the page break. Venue is unconfirmed.
- **Relevance score: 2/5.** The mechanism is useful for discussion, but the study is a small design-session comparison with no effort or PM data. **Chapter:** Bab 2 related work (distance effects), Bab 4/5 discussion.

---

## 6. Khan, Shameem, Nadeem & Akbar (2021), Agile trends in Chinese GSD industry: Fuzzy AHP based conceptual mapping

- **Citation:** Khan, A. A., Shameem, M., Nadeem, M., & Akbar, M. A. (2021). Agile trends in Chinese global software development industry: Fuzzy AHP based conceptual mapping. *Applied Soft Computing* (Elsevier). Received 15 Jun 2020, accepted 6 Jan 2021. The file has no DOI; the Elsevier PII in reference links is S1568-4946(21)00013-2.
- **Type & method:** Snowballing literature survey on Google Scholar (92 studies) produced 23 success factors for scaling agile in GSD. Kendall's W = 0.826 between authors and external reviewers. The factors were conceptually mapped to four categories (Ramasubbu's framework) and refined with Norwegian experts. Survey of 83 practitioners (35 visited in person in Nanjing; 48 online via WeChat, QQ, LinkedIn and ResearchGate; Nov 2019 to Jan 2020), five-point Likert, frequency analysis. FAHP with 23 respondents (MATLAB, Chang's method, CR < 0.1).
- **Context:** Chinese GSD industry. Respondents came from many cities, **including Shenzhen**, plus Nanjing, Beijing, Shanghai, Hangzhou, Suzhou, Guangzhou, Chengdu, Chongqing, Wuhan and others (Table B.17). Agile frameworks used: Scrum, XP, Kanban, Lean, FDD, Crystal.
- **Key findings:**
  - Communication and control (SF13) had 95% positive agreement and ranks first locally and globally (LW 0.382, GW 0.165) (6; 9.2).
  - Organizational Management is the top category (0.434), then Technology (0.365), Team (0.105) and Process (0.094) (Table 10; 9.2).
  - The next priorities are arrange social activities (SF7, GW 0.157), engineering excellence (SF3, GW 0.157; it notes that continuous delivery pressure creates technical debt needing more effort) and maturity model for agile transformation (SF23).
  - "Use a large-scale agile framework" (SF21) had the most negative responses (23%). Respondents said SAFe and LeSS do not address GSD (6).
  - Chinese-specific barriers: Mandarin vs English, indirect communication style using analogies and stories, and the cultural norm that saying "no" to superiors is rude. Failing to finish on time can be seen as irresponsible (1. Introduction).
- **Relevance to plan-vs-actual effort discrepancy:** Moderate and context-specific. The cultural point bears directly on estimates: if engineers in a Chinese site avoid saying "no" or flagging risk to superiors, estimates and status reports may be optimistic, and discrepancies surface late. Language and communication-style barriers add clarification and rework effort between the Shenzhen and Indonesia/Singapore teams. Workflow transparency (SF11) relates to how visible actual progress is.
- **Usable constructs/factors:** 23 success factors in four categories: Organizational Management, Team, Technology, Process (Table 2, Table 3, Fig. 1). Factors relevant for coding include SF11 Workflow transparency, SF13 Communication and control, SF10 Selecting and customizing the approach (hybrid tailoring), SF16 Instant feedback, SF17 Skilled human resources, SF22 Planning (define roles and responsibilities, dependencies). The cultural communication barriers in 1. Introduction (language, communication style, organizational culture) can be used as interview probes for the Shenzhen site.
- **Methodological precedent:** Same template as Akbar et al.: literature, then survey, then FAHP. Also shows physical access to firms through a science-park executive and Chinese social platforms (WeChat, QQ) for recruitment, which is useful if Shenzhen staff are hard to reach. It defends small FAHP samples (n = 23) (8, Step 2). Appendix A gives a sample questionnaire.
- **Quotable lines:**
  - "However, it is not that straightforward in Chinese organizational culture and considers rude to say no to the boss or superiors." (1. Introduction)
  - "It could also be considered irresponsible behavior in case of not completing the task on time [16,17]." (1. Introduction)
- **Conversion / quality flags:** Table 15 (local and global weights) and Table B.17 (respondents) are garbled in the conversion, with process-category rows misaligned. The prose in 9.2 has the clean key numbers. The paper itself is inconsistent: Table 8 category weights (0.366/0.173/0.292/0.168) differ from Table 10 (0.434/0.105/0.365/0.094), and the Section 5 prose swaps the labels SF7 and SF13. The focus is *agile scaling*, which differs from the thesis's non-Scrum process.
- **Relevance score: 3/5.** It gives Chinese-site cultural and communication factors (including Shenzhen respondents), but it is about agile-scaling success factors, not estimation. **Chapter:** Bab 2 related work (China GSD context), Bab 4/5 discussion.

---

## 7. Zahedi, Shahin & Ali Babar (2016), Systematic review of knowledge sharing challenges and practices in GSD

- **Citation:** Zahedi, M., Shahin, M., & Ali Babar, M. (2016). A systematic review of knowledge sharing challenges and practices in global software development. *International Journal of Information Management* (Elsevier). Received 6 Jul 2015, accepted 13 Jun 2016. The converted file has no DOI or volume.
- **Type & method:** SLR following Kitchenham & Charters. Scopus search (1,320 hits, 7 Sep 2014), cross-check with Nidhra et al. (2013), and snowballing gave 61 empirical primary studies (2000 to Sep 2014). Analysis used **thematic analysis (Braun & Clarke, six phases)** for challenges and practices and descriptive statistics for context.
- **Context:** A cross-study synthesis. Primary studies are mostly offshore-outsourcing (70 cases) or offshore-insourcing (30), mostly 2 sites (82 cases), mostly large organisations. Locations are dominated by India (57) and the USA (42); China appears 7 times and Singapore once, and Indonesia is absent (Table 5). Of the primary studies, 43 are case studies and 49 use interviews.
- **Key findings:**
  - 16 knowledge-sharing challenges and 16 practices in 6 themes: Management, Team Structure, Work Processes/Practices, Team Cognition, Social Attributes, Technology (Tables 7 and 8; 11).
  - The most frequent challenges are **Cost of knowledge sharing** (7 studies), **Contextual difference** (7), **Lack of openness** (7), **Employee turnover** (6) and **Documentation problems** (6) (Table 9).
  - Knowledge-sharing costs (travel, virtual communication, codification, filtered information) "might not be known beforehand" and "impact project plans" (6.1.1; 10).
  - Knowledge-sharing activities are low priority and get "sacrificed" under harsh deadlines. Onshore staff treat offshore questions as second priority (6.1.3).
  - Turnover forces knowledge to be transferred repeatedly to newcomers (6.1.2). Domain and business knowledge is tacit and context-bound, so remote teams misinterpret requirements (6.4.1).
  - Top practices: Temporary collocation (17), Frequent communication (12), Groupware (12), Boundary spanners (10), Verifying understanding through reverse presentation and similar techniques (10) (Table 9). One study (P30) recommends **estimating the time required for knowledge transfer**, such as answering questions, and making it transparent (7.1.1).
- **Relevance to plan-vs-actual effort discrepancy:** Strong conceptual link. It names a specific class of **hidden, unestimated effort** in GSD: knowledge transfer, clarifications, re-onboarding after turnover, documentation upkeep, and correcting misread domain requirements. These costs are explicitly said to be unanticipated and to disrupt plans. This supports hypotheses that cross-site tasks and epics, or those with new joiners or domain-heavy requirements, deviate more. The practice list gives interview prompts about mitigation.
- **Usable constructs/factors:** The six-theme taxonomy with Ch1 to Ch16 (6. Knowledge sharing challenges; Table 7) and PR1 to PR16 (7. Knowledge sharing practices; Table 8). Particularly codable: Ch1 Cost of knowledge sharing, Ch2 Employee turnover, Ch3 Low priority perception, Ch4 Vague role definitions between sites, Ch6 Documentation problems, Ch7 Group awareness (task status and interdependencies between sites), Ch9 Contextual difference, Ch13 Lack of openness (reluctance to ask questions), Ch14 Linguistic distance. The contextual attributes to report are collaboration model (onshore/offshore × insourcing/outsourcing), number of sites, organisation size (5.1 to 5.3).
- **Methodological precedent:** A detailed, citable description of Braun & Clarke thematic analysis applied to software-engineering data (2.5.2), usable for the interview strand. A strong call to *report context*: business domain, distribution strategy, team size, methodology, maturity (10. Discussion). The thesis can position itself as answering that call: offshore-insourcing (same company), 3 sites, fintech, hybrid process.
- **Quotable lines:**
  - "Our review underscored that sharing knowledge in GSD can be associated with costs (e.g., for travelling between sites, maintaining detailed documentation) that may not be expected beforehand, which impact project plans." (10. Discussion)
  - "It was evident that knowledgesharing activities were ranked as low-priority (P30, P46, P47) that could be sacrificed (e.g., cutting allocated time and budget) when the team faced harsh deadlines." (6.1.3 Low priority perception to knowledge sharing activities)
  - "...causes sharing project knowledge repetitively with newcomers (P48, P49, P32), which is not only time-consuming but also de-motivating for knowledge sources (P49)." (6.1.2 Employee turnover)
- **Conversion / quality flags:** Table 4 (research design attributes) is an image only, but the counts are repeated in the prose of 4.1 to 4.3. Otherwise the conversion is clean and complete, including Appendix A.
- **Relevance score: 4/5.** It gives the best theoretical account of hidden GSD effort (knowledge-transfer cost) and a ready thematic-analysis precedent. It covers effort only indirectly and has little coverage of Asian insourcing. **Chapter:** Bab 2 theory (knowledge-sharing taxonomy), Bab 3 method (thematic analysis), Bab 4/5 discussion.

---

## Group synthesis

### What this cluster contributes
- **Explanatory vocabulary for hidden effort in GSD.** Together the papers show *why* actual effort can exceed plan when work spans sites. The causes are coordination and communication overhead (Jolak, Bundhun), asynchronous wait time and lost days (Beecham, Bundhun), unanticipated knowledge-transfer cost and re-onboarding after turnover (Zahedi), requirement ambiguity and late requirements churn (Beecham, Bogopa, Zahedi), role and process ambiguity across sites (Akbar, Beecham, Zahedi), and culture-driven reluctance to raise problems (Khan 2021, Zahedi "lack of openness").
- **Codable taxonomies for interviews.** Akbar's 20 GSD-PM challenges (People/Business/Change), Zahedi's 6-theme knowledge-sharing taxonomy (16 challenges, 16 practices), Nasir & Sahibuddin's 26 CSFs via Bogopa (People/Process/Technical), Khan 2021's 23 factors (Org Mgmt/Team/Technology/Process), and Beecham's GSD issue groups.
- **Direct support that estimation is a GSD problem.** Akbar ranks "Lack of accurate effort estimation" as the top GSD-PM challenge. Bogopa finds time to be the weakest project-success dimension (66%).
- **Methodological precedents.** Beecham (24 multi-site semi-structured interviews with PMs, architects and managers, documents, content analysis, plan-driven financial-services firm). Bundhun (explicit mixed-methods case study with an insider researcher, then a survey). Zahedi (Braun & Clarke thematic analysis). Akbar and Khan 2021 (FAHP to prioritise factors with small expert samples). Jolak (comparing co-located and distributed conditions, which can be reused as single-site vs cross-site task comparison in the effort data).
- **A non-agile anchor.** Beecham is the only empirical GSD case in a plan-driven organisation, and it records staff disagreeing about which process they follow, which matches a hybrid setting. Bogopa notes that organisations combine Waterfall and Agile (hybrid).

### Recurring factors (number of the 7 papers that substantively discuss each)
| Factor | Count | Papers |
|---|---|---|
| Communication problems / overhead | 7 | Akbar, Beecham, Bogopa, Bundhun, Jolak, Khan 2021, Zahedi |
| Tools / infrastructure limitations | 7 | Akbar, Beecham, Bogopa, Bundhun, Jolak, Khan 2021, Zahedi |
| Knowledge transfer / common ground / domain knowledge | 6 | Akbar, Beecham, Bundhun, Jolak, Khan 2021, Zahedi |
| Time-zone / temporal distance | 5 | Akbar, Beecham, Bundhun, Khan 2021, Zahedi |
| Trust | 5 | Akbar, Beecham, Bundhun, Jolak, Zahedi |
| Language / cultural differences | 5 | Akbar, Beecham, Bundhun, Khan 2021, Zahedi |
| Requirements ambiguity / change | 5 | Akbar, Beecham, Bogopa, Jolak, Zahedi |
| Unclear roles and responsibilities | 5 | Akbar, Beecham, Bogopa, Khan 2021, Zahedi |
| Process asymmetry / undefined or tailored process | 5 | Akbar, Beecham, Bogopa, Khan 2021, Zahedi |
| Estimation / schedule realism / plan disruption (explicit) | 5 | Akbar, Beecham, Bogopa, Bundhun, Zahedi |
| Awareness / visibility of status and dependencies | 4 | Akbar, Jolak, Khan 2021, Zahedi |
| Staffing, skills and turnover | 4 | Beecham, Bogopa, Khan 2021, Zahedi |
| Overtime / out-of-hours work | 2 | Beecham, Bundhun |

Only Akbar treats *effort estimation* as a named construct. In the other four papers in the estimation row, it appears as an outcome (schedule slip or plan disruption) or a passing claim.

### What the cluster does NOT cover that the thesis needs
- **No quantitative estimate-vs-actual analysis.** None of the papers measures deviation at task or epic level, uses accuracy metrics (e.g., MRE/BRE, over/under-run ratio), or links factors to deviation size. The quantitative strand needs the effort-estimation literature. In the same folder: Jørgensen (2014); Usman & Britto (2016) on estimation in co-located vs distributed agile.
- **Estimation process and human bias.** Who estimates (TL vs engineer vs PM), expert judgement, anchoring and optimism, padding, and the effect of estimates as targets are absent.
- **Hybrid process.** Every empirical paper here is agile (Bundhun, Khan 2021) or plain plan-driven (Beecham), or not method-specific (Bogopa). How phase gates, upfront estimation of epics, and iterative execution interact in a hybrid process is not covered.
- **The ShopeePay configuration.** No paper covers intra-company (offshore-insourcing) GSD across Indonesia, Singapore and China. Zahedi's corpus lists China 7, Singapore 1 and Indonesia 0, and is dominated by US–India outsourcing. Time-zone distance is a major factor in this literature, but it is minimal for UTC+7/UTC+8 sites. Language (Bahasa Indonesia, English, Mandarin), communication style and hierarchy norms are likely more important. Khan 2021 is the only source on Chinese-site culture.
- **Fintech and organisational context.** None covers regulatory or compliance-driven scope change, payment-domain complexity, or the effect of a business unit separating from its parent (shared platforms, cross-org dependencies).
- **Dependency and wait-time effort.** Cross-team dependencies, blocked work and integration with other teams are mentioned (Akbar Ch4; Zahedi Ch7) but not studied. They also bear on how the effort export records waiting time compared with working time.
- **Data-quality caveat for the export.** Beecham and Bundhun show unrecorded overtime. No paper discusses how logged "actual effort" can under- or over-state real effort, which the thesis must address in Bab 3.
