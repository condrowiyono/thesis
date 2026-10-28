---
title: "Software development effort estimation: a systematic mapping study"
source: "references/classified/Carbonera et al. - 2020 - Software development effort estimation A systematic mapping study.pdf"
type: "paper"
pages: 17
converter: "docling, ocr=regions"
converted: "2026-10-27"
---

Review Article

![Image](Carbonera%20et%20al.%20-%202020%20-%20Software%20development%20effort%20estimation%20A%20systematic%20mapping%20study_artifacts/image_000000_c700984996e45e70270e7412fbe2ce2f14b4e749aa4ca69f7bc26492f74c4a3e.png)

![Image](Carbonera%20et%20al.%20-%202020%20-%20Software%20development%20effort%20estimation%20A%20systematic%20mapping%20study_artifacts/image_000001_aa51bd7e629b5a1cd1f0e164361908289403902f11da5797ab22e71f62a0f7b2.png)

# Software development effort estimation: a systematic mapping study

Carlos Eduardo Carbonera 1 , Kleinner Farias 1 , Vinicius Bischoff 1

1 Applied computing graduate program (PPGCA), University of Vale do Rio dos Sinos, São Leopoldo, RS, Brazil E-mail: kleinnerfarias@unisinos.br

Abstract: The field of software-development effort estimation explores ways of defining effort through prediction approaches. Even though this field has a crucial impact on budgeting and project planning in industry, the number of works classifying and examining currently available approaches is still small. This article, therefore, presents a comprehensive overview of these approaches, and pinpoints research gaps, challenges and trends. A systematic mapping of the literature was designed and performed based on well-established practical guidelines. In total, 120 primary studies were selected, analysed and categorised, after applying a careful filtering process from a sample of 3746 candidate studies to answer six research questions. Over 70% of the selected studies adopted multiple effort estimation approaches; over 45% adopted evaluation research as a research method; over 90% of the participants were students, rather than professionals; most studies had their quality assessed as high, and were most commonly published in journals. Our study benefits practitioners and researchers by providing a body of knowledge about the current literature, serving as a starting point for upcoming studies. This article reports challenges worth investigating, regarding the use of cognitive load and team interaction.

## 1 Introduction

The estimation of effort development can be briefly defined as a set of tasks that should be performed to create estimates, which are usually expressed in terms of hours or money [1-4]. Many approaches for effort estimation were proposed in the past few decades, mainly to support managers and developers while performing software development tasks. Planning Poker [5], Constructive Cost Model (COCOMO) [6], Delphi [7] and multiobjective software effort estimation [8] would be examples of these approaches, which are often used by project managers to elaborate budget, forecast iteration plans and define project plans.

Even though estimating effort has a crucial impact on budgeting and project planning in industry, it is still an open question. This means that practitioners and researchers do not have an effective and widely adopted approach. Consequently, they still need to select one approach, among currently available approaches, that best fits their needs. If an estimation approach does not fit their needs, then the adoption of this approach becomes questionable in realistic scenarios.

In this sense, researchers and practitioners need to survey the current literature, being an inherently manual, error-prone task. Moreover, works classifying and examining the literature are still scarce. They end up not having a mapping of the literature considering recent works. As a result, some important questions remain without answers: Which cost-drivers have been most commonly used? What are the most commonly used research methods? Which research issues have been investigated more frequently? Who participates in the studies? How can the current studies be qualitatively assessed? Where have the current studies been published?

Recent literature reviews aim to gather findings about: (i) a new view on best practices in model-based effort estimation [9]; (ii) a basis for the improvement of software estimation research [10]; (iii) a summary of estimation knowledge through a review of surveys on software effort estimation [P30]; and (iv) an extensive review of studies on the expert-judgment-based estimation of software development effort [P31]. Although the results introduced by these studies reveal the maturity of particular topics related to software development effort estimation, they do not provide a systematic map of the literature and draw some research directions and trends. Instead, they focus on specific facets of effort estimation, such as cost estimation based on expert judgment.

This article, therefore, presents a comprehensive overview and understanding of the literature (Section 4), as well as pinpoints research gaps, challenges and trends (Section 5). A systematic mapping of the literature was designed and performed based on well-established practical guidelines [10-13]. In total, 120 primary studies were selected, analysed and categorised after applying a careful filtering process from a sample of 3767 studies to answer six research questions (RQs). We chose a systematic mapping study as the research method to address our RQs because of some reasons. First, it provides a wide overview of a research area and establishes if empirical evidence exists on a topic, and if this evidence is (or can be) quantified. Second, it summarises the current literature and highlights some challenges and directions that can be explored in upcoming studies. Third, it discusses which research topics still require an in-depth analysis and synthesis [1418].

The main contributions of our article are: (i) a body of knowledge through a systematic map about the current literature, which serves as a starting point for future works of PhD students, and encourages researchers to explore some promising challenges; (ii) a review protocol that can be reused in future research; and (iii) a comprehensive overview and quality assessment of the current studies. In addition, this article reduces the learning curve and bias to perform upcoming literature reviews and uncovers when and where the most representative studies have been published. It also shows how such studies are distributed over the last years.

The remainder of the paper is organised as follows: Section 2 introduces our review protocol. Section 3 explains the adopted procedures to filter potentially relevant studies, and Section 4 presents the obtained results. Section 5 introduces discussions and draws some future directions. Section 6 introduces the adopted procedures to minimise threats to validity. Section 7 compares this study with the current literature. Finally, Section 8 presents some concluding remarks and future work.

## 2 Planning

This section aims to outline our review protocol. Fig. 1 introduces the adopted systematic mapping process, which is formed by three

ISSN 1751-8806 Received on 13th September 2018 Revised 10th January 2020 Accepted on 10th February 2020 E-First on 29th May 2020 doi: 10.1049/iet-sen.2018.5334 www.ietdl.org phases composed by a set of activities and artifacts, including planning phase (Section 2), conduction phase (Section 3) and reporting phase (Section 4 and Section 5). This protocol addresses steps, claimed as essential in [18-20], to plan and create a systematic mapping of the literature. Moreover, our study protocol is based on previously validated systematic mapping studies [12, 21-23]. This article makes use of systematic mapping study as the methodology because it minimises bias when compared to single literature reviews, thus getting more reliable findings [24]. Mapping study does not only discuss the findings obtained but also seeks to properly describe all activities required to run the review as a whole.

Fig. 1 Systematic mapping process used in our study (adapted from [19])

![Image](Carbonera%20et%20al.%20-%202020%20-%20Software%20development%20effort%20estimation%20A%20systematic%20mapping%20study_artifacts/image_000002_23a1874083d9727f67edaf334a49cc1120da3bacb500f18d08e2e275dd7944b7.png)

Table 1 RQs that were investigated in this article

| RQ                                                                 | Motivation                                                                                                                                      | Variable           |
|--------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|
| RQ1: Which cost-drivers have been most commonly used?              | determine which the main concepts are, study models and researches applied in the software industry, and survey the state-of-the-art approaches | used cost-drivers  |
| RQ2: What are the most commonly used research methods?             | reveal which research methods have been most commonly used in practice                                                                          | research method    |
| RQ3: Which research issues have been investigated more frequently? | reveal which issues have been explored in the last decades. considering effort estimation                                                       | research issue     |
| RQ4: Who participates in the studies?                              | understand who often participates in studies about effort estimation                                                                            | study participant  |
| RQ5: How can the current studies be qualitatively assessed?        | evaluate the literature concerning qualitative issues                                                                                           | quality assessment |
| RQ6: Where have the studies been published?                        | elicit the target venues used to disclose the results.                                                                                          | research venue     |

Table 2 Description of the major terms and their synonyms

| Main term   | Alternative terms                    |
|-------------|--------------------------------------|
| software    | application, product, project        |
| effort      | cost, pricing, time                  |
| estimation  | evaluation, measurement, judgment    |
| development | maintenance, evolution, productivity |

### 2.1 Objective and RQs

The objective of this work is to provide an overview of the literature by classifying currently available articles, pinpointing gaps, and promising research directions for further investigation. In addition, we perform a meta-analysis by presenting a quantitative synthesis of results produced from different studies. Lau et al. [25] emphasise that this meta-analysis by combining information from 'different studies can increase statistical power and provide answers that no single study can give' [25]. For this, we seek to analyse the literature concerning the following variables: costdrivers that were used more frequently, research methods used to evaluate the studies, research issues addressed, participants, quality assessment and research venue. With this in mind, we state the objective of our study based on the GQM template [26] as follows:

Analyse the current literature

for the purpose of investigating its state

with respect to used cost-drivers, research methods, research issues, participants, quality assessment and research venue from the perspective of researchers and practitioners in the context of effort estimation.

To properly address this objective, we define six RQs, which are presented in Table 1, along with their motivations and explored variables. Petersen et al. [20] mention that the RQs of systematic mapping studies should be generic so that research trends over time and topics covered in the literature can be identified. For this reason, these RQs are generic so that a literature overview can be created.

### 2.2 Search strategy

After defining the RQs, the next step was to determine a search strategy. For this, we followed the well-known empirical guidelines discussed in [15, 18, 20, 27] so that an unbiased and iterative search strategy could be elaborated. Our focus was the definition of search strings, which were fundamental to select a list of representative studies of the current literature. Table 2 shows the key terms and alternative terms of the search strings. These terms were determined after a careful review of the most commonly used keywords in the selected articles.

Steps to define our search strings: we adopted the following aspects to define our search string:

- (i) Specify the main keywords,
- (ii) define alternative words, synonyms or related terms to chief keywords,
- (iii) check if the major keywords are contained in the articles,
- (iv) associated synonyms, alternative words or terms related to the main keywords with the Boolean 'OR' and
- (v) link the major terms with Boolean 'AND'.

Several combinations of such search terms were formulated and applied to four electronic databases, which are listed in Table 3. The combinations that produced the most significant results are presented as follows:

(Software OR Application OR Product) AND (Effort OR Cost OR Pricing OR Time) AND (Estimation OR Evaluation OR Measurement OR Judgment) AND (Development OR Maintenance OR Evolution) AND

Table 3 List of the selected electronic databases

| Source         | Electronic address                  |
|----------------|-------------------------------------|
| ACM DL         | dl.acm.org                          |
| IEEE Xplore    | ieeexplore.ieee.org/Xplore/home.jsp |
| Science Direct | www.sciencedirect.com               |
| Scopus         | www.scopus.com                      |

Fig. 2 Illustrative form to extract data from the selected studies

![Image](Carbonera%20et%20al.%20-%202020%20-%20Software%20development%20effort%20estimation%20A%20systematic%20mapping%20study_artifacts/image_000003_090b06c1857a142074b8132fe7fd922b7aba5aeb3dfe1dade0f2d0e323cd29a3.png)

Table 4 Used classification scheme to extract data

| RQ   | Variable             | Answers                                                                                                                    |
|------|----------------------|----------------------------------------------------------------------------------------------------------------------------|
| RQ1  | used cost-drivers    | multiple cost-drivers, COCOMO, use case point, function point, story point or other                                        |
| RQ2  | research method used | evaluation research, philosophical papers, experience papers, opinion papers, solution proposal, validation research       |
| RQ3  | research issue       | effort estimation, effort prediction, cost prediction, expert judgment, empirical studies, cost estimation, function point |
| RQ4  | study participant    | student, professional                                                                                                      |
| RQ5  | quality assessment   | high, medium, low                                                                                                          |

(Prediction OR Effort) AND (Project OR Productivity)

The next step was to define where the current literature would be retrieved (i.e. the source of information). Table 3 shows four electronic databases that were used to retrieve works. These databases were chosen because of their elevated number of studies stored. Moreover, they have been widely used in previous systematic mapping studies [11, 21-23].

### 2.3 Exclusion and inclusion criteria (IC)

This section aims to establish criteria to exclude and include candidate studies retrieved from the selected electronic databases showed in Table 3. The following exclusion criteria (EC) were used to discard literature works:

- EC1: the title, abstract or even their content was not closely related to our search string, however without any semantic interplay;
- EC2: were not published in English, were patent, or might be considered as an initial stage, typically represented by abstract and summary;
- EC3: no similarity with the research theme, or even the focal aim was completely contrary to the purpose of the issues addressed in the RQs;
- EC4: no aspect of the RQs was found in the abstract;
- EC5: it was a duplicate; and
- EC6: it did not address issues about effort estimation.

Reasons for choosing the EC: These ECs were chosen because of some reasons. First, it would not make any sense to consider studies without any semantic relation with the subject of effort estimation, just because the search string has matched with its title or abstract (EC1). Second, early-stage studies would contribute not so much to create an overview of the area, as well as generate important findings in this study. On the contrary, they could misrepresent the creation of an overview of the literature, the definition of trends and gaps (EC2). Third, we believe that work that was not minimally related to RQs could not contribute to effectively answer the RQs explored (EC3). Fourth, if the abstract of an article did not present any aspect of investigations explored by the RQs, then it would not make sense to consider it (EC4). Fifth, it would not make sense to consider investigating duplicate studies (EC5), or not addressing the subject of effort estimation (EC6). More importantly, these EC have already been validated in previous studies, such as [11, 21, 28, 29].

Application of the EC: The EC were applied by the authors manually, as this application requires the understanding of the surveyed articles as a whole. The process of applying the criteria was performed following an iterative and incremental process. The exclusion of an article was always based on the authors' consensus, so that bias might be minimised. To this end, two review cycles were performed to avoid any unwanted removal of articles. Moreover, we describe the adopted criteria to include the candidate works in our sample, which were retrieved from the electronic databases, into our list of selected studies (Section 3). The IC are presented as follows:

