---
title: "Identification and Prioritization of Agile Requirements Change Management Success Factors in the Domain of Global Software Development"
source: "references/classified/Kamal et al. - 2020 - Identification and Prioritization of Agile Requirements Change Management Success Factors in the Do.pdf"
type: "paper"
pages: 13
converter: "docling, ocr=regions"
converted: "2026-10-27"
---

![Image](Kamal%20et%20al.%20-%202020%20-%20Identification%20and%20Prioritization%20of%20Agile%20Requirements%20Change%20Management%20Success%20Factors%20in%20the%20Do_artifacts/image_000000_c13693b65d6b53953458153484fbac48641b7600dcbb4f625e48e90ca48cb69b.png)

Received February 5, 2020, accepted February 15, 2020, date of publication February 27, 2020, date of current version March 13, 2020.

Digital Object Identifier 10.1109/ACCESS.2020.2976723

# Identification and Prioritization of Agile Requirements Change Management Success Factors in the Domain of Global Software Development

TAHIR KAMAL 1 , QINGHUA ZHANG 1,2 , MUHAMMAD AZEEM AKBAR 3 , MUHAMMAD SHAFIQ 1 , ABDU GUMAEI 4 , AND AHMED ALSANAD 4

1 School of Computer Science and Technology, Chongqing University of Posts and Telecommunications, Chongqing 400065, China

2 Chongqing Key Laboratory of Computational Intelligence, Chongqing University of Posts and Telecommunications, Chongqing 400065, China

3 College of Computer Science and Technology, Nanjing University of Aeronautics and Astronautics, Nanjing 211100, China

4 Research Chair of Arti�cial Intelligence (RCAI), Department of Information Systems, College of Computer and Information Sciences, King Saud University, Riyadh 11451, Saudi Arabia

Corresponding authors: Qinghua Zhang (zhangqh@cqupt.edu.cn) and Ahmed Alsanad (aasanad@ksu.edu.sa)

This work was supported by the National Science Foundation of China under Grant 61876201.

ABSTRACT The economic and strategic gains motivated the majority of software �rms to adopt global software development (GSD). The adoption of GSD is not straightforward. The geographical distance between the GSD teams causes the various problems for the implementation of agile software development activities, particularly, that related to requirements change management in agile (ARCM). The objective of this study is to explore the success factors of ARCM in GSD context and prioritized them based on their signi�cance. The study comprised of two steps: (1) identify the success factors of ARCM using systematic mapping study (SMS) and validate them with industry practitioners using questionnaire survey approach; (2) prioritize the identi�ed success factors by applying the analytical hierarchy process (AHP) approach. A total of 21 success factors that are signi�cant for ARCM process were identi�ed using SMS and questionnaire survey study. The results of AHP shows that allocation of resources at overseas sites, 3C's (communication, coordination and control), geographically distributed change control board (CCB), RCM process improvement expertise and continuous top management support are the highest priority success factors of ARCM process in the context of GSD. The �ndings assist the practitioners to address the most priority success factors in order to successfully implement the ARCM activities in the domain of GSD.

INDEX TERMS Global software development (GSD), agile requirements change management (ARCM), analytical hierarchy process (AHP), success factors.

## I. INTRODUCTION

In Agile software development process, focus should be given on practitioners activities, development with complex documentation, development tools and process, customer collaboration with contract cooperation, and also various changes over the respondent in pursuing a plan [1]. The activities of software development process in agile environment are observed as team oriented [1]. Williams [2] underlined that the agile development process discouraged the

The associate editor coordinating the review of this manuscript and approving it for publication was Por�rio Tramontana .

documentation. Furthermore, they highlighted that activities of agile processes are more concerned with communication and coordination. Quelal et al. [3] indicated that there is no proper documentation exist in agile development process, and the lack documentation causes to increase the complexities of change management process. Akbar et al. [4] underlined that the changes in requirements can be claimed at any stage of software development e.g. from requirements elicitation to software deployment. The causes of requirements changes include: customer consideration, organizational or government policies, change in market queries, competition in market etc. Nurmuliani et al. [5] de�ne the requirement change as

![Image](Kamal%20et%20al.%20-%202020%20-%20Identification%20and%20Prioritization%20of%20Agile%20Requirements%20Change%20Management%20Success%20Factors%20in%20the%20Do_artifacts/image_000001_1862c558185280b7a25763be99c092c0ffd3af32e7a1b1e5da9087ec1763427c.png)

''the tendency of requirements to change over time reacting to the evolving needs of customers, stakeholders, organizations, and the work environment''.

The agile software development as well as requirements change management (RCM) process, both require rich communication and collaboration [6], [7]. However, change management is a complicated activity in agile development environment while adopting GSD paradigm [8], [9]. Khan et al. [10] indicated that the change management is a dif�cult process in single sited environment and it became more complex while adopting GSD. The GSD refer to a ''plan of action in which the knowledge workers carried the software development activities beyond the geographical, cultural and temporal boundaries'' [11]. As the activities of ARCM are communication and coordination oriented, though the ecological gap among offshore sites causes the lack of frequent communication and coordination [12]. Akbar et al. [13] conducted a systematic literature review study and explore the success factors of requirements change management process in GSD context. They further analyzed the identi�ed factors with respect to organization size, organization type and expert's levels. They developed a robust framework by classifying the identi�ed success factors in six core categories of software process improvement. In another study, Akbar et al. [14] identify the requirements change management challenging's faced by the practitioners in the domain of GSD. They classify the investigated challenge with respect to organization size, organization and based on temporal distribution. The literature shows that no empirical study has been conducted, particularly, to explore the in�uencing factors of ARCM process in GSD environment.

In summary, few research studies have highlighted the agile process in GSD in the context to propose new tools or techniques, and particularly they have ignored to reveal the success factors of ARCM process in geographically distributed environment. There is a dire need for a study that assist to understand the ARCM program in GSD environment. This paper investigates the success factors that positively impact the implementation of ARCM activities in the domain of GSD. Furthermore, no study has been conducted to analyze and prioritize the factors that could in�uence the ARCM activities in GSD projects. The basic aim of this paper is to reveal and prioritize the success factors that could positively impact the ARCM process in context of GSD. We apply an analytical hierarchy process (AHP) in order to priorities the challenging factors of ARCM in GSD. The AHP approach has been adopted by several existing studies for solving the complex decision making problems in production houses, managerial policies and various other areas e.g. selection of intelligent building systems [15], prioritizing key success factors of software projects [16], selection of agile software development factors [17], clinical engineering health technology projects assessment [18], selection and evaluation of project in mechanical engineering [19], risk analysis and management of engineering projects [20]. The investigated ARCM challenges were prioritized based on the expert's opinion. The summarized results of this study provide knowledge base for industry practitioners and academic which help to design the plans and policies in order to improve their ARCM practices. The deep analysis of the ARCM success factors helps to address the key areas of ARCM prior to implement the demanded changes in requirements.

## II. BACKGROUND AND MOTIVATIONS

In order to address the challenges of RCM, several frameworks and models were developed. Minhas and Zul�qar [21] developed a change management model that address the commencement of change, assessment of change and the procedure of RCM. This model is helpful for managing the required changes in collocated (single site) environment, but there is no mechanism to deal with the changes in GSD paradigm. Akbar [22] suggested a framework of RCM model for GSD organizations. The model broadly categorized in three core phases i.e. planning the change, assessment of change and implementation of change. The model covers all the important of phase of change management process but lacking to provide the roadmap for the changes in agile development process. Niazi et al. [23] develop a framework to implement the special practice (SP1.3) of the ''capability maturity model integration'' (CMMI) that deal with the management of requirements changes. The model contents are on the basis of existing RCM literature and industrial study. The framework contains �ve phases: ''request'', ''validate'', ''implement'', ''verify'', and ''update''. The Niazi et al. model do not deal with communication and coordination activities in GSD organizations. Similarly, Keshta et al. [24] develop a change management model especially for small and large organizations. The model contains the important phases i.e. ''initiate'', ''validate'', ''implement'', ''verify'', ''update'' and ''release''. In this model there is no way to deal with large organization and also for distributed development paradigm. Moreover, Bhatti et al. [25] developed a formal RCM model having the core phases: ''initiate'', ''receive'', ''evaluate'', ''approve or disapprove'', ''implement'', and ''con�gure''. The model contain all the signi�cant step address the requested changes but there is a lack of batch and veri�cation phase. Ince's [26] has also been developed a model to deal with basic RCM activities to manage the claimed changes. This model comprises of �ve key phases i.e. ''change request'', ''rejection'', ''batch'', ''implementation'', and ''updating''. After applying the evaluation criteria of the model upon each occurred request of change, the change control board will take �nal decision for every individual request of change [27]. Ince's model contains almost all RCM aspects however it fails to cover the veri�cation phase of implemented changes [27]. So, it is very dif�cult to know about the good working of implemented change. The above discussed models and frameworks help to implement the requested changes in context of in-house development [24], [27]�[29].

The above discussed model are signi�cant to manage the RCM especially in single site development paradigm.

![Image](Kamal%20et%20al.%20-%202020%20-%20Identification%20and%20Prioritization%20of%20Agile%20Requirements%20Change%20Management%20Success%20Factors%20in%20the%20Do_artifacts/image_000002_e5087b611fdcf3225a52253e49da7c9444171b33a31970cbc16503267d3b24ce.png)

However, they ignore the RCM process in agile software development environment while adoption GSD paradigm. The requirements change management become more complex in GSD due the lack of frequent communication and coordination between overseas development sites. Based on the above discussion, it is assumed that a little attention has been given to ARCM program implementation in GSD environment, especially about success factors of ARCM process improvement [24], [27]�[30].

## III. RESEARCHMETHODOLOGIES

The aim of study is to explore and prioritize the factors of ARCM program in GSD context. To achieve such research goals, �rst we have used the systematic mapping study (SMS) technique to explore the success factors from the existing literature and validate them with experts working in software industry. Further, we applied the step by step protocols of analytical hierarchy process (AHP) technique to prioritize them on the basis of their signi�cance to ARCM process in GSD context. All the adopted methodologies are brie�y described in the sub-sections and diagrammatically presented in Figure 1.

