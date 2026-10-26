# Literature notes, cluster D: cross-border PM practice and site context

Thesis lens: plan-vs-actual effort discrepancy (tasks and epics) at ShopeePay. The engineering teams are spread across Indonesia, Singapore and Shenzhen and work under a hybrid, non-Scrum method. The design is a mixed-methods case study: an estimate-vs-actual export plus interviews with TLs, senior engineers, PMs and product managers.

Source directory: `/Users/condro/Personal/School/thesis/references/md/unclassified/`

---

## 1. Zwikael et al. (2022): Variation in project management practices across borders

**Citation:** Zwikael, O., Pathak, R. D., Ling, F. Y. Y., Titov, S., Husain, Z., Sharma, B., Tay, C. Y., & Samson, D. (2022). Variation in project management practices across borders. *Production Planning & Control*, 33(13), 1270-1282. DOI: 10.1080/09537287.2020.1858362. (Published online 22 Feb 2021; received 1 Jun 2020, accepted 11 Nov 2020.)

**Type & method:** Quantitative cross-national survey. 1,166 project managers in 7 countries rated how much they used 26 PM practices on their last completed project, on a 5-point Likert scale. The 26 practices come from the PMPQ model (Zwikael & Globerson 2004): 9 PMBOK knowledge-area planning practices and 17 organisational-support practices. The independent variables are the 9 GLOBE national-culture scores (House et al. 2004), assigned at country level. The analysis is a multilevel (hierarchical linear) model in Stata, with projects nested in countries. It reports the variance partition coefficient (VPC) and a likelihood-ratio test against a single-level model. Questionnaires were given in local languages.

**Context:**
- Countries and sample sizes: New Zealand 315, Israel 275, India 204, Russia 173, Japan 125, Singapore 41, Malaysia 33.
- Industry: software 32.8% overall, government 15.1%, construction 11.6%. Software is 25.1% by project type.
- Caveat: Table 1 shows the Singapore sample is 100% construction (n = 41) and 0% software.
- China and Indonesia are not in the sample.

**Key findings:**
- Of the nine hypotheses, the paper says "only H3 and H9 were supported". Performance orientation has a significant positive effect, and gender egalitarianism a significant negative effect, on the adoption of several PM practices (Results, Hypotheses testing).
- Uncertainty avoidance (H1) and future orientation (H2) did not significantly predict planning practices, although the paper argued they were the dimensions most closely tied to planning (Theory development; Hypotheses testing).
- Performance orientation was positively associated with:
  - time management (coef. 0.3182, p = .003, VPC 6.6%)
  - communications management (1.6030, p < .001, VPC 18.7%)
  - supportive project organisational structure (SPOS)
  - PMO involvement (POI) (Table 4)
- Singapore has the highest GLOBE scores in the sample for uncertainty avoidance (5.31), future orientation (5.07) and performance orientation (4.90). Its power distance is 4.99 and its gender egalitarianism 3.70, the second highest (Table 2).
- On practices, Singapore scored lowest of the seven countries on cost management (3.1) and appropriate PM assignment (2.4). It scored 3.8 on time management and highest on PMO involvement (3.9) and project success measurement (3.9) (Table 3 and Tables 5 and 6).
- India had the highest adoption overall (highest on 21 of 26 practices). Russia and Malaysia had the lowest (Results, PM practices across countries).
- The paper explicitly calls for research on "how attitudes towards time and deadlines interact with performance orientation" (Discussion, Performance orientation).

**Internal inconsistencies to watch:**
- H9 predicted *no* association for gender egalitarianism, yet the paper reports a significant negative association and still calls H9 "supported".
- Table 3 marks India (3.7) as highest on POI, while Singapore shows 3.9 in the same row and Table 5 calls Singapore the highest.

Do not lean on either point without checking the PDF.