- IC1: academic works (i.e. articles, surveys, papers, master and doctoral thesis) aimed to propose cost-drivers, report empirical results or survey;
- IC2: works written, published or disseminated in English;
- IC3: works found in scientific journals, conferences, research groups web page or educational institutions; and
- IC4: studies published from January 2000 until December 2016.

### 2.4 Data extraction

This section explains how we extracted data from the selected studies, which are presented in Section 3. The data extraction procedures consist of reading each selected study carefully and storing the extracted data in a spreadsheet. For this, the data extraction form, shown in Fig. 2, was used. This form is based on a well-validated one found in [28]. It served as a template for easing the data synthesis, enabled us to carefully obtain data and generate qualitative indicators, as well as plot evidence about the formulated RQs (Table 1). The data extraction generates numerical values, nominal or ordinal data, which were crucial for any attempt to create a snapshot of the current literature. Table 4 presents the classification scheme used to extract data from the selected works.

In RQ1, each study was reviewed and classified as multiple cost-drivers, COCOMO, use case point, story point, function point or other. Considering the research method used (RQ2), we used an existing classification of research approaches, proposed by Wieringa et al. [30]. Recent studies (e.g. [20, 31]) also used this classification scheme for the same purpose. Our research classification scheme considers the following research methods (based on [20]):

- Evaluation research: studies sketching a particular problem, proposing a solution and conducting an empirical analysis, so that the benefits and drawbacks can be drawn.
- Philosophical papers: studies looking for proposing a taxonomy or conceptual framework as a way of sketching a new way of looking at existing approaches about cost-drivers.
- Experience papers: studies reporting the personal perception of the author on the use of a particular cost-driver. Usually, these studies explain about what and how something has been done in practice.
- Opinion papers: studies reporting the personal opinion of somebody regarding the quality of cost-drivers. This evaluation does not take into account related works or research methodologies.
- Solution proposal: studies proposing a solution for a particular problem, being the solution either novel or a significant extension of previous ones. Petersen et al. [20] highlight small examples, which are typically used to demonstrate the potential benefits and the applicability of the proposed solution.

17518814, 2020, 4, Downloaded from https://ietresearch.onlinelibrary.wiley.com/doi/10.1049/iet-sen.2018.5334 by Nat Prov Indonesia, Wiley Online Library on [27/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Quality (Max: 20 points)

1. aspects and objectives

total: 4 points

- 1.1. Are the research objectives clearly defined?

if the objectives are defined (add 1 point)

- 1.2. Is the study properly motivated?

if the reasons are properly explained (add 1 point)

- 1.3. Are the RQs defined?

if the RQs are defined (add 1 point)

- 1.4. Does the study define hypotheses and theories?

if the hypotheses are presented and explained (add 1 point)

2. context definition

total: 2 points

- 2.1. Does the study describe the sample and experimental steps?
- 2.2. Does the study explain the context?

if the sample and experimental steps are properly presented (add 1 point)

if the experimental context is outlined (add 1 point)

3. experimental design

total: 2 points

- 3.1. Do the authors explain the design research?

if the experimental design is explained (add 1 point)

- 3.2. Do the authors define and describe all treatments?

if the treatments are described (add 1 point)

4. data analysis techniques

total: 4 points

- 4.1. Does the study explain their choices and describe the data analysis procedures?
- 4.2 Does the study report significance levels, effect sizes and power of tests?
- 4.3. Does the study have sufficient data to execute the validation process?
- 4.4. Does the statistical test provide support for the assessment to the collected data quality?
5. threats to validity

if the choices and data analysis procedures are described (add 1 point)

if there is a significant explanation (add 1 point)

if there is the sufficient data to analyse (add 1 point)

if the descriptive statistics are reported (add 1 point)

total: 4 points

- 5.1. Is the relationship between researchers and participants with the experiment execution considered?
- 5.2. Do the authors explain the implications results over the users?

if the relationship is considered (add 1 point)

if the implications are explained (add 1 point)

- 5.3. Do the participants receive training properly?

if the training is presented (add 1 point)

- 5.4. The threats to validity were discussed by the authors?

if the threats to validity are presented (add 1 point)

6. conclusions

total: 4 points

- 6.1. Do the authors present results clearly?

if the results are properly presented (add 1 point)

- 6.2. Do the authors present conclusions clearly?
- 6.3. Are the conclusions supported by the collected data?

if the study concludes and indicates new research avenues (add 1 point)

if the conclusions are extracted from data results (add 1 point)

- 6.4. Do the authors discuss the interplay between the RQs and the results?

if there is interplay between RQs and conclusions (add 1 point)

- Validation research: studies explored are novel, but have not yet been implemented and used in production. These studies refer, e.g. experiments, i.e. work done in the laboratory [20], to test prototypes. Usually, it evaluates an early sample, model or release of a technique, and serves as a first step to measure the proposed technique and acts as an initiative to be replicated or learned from.

The RQ3 addresses research issues explored in the selected studies, including effort estimation, effort prediction, cost prediction, expert judgment, empirical studies and cost estimation. The term cost estimation refers to the usage of empirical models based on experience, represented as historical results in a database, or mathematical formulas to calculate the effort to be employed in the execution of a development task. On the other hand, the term cost prediction refers to the usage of mathematical models to exclusively achieve an effort measure. Note that in cost prediction, the experience is not taken into account. However, the values of environmental variables can be considered in the prediction, and if they are changed, they may present different results. The RQ4 tries to reveal who are the participants, considering two categories including students and professionals. The RQ5 classifies the studies in terms of their quality, such as high, medium and low. We explain how this classification is computed in Section 2.5.

### 2.5 Quality assessment

The form shown in Table 5 was elaborated to qualitatively assess the selected studies. This assessment form enables us to examine some key quality issues, thereby classifying the selected studies in terms of quality. In total, six quality issues are determined. Each one has a specific purpose and score, as follows: (i) aspects and objectives (4 points); (ii) context definition (2 points); (iii) experimental design (2 points); (iv) data analysis techniques (4 points); (v) threats to validity (4 points); and (vi) conclusions (4 points). The studies that counted &lt;10 points, from 10-15 points, and &gt;15 points were classified as low, medium and high quality, respectively.

This quality assessment form was elaborated based on the previous ones, available in [28, 32-37]. The entries of the form can be justified by explaining the reasons to explore these issues. The first issue seeks to understand the objectives and definition of scope. For this, we evaluate if the research objectives are clearly defined and motivated. Additionally, we check if the RQs, hypotheses or theories are properly stated.

Second, it explains about the context definition. We are concerned about investigating if the context in which the explored studies were run is properly delineated, and the experimental procedures are carefully stated. Third, this issue addresses the experimental design. We evaluate whether the experimental design is aligned with the study objective. In addition, we check if researches participated in the study. If so, we verify how they were allocated to experimental groups. Note that if experimental design is not properly addressed, then all planning of a study to meet specified objectives can be compromised. Fourth, we investigate if the study describes the data analysis procedures adopted, and reports significance levels, effect sizes and power of statistical tests applied.

Furthermore, we examine if a statistical method used is proper to the collected data quality. Fifth, we also concern on checking if threats to validity of the collected data were identified and mitigated appropriately. In our last issue, we assess if the results are clearly demonstrated, if conclusions are also properly stated and supported by the collected data. Moreover, we analyse if the study authors discuss the interplay between the RQs and findings.

Fig. 3 Selected studies throughout the filtering process

![Image](Carbonera%20et%20al.%20-%202020%20-%20Software%20development%20effort%20estimation%20A%20systematic%20mapping%20study_artifacts/image_000004_8b778cb4c9ffb4eba14db3cc77a9c2fa4adb913d8c16818efb3453bd81a9975b.png)

Fig. 4 Search stratification based on the electronic databases used

![Image](Carbonera%20et%20al.%20-%202020%20-%20Software%20development%20effort%20estimation%20A%20systematic%20mapping%20study_artifacts/image_000005_7822ee389673ff23257444289a687ef1424e59aa8cb4cc6b6815b6398b2fa7de.png)

## 3 Study filtering

This section describes how the conduction phase (Fig. 1) of our study was performed. For this, we introduce the process applied to filter candidate studies. This filtering is formed by nine steps, in which the EC is applied. Fig. 3 illustrates the results obtained in each step. Each step of the study filtering process is described as follows:

- Step 1, initial search: bring together the initial results, after submitting the search string to the electronic databases (Table 3). In total, 3746 candidate studies were retrieved.
- Step 2, impurity removal (EC1 and EC2): we then applied two ECs, EC1 and EC2, to remove impurities. After applying EC1 and EC2 (described in Section 2.3) to the primary studies, some were thrown away due to the absence of any semantic interplay of their title, abstract or even contents with regards to the subject investigated in our article (i.e. out of scope). In addition, studies that were not written in English were also discarded. In total, 1263 studies (33.72%) remained for the next step while 66.28% (i.e. 2483 works) were removed. Examples of these works that were retrieved would be a call for papers of conferences, special issues of journals, patent specifications, research reports and no peer-reviewed materials.
- Step 3, filter by similarity (EC3): this step removed all studies that did not have similarity with our search string. For this, 72.05% (910 of 1263) of the studies were filtered.
- Step 4, filter by the abstract (EC4): this step examined 910 studies based on their abstract. In total, 79.67% (725 of 910) of
- the articles were filtered. It was possible to remove studies whose content was not closely related to the key issues addressed by our RQs.
- Step 5, combination: the remaining studies were brought together to produce a sample of 725 candidate studies.
- Step 6, duplicate removal (EC5): usually, a study can be found in several digital libraries. Thus, we applied EC5 to remove all duplicates, thereby ensuring the uniqueness of each study: 48.68% (353 of 725) were filtered.
- Step 7, study addition by heuristic: although the search mechanisms (Table 3) are widely recognised, some works may not be retrieved. Thus, we inserted certain studies manually to our primary studies to mitigate this threat. We added 21 studies by applying heuristics and a snowballing process [38], producing a sample of 374 studies (i.e. 5.95% added). We reviewed the DBLP of some authors and the references and citations of the articles themselves.
- Step 8, filter by full text (EC6): after reading the full text of the remaining 374 studies, 33.42% were filtered by applying the EC6, excluding studies where the contents were away from the expected issues on effort estimation and closely related to our RQs. The following rules were applied to support our filtering process:
- o Rule 1: articles whose content was related to the theme of effort estimation, but was not applied to the area of software engineering. Although they have been identified by our search string, their content is not within the scope of this work.
- o Rule 2: articles of literature review were removed and tried as related works.
- o Rule 3: articles whose size was small (up to two pages) were also filtered.
- o Rule 4: Articles that were not directly aligned with the purpose of our article (Section 2.1). That is, we filtered all articles that were met by our search strings, but their content was not closely related to the purpose of this article.
- Step 9, representative work selection: by exploring the remaining 125 studies, we observed that some were technically similar, i.e. studies produced based on previous ones and their contributions were closely related. Thus, 96% were selected. Finally, 120 works were selected as the most representative ones, hereinafter called the primary studies (presented in Appendix).

Fig. 4 shows the stratification of the obtained results from the search. To mitigate issues related the reliability of the filtering process, three review cycles were performed to discuss quality issues and avoid false positives/negatives, which might appear due to improper application of the inclusion/EC. The authors were fully

involved in each filtering step, which lasted for six months so that the articles might be selected and classified, two months to extract data, and by about five months for writing and reviewing this mapping study.

Furthermore, the authors were always available to discuss the correct application of the selection and evaluation criteria. Therefore, we believe that all these aspects provided a careful selection process, contributing to creating a common sense about the quality, and form representative situations where all authors might inquire about the quality of the candidate articles upfront. Table 6 shows the final punctuation of the primary studies evaluated in our work.

## 4 Study results

### 4.1 RQ1: which cost-drivers have been most commonly used?

The RQ1 aims to reveal the cost-drivers that have been often used. Table 7 shows the results related to the RQ1. The main feature is that most studies (71.67%, 86/120) use multiple cost-drivers rather than prioritise a specific one. Examples of these cost-drivers would be: COCOMO, effort correlation, function point ([P120, P119]) and use case point (e.g. [P25, P26], [9, 32, 39-44]). The collected data also suggest that COCOMO is the second most-used costdriver (11.66%, 14/120). A lower amount of primary studies (2.50%, 3/120) has applied use case or story point to estimate development effort and (1.67%, 2/120) primary studies used function point. Additionally, we highlight that some studies (12.5%, 15/120) aim to apply statistical methods to predict effort, including regression multivariate analysis [45], evolutionary computing [46-49], Bayesian belief network [50], error rate variation, fuzzy logic and linear regression [51, 52]. To address the problem of estimating effort based on a particular cost-driver, multimodal estimation mechanisms might be proposed in upcoming studies to eliminate the weakness of relying on one data source or information in an unimodal estimation approach.

### 4.2 RQ2: what are the most commonly used research methods?

The RQ2 seeks to reveal the most commonly used research methods in the primary studies. For this, the classification scheme, shown in Table 4, was used, and Table 8 shows the obtained data. In total, most primary studies (45.83%, 55/120) focused on performing evaluation research, while 19.17% (23/120) produced philosophical papers. Together, experience and opinion papers computed a total of (24.17%, 29/120). While experience papers report authors' personal experience about how specific practices have taken in practice, opinion papers do not rely on related work and research methodologies. Finally, solution proposal and validation research received little attention, registering (7.50%, 9/120) and (3.33%, 4/120), respectively.