FIGURE 1. Proposed research methodology.

![Image](Kamal%20et%20al.%20-%202020%20-%20Identification%20and%20Prioritization%20of%20Agile%20Requirements%20Change%20Management%20Success%20Factors%20in%20the%20Do_artifacts/image_000003_8326b73ce8a9dbe868c04c2f62f3e4ee6fa9850884774ed8401caa4f3faffc4b.png)

### A. PHASE 1: LITERATURE REVIEW

The literature review study was conducted to identify the success factors of ARCM process. We have used the systematic mapping study (SMS) approach to conduct the literature review in the light of the guidelines of Peterson [31]. The SMS is different from an ordinary literature review, as it is properly planned and logically performed. All existing evidence on a particular study question is found, evaluated, and summarized; an SMS presents a greater level of validity through its systematic process of �ndings [38]. They recommend a systematic way to conduct the literature review study which is called systematic mapping study (SMS). In literature review study the SMS provides a greater validity due to its systematic data extraction process. In this study, we have adopted the �ve steps, i.e. ''research questions'', ''search process'', ''inclusion and exclusion criteria'', ''data selection'', ''quality evaluation'', ''data extraction'' were adopted. The adopted phases are presented in Figure 1 and brie�y discussed in the subsequent sections.

### 1) RESEARCH QUESTIONS

RQ1: What are the success factors of agile RCM process as reported in the literature?

RQ2: What do practitioners really think about the identi�ed success factors of agile RCM from the literature?

RQ4: How the identi�ed success factors be prioritized?

### 2) SEARCH PROCESS

## a: SELECTION OF DIGITAL REPOSITORIES

We have used systematic mapping study process to search and retrieve relevant primary studies for our paper. To address the research questions, the selection of appropriate literature is important. Chen et al. [32] and Zhang et al. [33] underlined that the selection of appropriate data repositories are signi�cant for the collection of related literature to the study objective. Though, by considering recommendations of Chen et al. [32], Zhang et al. [33] and based on the research experience. We used these �ve subscription based digital databases (i.e. ''IEEE Xplore'', ''ACM Digital Library'', ''Springer Link'', ''Wiley Inter Science'', ''Science Direct'') because they are well established academic repositories for literature publication. Furthermore, we used Google Scholar search primary studies not indexed these �ve databases to avoid missing any relevant study.

## b: SEARCH STRING

We have developed a search string to collect the data from selected databases. The search string was developed using the keywords and their alternative related to the research question [34], Khan et al. [35] and Jayatilleke and Lai [29]. The selected keywords along with their alternative words were based on the existing literature of RCM as well as GSD domain. The keywords and their alternative words were concatenated with Boolean ''OR'' and ''AND''. The used search string is given below:

![Image](Kamal%20et%20al.%20-%202020%20-%20Identification%20and%20Prioritization%20of%20Agile%20Requirements%20Change%20Management%20Success%20Factors%20in%20the%20Do_artifacts/image_000004_d3fe0585e9643860bb201c96b5d37878e698a23c91d65de959a0b032063bf49d.png)

(''factors'' OR ''aspects'' OR ''items'' OR ''elements'' OR ''variables'' OR ''Drivers'' OR ''motivators'') AND (''RCM'' OR ''requirements change management'' OR ''requirements management'' OR ''requirements changes'' OR ''requirements volatility'' OR '' requirements change management practices '' OR ''impact of requirements change management'', OR ''effect of requirements change management'') AND (''Agile'' OR ''Extreme Programming'' OR ''XP'' OR ''SCRUM'' OR ''Kanban'') AND (''Global software development'' OR ''GSD'' OR ''Distributed software development'' OR ''Offshore software development'' OR ''Outsourcing'' OR ''Multisite software development'' OR ''Global software teams'' OR ''Collaborative software development'' OR ''Collaborative software engineering'').

### 3) INCLUSION CRITERIA

To include the collected literature with response to the execution of search string on selected databases, we have developed the following criteria's Khan et al. [35] and Jayatilleke and Lai [29].

- � The study must be published as book chapter, conferences paper or journal paper.
- � The study must de�ne the RCM in GSD environment.
- � The study must de�ne the factors that have positive in�uence of RCM in GSD environment.
- � The �ndings of the article should be based on empirical evaluation.

### 4) EXCLUSION CRITERIA

To exclude the literature collected in response to the search string execution of selected databases, the following criteria were adopted [29], [35].

- � Article do not describe the ARCM process in detail.
- � In case of duplicate publications, we entertain the �nal study.
- � The articles should be in English.
- � The publishing body of the article was not authentic.

### 5) QUALITY EVALUATION

To determine the quality of the selected article related to the study objectives, we have developed the following checklist. The quality evaluation criteria were developed based on the existing studies Petersen [31].

1. Does the selected study highlight the in�uencing factors of RCM?
2. Is the study �ndings based on empirical evaluation?
3. Does the study conducted to address the concerns of RCM in GSD?
4. Does the �ndings of the study have association to address the research questions?

If a study answer to the questions of the check list then it assign 1 score. If the study answer partially then the assign score was 0.5. If the study does not answer to the checklist question, then 0 score was assigned. The calculated score for each study is presented in Appendix-C which shows that about 79% of the selected studies score greater than 75%. The 50% QE score was used as a threshold for selecting primary studies, as shown in Appendix-A.

FIGURE 2. Study refinement process.

![Image](Kamal%20et%20al.%20-%202020%20-%20Identification%20and%20Prioritization%20of%20Agile%20Requirements%20Change%20Management%20Success%20Factors%20in%20the%20Do_artifacts/image_000005_74f39c9aff22ad0960026a4a71b5b18f03c92ad5bad900012571b8e62219105a.png)

### 6) DATA SELECTION

To re�ne the collected literature, we have used the tollgate approach proposed by Afzal [36]. All the phase of the data extraction process performed by the �rst three authors of this study. Initially, 1260 articles were selected from the digital repositories (section 3.1.2.1) by executing the search strings (section 3.1.2.2) and using the inclusion and exclusion criteria (section 3.1.3). Through the application of tollgate approach (Figure 2) �nally 83 articles were �nalized for the data collection process. The selected articles along with along with their score of quality evaluation is enlisted in Appendix-C.

### 7) DATA EXTRACTION AND SYNTHESIS

The �nal selected articles were used for data extraction process. The data extraction team consists of the �rst three authors of this study. All the articles were carefully reviewed and the extracted data (concepts, statements, factors) were recorded in Microsoft Excel Sheet. The last two authors of this study randomly involve to validate the data extraction process. A total of 32 different factors were recorded and by discussing with research advisor, we have merge them into 21 core categories (Table 1).

In addition, we have performed the temporal distribution analysis of the selected primary studies Figure 3. The �nal selected studies were published during 2000-2018. The period of time is based on the study exclusion criteria of the SMS approach. We have further divided the publication time period into two sub-periods as: �rst sub-period (2000� 2009) and the second sub-period (2010�2018). Twenty-two (27%) of the �nal selected articles were published in �rst sub-period (2000-2009), and sixty-one (73%) studies were in the second sub-period (2010-2018) (Figure 3). However, we observed that there is 46% more publications in second sub-period related to RCM and GSD. This signi�cant increase in the percentage of publication indicated that currently the RCM in GSD is an important research topic.

![Image](Kamal%20et%20al.%20-%202020%20-%20Identification%20and%20Prioritization%20of%20Agile%20Requirements%20Change%20Management%20Success%20Factors%20in%20the%20Do_artifacts/image_000006_e5087b611fdcf3225a52253e49da7c9444171b33a31970cbc16503267d3b24ce.png)

FIGURE 3. Hierarchy structure of AHP.

![Image](Kamal%20et%20al.%20-%202020%20-%20Identification%20and%20Prioritization%20of%20Agile%20Requirements%20Change%20Management%20Success%20Factors%20in%20the%20Do_artifacts/image_000007_f3b7fbc04400834222a5355d5ebc479f88c0e638ca69550b9bcc39e47df1c176.png)

The research approach adopted in the �nalized articles are: ''24% questionnaire surveys (QS), 35% case studies (CS), 7% grounded theory (GT), 4% interview (IR), 14% action research (AR), and 16% mixed methods (MM) as presented in Figure 3. However, this analysis shows that CS (35%)'' is the most wildly used research methodology and QS (24%) is declared as the second most signi�cantly adopted research technique.

### B. PHASE 2: EMPIRICAL STUDY (QUESTIONNAIRE SURVEY)

### 1) DATA COLLECTION

To validate the �nding of SMS study, we have apply the questionnaire survey approach. To do this, we have conducted an online questionnaire survey. Based on the identi�ed factors of SMS, we have design a questionnaire survey. The questioner survey is broadly divided into two parts: respondent's bibliographic information and the second section consists of factor of ARCM process. The second part is further categorized into two parts: open ended and closed ended. The closed ended parts consist of the questions which are identi�ed through SMS study and in open ended, we request to the survey respondents to put any factor which is not enlisted in close ended part. To get the opinions of survey respondents, the applied Likert scale consists of �ve possible options: ''strongly agree, agree, neutral, disagree, and strongly disagree''. To verify the questionnaire survey, we have conducted a pilot study with three different GSD experts. The experts suggested to put the more queries about respondent's bibliographic information. They further suggested that put the list of success factors along-with Likert scale in tabular form. We update the survey instrument and the updated questionnaire was used for data extraction process. The sample of used questionnaire is given in Appendix B.

### 2) DATA SOURCES

To collect the appropriate data, related to the context of the study, we have approach the survey population using snow ball sampling technique [40]. The snowballing is an effective and easy way to approach the potential population [40].

The snowballing process was executed using personal email, LinkedIn and Research-Gate [37], [38]. The online data was collected from August-2018 to Januavery-2019. A total of 65 responses were collected form the during data collection process. All the responses were manually reviewed and 6 responses were found incomplete. Finally, 56 survey responses were considered for data analysis purpose. The responds designation include: project manager, academic researcher, software designer, tester etc. The detail of bibliographic data is presented in Appendix-C.