**Relevance to plan-vs-actual effort discrepancy:**
- The paper measures how much planning and other PM practices are *used*. It does not measure estimation accuracy or schedule or effort overrun, so it cannot be cited as evidence that culture causes estimate deviation.
- What it does support is the premise that national culture shapes which planning and control practices people naturally emphasise, and that global or virtual teams with mixed membership need "cognizant and careful team leadership" (Abstract).
- For a team spanning Indonesia, Singapore and China:
  1. The paper gives GLOBE scores only for Singapore, which is the highest on performance orientation, future orientation and uncertainty avoidance. Indonesia and China would have to be sourced from the original GLOBE study (House et al. 2004).
  2. Its finding that high performance orientation goes with stronger time management and PMO involvement suggests a hypothesis to probe in interviews: Singapore-side PMs or leads may push stricter schedule tracking than the other sites, and that friction could appear as re-planning or as different estimation habits.
  3. Its managerial advice contrasts high-power-distance settings ("give explicit instructions … through formal communications") with high-performance-orientation settings ("emphasize the adoption of time management practices"). This frames how a hybrid, non-Scrum method may be enacted differently at each site.
- Caveats that limit transfer: the Singapore data come from construction PMs only, n = 41; the measures are self-reported; and the data are at country level.

**Usable constructs/factors:**
- GLOBE's nine dimensions (Appendix C; Table 2). The most relevant are performance orientation, power distance, uncertainty avoidance and future orientation.
- PMPQ practice list (Appendix A): Time management plan; Scope; Communications; PMO involvement (POI); Project procedures (PP); Involvement of PM during initiation stage (IPM); Project success measurement (PSM); Use of standard PM software (PMS).
- Andersen's (2016) task perspective vs organisational perspective of PM (Measures, Dependent variables).

**Methodological precedent:**
- The multilevel model (Methodology, Data analysis; Appendix B) is a direct template for the quantitative strand. Task- or epic-level deviation could be modelled with site, team or epic as the higher level, and the VPC reported as the share of deviation variance attributable to site.
- With only 3 sites, level-2 inference would be weak. The paper itself lists "only seven countries" as a limitation.
- The paper is also an example of combining an existing cultural index with practice data. Note that it is purely quantitative, so it gives no precedent for the qualitative strand.

**Quotable lines:**
- "Conversely, poorly managed cultural diversity may increase ambiguity and confusion, and as a result reduce project team effectiveness." (Introduction)
- "Increased uncertainty avoidance logically links with increased planning which is the proactive prevention of 'looseness' in future paths of action." (National cultural and project planning)
- "Project managers should bear in mind that cultural attitudes are difficult to change." (Managerial implications for global project managers)

**Conversion quality:**
- The body text and Tables 1–6 are readable.
- Symbols were mangled: "¼" stands for "=" and "þ" for "+" in the formulas and Appendix B, and the regression equation renders oddly.
- Appendix Table B3 has merged rows (UA and PD share one row; C2 and GE share one row).
- One reference (Ojiako et al. 2015) is truncated.
- Usable overall.

**Relevance score: 3/5.** This is the only paper in the cluster that links national culture to planning and time-management practice. However, it does not measure estimation accuracy, its Singapore data are construction-only, and it omits China and Indonesia.
**Suggested chapter:** Bab 2 (culture and PM practice in GSD; GLOBE as a sensitising lens); Bab 3 (precedent for the multilevel analysis); Bab 4/5 (interpreting site differences).

---

## 2. Zhang, Qiu & Wen (2024): Language policy and planning in Shenzhen during the Greater Bay Area period (bottom-up perspective)

**Citation:** Zhang, C., Qiu, X., & Wen, Y. (2024). The language policy and planning in Shenzhen during the Greater Bay Area period: a bottom-up perspective. *Current Issues in Language Planning*. Published online 30 Dec 2024. DOI: 10.1080/14664208.2024.2447633. Open access under CC BY. **No volume or issue appears in the converted file.**

**Type & method:**
- Quantitative descriptive sociolinguistic survey (structured questionnaire in Chinese, 22 items, completed in person), cross-referenced against government policy documents.
- Of 800 people recruited by convenience sampling from universities, government offices, markets and factories across Shenzhen's 10 districts, 699 were valid, an 87.36% response rate. Data were collected from June 2023 to July 2024.
- The frameworks are Fishman's bilingualism/diglossia patterns, Fishman's domain analysis (topics, interlocutors, locales) and the Lambert & Lambert cognitive, affective and conative model of attitudes.
- Analysis is descriptive percentages only. Ethics approval: Shenzhen University, RECSZU 20230208005.