Although some works had performed evaluation research, their experimental designs were not similar. This means that these studies, and their results, may not be comparable. Therefore, their collected results cannot be generalisable. It would be very important if a case study could be performed in several companies. This replication of the study in different contexts will generate results with a greater degree of confidence. An insightful recommendation to the community would be to produce new studies, or even previous ones, based on the methods already used in the primary studies so that the results can be comparable. This replication of the study in different contexts will generate results with a greater degree of confidence.

### 4.3 RQ3: which research issues have been investigated more frequently?

The RQ3 focuses on investigating the research topics that have been most explored in the current literature. Table 9 depicts the obtained data regarding the RQ3. Six research issues were explored. First, most primary studies focused on research topics related to effort estimation (68.33%, 82/120). Effort prediction is the second most explored issue (10.84%, 13/120). This category explores studies that use cost-drivers to predict effort to be invested in software development tasks. For example, Briand et al. [53] pointed out that the ordinary least-squares regression presented the best results, compared to the other approaches. Expert judgment and cost prediction registered 5.83% (7/120) and 4.16% (5/120), respectively. Finally, empirical studies (3.34%, 4/120), cost estimation (5.83%, 7/120) and function point (1.67%, 2/120) registered four studies for each ones, respectively.

We identified that seven research topics were commonly explored (effort estimation, effort prediction, cost prediction, expert judgment and empirical studies). This means that the estimation of project s effort through approaches still remains a constant concern in software engineering community, being explored through various perspectives. We also perceived that although the subject of effort estimation has been widely explored in recent decades, it still remains widely current and required by industry. The need for accurate effort estimations for agile projects, e.g. is one of the most critical issues in the software industry, where software requirements are increasingly volatile.

Moreover, an in-depth analysis of results about empirical studies like case studies might also be done. Typically, case studies are run to explore characteristics (e.g. profiles of development team) or phenomena (e.g. a fact observed in agile practices) related to effort estimation in its real-life context in a specific time space. Such estimation-influencing phenomena and characteristics may be hard to clearly distinguish from their environment. This means that the produced empirical results ending up being hard to be applied in other contexts, making it difficult to produce accurate estimates.

The primary studies classified as effort prediction used predictors, with a set of data, to guess at some random value that is not part of an initial data set. As prediction is a part of statistical analysis, some statistical techniques were perceived in our primary studies, including regression analysis and its facets, such as linear regression, logistic regression and Poisson regression. In general, these studies, supported by predictive inference, sought to generate knowledge from previous projects, so that new estimates might be produced. The primary studies classified as effort estimation made use of estimators, along with data, to guess at a parameter. These studies also had knowledgeable persons in a particular area generated estimates based on their experience, or even inductive and deductive reasoning. For example, Brown [7] proposed the Delphi method as an approach for defining expert-judgment-based predictions in a controlled way. Thus, an interesting research direction would be to explore a matching between intuitive probability curves generated by experts, and prediction elaborated from statistical inference.

### 4.4 RQ4: Who participates in the studies?

The RQ4 aims to investigate who has participated in the primary studies. Table 10 shows the data related to the RQ4. The main result is that students (or researchers) are the most common participants in the primary studies (91.67%, 110/120), while practitioners participate in a reduced number of studies (8.33%, 10/120). Although researchers recognise the value of students in empirical studies [54], the presence of professionals in effort estimation studies is critical to produce realistic findings. If results are produced considering students only, then it is questionable to apply such empirical knowledge in practice where time is tight and is predominantly formed by professionals, rather than beginners.

### 4.5 RQ5: How can the current studies be qualitatively assessed?

The RQ5 seeks to assess the primary studies in terms of quality. For this, we elaborated a quality assessment form present in Table 5. Each study was evaluated according to the issues presented in this form. As previously cited in Section 2.5, we used this quality assessment form because it has been validated in previous studies, such as [28, 32-34]. Table 11 presents the obtained results regarding the quality level of the primary studies. In part, this result shows the maturity of the research area by presenting a quantitative synthesis of the obtained results after

17518814, 2020, 4, Downloaded from https://ietresearch.onlinelibrary.wiley.com/doi/10.1049/iet-sen.2018.5334 by Nat Prov Indonesia, Wiley Online Library on [27/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License aggregating information from the different studies. Lau et al. [25] argue that this quantitative synthesis, named as meta-analysis, can increase statistical power, as well as supply answers that no single study can give [25].

Table 6 Results of the quality assessment

| Id      | Q1      | Q2      | Q3      | Q6      | Q5      | Q6      | Total     | Score         |
|---------|---------|---------|---------|---------|---------|---------|-----------|---------------|
| P01     | 3,0     | 2,0     | 2,0     | 3,5     | 3,5     | 4,0     | 18        | high          |
| P02     | 3,0     | 2,0     | 2,0     | 3,5     | 3,5     | 4,0     | 18        | high          |
| P03     | 3,5     | 2,0     | 2,0     | 4,0     | 4,0     | 4,0     | 19,5      | high          |
| P04     | 3,0     | 2,0     | 1,5     | 3,0     | 3,5     | 3,5     | 16,5      | high          |
| P05     | 3,0     | 2,0     | 2,0     | 4,0     | 3,5     | 4,0     | 18,5      | high          |
| P06     | 3,0     | 1,5     | 2,0     | 2,5     | 3,0     | 3,0     | 15        | medium        |
| P07     | 3,5     | 1,5     | 1,0     | 2,5     | 3,0     | 3,0     | 14,5      | medium        |
| P08     | 3,5     | 2,0     | 2,0     | 4,0     | 4,0     | 3,5     | 19        | high          |
| P09     | 3,5     | 2,0     | 2,0     | 4,0     | 4,0     | 4,0     | 19,5      | high          |
| P10     | 3,5     | 2,0     | 2,0     | 4,0     | 3,5     | 3,5     | 18,5      | high          |
| P11     | 3,5     | 2,0     | 2,0     | 3,5     | 3,5     | 4,0     | 18,5      | high          |
| P12     | 4,0     | 2,0     | 2,0     | 3,5     | 4,0     | 4,0     | 19,5      | high          |
| P13     | 3,0     | 1,5     | 2,0     | 3,0     | 4,0     | 3,5     | 17        | high          |
| P14     | 3,0     | 1,5     | 2,0     | 3,5     | 3,5     | 3,5     | 17        | high          |
| P15     | 3,0     | 2,0     | 2,0     | 2,5     | 2,5     | 2,5     | 14,5      | medium        |
| P16     | 4,0     | 1,5     | 2,0     | 4,0     | 4,0     | 4,0     | 19,5      | high          |
| P17     | 3,0     | 2,0     | 1,5     | 3,0     | 3,5     | 3,5     | 16,5      | high          |
| P18     | 3,0     | 2,0     | 2,0     | 3,5     | 3,5     | 4,0     | 18        | high          |
| P19     | 3,0     | 2,0     | 2,0     | 2,5     | 2,5     | 2,5     | 14,5      | medium        |
| P20     | 3,5     | 2,0     | 2,0     | 4,0     | 3,5     | 4,0     | 19        | high          |
| P21     | 2,5     | 2,0     | 2,0     | 2,0     | 3,0     | 3,0     | 14,5      | medium        |
| P22     | 2,0     | 1,5     | 2,0     | 3,0     | 2,5     | 3,5     | 14,5      | medium        |
| P23     | 4,0     | 2,0     | 2,0     | 4,0     | 4,0     | 4,0     | 20        | high          |
| P24     | 3,0     | 2,0     | 1,5     | 3,5     | 4,0     | 3,5     | 17,5      | high          |
| P25     | 3,5     | 2,0     | 2,0     | 3,5     | 3,5     | 3,5     | 18        | high          |
| P26     | 2,0     | 1,0     | 1,0     | 2,0     | 2,0     | 2,0     | 10        | low           |
| P27     | 3,0     | 2,0     | 2,0     | 3,0     | 2,5     | 3,0     | 15,5      | medium        |
| P28     | 4,0     | 2,0     | 2,0     | 3,5     | 4,0     | 4,0     | 19,5      | high          |
| P29     | 4,0     | 2,0     | 2,0     | 4,0     | 4,0     | 4,0     | 20        | high          |
| P30     | 3,0     | 2,0     | 2,0     | 3,5     | 3,0     | 3,5     | 17        | high          |
|         | 4,0     | 2,0     |         |         |         | 4,0     | 20        | high          |
| P31 P32 | 3,5     |         | 2,0     | 4,0     | 4,0 3,5 | 3,5     | 18        | high          |
| P33     | 2,5     | 2,0 1,0 | 2,0 2,0 | 3,5 3,5 | 3,0     | 3,0     | 15        | medium        |
| P34     | 4,0     | 2,0     | 2,0     | 3,5     | 4,0     | 4,0     | 19,5      | medium        |
| P35     | 3,5     | 2,0     | 2,0     | 2,5     | 2,5     | 2,5     | 15        | medium        |
| P36 P37 | 2,5     | 1,5     | 2,0     | 2,5     | 3,0     | 3,0 3,5 | 14,5 18,5 | medium        |
| P38     | 4,0     | 2,0     | 2,0     | 3,5     | 3,5     |         |           | high          |
|         | 3,0     | 2,0     | 2,0     | 2,5     | 3,0     | 2,5     | 15        | medium        |
| P39     | 3,5     | 2,0     | 2,0     | 4,0     | 3,5     | 3,5     | 18,5      | high          |
| P40 P41 | 2,0 2,5 | 1,0     | 1,0     | 2,0     | 1,5 3,0 | 1,5 3,0 | 9 15      | low           |
| P42     | 3,0     | 2,0 1,5 | 2,0 2,0 | 2,5 2,5 | 3,0     | 3,0     | 15        | medium medium |
| P43     | 3,0     | 2,0     | 2,0     | 3,5     | 3,5     | 4,0     | 18        | high          |
| P44     |         | 2,0     | 2,0     | 2,5     | 2,5     | 2,5     | 15        | medium        |
|         | 3,5     |         |         |         |         |         |           |               |
| P45     | 2,5     | 2,0     | 2,0     | 2,5     | 2,5     | 3,5     | 15        | medium        |
| P46     | 3,0     | 2,5     | 2,0     | 2,5     | 2,5     | 2,5     | 15        | medium        |
| P47 P48 | 2,5     | 2,0     | 2,0     | 3,0     | 3,0     | 2,5     | 15        | medium        |
| P49     | 2,0 3,5 | 1,0 2,0 | 1,0 2,0 | 1,5 4,0 | 1,5     | 2,0     | 9 18,5    | low high      |
|         | 2,5     | 2,0     | 2,0     | 3,0     | 4,0 2,5 | 3,0     | 15        |               |
| P50     |         |         |         |         |         | 3,0     |           | medium        |
| P51     | 3,5     | 2,5     | 2,0     | 3,5     | 3,0     | 3,0     | 17,5      | high          |
| P52     | 3,5     | 2,0     | 2,0     | 2,5     | 2,5     | 2,5     | 15        | medium        |
| P53     | 3,0     | 2,0     | 2,0     | 2,5     | 2,5     | 3,0     | 15        | medium        |
| P54     | 4,0     | 2,0     | 2,0     | 4,0     | 3,5     | 4,0     | 19,5      | high          |
| P55     | 2,0     | 2,0     | 2,0     | 3,0     | 3,0     | 3,0     | 15        | medium        |
| P56     | 4,0     | 2,0     | 2,0     | 3,5     | 4,0     | 4,0     | 19,5      | high high     |
| P57     | 4,0     | 2,0     | 2,0     | 4,0     | 4,0     | 4,0     | 20        |               |
| P58 P59 | 4,0 2,0 | 2,0 1,0 | 2,0 1,0 | 4,0 1,5 | 4,0 1,5 | 4,0 2,0 | 20 9      | high low      |