### 3) SURVEY DATA ANALYSIS

Frequency analysis method was used to manage the descriptive data. The frequency analysis approach is helpful to analyze the ordinal and nominal data across variables or group of variables [37], [38].

### C. ANALYTIC HIERARCHY PROCESS (AHP)

Finally, we applied AHP method in order to prioritize the success factor of ARCM in the context of GSD. The AHP is most commonly used technique for multi criteria decision making (MCDM) developed by Saaty [39]. This MCDM approach has been previously adopted by various other researchers in different areas to solve the complicated decision making problems, including multiple quantitative and qualitative aspects [15], [17], [40]�[42].

The AHP approach consists of the following steps:

- � Step-1: Classifying the goal, categories (factors), and their corresponding success factors (sub- factors). The complicated goal (decision problem) is divide into a hierarchical structure, as shown in Figure 2.
- � Step-2: Construct the pairwise comparison matric of the factors.
- � Step-3: Calculate the priority weight of each factor and sub-factor with the help of pairwise comparisons.
- � Step-4: Check the consistency of the judgments.
- � Step-5: Ranking of success factors in their corresponding categories (local ranking of success factors).
- � Step-6: Determine the global weight of success factors (�nal rank of success factors).
- � Step-7: Prioritizing of success factors.

## IV. FINDINGS

### A. FINDINGS OF SMS

By applying the step by step instructions of SMS approach, a total of 21 success factors have been identi�ed that are critical for success and progression of ARCM programs in GSD context. Lindvall et al. [43] and Barroca et al. [44] indicated the importance of effective communication among the ARCM teams. In addition, Gill et al. [45] explored the importance of the Trust building among the team members of ARCM, especially when it conducted in GSD environment. Yag�e et al. [46] also highlighted that the activities of agile software development are team oriented, so the trust building is most signi�cant among teams for the successfulness of ARCM in the domain of GSD.

![Image](Kamal%20et%20al.%20-%202020%20-%20Identification%20and%20Prioritization%20of%20Agile%20Requirements%20Change%20Management%20Success%20Factors%20in%20the%20Do_artifacts/image_000008_288a6fd525d549ba0c2401567dea6749698c250e60bbdea20324e6c227480066.png)

We further noted that Roles and responsibilities is also a signi�cant factor that have more critical in�uence in the process of the ARCM implementation. Paasivaara [47] highlighted in a case study that assigning the accurate roles and responsibilities to the right teams is also a critical and result oriented for the successful and progressing of ARCM process.

Paasivaara and Lassenius [48] indicated that broad vision and goal is a vital factor that can have positive impact on the ARCM process activities in GSD paradigm. They further indicated that the broad vision and goal must be well de�ned for every practitioner of ARCM. As per Wickramaarachchi and Lai [49], the scope and the reason of the change is signi�- cant to know the demanded changes for success after required changes. So, learning environment must be established in order to accomplish the activities of the ARCM in GSD domain. The randommeetings and training sessions for team members should be arranged with senior practitioners and external independent experts. Further, a CCB (change control block) should be established in geographical distributed environment for implementation the requested changes [50]. Zaidi and Qureshi [51] underlined that an CCB at geographical sites is signi�cant to authenticate as well as to �nd the root cause of the demanded change. Jain and Suman [9] also shed light on the importance of CCB at distributed sites. Resistance management is a critical factor for RCM. The internal politics of the organizations badly effect in the process of RCM, as some of personnel do not want changes in requirements due to their personal bene�ts. Though, resistance management is important to elicit the pure requirement and to perform the activities of change management in an effective way. Noll et al. [52] highlighted that Formalize association among development teams is important for implementation of RCM especially while adopting agile software development process in GSD. Garbajosa et al. [53] highlighted the importance of formalization association among overseas development team members for sharing and accommodating the con�dential requirements and in order to trust building. Bardram [54] explored that experienced human resource are the fundamental competency of software development in agile paradigm. The whole activities of software development are based on practitioners and experts, however for successful implementation of requirements, the skilled labor is important. Dumitriu et al. [55] and Paasivaara and Lassenius [56] also emphasized the signi�cance of experienced experts in the context of agile RCM and GSD. The rest of the investigated factors through the existing studies on the topic are enlisted in Table 1.

### B. FINDINGS OF EMPIRICAL STUDY

To validate the success factors of distributed ARCM program, an online survey of ARCM practitioners is conducted on the bases of the �ndings of literature survey study. The �ndings of the survey study are classi�ed into three broad categories i.e. positive (strongly agree, agree), negative (strongly disagree, disagree) and neutral.

TABLE 1. List of identified success factors.

| Categories                      |                                                                                                                                                                                                                | Study IDs                                                                                                                                                                                                                                                                                                                                                                                                                           |
|---------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Project Administration (CH)     | Success factors Allocation of resources at GSD sites (SF1) Continuous top management support (SF2) Geographically distributed change control board(CCB) (SF3) Resistance management (SF4)                      | [P1], [P6], [P7], [P11], [P13], [P24], [P37], [P 39], [P41], [P42], [P47], [P48], [P49], [P50] [P4], [P10], [P12], [P19], [P29], [P36], [P47], [P49], [P57], [P69], [P78] [P16], [P23], [P33], [P46], [P60], [P73], [P83] [P8], [P18], [P21], [P30], [P38], [P50], [P59], [P63], [P81]                                                                                                                                              |
| Coordination (C2)               | 3C's (Communication, coordination and control) (SF5) Organizational culture awareness (SF6) Staff involvement (SF7) Effective information sharing (SF8) Adopt standards                                        | [P2], [P5], [P8], [P12], [P15], [P22], [P35], [P 36], [P40], [P44], [P45], [P58], [P66], [P76] [P4], [P11], [P20], [P23], [P24], [P32], [P33], [P 43], [P51], [P56], [P65], [P68], [P69], [P72], [P74], [P79] [P6], [P13], [P28], [P39], [P489], [P49], [P57], [P60], [P67], [P78], [P83] [P7], [P17], [P25], [P38], [P43], [P48], [P53], [P 59], [P69], [P72], [P76], [P81] [P9], [P32], [P39], [P49], [P56],                      |
| Software methodology (СЗ)       | and models (SF9) ARCM process awareness (SF10) ARCM process evaluation (SF11) Determining the effect of RCM (SF12) ARCM work synchronization (SF13) RCM process improvement                                    | [P57], [P59], [P67], [P73], [P80] [P13], [P16], [P17], [P31], [P43], [P44], [P57], [P 59], [P61], [P64], [P71], [P78], [P81] [P4], [P33], [P47], [P48], [P52], [P58], [P61], [P63], [P71] [P6], [P21], [P30], [P38], [P47], [P54], [P55], [P59], [P65], [P68], [P70] [P3], [P12], [P14], [P27], [P34], [P43], [P56], [P 58], [P62], [P66], [P70], [P80], [P82] [P9], [P20], [P32], [P39], [P49], [P56], [P57], [P59], [P67], [P73], |
| Human resources management (C4) | expertise (SF14) High skilled human resources (SF15) Process improvement leadership (SF16) Clearly define the roles and responsibilities of GSD teams (SF17) Trust building between overseas RCM teams (SF 18) | [P80] [P3], [P14], [P22], [P36], [P38], [P42], [P43], [P 50], [P51], [P53], [P54], [P69], [P70], [P76] [P14], [P22], [P31], [P34], [P37], [P44], [P57], [P59], [P63], [P65], [P75] [P12], [P19], [P32], [P37], [P45], [P50], [P54], [P58], [P66], [P76], [P79] [P1], [P3], [P27], [P32], [P44], [P49], [P56], [P 60], [P62], [P65], [P72], [P79], [P82]                                                                             |
| Technology factors (C5)         | Controlling ARCM activities at distributed sites (SF19) Joint management infrastructure (SF20) Ensure the in-time response between distributed GSD teams (SF21)                                                | [P10], [P26], [P33], [P48], [P56], [P59], [P63], [P62] [P5], [P16], [P17], [P26], [P28], [P32], [P38], [P 40], [P46], [P51], [P64], [P69], [P76], [P83] [P2], [P16], [P25], [P51], [P57], [P69], [P70]                                                                                                                                                                                                                              |

The positive category renders the percentages of the respondents who agreed with �ndings of the literature review.

![Image](Kamal%20et%20al.%20-%202020%20-%20Identification%20and%20Prioritization%20of%20Agile%20Requirements%20Change%20Management%20Success%20Factors%20in%20the%20Do_artifacts/image_000009_e5087b611fdcf3225a52253e49da7c9444171b33a31970cbc16503267d3b24ce.png)

TABLE 2. Success factors investigated in survey study.