**Context:**
- Shenzhen, Guangdong, China, within the Guangdong-Hong Kong-Macao Greater Bay Area.
- The sample is general residents, not specifically tech workers: 64.66% aged 18–30, 58.08% undergraduate-educated, 29.18% living in Nanshan district, and 76.97% permanent non-registered (that is, migrant) residents.

**Key findings:**
- The city is a migrant city. In 2022, 66.93% of its 17.66 million residents were non-registered, and the paper says there are "many more migrants than indigenous residents" (The sociolinguistic situation in the context of Shenzhen).
- First languages vary: Mandarin 34.91%, other Chinese varieties 20.89%, Cantonese 15.59%, Hakka 13.88%, Min 11.59%, Shenzhen vernaculars 3.14%, and no foreign-language L1s. 99.28% reached "fair" (Level 3) or better in Mandarin, and 82.69% were bilingual (Findings, Mandarin-dominated bilingualism…).
- Only 26.75% reported fair or better proficiency in a foreign language, of which English was 90.37% (same section).
- Mandarin dominates work settings: about 78.25% for study/work topics, 82.55% with classmates/coworkers and 78.11% at school/workplace. Foreign-language use was "far less frequent", though concentrated in work settings at roughly 11.59%, 12.16% and 14.02% respectively (Table 2 and text). **Table 2 is garbled in the conversion, so verify these figures in the PDF before citing.**
- On attitudes:
  - English and other foreign languages are valued purely instrumentally: 82.12% link them to higher employability and income, and 0% say they represent national or regional identity.
  - Mandarin is near-universally accepted: 99.86% see it as the prestige language, and 99.14% say residents should be required to learn it.
  - Only 22.46% support promoting foreign languages, and 35.34% support requiring residents to learn them (The acceptance of Mandarin prestige…).
- The authors pitch English as a growing need for Shenzhen's role in international trade under the GBA plan, and frame its promotion as reflecting grassroots demand as well as top-down policy (Discussion and implications).

**Relevance to plan-vs-actual effort discrepancy: weak to moderate, as context only.**
- This is the only paper in the cluster with *current* evidence on the working-language environment at one of the thesis sites.
- It supports a plausible case-context claim. Shenzhen's everyday and workplace communication is Mandarin-dominated, and only a minority of residents report working-level English. If the ShopeePay cross-site working language is English, as it plausibly is with Indonesia and Singapore (the student should confirm), language could add friction to requirement clarification, estimation discussions and handovers. That friction is a candidate explanatory theme to probe in interviews.
- Limits:
  - The sample is general residents, not software engineers, who are likely more educated and more English-exposed.
  - All data are self-reported.
  - The study says nothing about work practices, estimation or coordination.
- It cannot support any claim about engineers' English proficiency at ShopeePay.

**Usable constructs/factors:**
- Fishman's four bilingualism/diglossia patterns (Bottom-up LPP: language behaviour and language attitudes at the individual level).
- Domain analysis: topics, interlocutors, locales (Data sources, data collection, and data analysis).
- Instrumental vs cultural/identity value of a language (The acceptance of Mandarin prestige and bilingual varieties in language attitudes).
- Migrant-city demographic profile (The sociolinguistic situation in the context of Shenzhen).

**Methodological precedent:** Weak for this thesis. It is descriptive survey statistics triangulated with documents. The authors acknowledge that self-reports may not match reality and call for qualitative follow-up such as interviews and observation (Conclusion). That supports the thesis's own mixed-methods rationale only in a generic way.