| Id        | Q1      | Q2      | Q3      | Q6      | Q5      | Q6      | Total    | Score         |
|-----------|---------|---------|---------|---------|---------|---------|----------|---------------|
| P60       | 3,0     | 2,0     | 2,0     | 3,0     | 2,0     | 3,0     | 15       | medium        |
| P61       | 3,5     | 2,0     | 2,0     | 4,0     | 3,0     | 3,5     | 18       | high          |
| P62       | 3,5     | 2,0     | 2,0     | 3,5     | 3,5     | 3,5     | 18       | high          |
| P63       | 2,5     | 2,0     | 2,0     | 3,0     | 3,0     | 2,5     | 15       | medium        |
| P64       | 3,5     | 2,0     | 2,5     | 3,5     | 3,5     | 3,0     | 18       | high          |
| P65       | 2,5     | 2,0     | 2,0     | 3,0     | 3,0     | 2,5     | 15       | medium        |
| P66       | 2,5     | 2,0     | 2,0     | 3,0     | 3,0     | 2,5     | 15       | medium        |
| P67       | 4,0     | 2,0     | 2,0     | 4,0     | 3,5     | 4,0     | 19,5     | high          |
| P68       | 4,0     | 2,0     | 2,0     | 4,0     | 4,0     | 4,0     | 20       | high          |
| P69       | 4,0     | 2,0     | 2,0     | 4,0     | 3,0     | 4,0     | 19       | high          |
| P70       | 3,5     | 2,0     | 2,0     | 3,5     | 4,0     | 4,0     | 19       | high          |
| P71       | 4,0     | 2,0     | 2,0     | 3,5     | 4,0     | 4,0     | 19,5     | high          |
| P72       | 4,0     | 2,0     | 2,0     | 3,5     | 3,5     | 4,0     | 19       | high          |
| P73       | 3,5     | 2,0     | 2,0     | 4,0     | 3,5     | 3,0     | 18       | high          |
| P74       | 3,5     | 2,5     | 2,5     | 3,0     | 3,5     | 3,5     | 18,5     | high          |
| P75       | 3,5     | 2,0     | 2,0     | 4,0     | 3,5     | 4,0     | 19       | high          |
| P76       | 3,5     | 2,0     | 2,0     | 3,5     | 3,5     | 3,5     | 18       | high          |
| P77       | 4,0     | 2,0     | 2,0     | 4,0     | 4,0     | 4,0     | 20       | high          |
| P78       | 2,0     | 2,0     | 2,0     | 3,0     | 3,0     | 3,0     | 15       | medium        |
| P79       | 2,5     | 2,0     | 2,0     | 2,5     | 3,0     | 3,0     | 15       | medium        |
| P80       | 4,0     | 2,0     | 2,0     | 4,0     | 4,0     | 4,0     | 20       | high          |
| P81       | 4,0     | 2,0     | 2,0     | 3,5     | 4,0     | 4,0     | 19,5     | high          |
| P82       | 4,0     | 2,0     | 2,0     | 3,5     | 3,5     | 4,0     | 19       | high          |
| P83       | 4,0     | 2,0     | 2,0     | 3,5     | 3,0     | 3,5     | 18,5     | high          |
| P84       | 4,0     | 2,0     | 2,0     | 3,5     | 4,0     | 4,0     | 19,5     | high          |
| P85       | 2,0     | 2,0     | 2,0     | 3,0     | 3,0     | 3,0     | 15       | medium        |
| P86       | 2,0     | 2,0     | 2,0     | 2,5     | 3,0     | 3,0     | 14,5     | medium        |
| P87       | 4,0     | 2,0     | 2,0     | 3,0     | 4,0     | 4,0     | 19       | high          |
| P89       | 4,0     | 2,0     |         | 3,5     |         | 4,0     | 19,5     | high          |
| P88       | 4,0     | 2,0     | 2,0 2,0 | 3,5     | 3,5 4,0 | 4,0     | 19       | high          |
| P90       | 4,0     | 2,0     | 2,0     | 4,0     | 3,0     | 4,0     | 19       | high          |
| P91       | 3,5     | 2,0     | 2,0     | 3,5     | 3,5     | 3,5     | 18       | high          |
| P92 P93   | 3,0     | 2,0     | 2,0     | 3,5 3,5 | 3,5     | 4,0     | 18       | high          |
|           | 4,0     | 3,0     | 2,0     |         | 3,5     | 3,0     | 19       | high          |
| P94       | 4,0     | 2,0     | 2,0     | 3,5     | 3,5 3,0 | 3,5     | 18,5     | high          |
| P95       | 3,0 4,0 | 2,5 3,0 | 2,5 2,0 | 3,5 3,5 | 3,5     | 3,5 3,0 | 18,0     | high          |
| P96 P97   | 2,5     | 2,0     | 2,0     | 3,0     | 3,0     | 2,5     | 19 15    | high medium   |
| P98       | 3,0     | 2,0     | 2,0     | 3,0     | 3,0     | 2,5     | 15,5     | medium        |
| P99       | 3,0     |         |         | 3,5     | 3,5     | 4,0     | 18       | high          |
| P100      | 3,5     | 2,0 2,0 | 2,0 2,0 | 3,5     | 3,5     | 3,5     | 18       | high          |
| P101      | 4,0     |         |         | 3,5     | 4,0     | 4,0     |          | high          |
| P102      | 3,0     | 2,0 2,0 | 2,0 2,0 | 3,5     | 3,5     | 4,0     | 19,5 18  | high          |
| P103      | 3,0     | 2,0     | 2,5     | 3,5     | 3,5     | 3,5     | 18       | high          |
| P104      | 3,0     | 2,0     | 2,5     | 3,5     | 3,5     | 3,5     | 18       | high          |
| P105      | 3,0     | 2,0     | 2,5     | 3,5     | 3,5     | 3,5     | 18       | medium        |
| P106      | 3,0     | 1,5     | 1,0     | 3,0     | 3,0     | 3,5     | 15       | high          |
| P107      | 3,5     | 2,0     | 1,5     | 4,0     | 4,0     | 4,0     | 19       |               |
|           | 3,5     | 1,5     | 1,5     | 3,5     | 3,5     | 3,5     |          | high          |
| P108      | 3,0     |         | 2,0     | 2,0     |         |         | 17       | high          |
| P109 P110 | 1,5     | 2,0 2,0 | 1,0     | 1,5     | 2,5 1,5 | 3,0 2,0 | 14,5 9,5 | medium low    |
| P111      | 3,0     | 1,5     | 1,5     | 3,5 3,0 | 3,5 3,0 | 3,5 3,0 | 17 15    | high medium   |
| P112      | 2,5     | 2,0     | 2,0     |         |         |         | 15       | medium        |
| P113 P114 | 2,5     | 2,0     | 2,0     | 3,0     | 2,5     | 3,0     | 15       | medium        |
| P115      | 2,5 2,5 | 2,0     | 2,0     | 2,0 2,5 | 3,0 3,0 | 3,5     | 15       |               |
|           | 4,0     | 2,0     | 2,0     |         |         | 3,0     |          | medium        |
| P116 P117 | 2,5     | 2,0 2,0 | 2,0     | 4,0     | 4,0 3,0 | 3,5     | 19,5 15  | high          |
|           |         |         | 1,5     | 3,0     |         | 3,0     |          | medium medium |
| P118      | 2,5     | 2,0     | 1,5     | 2,5     | 3,5     | 2,5     | 14,5     | high          |
| P119      | 4,0     | 2,0     | 2,0     | 3,5     | 4,0     | 3,5     | 19       |               |
| P120      | 4,0     | 2,0     | 2,0     | 4,0     | 4,0     | 3,0 19  |          | high          |

Table 7 Cost-drivers that have been most commonly used (RQ1)

| Answers                 |   Amount Percentage |   Amount Percentage | List of primary studies                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-------------------------|---------------------|---------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| multiple cost- drivers  |                  86 |               71.67 | [P02], [P04], [P05], [P06], [P07], [P08], [P10], [P11], [P12], [P13], [P14], [P15], [P16], [P17], [P18], [P19], [P21], [P22], [P23], [P25], [P27], [P28], [P29], [P30], [P34], [P36], [P37], [P39], [P40], [P41], [P43], [P45], [P50], [P51], [P52], [P53], [P54], [P55], [P56], [P58], [P59], [P64], [P65], [P69], [P70], [P72], [P73], [P74], [P76], [P78], [P79], [P82], [P83], [P84], [P85], [P86], [P87], [P89], [P90], [P91] [P92], [P93], [P94], [P95], [P96] [P97], [P98], [P100], [P101], [P102], [P103], [P104], [P105], [P106], [P107], [P108], [P109], [P110], [P111], [P112], [P113], [P114], [P115], [P116], [P117], [P118] |
| COCOMO                  |                  14 |               11.66 | [P20], [P24], [P26], [P31], [P32], [P33], [P38], [P44], [P46], [P47], [P48], [P49], [P60], [P66]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| use case or story point |                   3 |                2.50 | [P35], [P88], [P99]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| function point          |                   2 |                1.67 | [P119], [P120]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| others                  |                  15 |               12.50 | [P01], [P03], [P09], [P42], [P57], [P61], [P62], [P63], [P67], [P68], [P71], [P75], [P77], [P80], [P81]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |

Table 8 Research method used by primary studies (RQ2)

| Answers              |   Amount Percentage |   Amount Percentage | List of primary studies                                                                                                                                                                                                                                                                                                                                                                                  |
|----------------------|---------------------|---------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| evaluation research  |                  55 |               45.83 | [P01], [P02], [P11], [P12], [P15], [P19], [P20], [P25], [P27], [P28], [P26], [P37], [P34], [P43], [P52], [P53], [P54], [P55], [P56], [P59], [P62], [P64], [P68], [P69], [P71], [P72], [P75], [P78], [P82], [P83], [P84], [P85], [P86], [P87], [P88] [P92], [P93], [P94], [P95], [P96] [P97], [P98], [P99], [P100], [P101] [P102], [P103], [P105], [P106], [P108], [P109], [P110], [P114], [P119], [P120] |
| philosophical papers |                  23 |               19.17 | [P17], [P29], [P30], [P31], [P32], [P38], [P42], [P47], [P48], [P57], [P58], [P73], [P76], [P77], [P80], [P81], [P89], [P90], [P104], [P107], [P111], [P117], [P118]                                                                                                                                                                                                                                     |
| experience papers    |                  17 |               14.17 | [P09], [P13], [P24], [P35], [P36], [P40], [P41], [P44], [P49], [P61] [P66], [P67], [P74], [P112], [P113] [P115], [P116]                                                                                                                                                                                                                                                                                  |
| opinion, papers      |                  12 |                  10 | [P10], [P14], [P18], [P23], [P33], [P39], [P45], [P51], [P60], [P63], [P65], [P70],                                                                                                                                                                                                                                                                                                                      |
| solution proposal    |                   9 |                7.50 | [P04], [P05], [P06], [P07], [P21], [P22], [P46], [P79], [P91]                                                                                                                                                                                                                                                                                                                                            |
| validation research  |                   4 |                3.33 | [P03], [P08], [P16], [P50]                                                                                                                                                                                                                                                                                                                                                                               |

Table 9 Investigated research topics (RQ3)

| Answers           |   Amount Percentage |   Amount Percentage | List of primary studies                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|-------------------|---------------------|---------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| effort estimation |                  82 |               68.33 | [P01], [P02], [P03], [P05], [P07], [P09], [P10], [P11], [P12], [P13], [P14], [P15], [P17], [P18], [P19], [P20], [P21], [P22], [P23], [P24], [P27], [P28], [P30], [P31], [P32], [P33], [P36], [P37], [P38], [P39], [P40], [P41], [P43], [P44], [P45], [P49], [P50], [P51], [P57], [P58], [P60], [P61], [P64], [P67], [P69], [P70], [P72], [P74], [P76], [P77], [P78], [P79], [P82], [P83], [P85], [P86], [P87], [P88], [P89], [P91], [P92], [P93], [P94], [P95], [P96], [P98], [P99], [P100], [P101], [P102], [P103], [P104], [P106], [P107], [P108], [P110], [P112], [P113], [P115], [P116], [P117], [P118] |
| effort prediction |                  13 |               10.84 | [P04], [P08], [P53], [P55], [P59], [P65], [P68], [P75], [P80], [P81], [P84], [P90], [P97]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| cost prediction   |                   5 |                4.16 | [P06], [P26], [P29], [P47], [P71]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| expert judgment   |                   7 |                5.83 | [P34], [P42], [P46], [P48], [P52], [P63], [P54],                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| empirical studies |                   4 |                3.34 | [P16], [P25], [P35], [P62]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| cost estimation   |                   7 |                5.83 | [P56], [P66], [P73], [P105], [P109], [P111], [P114]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| function point    |                   2 |                1.67 | [P119], [P120]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

| Table 10 - Answers   |   Participants of the primary studies (RQ4) - Amount Percentage |   Participants of the primary studies (RQ4) - Amount Percentage | Participants of the primary studies (RQ4) - List of primary studies                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
|----------------------|-----------------------------------------------------------------|-----------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| student              |                                                             110 |                                                           91.67 | [P01], [P02], [P03], [P04], [P05], [P06], [P07], [P08], [P09], [P10], [P11], [P12], [P13], [P14], [P15], [P16], [P17], [P18], [P19], [P21], [P22], [P23], [P24], [P25], [P26], [P27], [P28], [P29], [P30], [P31], [P32], [P34], [P37], [P39], [P40], [P41], [P42], [P43], [P44], [P45], [P47], [P48], [P49], [P50], [P51], [P52], [P53], [P54], [P55], [P56], [P57], [P58], [P59], [P60], [P61], [P62], [P63], [P64], [P65], [P67], [P68], [P69], [P70], [P71], [P72], [P73], [P74], [P75], [P76], [P77], [P78], [P79], [P80], [P81], [P82], [P83], [P84], [P85], [P86], [P87], [P88], [P89], [P90], [P91], [P92], [P93], [P94], [P95], [P96], [P97], [P98], [P99], [P100], [P101], [P102], [P103], [P104], [P105], [P106], [P107], [P108], [P109], [P111], [P114], [P115], [P116], [P117], [P118], [P119], [P120] |
| professional         |                                                              10 |                                                            8.33 | [P20], [P33], [P35], [P36], [P38], [P46], [P66]. [P110], [P112], [P113]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |

The main finding is that most primary studies presented high quality (62.5%, 75/120), while a minor part presented a medium quality (33.33%, 40/120) or a low quality (4.17%, 5/120). The studies that counted &lt;10 points, from 10 to 15 points, and &gt;15 points were classified as low, medium and high quality, respectively. While Table 11 shows the overall results of qualitative analysis, Table 6 presents all data.

### 4.6 RQ6: where have the current studies been published?

This section seeks to explore the major point of the RQ6, i.e. reveal where the primary studies are being published over the years. We classified the primary studies based on the publication year, type of publication (i.e. journal, conference and workshop papers) and the amount of studies published by year. Fig. 5 presents the data

Table 11 Classification of the primary studies (RQ5)