| Sr.No.   |   S.A |   No. Respondents=56 - Positive |   No. Respondents=56 - Positive - % |   No. Respondents=56 - Negative - S.D |   No. Respondents=56 - Negative - D |   No. Respondents=56 - Negative - % |   No. Respondents=56 - Neutral - N |   No. Respondents=56 - Neutral - % |
|----------|-------|---------------------------------|-------------------------------------|---------------------------------------|-------------------------------------|-------------------------------------|------------------------------------|------------------------------------|
| C1       |    20 |                              30 |                                  89 |                                       |                                     |                                     |                                    |                                  5 |
| SF1      |    15 |                              36 |                                  91 |                                       |                                   3 |                                     |                                  2 |                                  4 |
| SF2      |    18 |                              27 |                                  80 |                                     1 |                                   3 |                                     |                                  7 |                                 13 |
| SF3      |    13 |                              28 |                                  73 |                                       |                                   6 |                                  18 |                                    |                                  9 |
| SF4      |    16 |                              26 |                                  75 |                                       |                                   5 |                                  14 |                                  6 |                                    |
| C2       |    15 |                              36 |                                  91 |                                       |                                   3 |                                   5 |                                  2 |                                  4 |
| SES      |    23 |                              26 |                                  88 |                                       |                                     |                                     |                                    |                                  5 |
| SF6      |    13 |                              29 |                                  75 |                                       |                                   4 |                                     |                                    |                                 16 |
| SF7      |    19 |                              24 |                                  77 |                                       |                                     |                                     |                                    |                                 13 |
| SF8      |    19 |                              26 |                                  80 |                                       |                                   2 |                                     |                                  7 |                                 13 |
| СЗ       |    23 |                              27 |                                  89 |                                       |                                   3 |                                   5 |                                  3 |                                  5 |
| SF9      |    16 |                              23 |                                  70 |                                     3 |                                   5 |                                  14 |                                  9 |                                 16 |
| SF10     |    17 |                              29 |                                  82 |                                     2 |                                   5 |                                  13 |                                    |                                  5 |
| SF11     |    18 |                              25 |                                  77 |                                     2 |                                     |                                   9 |                                    |                                 14 |
| SF12     |    20 |                              31 |                                  91 |                                       |                                   2 |                                   5 |                                    |                                  4 |
| SF13     |    11 |                              29 |                                  71 |                                     2 |                                   6 |                                  14 |                                    |                                 14 |
| C4       |    20 |                              32 |                                  92 |                                       |                                   2 |                                   3 |                                    |                                  4 |
| SF14     |    17 |                              27 |                                  79 |                                       |                                     |                                   7 |                                    |                                 14 |
| SF15     |    18 |                              28 |                                  82 |                                       |                                   5 |                                  11 |                                  4 |                                  7 |
| SF16     |    17 |                              26 |                                  77 |                                     2 |                                     |                                  16 |                                  4 |                                  7 |
| SF17     |    15 |                              26 |                                  73 |                                     2 |                                   7 |                                  16 |                                  6 |                                 11 |
| SF18     |    11 |                              28 |                                  70 |                                     2 |                                   7 |                                  16 |                                    |                                 14 |
| C5       |    18 |                              27 |                                  80 |                                       |                                   3 |                                   7 |                                  7 |                                 13 |
| SF19     |    10 |                              26 |                                  64 |                                     2 |                                     |                                  18 |                                 10 |                                 18 |
| SF20     |    14 |                              29 |                                  77 |                                       |                                   4 |                                   7 |                                  9 |                                 16 |
| SF21     |    18 |                              25 |                                  77 |                                     2 |                                   3 |                                   9 |                                    |                                 14 |

Then negative category indicated the percentage of the respondents who dint agree with the �ndings of the literature review. Then neutral category indicates the percentage of the respondents who don't have knowledge about the impact of the investigated success factors.

The �ndings shows that the majority of the respondents agree that the investigated success factors could have positive impact on ARCM program (Table 5). According to analysis greater than 70% respondents agree with the �nding of the literature review, as the investigated success factor the positive impact on ARCM. However, we summarized that the investigated success factors were applicable for further analysis. The analyzed results presented in Table 2.

The results (Table 5) shows that most of the respondents are agreed that the investigated success factor could positively impact the ARCM program in GSD domain. The results show that all the success factors have &gt;70% score, except for SF14 (Organizational infrastructure, 64%). Though it is summarized that the investigated success factors have optimistic impact on ARCM implementation in GSD. So, these success factors are capable for further analysis.

We noted that C4 (Human resources management, 92%) was the most signi�cant category of investigated success factors. This renders that it is important to address the success factors of human resource management category for successfully implement the activities of ARCM in the GSD domain. However, C2 (Coordination, 91%) was declared as the second most important category of ARCM success factors in the context of GSD. Various studies [17], [57]�[59] have already been used the method for validation of questionnaire responses. An open ended question was added in the questionnaire to push the respondents to put some bonus success factors. However, no additional success factor was found in the questioner.

FIGURE 4. Proposed hierarchy structure.

![Image](Kamal%20et%20al.%20-%202020%20-%20Identification%20and%20Prioritization%20of%20Agile%20Requirements%20Change%20Management%20Success%20Factors%20in%20the%20Do_artifacts/image_000010_e9fc40a250188c84f3614788a0811ea8dc16156a55a10918623a9bf840a71235.png)

TABLE 3. Description of intensity scale.

| Description                    | Significance intensity   |
|--------------------------------|--------------------------|
| "Equally important"            |                          |
| "Moderately important"         |                          |
| "Strongly more important"      | 5                        |
| "Very strongly more important" | 7                        |
| "Extremely more important"     | 9                        |
| "Intermediate values"          | 2, 4, 6, ą               |

### C. APPLICATION OF ANALYTIC HIERARCHY PROCESS (AHP)

This section contains the steps applied to prioritize the investigated success factors using AHP approach.

<!-- formula-not-decoded -->

Classifying the goals, categories (factors), and their corresponding success factors (sub- factors) Table 2. The complicated goal (decision problem) is divide into a hierarchical structure, as shown in Figure 2.

Step-2 (Divide a Complicated Decision Problem Into a Hierarchical Structure):

At this level, a complicated decision making problem is divided in order of interconnected decision elements [17]. The hierarchical structure of the problem divided at a minimum of three stages as indicated in Figure 2. In this hierarchical structure, the objective of the problem is mentioned at �rst stage, however the factors and sub factors are positioned at stage 2 and stage 3, respectively. The proposed hierarchy structure of this study is presented in Figure 4.

Step-3 (Pairwise Comparison and Weights Determination):

In this step, pairwise comparison approach [17] was employed to determine the weights (W) of the factors and sub-factors. The factors are compared at each level by adopting pairwise approach, according to their degree of in�uence and based on the criteria which is paci�ed at higher level [15].

For pairwise comparison process of the success factors within each category, and in between �ve categories ''project administration'', ''coordination'', ''software methodology'',

TABLE 4. Pairwise comparison matrix between ''project administration'' category success factors.

![Image](Kamal%20et%20al.%20-%202020%20-%20Identification%20and%20Prioritization%20of%20Agile%20Requirements%20Change%20Management%20Success%20Factors%20in%20the%20Do_artifacts/image_000011_d3fe0585e9643860bb201c96b5d37878e698a23c91d65de959a0b032063bf49d.png)

TABLE 5. Normalized matrix of ''project administration'' category success factors.

| S.No.   | SF 1   | SF2   | SF3   |   SF4 |
|---------|--------|-------|-------|-------|
| SF1     |        |       |       |     7 |
| SF2     | 1/5    | 1     | 1/3   |     3 |
| SF3     | 1/3    |       | 1     |     5 |
| SF4     | 1/7    | 1/3   | 1/5   |       |
| Total   | 1.67   | 9.33  | 4.53  |    16 |

| ON'S   | TaS   |   SF2 |   SF3 |   SF4 |   Weights (W) |
|--------|-------|-------|-------|-------|---------------|
| TES    |       |  0.54 |  0.66 |  0.44 |          0.56 |
| ZIS    |       |  0.11 |  0.07 |  0.19 |          0.12 |
| EIS    |       |  0.32 |  0.22 |  0.31 |          0.26 |
| ₺₫S    |       |  0.04 |  0.04 |  0.06 |          0.06 |
| pejoL  |       |  1.00 |  1.00 |  1.00 |          1.00 |