**Quotable lines:**
- "These figures reveal that today there are many more migrants than indigenous residents in the population of Shenzhen." (The sociolinguistic situation in the context of Shenzhen)
- "Overall, bilingualism was widespread in Shenzhen and presented a Mandarin-dominated pattern." (Mandarin-dominated bilingualism in language proficiency and functional compartmentalisation in language use; the hyphen is lost in the converted file as "Mandarindominated")
- "The participants' use of foreign languages (the language was English more than 90% of the time) was far less frequent and mainly occurred in the formal/public settings of study/work, classmates/coworkers, and school/workplace." (same section)

**Conversion quality: partly garbled.**
- **Table 2** (language use by domain) has scrambled rows and columns. The language labels sit in the last row and the cells are unlabelled strings of percentages, so the per-language values must be inferred from column order. Verify against the PDF.
- **The policy document list** says "eleven retrieved government documents", but item (11) is missing; the list ends at "(10) … and".
- **The Appendix questionnaire** is incomplete: item 3 (age) and several response options are missing.
- Soft hyphens appear throughout ("govern­ ments", "class­ mates").
- The narrative text and Table 1 are fine.

**Relevance score: 2/5.** It gives current, site-specific evidence on Shenzhen's Mandarin-dominant workplace language and limited English use. That is useful for case context and for interpreting coordination themes, but the sample is not tech workers and the paper says nothing about estimation.
**Suggested chapter:** Bab 3 (case context: the Shenzhen site); Bab 4/5 (if interviews surface language or communication issues).

---

## Group synthesis

**What this cluster contributes:**
- **One substantive PM paper (Zwikael et al. 2022).**
  - Theory: it gives a citable basis for the claim that national culture shapes which planning and control practices project managers adopt, and for the GLOBE dimensions as a sensitising lens for site differences.
  - Data: Singapore's GLOBE profile, the highest in its sample on performance orientation, future orientation and uncertainty avoidance.
  - Method: the multilevel-modelling template (VPC, likelihood-ratio test) can be borrowed to analyse estimate-vs-actual deviation nested by epic, team or site.
  - Limits: it measures how much practices are used, not estimation accuracy; its Singapore data are construction-only (n = 41); and China and Indonesia are absent.
- **One usable context paper (Zhang et al. 2024)**, with current (2023–24) evidence that Shenzhen is a migrant city with Mandarin-dominant workplace communication, where only about a quarter of residents report working-level foreign-language (mostly English) proficiency. This supports a carefully hedged Bab 3 statement about potential language friction at the Shenzhen site. Table 2 must be verified against the PDF.

**What is missing:**
1. **The Indonesian site.** Nothing here covers Indonesian work culture, language use or PM and estimation practice. Zwikael's sample excludes Indonesia, so its GLOBE scores, and China's, would have to come from the original GLOBE study (House et al. 2004).
2. **Software effort estimation itself.** The cluster has nothing on expert-judgment estimation, optimism or planning-fallacy biases, estimate-vs-actual error metrics (such as MRE/MMRE or relative error), or task vs epic granularity.
3. **Global Software Development.** Nothing addresses temporal, geographic or socio-cultural distance, time-zone overlap, hand-offs or coordination cost in distributed teams. Zwikael only mentions "global virtual teams" in passing.
4. **Hybrid project-management and development methodologies.** No paper addresses hybrid (neither Scrum nor waterfall) approaches or how planning and re-planning work in them.
5. **Site-specific tech-workplace context.**
   - Singapore: nothing on engineering or tech-industry work culture, as opposed to urban policy.
   - Shenzhen: nothing on tech-industry working practices; the only Shenzhen paper is a general sociolinguistic survey.
6. **Fintech or e-wallet context.** Nothing covers regulatory or compliance-driven work as a source of unplanned effort, or the organisational context of a business unit spun out of an e-commerce parent.
7. **The cross-site working language.** Nothing examines English as a lingua franca in multinational software teams, which is the more direct literature for the language-friction theme Zhang et al. (2024) hints at.

**Per-paper scores:**
- Zwikael et al. 2022: **3/5.** Bab 2, Bab 3 (method), Bab 4/5.
- Zhang, Qiu & Wen 2024: **2/5.** Bab 3 (Shenzhen context), Bab 4/5.