| Answers Amount Percentage   |   Answers Amount Percentage |   Answers Amount Percentage | List of primary studies                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-----------------------------|-----------------------------|-----------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| high                        |                          75 |                        62.5 | [P01], [P02], [P03], [P04], [P05], [P08], [P09], [P10], [P11], [P12] [P13], [P14], [P16], [P17], [P18] [P20], [P23], [P24], [P25], [P28] [P29], [P30], [P31], [P32], [P37] [P39], [P43], [P49], [P51], [P54] [P56], [P57], [P58], [P61], [P62] [P64], [P67], [P68], [P69], [P70] [P71], [P72], [P73], [P74], [P75] [P76], [P77], [P80], [P81], [P82] [P83], [P84], [P87], [P88], [P89] [P90], [P91], [P92], [P93], [P94] [P95], [P96], [P99], [P100] [P101], [P102], [P103], [P104] [P105], [P107], [P108], [P111] [P116], [P119], [P120] |
| medium                      |                          40 |                       33.33 | [P06], [P07], [P15], [P19], [P21], [P22], [P27], [P33], [P34], [P35], [P36], [P38], [P41], [P42], [P44], [P45], [P46], [P47], [P50], [P52], [P53], [P55], [P60], [P63], [P65], [P66], [P78], [P79], [P85], [P86], [P97], [P98], [P106], [P109], [P112], [P113], [P114], [P115], [P117], [P118]                                                                                                                                                                                                                                            |
| low                         |                           5 |                        4.17 | [P26], [P40], [P48], [P59], [P110]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |

Fig. 5 Distribution of the primary studies over the years (based on [14]) (RQ6)

![Image](Carbonera%20et%20al.%20-%202020%20-%20Software%20development%20effort%20estimation%20A%20systematic%20mapping%20study_artifacts/image_000006_37306b5ff836c1a126e99b1ab4580aafcfd0613bb736ec7c65163d392ff8d7ac.png)

obtained on these points. This distribution of the primary studies over the years helps to create a panoramic view of the current literature in terms of time. We noted that, although effort estimation is not a recent area of research, the number of published articles continues to grow. This result demonstrates that this area of research is very active.

Table 12 presents the main research venue where the primary studies were published. We can note that the Journal of Systems and Software is the vehicle where the articles have been most published (13.34%, 16/120). The Journal Information and Software Technology registered (5.83% 7/120), followed by IEEE Software with (4.17%, 5/120). The collected data suggest that there is no predominant vehicle in which researchers have prioritised the publication of their articles. On the contrary, we observed a great heterogeneity in relation to the place of publication.

## 5 Discussion and future directions

This section presents discussions about the collected data by investigating which are the most explored research topics over the years, and pinpointing who are the researchers who have most published articles. Moreover, we introduce some future directions about the use of cognitive load and domain, human and team factors in effort estimation.

Most explored research topics: we also seek to understand which research topics are being explored and how the primary studies have been published over the years. For this, we organise our primary studies through three dimensions of their data using a Bubble chart shown in Fig. 6. Each bubble has a triplet (t1, t2, t3) of obtained data, where t1 represents the research topic explored, t2 is the publication year and t3 consists of the amount of studies exploring a particular research topic. This chart enables us to understand, based on quantitative evidence, in which research topics the community has put more attention. The results suggest that effort estimation is the area most explored over the years, while works aimed at empirical studies are still scarce.

Most active researchers: we seek to identify the researchers who have most contributed to the field of effort estimation in the last years. For this, Table 13 shows the number of publications by author. Emilia Mendes and Magne Jorgensen has been the most active researchers with 20 and 17 publications. Ali Idri and Alain Abran were the third most active researcher with 14 publications.

Cognitive load: recent studies have used the measure of cognitive load as a base to calculate the performance of developers on software-development tasks [55, 56]. According to Fritz and Muller, cognitive load refers to the cognitive effort that developers should apply to perform a development task [55, 57]. Today, we have learned from previous studies [55, 57-59] that the effort that developers invest to do a development task can be narrowly related to the cognitive load realised by them. This means that the higher measures of cognitive effort, the lower performance of developers [56]. Unfortunately, the studies fail short to usage the cognitive load of developers to estimate effort; rather, the current works have neglected the use of cognitive data to predict temporal effort.

17518814, 2020, 4, Downloaded from https://ietresearch.onlinelibrary.wiley.com/doi/10.1049/iet-sen.2018.5334 by Nat Prov Indonesia, Wiley Online Library on [27/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License Venue description List of primary studies

Table 12 Main research venue where the primary studies have been published

| Journal of Systems and Software                                                      | [P04], [P05], [P06], [P13], [P20], [P28], [P31], [P37], [P42], [P58], [P67], [P71], [P82], [P83], [P89], [P116]   |
|--------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| Information and Software Technology                                                  | [P09], [P10], [P12], [P69], [P80], [P81], [P90], [P119]                                                           |
| IEEE Software                                                                        | [P01], [P08], [P45], [P51], [P110]                                                                                |
| IEEE Trans. on Software Engineering                                                  | [P03], [P23], [P29], [P53], [P111]                                                                                |
| International Conference on Global Software Engineering                              | [P16], [P17], [P40], [P49]                                                                                        |
| International Symposium on Emp. Software Engineering and                             | [P21], [P32], [P47], [P55]                                                                                        |
| Measurement International Conference on Predictive Models and Data Analytics in SE   | [P78], [P79]                                                                                                      |
| IWSM-MENSURA                                                                         | [P44], [P57], [P02], [P112], [P115]                                                                               |
| ACM Transactions on Software Engineering and Methodology                             | [P70], [P77]                                                                                                      |
| ACM International Conference                                                         | [P94], [P97]                                                                                                      |
| International Conference on Evaluation and Assessment in SE                          | [P73], [P74], [P76]                                                                                               |
| International Conference on Software Engineering                                     | [P60], [P64]                                                                                                      |
| International Symposium on Empirical Software Engineering                            | [P30], [P63], [P86]                                                                                               |
| Journal of Software                                                                  | [P48]                                                                                                             |
| International Conference on Software Process and Product Measurement                 | [P07]                                                                                                             |
| ACM Symposium on Applied Computing                                                   | [P75]                                                                                                             |
| ACM on Hypertext and hypermedia                                                      | [P59]                                                                                                             |
| Applied Soft Computing                                                               | [P68]                                                                                                             |
| Computational Engineering in Systems Applications                                    | [P46]                                                                                                             |
| Decision Support Systems                                                             | [P14]                                                                                                             |
| International Conference on Machine Vision                                           | [P50]                                                                                                             |
| Frontiers in Education Conference                                                    | [P35]                                                                                                             |
| International Conference on Control and Automation                                   | [P33]                                                                                                             |
| IET Software International Journal of Software Engineering and Knowledge Engineering | [P38], [P88], [P95], [P99] [P52]                                                                                  |
| Innovations in Software Engineering Conference                                       | [P62]                                                                                                             |
| International Conference on Information Systems and Design of Communication          | [P26]                                                                                                             |
| India Software Engineering Conference                                                | [P61]                                                                                                             |
| International Conference on Quality Software                                         | [P41]                                                                                                             |
| Research, Innovation, and Vision for the Future                                      | [P24]                                                                                                             |
| International Conference on Software and System Processes                            | [P66]                                                                                                             |
| International Software Metrics Symposium                                             | [P39]                                                                                                             |
| Journal of Computing and Information Technology                                      | [P25]                                                                                                             |
| Symposium on Information and Communication Technology                                | [P65]                                                                                                             |
| Software, Telecommunications and Computer Networks                                   | [P22]                                                                                                             |
| Australian Software Engineeering Conference                                          | [P36]                                                                                                             |
| XP Workshops 2014                                                                    | [P87]                                                                                                             |
| ICGSE ENASE 2016                                                                     | [P85], [P11], [P18] [P27], [P72]                                                                                  |
| ENASE 2015                                                                           | [P56]                                                                                                             |
| ICEIS                                                                                | [P34]                                                                                                             |
| ICSE                                                                                 | [P92]                                                                                                             |
| ISCBI                                                                                | [P100]                                                                                                            |
| IJCTA                                                                                | [P102]                                                                                                            |
| ICGSE 2016                                                                           | [P93]                                                                                                             |
| SWQD 2016                                                                            | [P84], [P101]                                                                                                     |
| SNPD 2015                                                                            | [P54]                                                                                                             |
| International Journal of Intelligence Systems 31                                     | [P43]                                                                                                             |
| Journal of Web Engineering 8                                                         | [P96]                                                                                                             |
| SEAA 2016                                                                            | [P19]                                                                                                             |
| Artificial Intelligence Research 4                                                   | [P15]                                                                                                             |
| Procedia Computer Science 89                                                         | [P91]                                                                                                             |
| Proceedings - International Computer Software and Applications Conference            | 2 [P98]                                                                                                           |
| ICRITO 2016                                                                          | [P103] [P104]                                                                                                     |
| WMSCI                                                                                |                                                                                                                   |
| ICWE'06 2006                                                                         | [P105]                                                                                                            |
| ICCS                                                                                 | [P106]                                                                                                            |
| PROMISE'14 IEE Proceedings - Software                                                | [P107], [P118] [P108], [P120]                                                                                     |
| Journal on Information and                                                           |                                                                                                                   |
| Management                                                                           | [P109]                                                                                                            |

| Venue description   | List of primary studies   |
|---------------------|---------------------------|
| SEW                 | [P113]                    |
| ASWEC               | [P114]                    |
| EASE'15             | [P117]                    |

Fig. 6 Distribution of the primary studies based the explored research topics over the years

![Image](Carbonera%20et%20al.%20-%202020%20-%20Software%20development%20effort%20estimation%20A%20systematic%20mapping%20study_artifacts/image_000007_18ecdd1d10f1f37c985da3ac872408c944f0b63b75de05ff993be407a0cb1e2a.png)

Table 13 Amount of publications by author

| Author                  | Quantity   |   Percentage |
|-------------------------|------------|--------------|
| Emilia Mendes           | 20/120     |        16.67 |
| Magne Jorgensen         | 17/120     |        14.16 |
| Ali Idri                | 14/120     |        11.66 |
| Alain Abran             | 14/120     |        11.66 |
| Ricardo Britto          | 9/120      |         7.50 |
| Tayana Conte            | 4/120      |         3.33 |
| Martin J. Shepperd      | 3/120      |         2.50 |
| Stein Grimstad          | 3/120      |         2.50 |
| Kjetil Molokken-Ostvold | 3/120      |         2.50 |

Future works might investigate the relation of the developers' cognitive load and the required temporal effort to properly carry out development tasks. For example, linear regression modelling might be used to explore the overall associations between cognition factors and types of development tasks.

In addition, identifying human, organisational and technical factors that are related to increased cognitive load would be another relevant work. We conjecture that the level of artifact abstraction, the degree of task complexity, organisational culture and time constraints can influence cognitive activities and, consequently, productivity. However, there is no empirical evidence that actually tests this hypothesis; it is not even known to what extent such factors could influence estimates if this hypothesis was confirmed. Moreover, the development of innovative estimation approaches for recommending tasks according to their cognitive load would also be a significant contribution. Specifically, smart estimation approaches might be created to recommend development tasks (e.g. testing, coding and modelling) based on machine learning techniques, such as deep learning. These new approaches could recommend complex tasks for people who are likely to have to spend a low cognitive load to do those tasks, thereby reducing the likelihood that estimates will not be met.

Domain, human and team factors matter to effort estimates: the team definition is a pivotal task in software development as teams should properly interact with each other to achieve certain levels of productivity. If collaborative teams are not created, then productivity-favouring situations cannot often be experienced. Hence, effort estimation approaches tend not to be effective; no matter how good they are. This means that effective productivity situations need to be properly sized and considered when estimating development costs, which are related to factors not previously considered in the current literature, such as domain, human and team factors. When we try to understand how such factors together could influence the practice of estimating effort, no reasonable line of reasoning can be proposed or even found in the literature.

In this sense, a promising research direction would be to propose a prediction model that could determine estimates by (i) considering the configurations and profiles of software-development teams created, as well as (ii) suggesting team configurations that could achieve a greater number of high-quality interactions. Still, none of the primary studies considered the combination of domain, human and team factors - e.g. application domains, implementation platforms, emotional states, gender, individual and group interest, development methodologies, cultural issues and interaction patterns - and their relationships with effective estimates. Therefore, we believe that domain, human, and team factors are essential for developing more realistic effort estimates.

## 6 Threats to validity

Several factors may become a threat to validity of our results. For example, the difficulty to establish a precise relationship between the different kinds of research techniques (while some are based on empirical studies, the others are on statistical studies), identify the feature scope (i.e. detailed or generic) to assure the completeness and precision of the public domain databases and search engines among other aspects [38]. In this sense, we analysed some threats related to internal, construct and conclusion validity.

Internal validity: it has identified two major threats. First, it was the difficulty in establishing a relationship between the surveyed techniques due to the various existing concepts (e.g. empirical and statistics). This thread was characterised as heterogeneous aspects, which exist between the evaluated techniques. We realised a careful analysis to identify the common features. Next, it was the difficulty to identify the scope of each primary study. To mitigate these threats, we looked for understanding each technique, and then classifying them. Filtering process was performed three times to avoid any bias. All primary studies are listed in Appendix. In an attempt to ensure that the process of selection of primary studies was as unbiased as possible, it was organised the selection of primary studies as a multi-phase activity, documenting the reasons for the inclusion or exclusion of these and which were the selection criteria, as previously described in Section 2.

Constructor validity: incorrect classification and deletion of relevant articles are two imminent threats in reviewing the literature. We try to minimise this problem by establishing a review protocol, with well-defined and auditable inclusion and EC. Moreover, we have observed other articles not to adopt the good practices highlighted.

Conclusion validity: this threat is strictly related to problems that can affect the reliability of our conclusions. We note that the article selection process may have been influenced by our interests with the study results, as well as our experience in estimating effort in realistic projects. To overcome this problem, inclusion and EC were defined to minimise the risk of bias in the selection and filtering process. In addition, the authors have always been aware of possible personal influences. Therefore, this bias was always monitored to reduce negative impacts on the results. Another threat is related to the classification of the works. When conflicting or dubious classifications were found, the authors conducted a collaborative evaluation to reach consensus. In addition, the formulation of search strings is also a process in which some threats can occur, since it is not possible to completely avoid that some specific term has not been considered, simply because the authors do not know any relevant synonym. Finally, all conclusions in this article were made after collecting the results avoiding any possibility of the error rate [38].