''human resources management'', ''technology factors'' were compared in order to calculate W. For this purpose, expert's team was involved. In the expert's selection process, we avoided random selection process. In-ARCMte, we selected the top global software development organizations (i.e. ''NetSol'', ''Ovex Technologies'', ''KalSoft'' and universities (i.e. ''City University Hong-Kong'', ''King Fahd University of Petroleum and Minerals, Saudi Arabia''). The questionnaire used to get the opinions of the experts in the context of pairwise comparison for the success factors and their categories are available through the link: https://tinyurl.com/y5mnyhe7. By using the scale shown in Table 4 the pairwise comparison matrixes were prepared based on expert's opinions and presented in Tables 5, 8, 9, 10, 11, 12.

In AHP, the standardized nine-point comparison scale (Table 4) is used in order to determine the pairwise comparison among the factors to check the signi�cance of one factor as compared to others. A pairwise comparison matrix is developed [61] for every factor and its corresponding subfactor. A pairwise comparison matrix is developed [61] for every factor and its corresponding sub-factor. For this pairwise comparison (n � n) matrix is used. For example,

<!-- formula-not-decoded -->

However, to calculate the weights the followings calculations are adopted:

- � C D [criteria comparison matrix]:(pairwise comparison of the factors)
- � Normalized the matrix [C]:(divide the each element of the every Column by the sum of that Column)
- � Criteria weights [W]:(calculate the average of each row in the normalized matrix)

Weight vector {W} is called priority vector. Step-4:

In order to check the consistence of the pairwise comparison of the investigated success factors we follow the following procedure.

TABLE 6. Random consistency index (RI) with respect to matrix size.

| Size of matrıx   | 2        | 3   |   4 |    5 |           | 10             |
|------------------|----------|-----|-----|------|-----------|----------------|
| RI               | 0 0 0.58 |     | 0.9 | 1.12 | 1.24 1.32 | 1.41 1.45 1.49 |

TABLE 7. Pairwise comparison matrix between the success factors of ''coordination'' category.

| S.No.   | SF5   | SF6                                                      | SF7   | SF8   |   Weight (W) |
|---------|-------|----------------------------------------------------------|-------|-------|--------------|
| SF5     | 1     | 9                                                        |       |       |         0.52 |
| SF6     | 1/9   | 1                                                        |       | 1/5   |         0.12 |
| SF7     | 1/5   | 1/3                                                      | 1     |       |         0.20 |
| SF8     | 1/3   | A=4.17842, CI=0.05947, RI=0.9, CR=0.066<0.1 (consistent) | 1/5   |       |         0.16 |

TABLE 8. Pairwise comparison matrix of ''Software methodology'' category success factors.

| S.No.                                                    | SF9                                                      | SF10                                                     | SF11                                                     | SF12                                                     | SF13                                                     | Weight (W                                                |
|----------------------------------------------------------|----------------------------------------------------------|----------------------------------------------------------|----------------------------------------------------------|----------------------------------------------------------|----------------------------------------------------------|----------------------------------------------------------|
| SF9                                                      |                                                          |                                                          | 1/5                                                      | 1/5                                                      | 7                                                        | 0.176                                                    |
| SF10                                                     | 1/3                                                      |                                                          | 3                                                        | 1/3                                                      | 1/5                                                      | 0.110                                                    |
| SF11                                                     | 5                                                        | 1/3                                                      | 1                                                        | 1/7                                                      | 5                                                        | 0.186                                                    |
| SF 12                                                    | 5                                                        |                                                          | 7                                                        | 1                                                        |                                                          | 0.396                                                    |
| SF13                                                     | 1/7                                                      |                                                          | 1/5                                                      | 1/3                                                      |                                                          | 0.132                                                    |
| A=5.0564, CI=0.0141, RI1.12, CR=0.01259<0.1 (consistent) | A=5.0564, CI=0.0141, RI1.12, CR=0.01259<0.1 (consistent) | A=5.0564, CI=0.0141, RI1.12, CR=0.01259<0.1 (consistent) | A=5.0564, CI=0.0141, RI1.12, CR=0.01259<0.1 (consistent) | A=5.0564, CI=0.0141, RI1.12, CR=0.01259<0.1 (consistent) | A=5.0564, CI=0.0141, RI1.12, CR=0.01259<0.1 (consistent) | A=5.0564, CI=0.0141, RI1.12, CR=0.01259<0.1 (consistent) |

TABLE 9. Pairwise comparison between ''human resource management'' category success factors.

| S.NO.                                                    | SF14                                                     | SF15                                                     | SF16                                                     | SF17                                                     | SF18                                                     | Weight (W                                                |
|----------------------------------------------------------|----------------------------------------------------------|----------------------------------------------------------|----------------------------------------------------------|----------------------------------------------------------|----------------------------------------------------------|----------------------------------------------------------|
| SF14                                                     | 1                                                        |                                                          |                                                          | 7                                                        |                                                          | 0.376                                                    |
| SF15                                                     | 1/3                                                      | 1                                                        | 1/5                                                      |                                                          | 1/3                                                      | 0.132                                                    |
| SF16                                                     | 1/3                                                      |                                                          |                                                          | 1/3                                                      | 1/5                                                      | 0.139                                                    |
| SF17                                                     | 1/7                                                      | 1/5                                                      |                                                          |                                                          | 7                                                        | 0.185                                                    |
| SF18                                                     | 1/5                                                      |                                                          | 5                                                        | 1/7                                                      | 1                                                        | 0.168                                                    |
| A=5.0816, CI=0.0204, RI=1.12, CR=0.0182<0.1 (consistent) | A=5.0816, CI=0.0204, RI=1.12, CR=0.0182<0.1 (consistent) | A=5.0816, CI=0.0204, RI=1.12, CR=0.0182<0.1 (consistent) | A=5.0816, CI=0.0204, RI=1.12, CR=0.0182<0.1 (consistent) | A=5.0816, CI=0.0204, RI=1.12, CR=0.0182<0.1 (consistent) | A=5.0816, CI=0.0204, RI=1.12, CR=0.0182<0.1 (consistent) | A=5.0816, CI=0.0204, RI=1.12, CR=0.0182<0.1 (consistent) |

TABLE 10. pairwise comparison matrix between ''technology factor'' category.

| S.No.                                                    | SF 19                                                    | SF20                                                     | SF21                                                     | Weight (W                                                |
|----------------------------------------------------------|----------------------------------------------------------|----------------------------------------------------------|----------------------------------------------------------|----------------------------------------------------------|
| SF19                                                     | 1                                                        | 1/3                                                      | 7                                                        | 0.33                                                     |
| SF20                                                     |                                                          | 1                                                        | 5                                                        | 0.59                                                     |
| SF21                                                     | 1/7                                                      | 1/5                                                      |                                                          | 0.08                                                     |
| A=3.0513, CI=.02565, RI=0.58, CR=0.0442<0.1 (consistent) | A=3.0513, CI=.02565, RI=0.58, CR=0.0442<0.1 (consistent) | A=3.0513, CI=.02565, RI=0.58, CR=0.0442<0.1 (consistent) | A=3.0513, CI=.02565, RI=0.58, CR=0.0442<0.1 (consistent) | A=3.0513, CI=.02565, RI=0.58, CR=0.0442<0.1 (consistent) |

- iv. Random consistency index (RI) D 0.9 (Table 7)
- v. Consistency ratio (CR) D CI RI D 0.0642/0.9
- vi. CR D 0.071 (if CR&lt;0.1, then the consistency is OK)

Therefore, the weight vector (W) was calculated for the success factors of ''project administration'' category as SF1 (W D 0.56), SF2 (W D 0.12), SF3 (W D 0.26) and SF4 (WD 0.06). This shows SF1 (management commitment) has the highest priority and SF3 (project pilot implementation) has second highest priority in project administration category. In order to check the consistency of the consistency in pairwise comparison we calculate consistency ratio (CR D 0.071&lt;0.01), which shoes the pairwise comparison is consistent.

![Image](Kamal%20et%20al.%20-%202020%20-%20Identification%20and%20Prioritization%20of%20Agile%20Requirements%20Change%20Management%20Success%20Factors%20in%20the%20Do_artifacts/image_000012_e5087b611fdcf3225a52253e49da7c9444171b33a31970cbc16503267d3b24ce.png)

TABLE 11. Pairwise comparison between categories.

| Categories                                                | Project Administration                                    | Coordination   |   Software methodology | Human resources management   | Technology factors   |   Weight (W) |
|-----------------------------------------------------------|-----------------------------------------------------------|----------------|------------------------|------------------------------|----------------------|--------------|
| Project Administration                                    | 1                                                         |                |                      3 | 3                            | 7                    |        0.426 |
| Coordination                                              | 1/5                                                       | 1              |                      7 | 3                            | 5                    |        0.251 |
| Software methodology                                      | 1/3                                                       | 1/7            |                      1 | 1/5                          | 1/3                  |        0.056 |
| Human resources management                                | 1/3                                                       | 1/3            |                      5 |                              | 9                    |        0.203 |
| Technology factors                                        | 1/7                                                       | 1/5            |                        | 1/9                          |                      |        0.064 |
| A= 5.0736, CI-0.0184, RI=1.12, CR-0.0164<0.1 (consistent) | A= 5.0736, CI-0.0184, RI=1.12, CR-0.0164<0.1 (consistent) |                |                        |                              |                      |              |

TABLE 12. Global and local weighs and ranks of success factors.

| Categories                      |   Weights of the categories | Success factors   |   Local weights |   Local ranking |   Global weights |   Global ranking |
|---------------------------------|-----------------------------|-------------------|-----------------|-----------------|------------------|------------------|
| Project Administration (CI)     |                             | SF1               |            0.56 |                 |            0.238 |                1 |
|                                 |                             | SF2               |            0.12 |                 |            0.051 |                  |
|                                 |                       0.426 | SF3               |            0.26 |               2 |            0.110 |                3 |
|                                 |                             | SF4               |            0.06 |               4 |            0.025 |               14 |
| Coordination (C2)               |                             | SF5               |            0.52 |                 |            0.131 |                2 |
| Coordination (C2)               |                       0.251 | SF6               |            0.12 |               4 |            0.030 |               11 |
| Coordination (C2)               |                             | SF7               |            0.20 |                 |            0.050 |                6 |
| Coordination (C2)               |                             | SF8               |            0.16 |               3 |            0.040 |                  |
| Software methodology (СЗ)       |                       0.056 | SF9               |           0.176 |               3 |            0.009 |               18 |
| Software methodology (СЗ)       |                             | SF10              |           0.110 |               5 |            0.006 |               20 |
| Software methodology (СЗ)       |                             | SF11              |           0.186 |               2 |            0.010 |               17 |
| Software methodology (СЗ)       |                             | SF12              |           0.396 |               1 |            0.022 |               15 |
| Software methodology (СЗ)       |                             | SF13              |           0.132 |               4 |            0.007 |               19 |
| Human resources management (C4) |                             | SF14              |           0.376 |                 |            0.076 |                4 |
| Human resources management (C4) |                             | SF15              |           0.132 |               5 |            0.026 |               13 |
| Human resources management (C4) |                       0.203 | SF16              |           0.139 |               4 |            0.028 |               12 |
| Human resources management (C4) |                             | SF17              |           0.185 |               2 |            0.037 |                  |
| Human resources management (C4) |                             | SF18              |           0.168 |               3 |            0.034 |               10 |
| Technology factors (C5)         |                             | SF 19             |            0.33 |               2 |            0.021 |               16 |
| Technology factors (C5)         |                             | SF20              |            0.59 |                 |            0.038 |                  |
| Technology factors (C5)         |                       0.064 | SF21              |            0.08 |                 |            0.005 |               21 |

Similarly, we calculate the weight vector (W) to determine the priority of each success factors and calculate consistency ration (CR) for all other categories of success factors (coordination, software methodology, human resources management, technology factors) in Table 8, 9, 10, 11, 12.

In addition, we also applied the pairwise comparison and all the other steps of AHP to determine the priority ranks in between the categories of the success factors. However, Table 12 demonstrated that ''project administration'' category has the highest priority, and ''coordination'' is ranked as the second highest priority categories of success factors.

Step-5 (Final Ranking of Success Factors in Their Corresponding Categories (Local Ranking of Success Factors)):

On the basis of the priority weight given in column 4 of Table 13, the ranks of the success factors in a particular category were determined and are listed in column 5 of Table 13.

Step-6 (Global Weight of Success Factors (Final Rank of Success Factors)):

The global weight explains the contribution of a particular success factor to the overall objective of the study. The global weight of each success factors is the product of the local weight of a success factor and the weight of its respective category. For example, the global weight for success factor, SF1 is (0.56 �0.426 D 0.238). In column 6 of Table 13, we give the global weight for each success factor of the respective category.

Step-7 (Prioritizing the Success Factors):

In the �nal step, the global weights are used to evaluate the �nal rank of each success factor. Table 13 summarizes the �nal ranking of the success factors. The success factors SF1 (Management commitment) is found to be the most important factor, SF5 (3C's (communication, coordination and control) is found as second most signi�cant success factors for the implementation of ARCM program in GSD. However, SF21 (Joint management infrastructure) is declared as the least signi�cant success factor among the 21 identi�ed success factors for ARCM program implementation in the domain of GSD.

## V. SUMMARY RESEARCH QUESTIONS

The aim of this study is to identify the success factors of ARCM process in GSD context and prioritize them with respect to their signi�cance to implement the demanded requirements changes while adopting agile software development methodology in the context of GSD. To address the study objective, �rstly we have applied the systematic mapping study with the aim to explore the critical success factors of ARCM program in GSD domain. Based on the �ndings of SMS, we design and questionnaire survey with aim to validated the �ndings of SMS study with industry practitioners. Finally, we apply the AHP approach to prioritize the success factors with respect to their signi�cance to ARCM program in GSD context. The brief results are presented in Table 14.

![Image](Kamal%20et%20al.%20-%202020%20-%20Identification%20and%20Prioritization%20of%20Agile%20Requirements%20Change%20Management%20Success%20Factors%20in%20the%20Do_artifacts/image_000013_d3fe0585e9643860bb201c96b5d37878e698a23c91d65de959a0b032063bf49d.png)

TABLE 13. Final rank order.

| S.No.   | Success Factors                                            |   Priority |
|---------|------------------------------------------------------------|------------|
| SF 1    | Allocation of resources at overseas sites                  |          1 |
| SFS     | 3C's (Communication, coordination and control)             |          2 |
| SF3     | Geographically distributed change control board(CCB)       |            |
| SF14    | RCM process improvement expertise                          |          4 |
| SF2     | Continuous top management support                          |          5 |
| SF7     | Staff involvement                                          |          6 |
| SF8     | Effective information sharing                              |          7 |
| SF20    | Joint management infrastructure                            |          8 |
| SF17    | Clearly define the roles and responsibilities of GSD teams |          9 |
| SF18    | Trust building between overseas RCM teams                  |         10 |
| SF6     | Organizational culture awareness                           |            |
| SF16    | Process improvement leadership                             |         12 |
| SF15    | High skilled human resources                               |         13 |
| SF4     | Resistance management                                      |         14 |
| SF12    | Determining the effect of RCM                              |         15 |
| SF 19   | Controlling RCM activities at distributed sites            |         16 |
| SF11    | RCM process evaluation                                     |         17 |
| SF9     | Adopt standards and models                                 |         18 |
| SF13    | RCM work synchronization                                   |         19 |
| SF10    | RCM process awareness                                      |         20 |
| SF21    | Ensure the in-time response between distributed GSD teams  |         21 |

TABLE 14. Summary of study findings.

| RQS   | Findings                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| RQ1:  | Allocation of resources at overseas sites (SF1) Continuous top management support (SF2) Geographically distributed change control board(CCB) (SF3) Resistance management (SF4) 3C's (Communication, coordination and control) (SF5) Organizational culture awareness (SF6) Staff involvement (SF7) Effective information sharing (SF8) Adopt standards and models (SF9) RCM process awareness (SF10) RCM process evaluation (SF11) Determining the effect of RCM (SF12) RCM work synchronization (SF13) RCM process improvement expertise (SF14) High skilled human resources (SF15) Process improvement leadership (SF16) Clearly define the roles and responsibilities of GSD teams (SF17) Trust building between overseas RCM teams (SF18) Controlling RCM activities at distributed sites (SF19) Joint management infrastructure (SF20) |
| RQ2:  | Ensure the in-time response between distributed GSD teams (SF21) Majority of the survey respondents are agreed as the identified success factors have positive impact on ARCM process in GSD                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| RQ3:  | context. The AHP results demonstrated that "Project administration" is the most significant category of identified success factors. The highest priority success factors are: Allocation of resources at overseas sites, 3C's (Communication, coordination and control), Geographically distributed change control board (CCB), RCM process improvement expertise and Continuous top management support.                                                                                                                                                                                                                                                                                                                                                                                                                                    |

## VI. RESEARCH IMPLICATION

The work provides a state-of-the-art review in the areas of ARCM and GSD, which is signi�cant for the researchers and practitioners. This work has both research and practical implications as it provides the overview of agile RCM and GSD success factors. To successfully execute the ARCM practices in GSD context, the practitioners can consider the investigated success factors of ARCM process speci�cally for GSD environment.

In addition, the investigated success factors were prioritize using AHP approach based on their signi�cance to ARCM in GSD domain. The prioritization process provides the local and global weights of investigated success factors. The local weights presents the rank order of each success factors with in their own category and global rank is usefully to determine the overall impact of a particular success factor on ARCM process in GSD context. This predication process is helpful for industry practitioners to consider the highest signi�cant success with in the categories and on overall project objective. The prioritization process assists to practitioner to develop the strategies to the successful implementation of ARCM practices in GSD context. Moreover, the prioritization process is also helpful for researcher to consider the heights category of success factor sin their future research.

## VII. STUDY LIMITATIONS

Most of success factors were extracted by the �rst author of this study. It might be a threat towards the validity of this study because the results of a single researcher could be biased and may constantly extract the wrong data. However, this threat was tried to be reduced by the participation of the other authors to arbitrarily examine the literature review results in order to �nd any issues that might exist.

We adopted an SMS approach in order to identify the success factors, this might cause of missing some relevant success factors, but this is not systematic omission as different other researchers have also conducted the SMS for the identi�cation and categorization of factors in different other domains [23], [60].

One possible threat towards the validity of this study is that, due to the limited time and resources, the sample size of survey questionnaire (n D 56) might not be strong enough to justify the validity of the reported success factors. However, based on the different other existing studies [57], [61]�[63], this is a representative sample to justify the understanding and assessment of the success factors.

Construct validity refers that whether or not the selected measurement scale precisely measured the given variables. The RCM success factors were extracted from the available state of the art literature and validated by conducting the empirical study with the industry experts. The feedback of the survey participants revealed that the reported success factors related to their work. Internal validity represents the assessment of the reported results and analysis. We have conducted a pilot study with the industry experts and academic researchers'; the results of the study provide an acceptable internal validity level. External validity related to generalize the results of the study. In this research study, most of the survey respondents were from Asian countries and we were unable to generalize the results with respect to other regions. However, the data sample of this study also consists of responses from different other continents and we believe that this data sample was suf�ciently representative.

![Image](Kamal%20et%20al.%20-%202020%20-%20Identification%20and%20Prioritization%20of%20Agile%20Requirements%20Change%20Management%20Success%20Factors%20in%20the%20Do_artifacts/image_000014_e5087b611fdcf3225a52253e49da7c9444171b33a31970cbc16503267d3b24ce.png)

## VIII. CONCLUSION AND FUTURE WORK

Due to the increasing trend of GSD, we are motivated to explore the factors that can positive impact the activities of ARCM process. Using SMS study, we have identi�ed a total of 21 success factors which are critical for success and progression of ARCM programs in GSD context. To validate the factors we have conducted a questionnaire survey study with industry experts, and results shows that most of the survey participants agree as the investigated success factors can positively in�uence the ARCM practices in GSD. Moreover, we have applied the AHP approach to prioritize the explored factors with respect to their signi�cance to implement the RCM activities while adoption agile development process in the context of GSD. The results shows that C1 (Project Administration, WD 0.426) is the most signi�cant category of the investigated success factors. Furthermore, Allocation of resources at overseas sites, 3C's (Communication, coordination and control), Geographically distributed change control board(CCB), RCM process improvement expertise and Continuous top management support are declared as the most signi�cant success factors of ARCM process in GSD context. The �ndings of this study are helpful for industry practitioner to adopt the high priority success factors for the successful implementation of ARCM activities in GSD context.

The ultimate objective of this research project is to develop a comprehensive readiness model for ARCM process activities in GSD context. However, to address our main objective, will conduct a multivocal literature review study, to identify the factors that have negative impact on ARCM in GSD domain. We further aim to conduct multiple case study with the GSD organization with the aim to collect the best practices, which are signi�cant to address the success factors and challenges of RCM process in GSD context.

## APPENDIX

Please explore the following links for appendixes:

Appendix-A: Selected primary studies with quality evaluation score (https://tinyurl.com/yxfbwt9p)

Appendix-B: Sample of questionnaire survey (https://tinyurl.com/y6zagreu)

Appendix-C: Bibliographic information of survey participants (https://tinyurl.com/yyqdyzo6)

## ACKNOWLEDGMENT

The authors would like to thank to the Deanship of Scienti�c Research, King Saud University for Supporting through Vice Deanship of Scienti�c Research Chairs.

## REFERENCES

- [1] K. Beck et al. (2001). Manifesto for Agile Software Development. [Online]. Available: http://agilemanifesto.org/
- [2] L. Williams, ''Agile software development methodologies and practices,'' in Advances in Computers, vol. 80. Amsterdam, The Netherlands: Elsevier, 2010, pp. 1�44.
- [3] R. E. Quelal, M. Villavicencio, and L. E. Mendoza, ''A survey of agile software development methodologies in ecuador,'' in Proc. 13th Iberian Conf. Inf. Syst. Technol. (CISTI), Jun. 2018, pp. 1�6.
- [4] M. A. Akbar, Nasrullah, M. Sha�q, J. Ahmad, M. Mateen, and M. T. Riaz, ''AZ-model of software requirements change management in global software development,'' in Proc. Int. Conf. Comput., Electron. Electr. Eng. (ICE Cube), Nov. 2018, pp. 1�6.
- [5] N. Nurmuliani, D. Zowghi, and S. Powell, ''Analysis of requirements volatility during software development life cycle,'' in Proc. Austral. Softw. Eng. Conf., 2004, pp. 28�37.
- [6] G. S. Matharu, A. Mishra, H. Singh, and P. Upadhyay, ''Empirical study of agile software development methodologies: A comparative analysis,'' ACM SIGSOFT Softw. Eng. Notes, vol. 40, no. 1, pp. 1�6, 2015.
- [7] M. A. Akbar, Nasrullah, M. Shameem, J. Ahmad, A. Maqbool, and K. Abbas, ''Investigation of project administration related challenging factors of requirements change management in global software development: A systematic literature review,'' in Proc. Int. Conf. Comput., Electron. Electr. Eng. (ICE Cube), Nov. 2018, pp. 1�7.
- [8] M. Paasivaara and C. Lassenius, ''Agile coaching for global software development,'' J. Softw., Evol. Process, vol. 26, no. 4, pp. 404�418, Dec. 2012.
- [9] R. Jain and U. Suman, ''Effectiveness of agile practices in global software development,'' Int. J. Grid Distrib. Comput., vol. 9, no. 10, pp. 231�248, Oct. 2016.
- [10] A. A. Khan, S. Basri, and P. D. D. Dominc, ''A proposed framework for communication risks during RCM in GSD,'' Procedia-Social Behav. Sci., vol. 129, pp. 496�503, May 2014.
- [11] P. J. ¯gerfalk, B. Fitzgerald, H. H. Olsson, and E. Conchœir, ''Bene�ts of global software development: The known and unknown,'' in Proc. Int. Conf. Softw. Process, 2008, pp. 1�9.
- [12] U. Indumini and S. Vasanthapriyan, ''Knowledge management in agile software development-a literature review,'' in Proc. Nat. Inf. Technol. Conf. (NITC), Oct. 2018, pp. 1�7.
- [13] M. A. Akbar, J. Sang, Nasrullah, A. A. Khan, S. Mahmood, S. F. Qadri, H. Hu, and H. Xiang, ''Success factors in�uencing requirements change management process in global software development,'' J. Comput. Lang., vol. 51, pp. 112�130, Apr. 2019.
- [14] M. A. Akbar, J. Sang, A. A. Khan, and S. Hussain, ''Investigation of the requirements change management challenges in the domain of global software development,'' J. Softw., Evol. Process, vol. 31, no. 10, Jul. 2019.
- [15] J. K. W. Wong and H. Li, ''Application of the analytic hierarchy process (AHP) in multi-criteria analysis of the selection of intelligent building systems,'' Building Environ., vol. 43, no. 1, pp. 108�125, Jan. 2008.
- [16] T. Yaghoobi, ''Prioritizing key success factors of software projects using fuzzy AHP,'' J. Softw., Evol. Process, vol. 30, no. 1, p. e1891, Sep. 2017.
- [17] M. Shameem, R. R. Kumar, C. Kumar, B. Chandra, and A. A. Khan, ''Prioritizing challenges of agile process in distributed software development environment using analytic hierarchy process,'' J. Softw., Evol. Process, vol. 30, no. 11, p. e1979, Jul. 2018.
- [18] E. Sloane, M. Liberatore, R. Nydick, W. Luo, and Q. B. Chung, ''Clinical engineering technology assessment decision support: A case study using the analytic hierarchy process (AHP),'' in Proc. 2nd Joint 24th Annu. Conf. Annu. Fall Meeting Biomed. Eng. Soc.] [Eng. Med.Biol., Oct. 2002, pp. 1950�1951.
- [19] I. Palcic, ''Analytical hierarchy process as a tool for selecting and evaluating projects,'' Int. J. Simul. Model., vol. 8, no. 1, pp. 16�26, Mar. 2009.
- [20] W. Li, ''Application of ahp analysis in risk management of engineering projects,'' J. Beijing Univ. Chem. Technol., vol. 1, pp. 46�48, Jan. 2009.
- [21] N. M. Minhas and A. Zul�qar, ''An improved framework for requirement change management in global software development,'' J. Softw. Eng. Appl., vol. 7, no. 9, pp. 779�790, 2014.
- [22] M. A. Akbar, ''SRCMIMM: Managing requirements change activities in global software development: Student research abstract,'' in Proc. 34th ACM/SIGAPP Symp. Appl. Comput., 2019, pp. 1633�1636.
- [23] M. Niazi, C. Hickman, R. Ahmad, andM. A. Babar, ''Amodel for requirements change management: Implementation of CMMI level 2 speci�c practice,'' in Proc. Int. Conf. Product Focused Softw. Process Improvement, 2008, pp. 143�157.

![Image](Kamal%20et%20al.%20-%202020%20-%20Identification%20and%20Prioritization%20of%20Agile%20Requirements%20Change%20Management%20Success%20Factors%20in%20the%20Do_artifacts/image_000015_cb596c1524aeb60ddf1cc8ae00b988f29f1ec2aaf0ee1f32b36d061f82aca6fb.png)

- [24] I. Keshta, M. Niazi, and M. Alshayeb, ''Towards implementation of requirements management speci�c practices (SP1.3 and SP1.4) for Saudi Arabian small and medium sized software development organizations,'' IEEE Access, vol. 5, pp. 24162�24183, 2017.
- [25] M. WasimBhatti, F. Hayat, N. Ehsan, A. Ishaque, S. Ahmed, and E. Mirza, ''A methodology to manage the changing requirements of a software project,'' in Proc. Int. Conf. Comput. Inf. Syst. Ind. Manage. Appl. (CISIM), Oct. 2010, pp. 319�322.
- [26] D. C. Ince, Introduction to Software Quality Assurance and Its Implementation. New York, NY, USA: McGraw-Hill, 1995.
- [27] A. A. Khan, S. Basri, P. D. D. Dominic, and Fazal-e-Amin, ''A process model for requirements change management in collocated software development,'' in Proc. IEEE Symp. E-Learn., E-Manage. E-Services, Oct. 2012, pp. 1�6.
- [28] A. Ali Khan, S. Basri, and Fazal-e-Amin, ''A survey based study on factors effecting communication in GSD,'' Res. J. Appl. Sci., Eng. Technol., vol. 7, no. 7, pp. 1309�1317, Feb. 2014.
- [29] S. Jayatilleke and R. Lai, ''A systematic review of requirements change management,'' Inf. Softw. Technol., vol. 93, pp. 163�185, Jan. 2018.
- [30] S. Hussain, N. Ehsan, and S. Nauman, ''A strategic framework for requirements change in technical projects: Case study of a R&amp;D project,'' in Proc. 3rd Int. Conf. Comput. Sci. Inf. Technol., 2010, pp. 354�358.
- [31] K. Petersen, R. Feldt, S. Mujtaba, and M. Mattsson, ''Systematic mapping studies in software engineering,'' in Proc. 12th Int. Conf. Eval. Assessment Softw. Eng., 2008, pp. 68�77.
- [32] L. Chen, M. Ali Babar, and H. Zhang, ''Towards an evidence-based understanding of electronic data sources,'' in Proc. 14th Int. Conf. Eval. Assessment Softw. Eng., 2010, pp. 1�4.
- [33] H. Zhang, M. A. Babar, and P. Tell, ''Identifying relevant studies in software engineering,'' Inf. Softw. Technol., vol. 53, no. 6, pp. 625�637, Jun. 2011.
- [34] S. Arun Kumar and T. Arun Kumar, ''Study the impact of requirements management characteristics in global software development projects: An ontology based approach,'' Int. J. Softw. Eng. Appl., vol. 2, no. 4, pp. 107�125, Oct. 2011.
- [35] A. A. Khan, J. Keung, S. Hussain, M. Niazi, and S. Kieffer, ''Systematic literature study for dimensional classi�cation of success factors affecting process improvement in global software development: Client�vendor perspective,'' IET Softw., vol. 12, no. 4, pp. 333�344, 2018.
- [36] W. Afzal, R. Torkar, and R. Feldt, ''A systematic review of search-based testing for non-functional system properties,'' Inf. Softw. Technol., vol. 51, no. 6, pp. 957�976, Jun. 2009.
- [37] B. Kitchenham and S. L. P�eeger, ''Principles of survey research part 6: Data analysis,'' ACM SIGSOFT Softw. Eng. Notes, vol. 28, no. 2, pp. 24�27, 2003.
- [38] M. Lewis-Beck, A. E. Bryman, and T. F. Liao, The SAGE Encyclopedia of Social Science Research Methods. Newbury Park, CA, USA: Sage, 2003.
- [39] T. L. Saaty, ''Analytic hierarchy process,'' in Encyclopedia of Operations Research and Management Science. New York, NY, USA: Springer, 2013, pp. 52�64.
- [40] B. Anthony Jnr., ''Validating the usability attributes of AHP-software risk prioritization model using partial least square-structural equation modeling,'' J. Sci. Technol. Policy Manage., vol. 10, no. 2, pp. 404�430, Jun. 2019.
- [41] R. Luciano, ''The hazards of misusing the smart contract: An AHP approach to its risk,'' J. Inf. Secur., vol. 10, no. 01, pp. 25�44, 2019.
- [42] H. W. C. Tsang, W. B. Lee, and E. Tsui, ''AHP-driven knowledge leakage risk assessment model: A construct-apply-control cycle approach,'' in Start-Ups and SMEs: Concepts, Methodologies, Tools, and Applications, ed. Hershey, PA, USA: IGI Global, 2020, pp. 218�237.
- [43] M. Lindvall, D. Muthig, A. Dagnino, C. Wallin, M. Stupperich, D. Kiefer, J. May, and T. Kahkonen, ''Agile software development in large organizations,'' Computer, vol. 37, no. 12, pp. 26�34, Dec. 2004.
- [44] L. Barroca, H. Sharp, D. Salah, K. Taylor, and P. Gregory, ''Bridging the gap between research and agile practice: An evolutionary model,'' Int. J. Syst. Assurance Eng. Manage., vol. 9, no. 2, pp. 323�334, Apr. 2015.
- [45] A. Q. Gill, B. Henderson-Sellers, and M. Niazi, ''Scaling for agility: A reference model for hybrid traditional-agile software development methodologies,'' Inf. Syst. Frontiers, vol. 20, no. 2, pp. 315�341, Jul. 2016.
- [46] A. Yag�e, J. Garbajosa, J. D�az, and E. GonzÆlez, ''An exploratory study in communication in Agile Global Software Development,'' Comput. Standards Interfaces, vol. 48, pp. 184�197, Nov. 2016.
- [47] M. Paasivaara, ''Adopting SAFe to scale agile in a globally distributed organization,'' in Proc. IEEE 12th Int. Conf. Global Softw. Eng. (ICGSE), May 2017, pp. 36�40.
- [48] M. Paasivaara and C. Lassenius, ''Challenges and success factors for largescale agile transformations: A research proposal and a pilot study,'' in Proc. Sci. Workshop, 2016, pp. 1�5.
- [49] D. Wickramaarachchi and R. Lai, ''Software modularization in global software development,'' in Proc. Int. Conf. Data Softw. Eng. (ICODSE), Nov. 2014, pp. 1�6.
- [50] R. S. Wingo and M. M. Tanik, ''Using an agile software development methodology for a complex problem domain,'' in Proc. SoutheastCon, Apr. 2015, pp. 1�8.
- [51] A. S. AL Zaidi andM. R. J. Qureshi, ''Scrum practices and global software development,'' Int. J. Inf. Eng. Electron. Bus., vol. 6, p. 22, Oct. 2014.
- [52] J. Noll, M. A. Razzak, and S. Beecham, ''Motivation and autonomy in global software development: An empirical study,'' in Proc. 21st Int. Conf. Eval. Assessment Softw. Eng., 2017, pp. 394�399.
- [53] J. Garbajosa, A. Yag�e, and E. GonzÆlez, ''Communication in agile global software development: An exploratory study,'' in Proc. OTM Confederated Int. Conf. Move Meaningful Internet Syst., 2014, pp. 408�417.
- [54] J. Bardram, ''Activity-based computing support for Agile and Global software development,'' in Proc. CSCW Workshop Supporting Distrib. Team Work, 2008, pp. 1�5.
- [55] F. Dumitriu, D. Oprea, G. Mesnita, N. Gavriluta, R. Raducanu, and M. Iliescu, ''Issues and strategy for agile global software development adoption,'' in Proc. 3rd World Multiconf. Appl. Econ., Bus. Develop., AEBD, 2011, pp. 1�3.
- [56] M. Paasivaara and C. Lassenius, ''Could global software development bene�t from agile methods?'' in Proc. IEEE Int. Conf. Global Softw. Eng. (ICGSE), Oct. 2006, pp. 109�113.
- [57] M. Niazi, S. Mahmood, M. Alshayeb, M. R. Riaz, K. Faisal, N. Cerpa, S. U. Khan, and I. Richardson, ''Challenges of project management in global software development: A client-vendor analysis,'' Inf. Softw. Technol., vol. 80, pp. 1�19, Dec. 2016.
- [58] M. A. Akbar, J. Sang, A. A. Khan, F.-E. Amin, Nasrullah, S. Hussain, M. K. Sohail, H. Xiang, and B. Cai, ''Statistical analysis of the effects of heavyweight and lightweight methodologies on the six-pointed star model,'' IEEE Access, vol. 6, pp. 8066�8079, 2018.
- [59] M. A. Akbar, J. Sang, A. A. Khan, M. Sha�q, S. Hussain, and H. Hu, ''Improving the quality of software development process by introducing a newmethodology�AZ-model,'' IEEE Access, vol. 6, pp. 4811�4823, 2018.
- [60] J. Zhu, Y. Liang, and Y. Gu, ''The requirements change analysis for different level users,'' in Proc. Int. Symp. Intell. Inf. Technol. Appl. Workshops, Dec. 2008, pp. 987�989.
- [61] A. A. Khan, J. Keung, M. Niazi, S. Hussain, and A. Ahmad, ''Systematic literature review and empirical investigation of barriers to process improvement in global software development: Client�vendor perspective,'' Inf. Softw. Technol., vol. 87, pp. 180�205, Jul. 2017.
- [62] M. Sha�q, Q. Zhang, M. A. Akbar, A. A. Khan, S. Hussain, F.-E. Amin, A. Khan, and A. A. Soo�, ''Effect of project management in requirements engineering and requirements change management processes for global software development,'' IEEE Access, vol. 6, pp. 25747�25763, 2018.
- [63] M. Sha�q, Q. Zhang, and M. A. Akbar, ''Software requirements engineering maturity model (SREMM) in offshore software development outsourcing,'' in Proc. Int. Conf. Frontiers Inf. Technol. (FIT), Dec. 2019, pp. 101�1013.

![Image](Kamal%20et%20al.%20-%202020%20-%20Identification%20and%20Prioritization%20of%20Agile%20Requirements%20Change%20Management%20Success%20Factors%20in%20the%20Do_artifacts/image_000016_6a83c31f6b244180cc9fb98e7bcfde21bc48deb721c5958b791aeb1e8a69ffbf.png)

TAHIR KAMAL received the M.S. degree in computer science from the University of Agriculture, Faisalabad, Pakistan, in 2015. He is currently the Ph.D. Scholar with the Chongqing University of Posts and Telecommunications, Chongqing, China. His research interests are global software development life cycle, global software requirements change management, empirical studies, software defect prediction, and software risk management.

![Image](Kamal%20et%20al.%20-%202020%20-%20Identification%20and%20Prioritization%20of%20Agile%20Requirements%20Change%20Management%20Success%20Factors%20in%20the%20Do_artifacts/image_000017_7b109849f4e132698bcc0761b2ac6d0ab23c36f529c2cd46bde70c416c62216a.png)

![Image](Kamal%20et%20al.%20-%202020%20-%20Identification%20and%20Prioritization%20of%20Agile%20Requirements%20Change%20Management%20Success%20Factors%20in%20the%20Do_artifacts/image_000018_9b8d08fc82143041aa5a31a39cb9f1485f936dfcbb90fd17a45788dc5f33c06e.png)

QINGHUA ZHANG received the B.S. degree from Sichuan University, Chengdu, China, in 1998, the M.S. degree from the Chongqing University of Posts and Telecommunications, Chongqing, China, in 2003, and the Ph.D. degree from Southwest Jiaotong University, Chengdu, in 2010. He was with San Jose State University, USA, as a Visiting Scholar, in 2015. Since 1998, he has been with the Chongqing University of Posts and Telecommunications, where he is currently a and

the Dean of the School of Computer Science and Technology. His research interests include rough sets, fuzzy sets, granular computing and uncertain information processing.

![Image](Kamal%20et%20al.%20-%202020%20-%20Identification%20and%20Prioritization%20of%20Agile%20Requirements%20Change%20Management%20Success%20Factors%20in%20the%20Do_artifacts/image_000019_402ae4996d89874e5a50cfebe0fa0bb27e1e04bf7b2a390fa905c86c898c86be.png)

MUHAMMAD AZEEM AKBAR received the M.Sc. degree in computer science and the M.S. degree in computer science from the University of Agriculture Faisalabad (UAF), Faisalabad, Pakistan, and the Ph.D. degree in software engineering from Chongqing University, China. He is currently working as a Postdoctoral Researcher with the Nanjing University of Aeronautics and Astronautics, Nanjing, China. He has published more than 25 research articles in well-reputed journals and

conferences. He has an Outstanding Academic Carrier. His research interests are global software development, requirements engineering, empirical studies, global software requirements change management, software defect prediction, the Internet of Things, code recommender systems, and software risk management.

![Image](Kamal%20et%20al.%20-%202020%20-%20Identification%20and%20Prioritization%20of%20Agile%20Requirements%20Change%20Management%20Success%20Factors%20in%20the%20Do_artifacts/image_000020_9a870b65fdcf73cf0fc6a70da582bfdf3132f534dd5d7428bac5c0e4af1077e3.png)

MUHAMMAD SHAFIQ was born in Faisalabad, Pakistan, in 1978. He received the master's degree in computer science from the University of Agriculture, Faisalabad, Pakistan, in 2015. He is currently a Ph.D. Scholar with the Chongqing University of Posts and Telecommunications, Chongqing, China. With having great academic carrier, his research interests include global software development life cycle, offshore software development outsourcing, requirements engineering, empirical

studies, software defect prediction, and software risk management.

![Image](Kamal%20et%20al.%20-%202020%20-%20Identification%20and%20Prioritization%20of%20Agile%20Requirements%20Change%20Management%20Success%20Factors%20in%20the%20Do_artifacts/image_000021_42343f24e4203b60ccd03dbae7691d56d5dab7458214676ae0f58ef5b2062dc7.png)

ABDU GUMAEI received the Ph.D. degree in computer science from King Saud University, in 2019. He worked as a Lecturer and taught many courses such as programming languages at the Computer Science Department, Taiz University, Yemen. He is currently an Assistant Professor with the College of Computer and Information Sciences, King Saud University, Riyadh, Saudi Arabia. He has authored and coauthored more than 30 journals and conference papers in well-reputed

international journals. He has received a patent from the United States Patent and Trademark Of�ce (USPTO), in 2013. His main areas of interest are software engineering, image processing, computer vision, machine learning, networks, and the Internet of Things (IoT).

![Image](Kamal%20et%20al.%20-%202020%20-%20Identification%20and%20Prioritization%20of%20Agile%20Requirements%20Change%20Management%20Success%20Factors%20in%20the%20Do_artifacts/image_000022_cc8c028567136d4fdfa093703ede5c32a67076d51bcfe01fd8bd0d8eed462230.png)

AHMED ALSANAD received the Ph.D. degree in computer science from De Montfort University, U.K., in 2013. He is currently an Associate Professor with the Information System Department and the Chair Member of Pervasive and Mobile Computing, CCIS, King Saud University, Riyadh, Saudi Arabia. He has authored and coauthored more than 12 publications, including refereed IEEE/ACM/Springer journals, conference papers, and book chapters. His research interests

include cloud computing, health informatics, ERP, and CRM.