## 7 Related work

The current studies put huge attention on running empirical studies to produce evidence-based knowledge, and using purely statistical methods to predict effort. However, little has been done to create a systematic map of the published studies in the last decade.

Jorgensen and Halkjelsvik [P13] carried out empirical studies to understand how change requests of development tasks can impact on the effort estimation to complete them. The authors defined some change requests and then encouraged the participants to implement them. The results highlight that (i) such requests should be discouraged, and (ii) the pessimistic estimation should be prioritised. The authors performed four studies, which followed well-detailed guidelines. The result indicated that the use of tool support reduced by about 30-40% compared with traditional methods. This study did not evaluate, e.g. whether the experiment was performed within the desired time, the goal was to check the variance between the two techniques. These results were confirmed in another study available in [60].

Koch and Mitlohner [61] showed that the iterative and incremental models produced better results compared to other models, such as Kilo Lines Of Code, Functions Points Analysis, and COCOMO II. They claim that this type of iteration has been improperly applied to control incremental development. The research presents an analytic and quantitative framework that assessing the application of incremental approaches and details the impacts on the effort of software development. In the empirical study, the authors developed several techniques to predict the amount of interactions considered ideal for effort estimation in software-development projects. For this reason, these scenarios were detailed and served as a model for the new experiments, and many features were tested as context variables, such as deliveries versus team size, estimate of more elaborated models for further analysis, since the objective was to increase the scope of research and evaluate the impact of agile methodologies over other methodologies. The idea of the authors was to further explore the incremental development techniques and the iteration with other techniques widely used.

Britto et al. [P16] developed an additional study about effort estimation in the context of agile methodologies in a global scale. The estimated effort is a project management activity that is required for running software projects. Despite its importance, there have been few published studies (e.g. [P71]) on such activities within the overall context of agile software development. Moreover, the global development challenges (e.g. different cultures and time zones) were considered important factors. It was found that many challenges that affect the accuracy of estimates of efforts were reported by the participants, and among the chief aspects might be cited: problems regarding the definition of software requirements and technical communication among those involved, and in many cases can harm or help in the project success. In this research, it was detected as a lack of categorisation of information, just the collected data were saved and evaluated in general terms, rather than considering the detailed context. The results did not present statistic qualifiers, and were not compared to other results studied, since this topic research has been developed by other researchers previously.

Peixoto et al. [P17] demonstrated that in the global softwaredevelopment context, the effort estimation played a very important role for reducing costs. The authors highlight that it is possible to construct models that analyse existing resources in global softwaredevelopment projects.

Rosa et al. [P20] replicated an experiment to estimate effort, featuring the project on development attributes and performing compared to a number of similar projects. The evaluation was performed by comparing of several case studies with particular emphasis on the parameterisation of properties. The experiment was applied to 59 Enterprise Resource Planning systems, and the obtained estimated efforts were compared to the expected results always showing the best results, with an average estimate error of 24% less compared to a real effort. It was noted in this study the absence of analysis and stratification of the collected data. If the stratification was made beforehand, the final results would be more qualified and detailed, providing many possibilities to overcome these and result in a richer and broader context. The area of cost effort estimation in software development has a significant amount of techniques and concepts already tested and validated. These techniques are commonly applied in the production environment in the software industry. The academic communities in recent years have researched and improved several other techniques, which are being evaluated in a production environment. After reading the articles selected were highlighted some gaps described as follows.

## 8 Conclusions and future work

This article presented a systematic mapping study about effort estimation. We established a careful research protocol by precisely defining the objective, RQs, search strategy, exclusion and IC, data extraction and quality assessment. In total, 120 studies were filtered from a list of 3746 studies, which were initially retrieved from four widely known electronic databases. The collected results indicate that: (i) multiple effort estimation approaches are more frequently used than just one; (ii) the experimental procedures adopted are not carefully classified or detailed; (iii) over 90% of the studies had students the most common participants in their empirical evaluation; (iv) most studies analysed had their quality assessed as high; and (v) most studies were published in journal.

Some recommendations for future research would be to: increase the breadth of the analysis of the primary studies (Appendix); refine research about basic software effort estimation issues; conduct a systematic literature review to scrutinise best practices related to specific estimation approaches, technologies, or tools by bringing together information from comparative analysis; run new review studies considering our initial sample of primary studies to ensure that results are based on the best-quality evidence; identify a set of relevant properties, which can be used to catalog and classify public databases; refine the list of primary studies by searching manually for more candidate studies, since completeness matters; elaborate new estimation approaches based on finegrained project properties and supported by machine learning techniques; and carry out more empirical studies to evaluate the estimation approaches, based on expert estimation (e.g. Planning Poker and Delphi), formal estimation model (e.g. COCOMO), multi-objective software effort estimation (e.g. [8]), in real-world settings. In addition, we understand that the use of robust baselines for effort estimation is a practice to be explored in future research, as recently recommended by Sarro and Petrozziello [62]. Still, empirical studies need to be replicated under different technical and cultural settings so that results may be evaluated in terms of their generalisation.

Finally, we hope that the results discussed throughout this study can encourage researchers and practitioners to close the gaps described. In addition, this work can be the first step for a more ambitious agenda on how to advance the current literature on effort estimation.

## 9 Acknowledgment

The authors thank CNPq (grant no. 313285/2018-7) for partially funding this research.

## 10 References

- [1] Chatzipetrou, P., Papatheocharous, E., Angelis, L., et al.: 'A multivariate statistical framework for the analysis of software effort phase distribution', Inf. Softw. Technol., 2015, 59, pp. 149-169
- [2] Berlin, S., Raz, T., Glezer, C., et al.: 'Comparison of estimation methods of cost and duration in IT projects', Inf. Softw. Technol., 2009, 51, (9), pp. 738748
- [3] Seo, Y-S., Yoon, K-A., Bae, D-H.: 'An empirical analysis of software effort estimation with outlier elimination'. Proc. Fourth Int. Workshop on Predictor Models in Software Engineering, Leipzig, Germany, May 2008, pp. 25-32
- [4] Jorgensen, M., Carelius, G.J.: 'An empirical study of software project bidding', IEEE Trans. Softw. Eng., 2004, 30, (12), pp. 953-969

- [5] 'Planning Poker'. Available at: https://www.planningpoker.com, accessed September 2019
- [6] 'COCOMO'. Available at: http://csse.usc.edu/csse/research/COCOMOII, accessed September 2019
- [7] Brown, B.B: 'Delphi process: A methodology used for the elicitation of opinions of experts'. RAND Corp, Santa Monica, CA, USA, 1968
- [8] Sarro, F., Petrozzielloy, A., Harman, M.: 'Multi-objective software effort estimation'. Proc. 38th Int. Conf. on Software Engineering, Austin, Texas, USA, May 2016, pp. 619-630
- [9] Menzies, T., Chen, Z., Hihn, J., et al.: 'Selecting best practices for effort estimation', IEEE Trans. Softw. Eng., 2006, 11, (32), pp. 883-895
- [10] Jorgensen, M., Shepperd, M.: 'A systematic review of software development cost estimation studies', IEEE Trans. Softw. Eng., 2007, 33, (1), pp. 33-53
- [11] RodrÃguez, P., Haghighatkhah, A., Lwakatare, L.E., et al.: 'Continuous deployment of software intensive products and services: A systematic mapping study', J. Syst. Softw., 2017, 123, pp. 263-291
- [12] Montalvillo, L., DÃaz, O.: 'Requirement-driven evolution in software product lines: A systematic mapping study', J. Syst. Softw., 2016, 122, pp. 110-143
- [13] Ahmad, A., Babar, M.A.: 'Software architectures for robotic systems: A systematic mapping study', J. Syst. Softw., 2016, 122, pp. 16-39
- [14] Qiu, D., Li, B., Ji, S., et al.: 'Regression testing of web service: A systematic mapping study', ACM Comput. Surv., 2014, 47, (2), pp. 1-46
- [15] Al-Qudah, S., Meridji, K., Al-Sarayreh, K. T.: 'A comprehensive survey of software development cost estimation studies'. Int. Conf. on Intelligent Information Processing, Security and Advanced Communication, Batna, Algeria, November 2015, pp. 1-5
- [16] Keung, J.: 'Empirical evaluation of analogy-X for software cost estimation'. Proc. Int. Symp. on Empirical Software Engineering and Measurement, Kaiserslautern, Germany, 2008, pp. 294-296
- [17] Jalali, O., Menzies, T., Baker, D., et al.: 'Column pruning beats stratification in effort estimation'. Proc. Third Int. Workshop on Predictor Models in Software Engineering, Minneapolis, MN, USA, 2007, pp. 1-9
- [18] Kitchenham, B.A., Charters, S.: 'Guidelines for performing systematic literature reviews in software engineering' (Keele University, UK., 2007), pp. 1-65
- [19] Petersen, K., Feldt, R., Mujtaba, S., et al.: 'Systematic mapping studies in software engineering'. Proc. 12th Int. Conf. on Evaluation and Assessment in Software Engineering, Bari, Italy, June 2008, pp. 68-77
- [20] Petersen, K., Vakkalanka, S., Kuzniarz, L.: 'Guidelines for conducting systematic mapping studies in software engineering: an Update', Inf. Softw. Technol., 2015, 64, pp. 1-18
- [21] Bischoff, V., Farias, K., Gonçales, L., et al.: 'Integration of feature models: A systematic mapping study', Inf. Softw. Technol., 2019, 105, pp. 209-225
- [22] Gonçales, L.J., Farias, K., Oliveira, T.C., et al.: 'Comparison of software design models: an Extended systematic mapping study', ACM Comput. Surv. (CSUR), 2019, 52, (3), pp. 1-41
- [23] Gonçales, L.J., Farias, K., Silva, B., et al.: 'Measuring the cognitive load of software developers: A systematic mapping study'. Proc. 27th Int. Conf. on Program Comprehension, Montreal, Canada, May 2019, pp. 42-52
- [25] Lau, J., Ioannidis, J.P., Schmid, C.H.: 'Quantitative synthesis in systematic reviews', Ann. Intern. Med., 1997, 127, (9), pp. 820-826
- [26] Basili, V., Caldiera, G., Rombach, H.: 'The goal question metric paradigm', in Marciniak, John J. (Ed.): 'Encyclopedia of software engineering' (Wiley, New York, 1994), pp. 528-532
- [27] Kitchenham, B., Mendes, E.: 'Why comparative effort prediction studies may be invalid'. Proc. FIfth Int. Conf. on Predictor Models in Software Engineering, British Columbia, Canada, May 2009, pp. 1-5
- [28] Fernández-Sáez, A. M., Genero, M., Chaudron, M.: 'Empirical studies concerning the maintenance of UML diagrams and their use in the maintenance of code: A systematic mapping study', Inf. Softw. Technol., 2013, 55, (7), pp. 1119-1142
- [29] Gonçales, L.J., Farias, K., Scholl, M., et al.: 'Comparison of design models: A systematic mapping study', Int. J. Softw. Eng. Knowledge Eng., 2015, 25, pp. 1765-1769
- [30] Wieringa, R., Maiden, N., Mead, N., et al.: 'Requirements engineering paper classification and evaluation criteria: A proposal and a discussion', Requir. Eng., 2016, 11, (1), pp. 102-107
- [31] Bertolino, A., Calabro, A., Lonetti, F., et al.: 'A categorization scheme for software engineering conference papers and its application', J. Syst. Softw., 2018, 137, pp. 114-129
- [32] Nguyen, V.: 'Improved size and effort estimation models for software maintenance', Inf. Softw. Technol., 2008, 50, pp. 833-859
- [33] Kocaguneli, E., Menzies, T., Keung, J., et al.: 'Active learning and effort estimation: finding the essential content of software effort estimation data', IEEE Trans. Softw. Eng., 2013, 39, (8), pp. 1040-1053
- [34] Dyba, T., Dingsoyr, T.: 'Empirical studies of Agile software development: A systematic review', Inf. Softw. Technol., 2008, 50, pp. 833-859
- [35] Kocaguneli, E., Menzies, T., Bener, A., et al.: 'Exploiting the essential assumptions of analogy-based effort estimation', IEEE Trans. Softw. Eng., 2011, 38, (2), pp. 425-438
- [36] Kocaguneli, E., Menzies, T.: 'How to find relevant data for effort estimation?'. 5th Int. Symp. on Empirical Software Engineering and Measurement, Banff, Alberta, Canada, September 2011, pp. 255-264
- [37] Mendes, T.S., de F Farias, M.A., MendonÃ§a, M., et al.: 'Impacts of Agile requirements documentation debt on software projects: A retrospective study'. 31st Annual ACM Symp. on Applied Computing, Gyeongju, Korea, March 2014, pp. 1290-1295
- [38] Wohlin, C., Runeson, P., Host, M., et al.: 'Experimentation in software engineering' (Springer Science and Business Media, Germany, 2012)
- [39] Jorgensen, M., Grimstad, S.: 'Over-optimism in software development projects: the winner's curse', Inf. Softw. Technol., 2008, 50, pp. 833-859
- [40] Mendes, E., Turhan, B., RodrÃguez, P., et al.: 'Estimating the value of decisions relating to managing and developing software-intensive products and projects'. 11th Int. Conf. on Predictive Models and Data Analytics in Software Engineering, Beijing, China, 2015, pp. 1-7
- [41] Huijgens, H., Vogelezang, F.: 'Do estimators learn? On the effect of a positively skewed distribution of effort data on software portfolio productivity'. Seventh Int. Workshop on Emerging Trends in Software Metrics, Austin, Texas, USA., 2016, pp. 8-14
- [42] Gupta, S., Sikka, G., Verma, H.: 'Recent methods for software effort estimation by analogy', ACM SIGSOFT Softw. Eng. Notes, 2011, 4, pp. 1-5
- [43] Jeffery, R., Ruhe, M., Wieczorek, I.: 'Using public domain metrics to estimate software development effort'. Proc. Seventh Int. Software Metrics Symp., London, England, UK, April 2001, pp. 16-27
- [44] Briand, L.C., WÃst, J.: 'Modeling development effort in object-oriented systems using design properties', IEEE Trans. Softw. Eng., 2011, 11, (27), pp. 963-986
- [45] Song, L., Minku, L.L., Yao, X.: 'The potential benefit of relevance vector machine to software effort estimation'. Proc. Tenth Int. Conf. on Predictive Models in Software Engineering, Torino, Italy, September 2014, pp. 1-10
- [46] Saif, A., Abbas, S., Fayed, Z.: 'Finding the best software project options by PDBO algorithm for improving software development effort, time and quality'. Proc. Tenth Int. Conf. on Informatics and Systems, Giza, Egypt, May 2016, pp. 304-311
- [47] Ramacharan, S., Rao, K.V.G.: 'Software effort estimation of GSD projects using calibrated parametric estimation models'. Proc. Second Int. Conf. on Information and Communication Technology for Competitive Strategies, Udaipur, India, March 2016, pp. 1-8
- [48] Sigweni, B., Shepperd, M., Turchi, T.: 'Realistic assessment of software effort estimation models'. Proc. 20th Int. Conf. on Evaluation and Assessment in Software Engineering, Limerick, Ireland, June 2016, pp. 1-6
- [49] Mittas, N., Angelis, L.: 'Ranking and clustering software cost estimation models through a multiple comparisons algorithm', IEEE Trans. Softw. Eng., 2012, 39, pp. 537-551
- [50] Hamdan, K., Bibi, S., Angelis, L., et al.: 'A Bayesian belief network cost estimation model that incorporates cultural and project leadership factors'. Proc. IEEE Symp. on Industrial Electronics and Applications, Kuala Lumpur, Malaysia, October 2009, pp. 985-989
- [51] Azzeh, M., Neagu, D., Cowling, P.: 'Improving analogy software effort estimation using fuzzy feature subset selection algorithm'. Proc. 4th Int. Workshop on Predictor Models in Software Engineering, Leipzig, Germany, May 2008, pp. 71-78
- [52] Kumar, G., Bhatia, P.K.: 'Neuro-fuzzy model to estimate and optimize quality and performance of component based software engineering', ACM SIGSOFT Softw. Eng. Notes, 2015, 40, (2), pp. 1-6
- [53] Briand, L.C., Langley, T., Wieczorek, I.: 'A replicated assessment and comparison of common software cost modeling techniques'. Proc. 22nd Int. Conf. on Software Engineering, San Francisco, CA, USA, May 2013, pp. 377-386
- [54] Salman, I, Misirli, A.T., Juristo, N.: 'Are students representatives of professionals in software engineering experiments?'. Proc. 37th IEEE Int. Conf. on Software Engineering, Florence, Italy, May 2015, pp. 666-676
- [55] Muller, S. C.: 'Measuring software developers' perceived difficulty with biometric sensors'. 37th IEEE Int. Conf. on Software Engineering, Florence, Italy, May 2015, pp. 887-890
- [56] Crk, I., Kluthe, T., Stefik, A.: 'Understanding programming expertise: an empirical study of phasic brain wave changes', ACM Trans. Comput.-Hum. Interact., 2016, 23, (1), pp. 2-29
- [57] Fritz, T., Muller, S. C.: 'Leveraging biometric data to boost software developer productivity'. Proc. 23rd Int. Conf. on Software Analysis, Evolution, and Reengineering, Osaka, Japan, March 2016, vol. 5, pp. 66-77
- [58] Muller, S. C., Fritz, T.: 'Using (bio) metrics to predict code quality online'. Proc. 38th Int. Conf. on Software Engineering, Austin, Texas, USA, May 2016, pp. 452-463
- [59] Muller, S.C., Fritz, T.: 'Stuck and frustrated or in flow and happy: sensing developers' emotions and progress'. Proc. 37th IEEE Int. Conf. on Software Engineering, Florence, Italy, May 2015, vol. 1, pp. 688-699
- [60] Stammel, J., Trifu, M.: 'Tool-supported estimation of software evolution effort in service-oriented systems'. Proc. Fifth Int. Workshop on ModelDriven Software Migration (MDSM), and Fifth Int. Workshop on System Quality and Maintainability, Copenhagen, Denmark, October 2011, pp. 10-14
- [61] Benediktsson, O., Dalcher, D.: 'Effort estimation in incremental software development', IEE Proc., Softw., 2003, 150, (6), pp. 351-357
- [62] Sarro, F., Petrozziello, A.: 'Linear programming as a baseline for software effort estimation', ACM Trans. Softw. Eng. Methodology (TOSEM), 2018, 1, (2), pp. 1-7

## 11 Appendix: list of primary studies

The articles selected as primary studies in the systematic mapping study are listed below

- [P01] Jorgensen M.: 'Practical guidelines for expert-judgmentbased software effort estimation', IEEE Softw., 2005, 22, (3), pp. 57-62

- [P02] Usman M., Britto R.: 'Effort estimation in co-located and globally distributed agile software development: a comparative study'. IWSM-Mensura, 2016, pp. 219-224
- [P03] Grimstad S., Jorgensen M.: 'Software development estimation biases: the role of interdependence', IEEE Trans. Softw. Eng., 2012, 38, (3), pp. 677-693
- [P04] Stephen G. M., Shepperd M.: 'Combining techniques to optimize effort predictions in software project management', J. Syst. Soft., 2003, 66, (2), pp. 91-98
- [P05] Grimstad S., Jorgensen M.: 'Inconsistency of expert judgment-based estimates of software development effort', J. Syst. Softw., 2007, 80, (11), pp. 1770-1777
- [P06] Wallshein C., Loerch A. G.: 'Software cost estimating for CMMI level 5 developers', J. Syst. Softw., 2015, 105, (C), pp. 72-78
- [P07] Tunalilar S., Demirors O.: 'EFES: an effort estimation methodology'. Int. Workshop Software Measurement, 2012, pp. 205-214
- [P08] Jorgensen M.: 'Relative estimation of software development effort: it matters with what and how you compare', IEEE Softw., 2013, 30, (2), pp. 74-79
- [P09] Jorgensen M.: 'The influence of selection bias on effort overruns in software development projects', Inf. Softw. Technol., 2013, 87, (9), pp. 1640-1650
- [P10] Jorgensen M., Sjoberg D.I.K.: 'Impact of effort estimates on software project work', Elsevier, 2001, pp. 939-948
- [P11] Britto R., Mendes E., Borstler J.: 'An empirical investigation on effort estimation in agile global software development'. Tenth Int. Conf. Global Software Engineering, 2015, pp. 38-45
- [P12] Idri A., Amazal F.A., Abran A.: 'Analogy-based software development effort estimation: a systematic mapping and review', Inf. Softw. Technol., 2015, 58, pp. 206-230
- [P13] Jorgensen M., Halkjelsvik T.: 'The effects of request formats on judgment-based effort estimation', J. Syst. Softw., 2010, 83, (1), pp. 29-36
- [P14] Koch S., Mitlohner J.: 'Software project effort estimation with voting rules', Decis. Support Syst., 2009, 46, (4), pp. 895-901
- [P15] Nayebi F.H., Abran A., Desharnais J.: 'Automated selection of a software effort estimation model based on accuracy and uncertainty', Artif. Intell. Res., 2015, 4, (2), pp. 45-54
- [P16] Britto R., Mendes E., Borstler B.: 'An empirical investigation on effort estimation in agile global software development'. Tenth Int. Conf. Global Software Engineering, 2015, pp. 38-45
- [P17] Peixoto C., Audy J., Pricladnicki R.: 'Effort estimation in global software development projects: preliminary results from a survey'. Fifth IEEE Int. Conf. Global Software Engineering, 2010, pp. 123-127
- [P18] Britto R., Freitas V., Mendes E., et al. 'Effort estimation in global software development: a systematic literature review'. Ninth Int. Conf. Global Software Engineering, 2014, pp. 135-144
- [P19] Koutbi S.E., Idri A., Abran A.: 'Systematic mapping study of dealing with error in software development effort estimation'. 42nd Euromicro Conf. Software Engineering and Advanced Applications, 2016, pp. 140-147
- [P20] Rosa W., Packarda T., Krupananda A.,et al.: 'COTS integration and estimation for ERP', J. Syst. Soft., 2013, 86, (2), pp. 538-550
- [P21] Basten D., Mellis W.: 'A current assessment of software development effort estimation'. Int. Symp. on Empirical Software Engineering and Measurement, 2011, pp. 235244
- [P22] Karna H., Gotovac S.: 'Modeling expert effort estimation of software projects'. SoftCOM, 2014, pp. 356-360
- [P23] Jorgensen M., et al.: 'Reasons for software effort estimation error: impact of respondent role, information collection approach, and data analysis method', IEEE Trans. Softw. Eng., 2004, 30, (12), pp. 993-1007
- [P24] Yahya M., et al.: Effects of software process maturity on COCOMO II effort estimation from CMMI perspective, IEEE Int. Conf. Research, Innovation and Vision for the Future in Computing and Communication Technologies, 2008, pp. 255-262
- [P25] Alsmadi I., Nuser M. S.: 'Evaluation of Cost Estimation Metrics: Towards a Unified Terminology', J. Comput. Inf. Technol., 2013, 21, (1), pp. 23-24
- [P26] Kashyap D., Misra A. K.: 'Software development cost estimation using similarity difference between software attributes'. Int. Conf. on Information Systems and Design of Communication, 2013, pp. 729-741
- [P27] Idri A., Hosni M., Abran A.: 'Systematic mapping study of ensemble effort estimation'. ENASE, 2016, pp. 132139
- [P28] Idri A., Hosni M., Abran A.: 'Systematic literature review of ensemble effort estimation', J. Syst. Softw., 2016, 118, pp. 151-175
- [P29] Jorgensen M., Shepperd M.: 'A systematic review of software development cost estimation studies', IEEE Trans. Softw. Eng., 2007, 33, (1), pp. 33-53
- [P30] Molokken-Ostvold K., Jorgensen M.: 'A review of surveys on software effort estimation'. ESEM, 2003, pp. 223-230
- [P31] Jorgensen M.: 'A review of studies on expert estimation of software development effort', J. Syst. Softw., 2004, pp. 37-60
- [P32] Macdonell S., Shepperd M.: 'Comparing local and global software effort estimation models: reflections on a systematic review'. First Int. Symp. on Empirical Software Engineering and Measurement, 2007, pp. 401409
- [P33] Han W., Lu T., Jiang H., Li W.: 'A study on the improvement of software effort estimation'. IEEE ICCA, IEEE Computer Society, 2014
- [P34] Branco D.T. M. C., Oliveira E. C. C., Galvao L., et al.: 'An empirical study about the influence of project manager personality in software project effort', ICEIS, 2015, (2), pp. 102-113
- [P35] Alves L., Souza A., Ribeiro P., et al.: 'An empirical study on the estimation of software development effort with use case points'. Frontiers in Education Conf., 2013, pp. 101-107
- [P36] Verner J., Henderson-Sellers B.: 'A pilot study in effort estimation for the generalization of object-oriented components for reuse'. Software Engineering Conf., 2001, pp. 190-199
- [P37] Idri A., Abnane I., Abran A.: 'Missing data techniques in analogy-based software development effort estimation', J. Syst. Softw., 2016, 117, pp. 595-611
- [P38] Wijiayasiriwardhane T., Lai R., Kang K.: 'Effort estimation of component-based software development: a survey', IET Softw., 2010, 5, (2), pp. 216-228
- [P39] Grimstad S., Jorgensen M., Molokken-Ostvold K.: 'The clients' impact on effort estimation accuracy in software development projects'. METRICS'05, 2005, pp. 1-10
- [P40] Bajta M.: 'Analogy-based software development effort estimation in global software development'. Int. Conf. Global Software Development, 2015, pp. 51-54
- [P41] Furulund K., Molokken-Ostvold K.: 'Increasing software
- effort estimation accuracy: using experience data, estimation models and checklists'. QSIC, 2007, pp. 1-6
- [P42] Nauman B., Petersen K., Wohlin C.: 'A systematic literature review on the industrial use of software process simulation', J. Syst. Softw., 2014, 97, pp. 65-85
- [P43] Idri A., Amazal F. A., Abran A.: 'Accuracy comparison of analogy-based software development effort estimation techniques', Int. J. Intell. Syst., 2016, 31, (2), pp. 128152
- [P44] Top O., Ozkan B., Nabi M., et al.: 'Internal and external software benchmark repository utilization for effort estimation'. IWSM and MESURA, 2011, pp. 302-307

- [P45] Jorgensen M., Boehm B., Rifkin S.: 'Software development effort estimation: formal models or expert judgment?', IEEE Softw., 2009, 26, (2), pp. 15-19
- [P46] Ferchichi A., Bourey J., Bigand M., et al.: 'Design systems engineering of software products: implementation of a software estimation model'. CESA'06, 2006, pp. 1181-1188
- [P47] Girasella A., Pagin F.: 'An UML-based approach to software development cost estimation'. ACM/IEEE Int. Symp. on Empirical Software Engineering and Measurement, 2014, pp. 1-5
- [P48] Han W., Lu T., Zhang X.: 'A new estimation model for small organic software project', J. Softw., 2013, 2013, pp. 2218-2222
- [P49] Lamersdorf A., Munch J., Torre A. F. V., et al.: 'Estimating the effort overhead in global software development'. Int. Conf. Global Software Development, 2010, pp. 267-276
- [P50] Khatibi V., Khatibi E.: 'Investigating the effect of software project type on accuracy of software development effort estimation in COCOMO model'. ICMV'11, 2012, pp. 1-7
- [P51] Jorgensen M.: 'What we do and don't know about software development effort estimation', IEEE Softw., 2014, 31, (2), pp. 37-40
- [P52] Arumugam C., Babu C.: 'Developmental size estimation for object-oriented software based on analysis model', Int. J. Soft. Eng. Knowledge Eng., 2013, 23, (3), pp. 289308
- [P53] Fioravanti F., Nesi P.: 'Estimation and prediction metrics for adaptive maintenance effort of object oriented systems', IEEE Trans. Softw. Eng., 2001, 27, (2), pp. 1062-1084
- [P54] Idri A., Abnane I., Abran A.: 'Systematic mapping study of missing values techniques in software engineering data'. SNPD, 2015, pp. 671-678
- [P55] Abrahamsson P., Fronza I., Moser R., et al.: 'Predicting development effort from user stories'. Int. Symp. on Empirical Software Engineering and Measurement, 2011, pp. 400-403
- [P56] Bajta M.E., Idri A., Aleman J.L.F., et al.: 'Software cost estimation for global software development - a systematic map and review study'. ENASE, 2015, pp. 197-206
- [P57] Amazal F. A., Idri A., Abran A.:, An analogy-based approach to estimation of soft. development effort using categorical data, IWSM/Mensura, 2014, pp. 252-261
- [P58] Idri A., Hosni M., Abran A.: 'Systematic literature review of ensemble effort estimation', J. Syst. Softw., 2016, 118, pp. 151-175
- [P59] Mendes E., Hall W.: 'Towards the prediction of development effort for web applications', 2000, pp. 242243
- [P60] Minku L.L., Yao X.: 'How to make best use of crosscompany data in software effort estimation?'. ICSE, 2014, pp. 446-456
- [P61] Satapathy S. M., Rath S. K.: 'Class point approach for software effort estimation using various support vector regression kernel methods'. ISEC, 2014, pp. 1-10
- [P62] Satapathy S. M., Rath S. K.: 'Empirical assessment of machine learning models for effort estimation of webbased applications'. ISEC, 2016, pp. 74-84
- [P63] Oliveira E., Conte T., Cristo M., et al.: 'Software project managers perceptions of productivity factors: findings from a qualitative study', 2016, pp. 1-6
- [P64] Sarro F., Petrozziello A., Harman M.: 'Multi-objective software effort estimation'. Proc. 38th Int. Conf. on Software Engineering, 2016, pp. 619-630
- [P65] Basri S., Kama N., Haneem F., et al.: 'Predicting effort for requirement changes during software development'. SoICT, 2016, pp. 380-387
- [P66] Tanveer B., Guzmán L., Engel U. M.: 'Understanding and improving effort estimation in agile software
- development - an industrial case study'. IEEE/ACM ICSSP, 2016, pp. 41-49
- [P67] Idri A., Abnane I., Abran A.: 'Missing data techniques in analogy-based software development effort estimation', J. Syst. Softw., 2016, 117, pp. 595-611
- [P68] Idri A., Hosnia M., Abran A.: 'Improved estimation of software development effort using classical and fuzzy analogy ensembles', Appl. Soft Comput., 2016, 49, pp. 990-1019
- [P69] Idri A., Amazal F.A., Abran A.: 'Analogy-based software development effort estimation: a systematic mapping and review', Inf. Softw. Technol., 2015, 58, pp. 206-230
- [P70] Whigham P.A., Owen C. A., Macdonell S. G.: 'A baseline model for software effort estimation', ACM Trans. Softw. Eng. Methodol., 2015, 24, pp. 1-11
- [P71] Mittas N., Papatheocharous E., Angelis L., et al.: 'Integrating non-parametric models with linear components for producing software cost estimations', J. Syst. Softw., 2015, 99, pp. 120-134
- [P72] Idri A., Hosni M., Abran A.: 'Systematic mapping study of ensemble effort estimation'. ENASE, 2016, pp. 132139
- [P73] Mendes E., Kalinowski M., Martins D.,et al.: 'Cross- vs. within-company cost estimation studies revisited: an extended systematic review'. EASE, 2014, pp. 1-10
- [P74] Matos O., Conte T., Mendes E.: 'Is there a place for qualitative studies when identifying effort predictors? a case in web effort estimation'. EASE'14, 2014, pp. 1-10
- [P75] Basgalupp M. P., Barros R. C., da Silva T. S.: Software effort prediction: a hyper-heuristic decision-tree based approach, SAC'13, 2013, pp. 18-22
- [P76] Matos O., Fortaleza L., Conte T., et al.: 'Realising web effort estimation: a qualitative investigation'. EASE'13, 2013, pp. 12-23
- [P77] Minku L. L., Yao X.: 'Software effort estimation as a multiobjective learning problem', ACM Trans. Softw. Eng. Methodol., 2013, 22, pp. 1-32
- [P78] Ferrucci F., Mendes E., Sarro F.: 'Web effort estimation: the value of cross-company data set compared to singlecompany data set'. PROMISE, 2012
- [P79] Kosti M. V., Mittas N., Angelis L.: 'Alternative methods using similarities in software effort estimation', PROMISE, 2012, pp. 59-68
- [P80] Petersen K.: 'Measuring and predicting software productivity: a systematic map and review', Inf. Softw. Technol., 2011, 53, pp. 317-343
- [P81] Muzaffar Z., Ahmed M. A.: 'Software development effort prediction: a study on the factors impacting the accuracy of fuzzy logic systems', Inf. Softw. Technol., 2010, 52, pp. 92-109
- [P82] Jorgensen M.: 'Unit effects in software project effort estimation: work-hours gives lower effort estimates than workdays', J. Syst. Softw., 2016, 117, pp. 274-281
- [P83] Lohre E., Jorgensen M.: 'Numerical anchors and their strong effects on software development effort estimates', J. Syst. Softw., 2016, 116, pp. 49-56
- [P84] Jorgensen M.: 'The use of precision of software development effort estimates to communicate uncertainty'. SWQD, 2016, pp. 156-168
- [P85] Britto R., Mendes E., Wohlin C.: 'A specialized global software engineering taxonomy for effort estimation'. ICGSE, 2016, pp. 154-163
- [P86] Kocaguneli E., Menzies T., Mendes E.: 'Transfer learning in effort estimation', Empir. Softw. Eng., 2015, 20, (3), pp. 813-843
- [P87] Britto R., Usman M., Mendes E.: 'Effort estimation in agile global software development context'. XP Workshops, 2014, pp. 182-192
- [P88] Satapathy S.M., Barada P.A., Santanu K.R.: 'Early stage software effort estimation using random forest technique based on use case points', IET Softw., 2016, 10, (1), pp. 10-17

- [P89] Gonzalez F.L., Diego M.F., Loka C.: 'The usage of ISBSG data fields in software effort estimation: a systematic mapping study', J. Syst. Softw., 2016, 113, pp. 188-215
- [P90] Lokan C., Mendes E.: 'Investigating the use of durationbased moving windows to improve software effort prediction: a replicated study', Inf. Softw. Technol., 2014, 56, (9), pp. 1063-1075
- [P91] Rijwani P., Sonal J.: 'Enhanced software effort estimation using multi-layered feed forward artificial neural network technique', Proc. Comput. Sci., 2016, 89, pp. 307-312
- [P92] Mohagheghi P., Anda B., Conradi R.: 'Effort estimation of use cases for incremental large-scale software development'. 27th Int. Conf. Software Engineering, 2005, pp. 303-311
- [P93] Britto R., Mendes E., Wohlin C.: 'A specialized global software engineering taxonomy for effort estimation'. 11th IEEE Int. Conf. on Global Software Engineering, 2016, pp. 154-163
- [P94] Usman M., Mendes E., Borstler J.: 'Effort estimation in agile software development: a survey on the state of the practice, 2015'. ACM Int. Conf. Proc. Series, April 2015, pp. 27-29
- [P95] Lokan C., Mendes E.: 'Investigating the use of chronological split for software effort estimation', IET Softw., 2009, 3, pp. 422-434
- [P96] Martino S.D.I., Ferrucci F., Gravino C., et al.: 'Measures and techniques for effort estimation of web applications: an empirical study based on a single-company dataset', J. Web Eng., 2009, 8, (2), pp. 154-181
- [P97] Basri S., Kama N., Haneem F., et al.: 'Predicting effort for requirement changes during software development'. Int. Conf. Proc. Series, December 2016, pp. 380-387
- [P98] Moharreri K., Sapre A.V., Ramanathan J., et al.: 'Costeffective supervised learning models for software effort estimation in agile environments', Int. Comput. Softw. Appl. Conf., 2016, 2, pp. 135-140
- [P99] Satapathy S. M., Acharya B.P., Rath S.K.: 'Early stage software effort estimation using random forest technique based on use case points', IET Softw., 2016, 10, (1), pp. 10-17
- [P100] Tariq S., Usman M., Wong R., et al.: 'On learning software effort estimation'. Third Int. Symp. Computational and Business Intelligence, 2016, pp. 7984
- [P101] Jorgensen M.: 'The use of precision of software development effort estimates to communicate uncertainty'. Int. Conf. on Software Quality, 2016, pp. 156-168
- [P102] Nandal D., Sangwan O.P.A.: 'Survey report on various software estimation techniques and practices', Int. J. Control Theory Appl., 2016, 9, (22), pp. 75-83
- [P103] Khatri S. K., Malhotra S., Johri P.: 'Use case point estimation technique in software development'. Fifth Int. Conf. on Reliability, Infocom Technologies and Optimization (trends and future directions) (ICRITO), 2016, pp. 123-128
- [P104] Costagliola G., Di Martino S., Ferrucci F., et al.: 'Effort estimation modeling techniques: a case study for web
- applications'. Sixth Int. Conf. on Web Engineering, 2006, pp. 9-16
- [P105] Yahya M.A., Masoud F.A.M., Hudaib A.: 'The effects of software development environment on software cost estimation'. Tenth World Multi-Conf. Systemics, Cybernetics and Informatics, Jointly with the 12th Int. Conf. on Information Systems Analysis and Synthesis, 2006, pp. 239-243
- [P106] Zheng Y., Wang B., Zheng Y., et al.: 'Estimation of software projects effort based on function point'. Fourth Int. Conf. on Computer Science and Education, 2009, pp. 941-943
- [P107] Muhammad U., Mendes E., Weidt F., et al.: 'Effort estimation in agile software development: a systematic literature review'. PROMISE, 2014, pp. 82-91
- [P108] Benediktsson O., Dalcher D.: 'Effort estimation in incremental software development', IEE Proc. Softw., 2003, 150, (6), pp. 351-357
- [P109] Stamelos I., Angelis L., Morisio M., et al.: 'Estimating the development cost of custom software', J. Inf. Manage., 2003, 40, (8), pp. 729-741
- [P110] Ebert C., Soubra H.: 'Functional size estimation technologies for software maintenance', IEEE Softw., 2014, pp. 24-28
- [P111] Boehm B., Abts C., Chulani S.: 'Software development cost estimation approaches: a survey', Softw. Eng., 2000, pp. 177-205
- [P112] Moulla D., Damakoa I., Kolyang D.: 'Application of function points to software based on open source: a case study'. Joint Conf. Int. Workshop on Software Measurement and the Int. Conf. on Software Process and Product Measurement, 2014, pp. 191-195
- [P113] Cunha J., Cruz S., Costa M., Rodrigues A.: 'Implementing software effort estimation in a mediumsized company'. IEEE Soft. Engineering Workshop (SEW), 2011, pp. 92-96
- [P114] Naunchan P., Sutivong D.: 'Adjustable cost estimation model for COTS-based development'. ASWEC, 2007, pp. 1-8
- [P115] Wille C., Fiegler A., Neumann R., et al.: 'Evidence-based evaluation of effort estimation methods, software measurement'. Joint Conf. Int. Workshop on Software Measurement and the Int. Conf. on Software Process and Product Measurement, 2011, pp. 196-205
- [P116] Azzeh M., Neagu D., and Cowling P. I.: 'Analogy-based Software Effort Estimation Using Fuzzy Numbers', J. Syst. Softw., 2011, 84, pp. 270-284
- [P117] Usman M., Mendes E., Borstler J.: 'Effort estimation in agile software development: a survey on the state of the practice'. 19th Int. Conf. on Evaluation and Assessment in Software Engineering, 2015, pp. 1-10
- [P118] Usman M., Mendes E., Weidt F., et al.: 'Effort estimation in agile software development: a systematic literature review'. PROMISE, 2014, pp. 82-91
- [P119] Di Martino S., Ferrucci F., Gravino C., et al.: 'Web effort estimation: function point analysis vs. COSMIC', Inf. Softw. Technol., 2016, 72, pp. 90-109
- [P120] Anandi H., Boehm B.: 'Function point analysis for software maintenance'. Tenth Int. Symp. Empirical Software Engineering and Measurement, 2016, pp. 1-6
