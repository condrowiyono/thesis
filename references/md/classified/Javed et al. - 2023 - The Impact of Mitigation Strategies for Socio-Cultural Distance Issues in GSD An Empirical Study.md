---
title: "The Impact of Mitigation Strategies for Socio-Cultural Distance Issues in GSD: An Empirical Study"
source: "references/classified/Javed et al. - 2023 - The Impact of Mitigation Strategies for Socio-Cultural Distance Issues in GSD An Empirical Study.pdf"
type: "paper"
pages: 20
converter: "docling, ocr=regions"
converted: "2026-10-27"
---

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000000_c1897edbd3ed36c1763e8e1f37b469878052b46942d73863c1315ba6f3c46c83.png)

Received 12 July 2023, accepted 24 July 2023, date of publication 1 August 2023, date of current version 18 September 2023.

Digital Object Identifier 10.1109/ACCESS.2023.3300836

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000001_f19ce3ca2918ed91713c291d619c26ce17f0c663fd4bf8a8f7d23a1834f43ce1.png)

# The Impact of Mitigation Strategies for Socio-Cultural Distance Issues in GSD: An Empirical Study

IMRAN JAVED 1 , UZAIR IQBAL JANJUA 1 , SHAFI'I MUHAMMAD ABDULHAMID 2 , TAHIR MUSTAFA MADNI 1 , AND ADNAN AKHUNZADA 3 , (Senior Member, IEEE)

1 Department of Computer Science, COMSATS University Islamabad, Islamabad 44000, Pakistan

2 Department of Information Technology, Science and Technology Division, Community College of Qatar, Doha, Qatar

3 College of Computing and IT, University of Doha for Science and Technology, Doha, Qatar

Corresponding authors: Shafi'i Muhammad Abdulhamid (shafii.Abdulhamid@ccq.edu.qa) and Uzair Iqbal Janjua (uzair\_iqbal@comsats.edu.pk)

ABSTRACT Global Software Development (GSD) offers several benefits to software development organizations, including reduced development costs, the availability of low-wage and highly skilled employees, and an improved marketplace. Meanwhile, it faces severe communication, coordination, and control issues. The most important of these is the communication issue which is further categorized into socio-cultural, temporal, and geographical issues. Among these issues, researchers believe the socio-cultural issue is the most critical factor and, if not mitigated properly, may lead to software project failure. Although, in the past, many studies have identified socio-cultural distance-related issues, and a few studies proposed mitigation strategies. However, studies have yet to be carried out to prioritize and empirically evaluate all mitigation strategies. Thus the main objectives of this study are: a) to identify socio-cultural distance issues and mitigation strategies through a Systematic Literature Review (SLR), b) to empirically evaluate the impact of identified mitigation strategies on identified socio-cultural distance issues through a survey, and c) to prioritize effective mitigation strategies through a recommended Analytical Hierarchy Process (AHP). A total of six socio-cultural issues and twenty-eight mitigation strategies are identified from the SLR and survey. Out of which, seven mitigation strategies are most effective. This study's findings will help software organizations to overcome socio-cultural distance issues by using the highest priority mitigation strategies to reduce losses.

INDEX TERMS Analytical hierarchy process, communication issues, distributed software development, empirical evaluation, global software development, mitigation strategies, socio-cultural distance issues, survey, systematic literature review.

## I. INTRODUCTION

Global Software Development, Dispersed Software Development, Global Software Engineering, and Distributed Software Development are terminologies used to refer to the development of software applications in distributed environments [1], [2]. GSD benefits include reducing software development costs by delegating work to countries with low

The associate editor coordinating the review of this manuscript and approving it for publication was Fabrizio Messina .

labor costs, access to a talented workforce, knowledge and resource transfer, rapid innovation, better-quality software, and increased productivity [2]. GSD-based software development companies in India, China, Pakistan, and Thailand provide low-cost software to developed countries of America and Europe [3]. Meanwhile, GSD faces challenges/risks/issues threatening the industry's prospects [4].

Aside from the benefits mentioned above, physical separation, less overlapping, language barrier, and cultural differences among team members may negatively impact GSD, resulting in three significant challenges: communication, coordination, and control [5]. Communication issues have the most negative impact on GSD, and it costs billions of dollars yearly [6]. For instance, according to the Holmes Report [7], this issue cost around 37 billion euros. According to another study in which a survey is conducted of 400 organizations. It was found that the average corporation lost 62.4 million dollars per year due to poor communication among GSD teams [7].

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000002_2dc031ae8bdd873610c9ec4bedf6c6e5fa01347fffef5d84bbe904b48787e91a.png)

Communication challenge being the most significant one, [8], [9], [10] is the major reason for software project failure [11], thus, obstructing the effective utilization of GSD benefits [12]. Communication challenges are further, categorized into 1) Socio-Cultural Distance, 2) Geographical Distance, and 3) Temporal Distance [12]. Authors in different studies [13], [14], [15], [16] claimed that socio-cultural distance is the most critical challenge that affects communication among dispersed teams. Therefore, it is necessary to look for mitigation strategies to reduce the effect of socio-cultural distance risk [17]. To counter socio-cultural challenges, researchers in [17], [18], and [19] suggested many mitigation strategies but did not evaluate their impact on socio-cultural distance issues. Due to time and budget constraints, an organization cannot implement multiple mitigation strategies. Therefore, researchers believe there is a need to prioritize mitigation strategies based on their effectiveness

Based on the issues mentioned above, this study aims: a) to identify socio-cultural distance issues and mitigation strategies through a Systematic Literature Review (SLR), b) to empirically evaluate the impact of identified mitigation strategies on identified socio-cultural distance issues through a survey, and c) to prioritize effective mitigation strategies through a recommended Analytical Hierarchy Process (AHP). Moreover, a conceptual framework was proposed to evaluate the identified socio-cultural distance issues, such as cultural differences, language differences, lack of mutual understanding, etc.

The rest of the paper is organized as follows. Section II provides recent literature on socio-cultural distance issues and their mitigation strategies. Section III presents the research methodology of this study. Section IV describes the results and analysis of the empirical study and the application of AHP. Following the results of this study in section V, a detailed discussion is given. Section VI provides study limitations and section VII presents conclusion and future work.

## II. RELATEDWORK

In this section, the related work of previous studies has been discussed. According to recent studies, GSD has become an effective practice because of numerous advantages like costsaving, attain time to marketplace, technology revolution, and operational effectiveness [20], [21]. In recent years, GSD practice has captured the global market of the IT and software industry and has become an essential practice for software organizations [22]. However, GSD-based organizations experience several issues such as communication, coordination, and control [16]. Communication challenge being the most significant one, [6], [16], [23] is the major reason for software project failure [3], [8], [16].

The authors in [5] proposed a framework that identifies the risk factors of communication issues in GSD. These risk factors are classified into three categories: geographical distance, socio-cultural distance, and temporal distance. The identified factors of socio-cultural distance are poor business language skills, lack of cultural awareness, and lack of mutual understanding. However, the authors did not consider other affecting factors, such as different terminology usage and lack of frequent feedback exchange. Furthermore, mitigation strategies for socio-cultural distance issues were also not suggested.

In another study [9], the authors investigated the factors affecting communication challenges in GSD and proposed a conceptual framework. The five risk factors of communication issues in GSD have been identified. These risk factors are temporal distance, socio-cultural distance, geographical distance, team-member attitude, and social communication. However, limited sub-factors of socio-cultural distance, i.e., different cultural languages and lack of cultural trainers, were considered. Moreover, empirical evaluation was also not performed. The authors in [8] proposed a conceptual framework to fill the existing gap and introduce three other factors of communication issues in GSD, i.e., absence of a face-to-face meeting, absence of mutual understanding, and delay in response. However, the study considered the limited sample size, i.e., (166 respondents).

Furthermore, the authors in [16] illustrated a conceptual framework with eight communication issues: geographical distance, temporal distance, socio-cultural, team-member attitude, technical issues, team issues, organizational and architectural issues, and customer issues. The statistical analysis illustrates that geographical distance, temporal distance, and socio-cultural distance are the most significant issues of communication risk in GSD. The limitation of this study is that the authors did not have insight mitigation strategies for socio-cultural distance issues.

The authors in [23] used concept maps to illustrate communication barriers in GSD and their identified mitigation strategies by conducting SLR. The cultural barrier consists of only two factors: language differences and cultural differences. The mitigation strategies for cultural barriers are the members' relocation between remote sites, cultural exchange programs and workshops, frequent visits to remote locations, and intercultural communication. However, these identified mitigation strategies were not empirically evaluated. Many primary studies consider language differences as the critical issue of socio-cultural distance. Likewise, some studies discussed that the GSD teams' language difference is a significant factor.

Based on the operationalization, we conclude that language difference is the critical factor affecting socio-cultural distance in GSD. Moreover, from the recent studies, we explore other factors of socio-cultural distance issue and their mitigation strategies, i.e., cultural differences [16], [24], lack of mutual understanding [25], [26], different terminology usage [9], [11], lack of business language skills [27], [28], and no frequent feedback exchange [27], [29]. Even though the mitigation strategies of the issue as mentioned above were already discussed in the literature but not empirically evaluated. Therefore, the impact of these strategies must be analyzed to fill the existing gap in the research by collaborating with GSD teams. Moreover, a conceptual framework is proposed in this study to empirically evaluate the identified mitigation strategies of socio-cultural distance issues in GSD.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000003_3c16ad5386d6698ab07f857d909656c801f14c5f1f18f51346d920c34b4bc957.png)

## III. RESEARCHMETHODOLOGY

The research methodology of this study is given in this section. First, socio-cultural distance issues and their relevant mitigation strategies are identified through SLR. Next, a conceptual framework is proposed to evaluate the impact of mitigation strategies on their respective socio-cultural distance issues. Data is collected through an online survey to empirically evaluate the proposed conceptual framework. The online survey has multiple advantages [30]. In the survey, 235 IT professionals from Pakistan's software industry participate through Google Forms. The collected data is analyzed in two statistical tools, i.e., SPSS and WarpPLS. Finally, the recommended Analytical Hierarchy Process (AHP) is applied to prioritize the significant mitigation strategies. Figure 1 presents the overall research methodology of this research study.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000004_308b16ecd4584456db9b789d67777c73bc832258ffa2c4dcb7408b1b34a66eb4.png)

Data Analysis

FIGURE 1. Research methodology.

### A. SYSTEMATIC LITERATURE REVIEW

Systematic literature review (SLR) promotes the selection and compilation of the essential papers in a particular area of interest and the evaluation and analysis of the published discussions and findings. Three phases of SLR which are already followed in similar studies [18] have been adopted in this study which are given below and depicted in Figure 2.

FIGURE 2. Phases of SLR.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000005_cde8e7bb71f43628e3872533f456529031028a261988b38713d82d8643593d2a.png)

### 1) PLANNING THE REVIEW

In this phase, research questions were formulated to obtain the objective of this study. Recent and relevant studies were collected from electronic databases. Furthermore, a welldefined search string was used for primary study selection, and appropriate criteria for inclusion and exclusion of studies were followed. Moreover, appropriate quality assessment criteria were followed for primary study selection. Planning the review phase consists of six steps which are discussed below.

## a: RESEARCH QUESTIONS

The current study focuses on identifying the issues that affect socio-cultural distance in the GSD environment. The following research questions are considered.

RQ1: What are the challenges mentioned in the literature that affect socio-cultural distance in GSD?

RQ2: What are the mitigation strategies given in the literature for socio-cultural distance issues in GSD?

## b: ELECTRONIC REPOSITORIES

We have selected the following five electronic databases based on the existing knowledge provided in [31].

- Google Scholar
- Science Direct
- IEEE Xplore
- ACM
- Research Gate

## c: SEARCH STRING

In this study two search strings are used to extract the relevant studies from online repositories, as given in Table 1.

## d: INCLUSION CRITERIA

Criteria for inclusion of the study is followed from [16]:

- ''Selected studies are published in conferences or journals.''
- ''Selected studies are written in the English language. ''

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000006_2dc031ae8bdd873610c9ec4bedf6c6e5fa01347fffef5d84bbe904b48787e91a.png)

TABLE 1. Search strings.

| Online Databases   | Search String Used                                                                                                                                                                                                                                                                                             | Result   |
|--------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|
| Google Scholar     | ("socio-cultural issues" OR "socio-cultural challenges" OR "cultural diversity") AND ("mitigation practices" OR "solution" OR "mitigation strategies") AND ("global software development" OR 'distributed software development")                                                                               | 65 1     |
| Science Direct     | ("socio-cultural issues" OR "socio-cultural challenges" OR "cultural diversity") AND ("mitigation practices" OR "solution" OR "mitigation strategies") AND ("global software development" OR "distributed software development")                                                                               | 18       |
| IEEE Xplore        | ("socio-cultural issues" OR "socio-cultural challenges" OR "cultural diversity" OR "intercultural communication" OR "cultural problem") AND ("'mitigation strategies" OR "solutions* OR "mitigation practices*) AND ("GSD" OR "global software development" OR 'distributed software                           | 9773     |
| ACM                | development) ("socio-cultural issues" OR "socio-cultural challenges" OR "cultural diversity" OR "intercultural communication" OR "cultural problem") AND ("mitigation strategies" OR "solutions* OR "mitigation practices") AND ("GSD" OR "global software development" OR "distributed software development") | 27       |
| Research Gate      | ("socio-cultural issues" OR "socio-cultural challenges" OR "cultural diversity" OR "intercultural communication" OR "cultural problem") AND (*mitigation strategies" OR "solutions* OR "mitigation practices") AND ("GSD" OR "global software development" OR 'distributed software developmentồi              | 77       |

- ''The links to the studies are accessible.''
- ''Selected studies were published in the time duration of 2005 to 2021, as the trend of GSD in Pakistan arose in 2005 - 06''.

## e: EXCLUSION CRITERIA

Criteria for exclusion of the study is followed from [16]:

- ''Slides and tutorials, and other non-peer reviews are excluded. ''
- ''Books and various blogs are excluded. ''
- ''Duplicate studies were excluded from consideration.''
- ''Studies that are not in the English language are discarded.''

## f: QUALITY ASSESSMENT CRITERIA

The quality assessment criteria defined for the selected studies is presented in Table 2. It is used to evaluate the quality of the selected studies. Those primary studies that completely fulfill the quality criteria are scored 1. Similarly, those studies that partially fulfill the assessment criteria are scored as 0.5. However, studies that do not fulfill the defined quality assessment criteria are scored as 0.

TABLE 2. Quality assessment criteria.

| S. No.   | Questions for Quality Assessment                                                         |
|----------|------------------------------------------------------------------------------------------|
| QAI      | Does the study address the socio-cultural in global software development?                |
| QA2      | Does the study suggest any mitigation strategy to overcome socio-cultural issues in GSD? |
| QA3      | Does the study propose any model for socio-cultural challenges in GSD?                   |
| QA4      | Does the study related to GSD?                                                           |

### 2) CONDUCTING THE REVIEW

This phase deals with primary study selection, data analysis, and data synthesis. These steps are given in detail below.

## a: PRIMARY STUDY SELECTION

A tollgate approach has refined all the studies found throughout the primary studies selection. The tollgate approach involves five levels, as presented in Table 3.

- ''Level 1: Relevant studies are searched based on the search-string and inclusion criteria.''
- ''Level 2: Inclusion and exclusion of selected studies based on the title and abstract.''
- ''Level 3: Inclusion and exclusion of the selected studies based on the introduction and conclusion.''
- ''Level 4: Inclusion and exclusion of the selected studies based on the full text.''
- ''Level 5: Finally, selected studies are included in the SLR.''

TABLE 3. Tollgate approach for primary studies selection.

| Databases      |   Level 1 |   Level 2 |   Level 3 |   Level 4 |   Level 5 |
|----------------|-----------|-----------|-----------|-----------|-----------|
| Google Scholar |       651 |        31 |        17 |           |        12 |
| Science Direct |        18 |        16 |        12 |        10 |           |
| IEEE Xplore    |      9773 |       180 |       110 |        35 |        20 |
| ACM            |        27 |        16 |        12 |         7 |         4 |
| Research Gate  |        77 |        59 |        29 |        10 |        10 |
| Total          |     10546 |       302 |       180 |        70 |        53 |

Figure 3 depicts the tollgate approach of the selected studies.

## b: DATA EXTRACTION

Factors impacting socio-cultural distance issues of GSD teams such as: language difference, cultural difference, lack of mutual understanding, different terminology usage, lack of business language skills, and no frequent feedback exchange, were collected from 53 primary studies. A total of 28 mitigation strategies are extracted and classified into 6 categories: 1) mitigation strategy for language difference, 2) mitigation strategy for cultural difference, 3) mitigation strategy for lack of mutual understanding, 4) mitigation strategy for different terminology usage, 5) mitigation strategy for lack of business language skills and, 6) mitigation strategy for no frequent feedback exchange. These strategies help to reduce the identified risk factors of socio-cultural distance issues in GSD.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000007_3c16ad5386d6698ab07f857d909656c801f14c5f1f18f51346d920c34b4bc957.png)

FIGURE 3. Tollgate approach.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000008_8f9de8feb07cadd4515380aab217fa0b3404cf359109856a10bd108ba23e4f7f.png)

## c: DATA SYNTHESIS

The list of mitigation strategies for socio-cultural distance issues is obtained from 53 selected primary studies. According to the literature, these mitigation strategies positively influence the communication of GSD teams. Moreover, the GSD-based organization experiences several critical challenges without them, such as low productivity, misinterpretation of requirements, and revenue loss. The risk factors and their mitigation strategies extracted from the primary studies were evaluated against the proposed research questions.

### 3) REPORTING THE REVIEW

Reporting the review phase deals with quality assessment, types of primary studies, and temporal distribution of selected primary studies. These steps are discussed below.

## a: QUALITY ASSESSMENT OF PRIMARY STUDIES

The quality evaluation criteria have been applied to selected primary studies for quality evaluation. The score of quality assessment is illustrated in Table 4. Those studies that did not answer the questions of quality criteria are discarded because their overall quality score was less than 50%. Only those studies with an overall quality score of more than 50% are considered. Finally, out of 70 total studies, 53 studies fulfill the quality criteria.

## b: TYPES OF STUDIES

The types of selected primary studies are discussed in this section. These studies are classified into five categories. From the 53 primary studies, it is observed that 33% are empirical studies. The empirical study deals with data collection techniques such as focus groups, questionnaires, surveys, case studies, and interviews. 13% are systematic literature review studies that utilize a systematic method to acquire secondary information. Similarly, 22% are theoretical studies that were used to investigate the data from past studies. In addition, 22% are the studies that proposed a theoretical or conceptual framework. Furthermore, 11% are exploratory studies used to tackle the research problem that has not been explored in-depth. This classification of selected primary studies helps to investigate the effective research strategy and data collection technique. Figure 4 presents the distribution of primary studies.

TABLE 4. Score of quality assessment.

| Ref       | QA1   | QA2     | QA3   |   QA4 | Total Score   |
|-----------|-------|---------|-------|-------|---------------|
| 12]       |       | 1       |       |     1 |               |
| [3]       |       | 0.5     |       |       | 2.5           |
| [4]       | 1     | 0.5     |       |       | 2.5           |
|           | 1     |         |       |       | 2             |
| [6]       |       | 1       |       |     1 | 3             |
|           | 1     |         |       |       | 2             |
|           | 1     |         |       |       | 2             |
| [10]      | 0.5   | 0.5     | 0.5   |       | 2.5           |
| [11]      | 1     |         |       |       | 2             |
| [12]      |       | 0.5     | 0.5   |       |               |
| [13]      |       |         | 0.5   |       | 3.5           |
| [14]      |       | 1       | 0.5   |       | 3.5           |
| [15]      | 1     | 0.5     | 0.5   |       | 3             |
| [16]      |       | 1       |       |       | 3             |
| [17]      | 1     | 1       | 0.5   |       | 3.5           |
| 119]      | 1     | 0.5     |       |       | 2.5           |
| [20]      |       | 0.5     |       |       | 2.5           |
| [21]      |       | 0.5     |       |       | 2.5           |
| [22]      |       |         |       |       |               |
| [23]      |       | 0.5     | 0.5   |       |               |
| [24]      |       | 0.5     |       |       | 2.5           |
| [25]      |       | 0.5     |       |       | 2.5           |
| [26]      |       | 0.5     |       |       | 2.5           |
| [27]      |       | 0.5     |       |       | 2.5           |
| [28]      |       | 0.5     |       |       | 2.5           |
| [29]      |       | 0.5     |       |       | 2.5           |
| [32]      |       | 1       |       |       | 3             |
| [33]      |       | 0.5     | 0.5   |       | 3             |
| [34]      |       | 0.5     | 0.5   |       |               |
| [35]      |       | 0.5     | 0.5   |       |               |
| [36]      |       | 1       |       |       | 3             |
| [37]      | 0.5   | 1       | 0.5   |       | 3             |
| [38]      | 1 1   | 1       | 1 0.5 |       | 4 3           |
| [50] [51] | 1     | 0.5     |       |       | 2.5           |
| [52]      |       | 0.5     |       |       | 2             |
| [53]      |       | 0.5     | 0.5   |       | 3             |
|           |       |         |       |       | 3             |
| [54]      |       |         |       |       | 2             |
| [55]      |       |         |       |     1 |               |
| [56]      |       | 0.5     | 0.5   |       | 2             |
| [57]      |       |         |       |       |               |
| [58]      |       |         |       |       | 2             |
| [59]      |       | 1       |       |       | 3             |
| [60]      |       |         | 0.5   |       | 3.5           |
| [61]      |       |         |       |       |               |
| [63]      |       | 0.5     |       |       | 2.5           |
| [64]      |       | 1       | 1     |       | 4             |
| [66]      |       | 0.5 0.5 |       |       |               |
| [67]      |       |         | 0.5   |       | 2.5           |
| [68]      |       | 1       | 0.5   |       | 3.5           |
| 69] [70]  |       | 0.5 0.5 | 0.5   |       | 3 2.5         |
|           | 1     | 0.5     |       |     1 | 2.5           |
| [71]      |       |         |       |       |               |

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000009_2dc031ae8bdd873610c9ec4bedf6c6e5fa01347fffef5d84bbe904b48787e91a.png)

FIGURE 4. Types of studies.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000010_f528ebd1d7572145e60812fd781e6d0ba3b8459862f64511758728e1f6365b72.png)

## c: TEMPORAL DISTRIBUTION

The selected primary studies were published from 2005 to 2021 as the trend of GSD in Pakistan emerged in 2005- 06 [16]. Out of 53 primary studies, 41% of studies were published in the first interval, i.e., 2005 to 2013. While, 59% of selected primary studies were published in the second interval, i.e., 2014 to 2021. The temporal distribution in Figure 5 illustrates the increasing trend of socio-cultural distance issues in GSD-based organizations in recent years.

FIGURE 5. Temporal distribution of studies.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000011_b78da4e4612bb7cf4280335916f625d1548f50af49690eee9e827df4fb067e46.png)

### B. PROPOSED CONCEPTUAL FRAMEWORK AND HYPOTHESES DEVELOPMENT

A proposed conceptual framework is composed of two main second-order formative constructs: 1) socio-cultural distance mitigation practices and 2) socio-cultural distance issues. The socio-cultural distance mitigation practices second-order formative construct further consists of six first-order formative constructs: cultural difference mitigation strategies, language difference mitigation strategies, lack of mutual understanding mitigation strategies, different terminology usage between sites mitigation strategies, lack of business language skills mitigation strategies, and no frequent feedback exchange mitigation strategies. These first-order formative constructs are further comprised of 10, 4, 4, 5, 3, and 2 indicators, respectively. The socio-cultural distance issues second-order formative construct further comprised of 6 indicators. For the empirical evaluation of the framework, the impact of identified mitigation strategies on socio-cultural distance issues is investigated. The proposed conceptual framework is demonstrated in Figure 6.

### 1) CULTURAL DIFFERENCE (CD)

''Culture is defined as the norms, customs, and social behavior of a particular people or society. Cultural awareness among all team members is crucial'' [16]. In GSD, distributed team members are unfamiliar with each other's culture, so it is not easy to understand their working behavior [32], [33]. Because of cultural differences, there is no desire between team members to communicate at distributed sites [32]. In [28], the authors discussed that cultural diversity could be reduced by providing cultural training to distributed team members. It can be minimized by conducting group exercises, which increases the cohesiveness among distributed team members [34], so they effectively communicate with each other. English language training also increases informal communication among distributed teams, increasing trust and enhancing group awareness [35]. Therefore, we propose the following hypothesis:

H1: Cultural difference mitigation strategy has a significant role in measuring overall mitigation practices for socio-cultural distance for GSD.

### 2) LANGUAGE DIFFERENCE (LD)

Language difference is defined as ''using a different language among distributed team members'' [16]. The difference in accent leads to poor communication [16]. Due to reduced intensity of communication, job conflicts and difference in opinion between team members arises [24]. They use idioms, elaborate styles, and different pronunciations, causing misunderstandings [23]. Due to the language barrier, it is challenging to create a feeling of ''team-ness.'' Language differences can be resolved by frequent communication, language training, and asynchronous communication [36]. Therefore, we developed the given hypothesis on the basis of above discussion:

H2: Language difference mitigation strategy has a significant role in measuring overall mitigation practices for socio-cultural distance for GSD.

### 3) LACK OF MUTUAL UNDERSTANDING (LMU)

Mutual understanding is defined as a relation of affinity or harmony between people. Lack of mutual understanding occurs due to socio-culture differences. It creates misinterpretation between team members, by which communication can be negatively affected [8]. Lack of mutual understanding leads to poor quality products and destructive behaviors of team members with each other [28]. In [37] author suggested that a lack of mutual understanding can be resolved by team rotation, team-building exercises, and frequent visits. Therefore, we suppose the following hypothesis:

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000012_3c16ad5386d6698ab07f857d909656c801f14c5f1f18f51346d920c34b4bc957.png)

FIGURE 6. Proposed conceptual framework.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000013_ffff74c3e027fd427cdb0e84a12e60da217451d3fd2d819fabd87b566b24a1b6.png)

H3: Lack of mutual understanding mitigation strategy has a significant role in measuring overall mitigation practices for socio-cultural distance for GSD.

### 4) DIFFERENT TERMINOLOGY USAGE (DTU)

In GSD, different terminology usage between distributed sites creates misunderstandings and technical problems among teammembers [32]. By using inconsistent terminology, a lot of misinterpretation arises in requirements, which reduces productivity. The use of standard processes, methods, and terminology is recommended for distributed teams [38]. Therefore, we propose the following hypothesis:

H4: Different terminology mitigation strategy has a significant role in measuring overall mitigation practices for socio-cultural distance for GSD.

### 5) LACK OF BUSINESS LANGUAGE SKILLS (LOBLS)

English is considered a worldwide business language [5]. Communication issues might occur due to weak business language skills. Software developers use a common institutional language to communicate. However, organizational and socio-cultural distance affects comprehension of the intended meaning of such language, as interpretation is dependent on culture, organization, circumstances, profession, and local politics [5]. In [27], the authors recommend that frequent visits, the use of the standard language of the project, and promoting cultural awareness are the mitigation strategies of poor business language. Therefore, we propose the following hypothesis:

H5: Lack of business language skills mitigation strategy has a significant role in measuring overall mitigation practices for socio-cultural distance for GSD.

### 6) NO FREQUENT FEEDBACK EXCHANGE (NFFE)

In GSD, team members from various cultural and linguistic backgrounds typically collaborate on the same project but at several locations [37]. Language barriers will arise if the team members' native language is not the project's working language. In this situation, most people prefer to send emails rather than participate in conference calls since they are more comfortable with writing than speaking. Language difficulties cause limited feedback from remote locations. The authors in [39] stated that ''other sites reported that team members at his site don't say anything just listen and do not provide any active feedback!.'' Coordination also does not work well, when there is limited feedback from remote locations [29]. In [27], the authors recommend that the adoption of groupware applications and informal communication are the mitigation strategies to increase the exchange of feedback. Therefore, we propose the following hypothesis:

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000014_2dc031ae8bdd873610c9ec4bedf6c6e5fa01347fffef5d84bbe904b48787e91a.png)

H6: No Frequent feedback exchange mitigation strategy has a significant role in measuring overall mitigation practices for socio-cultural distance for GSD.

### 7) SOCIO-CULTURAL DISTANCE ISSUE

Socio-Cultural distance is the difference in cultural norms of dispersed team members over several distant locations [4]. Two sites within the same country with daily flights can be considered close because they have the same culture, even though a considerable distance separates them. However, this cannot be said for the two close locations with smaller kilometers between them, but they have different cultures, environments, religious practices, and possibly intervening borders [11]. Generally, less socio-cultural distance provides more opportunities for team members to meet and have informal communication [16]. Therefore, we propose the given hypothesis:

H7: Socio-cultural mitigation practices have a significant impact on the socio-cultural distance among team members in GSD.

### C. EMPIRICAL ANALYSIS OF CONCEPTUAL FRAMEWORK

This study used the quantitative research method to investigate the conceptual framework empirically. A survey questionnaire was developed to gather the data as it is the most convenient and frequently used technique [40]. The targeted population of the survey was practitioners from Pakistan's SME- GSD-based IT organizations. Practitioners included but were not limited to programmers, developers, data analysts, designers, testers, project managers, and chief executive officers. Following the SLR's result, a closedended questionnaire was used to collect data from the targeted population. The questionnaire consists of three main sections. The first section was designed to get the respondents' demographic information. The second section lists socio-cultural distance issues affecting GSD's communication process, whereas mitigation strategies were listed in the last section. Generally, the measures for the mitigation strategies are viewed in terms of extent because each mitigation strategy can contribute to the Socio-Cultural Distance Mitigation Practices to some extent. Similarly, Cultural Differences, Language Differences, Lack of Mutual Understanding, Different Terminology Usage between Sites, Lack of Business Language Skills, and, No Frequent Feedbacks Exchange can contribute to SocioCultural Distance Issues to some extent. Therefore, a 6-point Likert scale ranging from 0 to 5 (0 = ''No contribution at all'', 1 = ''slightly contributive'', 2 = ''Moderately contributive'', 3 = ''Noticeably contributive'', 4 = ''Very contributive'', 5 = ''Extremely contributive'') was adopted from [41], and was used throughout the questionnaire to record the responses of the respondents against the indicators. In [40], the authors highlight that pre-testing the questionnaire is necessary to evaluate its reliability. Pre-testing of the questionnaire consists of four steps. i.e., content validity, questionnaire readability, pilot study, and final review [40]. Content validity involves domain experts observing the questionnaire's items and determining whether or not the respondents understood them.

Moreover, questionnaire readability deals with the grammatical mistakes, font consistency, and sentence clarity of each question. After accessing the readability, the pilot study was conducted by the two GSD-based organizations to evaluate the validity of the questionnaire. Based on the results of the pilot study, the questionnaire was revised. A sample size of 200 or more is required for Partial Least Square - Structural Equation Modeling (PLS-SEM) [40]. The data was collected from May 2021 to November 2021. The final survey was distributed to around 315 targeted respondents using Google Form. These respondents were engaged through LinkedIn and emails. By the end of November, 235 responses were received. Out of 235 responses, 33 (14.04%) responses were discarded due to duplicate and redundancy. The final selection included 202 correct responses. In this study, a response rate of 85.95% was achieved. Figure 7 presents the time period of survey responses.

FIGURE 7. Time period of survey responses.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000015_0cc87083f53d5ed93bfe476486ac2e1ae43289dca17bebd3d4330ffe618ab237.png)

### D. ANALYTICAL HIERARCHY PROCESS (AHP)

Finally, the AHP method was applied to prioritize the mitigation strategies for socio-cultural distance issues in GSD. AHP is the frequently used approach for multicriteria decision-making (MCDM) proposed by Saaty [42]. Many researchers have previously adopted this MCDM approach in different domains to resolve complex decision-making problems. In [43], the authors used the AHP approach to prioritize the challenging factors of agile development. While In [44], AHP is applied to enhance human decision-making difficulties. Similarly, in [42], RCM challenges have been prioritized using AHP. The traditional AHP is the best way to analyze the data gathered via the survey method [45], [46]. The AHP method consists of seven steps, given below [37]:

- 1) Identifying the goal, factors(mitigation strategies), and subfactors(items).The complex problem is decomposed into the hierarchical structure as presented in Figure 8.
- 2) Construct a pairwise comparison matrix of the factors and sub-factors.
- 3) Calculate the criteria weight of each factor and sub-factor.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000016_3c16ad5386d6698ab07f857d909656c801f14c5f1f18f51346d920c34b4bc957.png)

- 4) Calculate the consistency of the comparison matrix. The consistency of the pairwise ratings of the decision-maker is calculated by using Equation 1 and 2 for consistency index (CI) and consistency ratio (CR), respectively [47], are given as:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

where λmax is the mean of the normalized new weights, n is the total number of weighted criteria or options, and RCI is Saaty's random consistency index [42]. The acceptable value of CR is &lt; 0.10. An acceptable value of consistency ratio ensures the reliability of the decision-maker [42].

- 5) Rank the mitigation strategies into their corresponding categories (local ranking).
- 6) Determine the global weight of each mitigation strategy (global ranking).
- 7) Prioritization of mitigation strategies.

FIGURE 8. Hierarchical structure of AHP.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000017_17e712cb648da6f13d7036cb9ceb8e20e88d83fe4e90da752bcfbceb8452c819.png)

### 1) GEOMETRIC MEAN METHOD-ANALYTICAL HIERARCHY PROCESS (GMM-AHP)

The AHP was developed initially as a single decision-maker technique. GMM-AHP has been developed to combine pairwise comparison assessments from several decision-makers. The WGMM is effectively utilized to aggregate individual ratings and criterion weights when decision-makers are judged to behave as a group or as independent individuals when providing their pairwise comparison ratings on decision criteria with the AHP [47].

Therefore, in this study, GMM-AHP is used to aggregate the individual judgments due to numerous experts. GMM is applied after the pairwise comparisons are obtained from experts by using Equation 3 [47].

<!-- formula-not-decoded -->

where,

<!-- formula-not-decoded -->

''where Z [G] is the geometric mean of the group; z [G] ij is the aggregated judgments for the compared criteria i and j; α represents the number of decision-makers, p is the p-th decision-maker with weight represented as αp. The value for αp is dependent on the weights assigned to decision-makers, and αp=1/p if the decision-makers are considered to have the same weight. Thus, the individual ratings from various pairwise comparisons are aggregated to form a single-group matrix'' [47].

## IV. RESULTS AND FINDINGS

This section discusses the findings of SLR. After that, an empirical analysis of the conceptual framework is discussed. Finally, AHP is applied to prioritize six mitigation strategies and their respective techniques.

### A. SLR RESULTS

The list of socio-cultural distance issues and their mitigation strategies are extracted by conducting an SLR. Here 53 primary studies are selected by applying the tollgate approach. A total of six risk factors for socio-cultural distance issues and their mitigation strategies are extracted from select studies after conducting data analysis. The number of occurrences is analyzed to calculate the frequency of the identified risks and their mitigation strategies. Most studies have discussed socio-cultural distance issues. Besides, very few of them have suggested mitigation strategies for those issues. A list of socio-cultural distance issues (SCDI) is present in Table 5 and their mitigation strategies are given in Table 6. Additionally, there is no study to prioritize the mitigation strategies of socio-cultural distance issues. Therefore, this empirical study aimed to identify all mitigation strategies and empirically evaluate their impact on socio-cultural distance issues and prioritize those strategies.

TABLE 5. Socio-cultural distance issues identified in SLR.

| ID    | Issues                                    | Reference                                                                                                                                          | Freq.     |
|-------|-------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|-----------|
| CD    | Cultural differences                      | [52] [37] [57] [71] [13] [60] [16] [8] [25] [26] [61] [62] [32] [32] [4] [24] [5] [55] [54] [17] [50] [11] [19] [64] [65] [14] [20] [66] [35] [36] | 30 (56%)  |
| LD    | Language differences                      | [54] [8] [4] [5] [9] [53] [11] [20] [71] [32] [59] [16] [26] [61] [37] [13] [55] [51] [63] [17] [64] [67] [23] [24] [70] [36]                      | 27 (50%)  |
| LMU   | Lack of mutual understanding              | [8] [5] [52] [25] [26] [37] [13] [55] [4] [64] [16] [11] [36]                                                                                      | 13 (24%)  |
| DTU   | Different terminology usage between sites | [2] [9] [11] [16] [38] [27]                                                                                                                        | 6 (11.3%) |
| LOBLS | Lack of business language skills          | [5] [27] [28]                                                                                                                                      | 4(7.5%)   |
| NFFE  | No frequent feedback exchange             | [6] [28] [13] [27] [29]                                                                                                                            | 5(5.6%)   |

### B. RESULTS OF EMPIRICAL STUDY

In this section, the results of the empirical study are discussed in detail. For empirical evaluation, a survey was organized in Pakistan's GSD-based software industries.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000018_2dc031ae8bdd873610c9ec4bedf6c6e5fa01347fffef5d84bbe904b48787e91a.png)

TABLE 6. Mitigation strategies for socio-cultural distance issues identified in SLR.

|                                  | Mitigation Strategies                                                           | Reference                          | Freq.                            |
|----------------------------------|---------------------------------------------------------------------------------|------------------------------------|----------------------------------|
| Cultural Difference              | Cultural Difference                                                             | Cultural Difference                | Cultural Difference              |
| MSCD1                            | Understand and be aware of cul- tural differences                               | [35] [28] [14] [37] [34]           | 5(9.4%)                          |
| MSCD2                            | Make On-site visit                                                              | [35] [14] [23]                     | 3(5.6%)                          |
| MSCD3                            | Standardize skills required for global team members                             | [35] [37]                          | 2(3.7%)                          |
| MSCD4                            | Provide cultural training                                                       | [35] [58 [69] [28] [34]            | 5(9.4%)                          |
| MSCD5                            | Develop and maintain cultural knowledge base                                    | [35] [14] [50] [28] [34]           | 5(9.4%)                          |
| MSCD6                            | Assign a local manager with the skills needed for a global team                 | [35] [14]                          | 2(3.7%)                          |
| MSCD7                            | Offer English language training sessions                                        | [35] [28]                          | 3(5.6%)                          |
| MSCD8                            | Plan how to mitigate issues caused by cultural Misunderstanding                 | [34] [35] [34]                     | 2(3.7%)                          |
| MSCD9                            | Prepare for distributed meetings                                                | [35] [28] [50] [72]                | 4(7.5%)                          |
| MSCD10                           | Project managers should take into account cultural differences during exercises | [35] [50] [34]                     | 3(5.6%)                          |
| Language Difference              | Language Difference                                                             | Language Difference                | Language Difference              |
| MSLDI                            | Appoint a liaison                                                               | 138] [36] [34] [28]                | 4(7.5%)                          |
| MSLD2                            | Asynchronous communication                                                      | [36] [28 [72] [34]                 | 4(7.5%)                          |
| MSLD3                            | Use modern language tools                                                       | [36] [28]                          | 2(3.7%)                          |
| MSLD4                            | Using English as Lingua Franca                                                  | [36] [50] [28] [14]                | 4(7.5%)                          |
| Lack of Mutual Understanding     | Lack of Mutual Understanding                                                    | Lack of Mutual Understanding       | Lack of Mutual Understanding     |
| MSLMU1                           | Team rotation among development sites                                           | [38] [37] [28] [34]                | 5(9.4%)                          |
| MSLMU2                           | Team building exercises during cross site visit                                 | [23] [38] [34] [28]                | 3(5.6%)                          |
| MSLMU3                           | Make On-site visit                                                              | [35] [37]                          | 4(7.5%)                          |
| MSLMU4                           | Develop and maintain cultural knowledge base                                    | [14] [23] [35] [37] [50] [28] [23] | 5(9.4%)                          |
| Different Terminology Usage      | Different Terminology Usage                                                     | Different Terminology Usage        | Different Terminology Usage      |
| MSDTU1                           | Develop a special terminology dic-                                              | [38] [34]                          | 2(3.7%)                          |
| MSDTU2                           | tionary Encourage frequent communica- tion                                      | [27] [50]                          | 3(5.6%)                          |
| MSDTU3                           | Encourage the use of the standard language of the project                       | [28] [27] [28]                     | 2(3.7%)                          |
| MSDTU4                           | Promote the cultural awareness                                                  | [27] [50] [28]                     | 3(5.6%)                          |
| MSDTU5                           | Promote the adoption of group- ware applications                                | [27] [28] [34]                     | 3(5.6%)                          |
| Lack of Business Language Skills | Lack of Business Language Skills                                                | Lack of Business Language Skills   | Lack of Business Language Skills |
| MSLOBLS1                         | Promote frequent visits among dis- tributed members                             | [27] [37] [28]                     | 3(5.6%)                          |
| MSLOBLS2                         | Encourage the use of the standard                                               | [27] [50]                          | 3(5.6%)                          |
| MSLOBLS3                         | language of the project Promote the cultural awareness                          | [72] [27] [50] [28] [72]           | 4(7.5%)                          |
| No Frequent Feedback Exchange    | No Frequent Feedback Exchange                                                   | No Frequent Feedback Exchange      | No Frequent Feedback Exchange    |
| MSNFFEI                          | Promote the adoption of group- ware applications                                | [27][34]                           | 2(3.7%)                          |
| MSNFFE2                          | Promote informal communication                                                  | [27] [50] [28]                     | 3(5.6%)                          |

### 1) DEMOGRAPHIC INFORMATION

The demographic statistics of survey respondents were analyzed in this section. In this study, the respondent's demographics and organizational information were collected using a survey and illustrated in Table 7. From the survey results, out of 202 respondents, 176 (88%) were male, while 26 (12%) were female. The qualification statistics of the respondents illustrate that (5%) were diploma holders, (72%) were bachelor's degree holders, (21%) were master's degree holders, and Ph.D. were (2%). It is also necessary to determine the experience of respondents. The results present that (29%) of respondents had work experience of between 1-4 years, (21%) of respondents had work experience between 5-9 years, and (2%) of respondents had more than ten years of experience in the GSD industry. The roles of respondents are categorized as developers (49%), designers (12%), tester (11%), analysts (7%), project managers (10%), test managers (5%), CEO (3%), and others (3%) to analyze their positions. This study targeted the GSD-based small and medium-sized enterprises (SMEs) in Pakistan's software industry. It is analyzed from the survey results that 55% of organizations have 10-25 employees, 32% of organizations have 26-50 employees, 8% of organizations have 51-100 employees, and 4% of organizations have 100-250 employees.

TABLE 7. Demographic profile of respondents.

| Demographics    | Respondents        |   Frequency | % age   |
|-----------------|--------------------|-------------|---------|
| Gender          | Male               |         176 | 88%     |
|                 | Female             |          26 | 12%     |
| Education       | Diploma            |          10 | 5%      |
| Education       | Bachelor's degree  |         146 | 72%     |
| Education       | Master's degree    |          43 | 21%     |
| Education       | PhD                |           3 | 2%      |
| Role            | Developer          |          99 | 49%     |
| Role            | Tester             |          23 | 11%     |
| Role            | Designer           |          24 | 11%     |
| Role            | Analyst            |          15 | 8%      |
| Role            | Test Manager       |          10 | 5%      |
| Role            | Project Manager    |          19 | 10%     |
| Role            | CEO                |           6 | 3%      |
| Role            | Others             |           6 | 3%      |
| No of employees | Between 10-25      |         113 | 55%     |
| No of employees | Between 26-50      |          64 | 32%     |
| No of employees | Between 51-100     |          18 | 9%      |
| No of employees | Between 100-250    |           7 | 4%      |
| Work experience | 1-4 Years          |         156 | 77%     |
| Work experience | 5-9 Years          |          42 | 21%     |
| Work experience | More than 10 years |           4 | 2%      |

### 2) RELIABILITY ANALYSIS

To examine the validity of the survey, the Cronbach alpha test was used. It examines the internal consistency of the questionnaire's variable. The value of Cronbach alpha should be greater than 0.7 [48]. For reliability analysis, the Cronbach value of each construct was analyzed individually and presented in Table 8. The results present that reliability of the questionnaire is statistically significant.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000019_3c16ad5386d6698ab07f857d909656c801f14c5f1f18f51346d920c34b4bc957.png)

TABLE 8. Results of reliability analysis.

| Constructs   |   No. of Items |   Cronbach Alpha |
|--------------|----------------|------------------|
| MSCD         |             10 |            0.951 |
| MSLD         |              4 |            0.864 |
| MSLMU        |              4 |            0.855 |
| MSDTU        |              5 |            0.903 |
| MSLOBLS      |              3 |            0.823 |
| MSNFFE       |              2 |            0.796 |

### 3) CORRELATION ANALYSIS

Correlation analysis was conducted between endogenous and exogenous variables before performing PLS-SEM analysis. Correlation analyses help to access the association between endogenous and exogenous variables. According to [48], the correlation value lies between +1 and -1. A correlation value close to +1 presents a strong correlation, close to 0 presents a weak correlation, and a value close to -1 depicts a negative correlation among variables [48]. The correlation analysis results of the proposed conceptual framework are given in Table 9.

### 4) RESULT OF STRUCTURAL EQUATION MODELING

In this study, PLS-SEM has been applied to supports the result of regression analysis and observe the authenticity and significance of models. It shows the cause and effect relationship between endogenous and exogenous variables. It is a two-step process; In the first step, the measurement model is followed to assess the accuracy and authenticity of the construct. Next, a structural model is followed to find the significance of the relationship or association between the constructs.

## a: ASSESSMENT OF STRUCTURAL MODEL

For the assessment of the structural model, the R-square, beta coefficient, and significance level of each construct have been analyzed using WarpPls version 7.0. The R-square value indicates the percentage of the variance in the endogenous variable caused by the exogenous variable [16]. The betacoefficient value shows the strength of each exogenous variable. If the P-value is less than 0.05, then the relationship among variables is significant [16].

In [49], the authors split the proposed conceptual framework into eight individual frameworks due to multicollinearity in exogeneous variables. This splitting of the proposed framework is based on the relevancy of the hypotheses to their endogenous variables. Therefore, in this study, the correlation between variables is very high (r &gt; 0.85); this affects the significance of the overall results. So, to test the impact of each mitigation strategy on their relevant risk, the proposed conceptual framework is split into six sub-frameworks based on hypothesis relevancy, as discussed below.

- Cultural Difference Mitigation Strategy (MSCD)

Cultural difference mitigation strategy (MSCD) helps to reduce the issue of CD, which is the leading risk that causes communication issues among the GSD team. Distance is a significant obstacle as team members do not know each other, so it's difficult for the organization to understand the cultural norms among members of the distributed team [50]. MSCD help to avoid these issues. It consists of ten items strategies which are: ''understand and be aware of cultural differences'' (MSCD1), ''make on-site visits'' (MSCD2), ''standardize skills required for global teammembers'' (MSCD3), ''provide cultural training'' (MSCD4), ''develop and maintain cultural knowledge base (MSCD5), ''assign a local manager with the skills needed for a global team'' (MSCD6), ''offer English language training sessions'' (MSCD7), ''plan how to mitigate issues caused by cultural misunderstanding'' (MSCD8), ''prepare for distributed meetings'' (MSCD9), ''project managers should take into account cultural differences during group exercises'' (MSCD10). Figure 9 presents a mitigation strategy for MSCD.

FIGURE 9. Framework for cultural difference mitigation strategy.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000020_82264e9895e0b0a473f61e6ed9bf22e23621aec39cd622062291b10755535782.png)

- Language Difference Mitigation Strategy (MSLD) Language difference mitigation strategy (MSLD) helps to reduce the issue of language difference (LD) in GSD. Because of the language difference, it is difficult for dispersed team members to communicate in GSD environments efficiently [51]. MSLD help to minimize the effect of the LD issue. It consists of four items, ''appoint a liaison'' (MSLD1), ''asynchronous communication (MSLD2), ''use modern language tools'' (MSLD3), and ''using English as Lingua Franca'' (MSLD4). Figure 10 presents a framework for MSLD.

FIGURE 10. Framework for language difference mitigation strategy.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000021_2188169fa4bda6f4432fb33cf980c9bc4de91243b81cf67929c7cc32a6b0dd66.png)

## · Lack of Mutual Understanding Mitigation Strategy (MSLMU)

In GSD, group interaction among team members is low because of the cultural gap, which causes mutual understanding issues [8]. MSLMU help to reduce this issue. It consists of four items, ''team rotation among development sites'' (MSLMU1), ''team-building exercises during cross-site visits'' (MSLMU2), ''make on-site visits'' (MSLMU3), and ''develop and maintain cultural knowledge base'' (MSLMU4). Figure 11 presents a framework for MSLMU.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000022_2dc031ae8bdd873610c9ec4bedf6c6e5fa01347fffef5d84bbe904b48787e91a.png)

TABLE 9. Correlation analysis.

|         | SCDI                                                                | MSCD   | MSLD   | MSLMU   | MSDTU   | MSLOBLS&#124; MSNFFE   |
|---------|---------------------------------------------------------------------|--------|--------|---------|---------|------------------------|
| SCDI    | 1                                                                   |        |        |         |         |                        |
| MSCD    | -0.735*                                                             | 1      |        |         |         |                        |
| MSLD    | -0.756*                                                             | 0.803* |        |         |         |                        |
| MSMU    | -0.687*                                                             | 0.819* | 0.859* |         |         |                        |
| MSDTU   | -0.698*                                                             | 0.779* | 0.823* | 0.895*  | 1       |                        |
| MSLOBLS | -0.633łą                                                            | 0.740* | 0.736* | 0.825*  | 0.876*  |                        |
| MSNFFE  | -0.660* *. Correlation is significant at the 0.05 level (2-tailed). | 0.690* | 0.663* | 0.662*  | 0.717*  | 0.686*                 |

FIGURE 11. Framework for lack of mutual understanding mitigation strategy.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000023_68997a5385e8a31c3f90e62bf05d8c1fc97d1a5ae2056ffe4efbf1d56b122077.png)

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000024_be853b870eedf9947515a94f40cfed4e8ecbbbf210619b24f3dba7fa04fcde70.png)

- Different Terminology Usage Mitigation Strategy (MSDTU)

Different terminology usage mitigation strategy (MSDTU) helps to reduce the issue of DTU. Because of the cultural distance, there exists a usage of different terminology in daily routine, resulting in a lot of misunderstanding among distributed teams [32]. MSDTU help to reduce this issue. It consists of five items, ''Develop a special terminology dictionary'' (MSDTU1), ''encourage frequent communication'' (MSDTU2), ''encourage the use of the standard language of the project'' (MSDTU3), ''promote the cultural awareness'' (MSDTU4), ''promote the adoption of groupware applications'' (MSDTU5). Figure 12 presents a framework for MSDTU.

FIGURE 12. Framework for different terminology usage mitigation strategy.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000025_5f33b02fd77a8801065107e960f2d3d62afb34cb8ef077352d061a4cc2042890.png)

- Lack of Business Language Skills Mitigation Strategy (MSLOBLS)

Business language skills are required to make profitable business deals among dispersed team members. Communication issues arise due to weak business language skills [16]. To minimize the potential effect of this issue, MSLOBLS will be helpful. It consists of the following three items, ''promote frequent visits among distributed members to support trust-building'' (MSLOBLS1), ''encourage the use of the standard language of the project'' (MSLOBLS2), and ''promote cultural awareness'' (MSLOBLS3). Figure 13 presents a framework for MSLOBLS.

- No Frequent Feedback Exchange Mitigation Strategy (MSNFFE)

Coordination also does not work well when there is limited feedback from remote locations [39]. No frequent feedback exchange mitigation strategy (MSNFFE) helps to improve the frequency of feedback exchange. It consists of two items, ''promote frequent visits among distributed members'' (MSNFFE1) and ''promote informal communication'' (MSNFFE2). Figure 14 presents a framework for MSNFFE.

FIGURE 13. Framework for lack of business language skills mitigation strategy.

FIGURE 14. Framework for no frequent feedback exchange mitigation strategy.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000026_684332052cac83c2fb7ed138fa285764c6a7be08a41ff9e0b85db4f4e43d484b.png)

The SEM analysis is performed individually on six subframeworks. Results in Tables 10 and 11 show that the MSCD impacts the socio-cultural distance issues with a beta-coefficient of 0.68 and an R-square value of 0.46 at p&lt;0.01, which is statistically significant. Moreover, the MSLD significantly impacts the socio-cultural distance issues with a beta-coefficient of 0.66 and R-square of 0.43 at p&lt;0.01. In addition, the MSLMU has a significant impact on socio-cultural distance issues with a beta-coefficient of 0.73, R-square of 0.53, and p&lt;0.01. Also, the MSDTU impacts the socio-cultural distance issues with a beta-coefficient of 0.66, R-square 0.43, and p&lt;0.01, which is statistically significant. Similarly, MSLOBLS significantly impacts socio-cultural distance issues with a beta-coefficient of 0.64, R-square 0.41, and p&lt;0.01. Moreover, the MSNFFE has a significant impact on socio-cultural distance issues with the beta-coefficient of 0.60, R-square 0.36, and p&lt;0.01. Overall, mitigation practices significantly impact socio-cultural distance issues with a p-value less than 0.01. Based on the above discussion, the hypothesis of mitigation practices for socio-cultural distance issues supports our findings.

## b: ASSESSMENT OF MEASUREMENT MODEL

A conceptual framework that is formative is presented in this study. It is a second-order formative model that consists of six independent variables and one dependent variable.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000027_3a18491602031f75ee5028b2e720197bd7fa67cdbfbdff88e25575fa48f7bbb1.png)

TABLE 10. Regression analysis results.

| Independent Variable   | Dependent Variable   |   R-Square Value |   Beta Value | Significance   |
|------------------------|----------------------|------------------|--------------|----------------|
| MSCD                   | CD                   |             0.46 |        -0.68 | P < 0.05       |
| MSLD                   | LD                   |             0.43 |        -0.66 | P < 0.05       |
| MSLMU                  | LMU                  |             0.53 |        -0.73 | P < 0.05       |
| MSDTU                  | DTU                  |             0.43 |        -0.66 | P < 0.05       |
| MSLOBLS                | LOBLS                |             0.41 |        -0.64 | P < 0.05       |
| MSNFFE                 | NFFE                 |             0.36 |        -0.60 | P < 0.05       |

TABLE 11. Structural model evaluation.

| Hypothesis Testing   | P- Value   | Results   |
|----------------------|------------|-----------|
| H1: MSCD → CD        | P < 0.01   | Accepted  |
| H2: MSLD → LD        | P < 0.01   | Accepted  |
| H3: MSLMU → LMU      | P < 0.01   | Accepted  |
| H4: MSDTO → DTU      | P < 0.01   | Accepted  |
| H5: MSLOBLS → LOBLS  | P < 0.01   | Accepted  |
| H6: MSNFFE → NFFE    | P < 0.01   | Accepted  |
| H7: MS → SCDI        | P < 0.01   | Accepted  |

In [16], the author specified that the ''PLS Mode B'' algorithm is very helpful for the critical assessment of formative measurements. The ''PLS Mode B'' algorithm is employed in the present study. One should calculate the variance inflation factor (VIF) to assess the construct validity by considering the following criteria.

- VIF is preferable if &lt;3.3 and acceptable if &lt; 5 [16].
- A Tolerance value of .989 or less is acceptable [16].
- To evaluate the validity of the formative construct, loading, weight, VIF, full collinearity, and significant level of items should be assessed [16].
- The loading value of an item &gt; 0.5 is acceptable [16].

Table 12 presents the assessment of the measurement model. The evaluation results of the measurement model presents that all constructs are statistically significant. Item loading is presented in Figure 15, where gray color ovals present six exogenous variables of the proposed model, while blue color presents endogenous variables, and boxes show the factors of the independent variables.

### C. APPLICATION OF AHP

This section discusses the application of AHP for prioritizing mitigation strategies of socio-cultural distance issues in GSD. The goal of the proposed hierarchical structure is the prioritization of mitigation strategies, whereas the six mitigation strategies are considered as factors and their respective techniques as sub-factors. The three-level hierarchical structure is presented in Figure 16.

The mitigation strategies are compared by adopting a pairwise comparison approach. For pairwise comparison of mitigation techniques within each strategy and between six strategies, MSCD, MSLD, MSLMU, MSDTU, MSLOBLS, and MSNFFE were compared to calculate Criteria Weights (CW).

FIGURE 15. Factor analysis with outer loadings and path coefficient.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000028_0808fd58ffea255235c3548463477a4b503ab258a4d5d7d017108d8c0c31c86e.png)

FIGURE 16. Proposed hierarchical structure.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000029_e24fee5373768d0f61035e5381908fcebab9abda82933b864b1f5f2124aee517.png)

AHP is a subjective approach that accepts on very small sample size [42], [43]. In order to implement the AHP, the respondents of the first survey were engaged to conduct a second survey. A total of 18 respondents were targeted, and 12 willingly filled the survey. From the 12 responses, 2 were discarded because of redundancy. Finally, 10 responses were considered. The survey questionnaire was used to obtain an expert judgment for a pairwise comparison of mitigation strategies. For pairwise comparison, the Saaty scale is used as given in [42].

All respondents are considered equally important, so they have equal weight. GMM is applied using Equation 3 to aggregate individual comparison matrices to calculate the group judgment matrix. The group judgment matrices were arranged based on individual matrices obtained from expert opinion. The comparison matrices with criteria weights are presented in Tables 14, 15, 16, 17, 18, 19, and 20.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000030_2dc031ae8bdd873610c9ec4bedf6c6e5fa01347fffef5d84bbe904b48787e91a.png)

TABLE 12. Measurement model evaluation.

| Constructs   |   Full Collinearity |   Beta Value |   R-Square Value | Items    |   Loadings |   Weights | Significance   |   VIF |
|--------------|---------------------|--------------|------------------|----------|------------|-----------|----------------|-------|
| MSCD         |                     |              |                  | MSCD1    |      0.819 |     0.118 | < 0.01         | 3.003 |
| MSCD         |                     |              |                  | MSCD2    |      0.828 |     0.119 | < 0.01         | 2.995 |
| MSCD         |                     |              |                  | MSCD3    |      0.832 |      0.12 | < 0.01         | 3.163 |
| MSCD         |                     |              |             0.46 | MSCD4    |      0.817 |     0.118 | < 0.01         | 2.918 |
| MSCD         |               1.615 |        -0.68 |             0.46 | MSCD5    |      0.871 |     0.125 | < 0.01         | 3.953 |
| MSCD         |                     |              |                  | MSCD6    |      0.846 |     0.122 | < 0.01         | 3.405 |
| MSCD         |                     |              |                  | MSCD7    |      0.801 |     0.115 | < 0.01         | 2.503 |
| MSCD         |                     |              |                  | MSCD8    |      0.828 |     0.119 | < 0.01         | 2.744 |
| MSCD         |                     |              |                  | MSCD9    |      0.862 |     0.124 | < 0.01         | 3.313 |
| MSCD         |                     |              |                  | MSCD10   |      0.825 |     0.119 | < 0.01         | 2.665 |
| MSLD         |                     |              |             0.43 | MSLD1    |      0.822 |     0.289 | < 0.01         | 1.977 |
| MSLD         |                     |              |                  | MSLD2    |      0.849 |     0.299 | < 0.01         | 2.158 |
| MSLD         |               1.491 |        -0.66 |                  | MSLD3    |      0.846 |     0.298 | < 0.01         | 2.223 |
| MSLD         |                     |              |                  | MSLD4    |      0.854 |       0.3 | < 0.01         | 2.267 |
| MSLMU        |                     |              |             0.53 | MSLMU1   |      0.831 |     0.298 | < 0.01         | 2.127 |
| MSLMU        |                     |              |             0.53 | MSLMU2   |      0.824 |     0.296 | < 0.01         | 2.104 |
| MSLMU        |               1.572 |        -0.73 |                  | MSLMU3   |      0.846 |     0.303 | < 0.01         | 2.318 |
| MSLMU        |                     |              |                  | MSLMU4   |      0.839 |     0.301 | < 0.01         | 2.286 |
| MSDTU        |                     |              |             0.43 | MSDTU1   |      0.836 |     0.232 | < 0.01         | 2.328 |
| MSDTU        |                     |        -0.66 |                  | MSDTU2   |      0.871 |     0.241 | < 0.01         | 2.738 |
| MSDTU        |               1.496 |              |                  | MSDTU3   |      0.849 |     0.235 | < 0.01         | 2.457 |
| MSDTU        |                     |              |                  | MSDTU4   |      0.856 |     0.237 | < 0.01         | 2.498 |
| MSDTU        |                     |              |                  | MSDTU5   |      0.834 |     0.231 | < 0.01         | 2.215 |
|              |                     |              |                  | MSLOBLS1 |      0.869 |     0.392 | < 0.01         | 1.939 |
| MSLOBLS      |               1.389 |        -0.64 |             0.41 | MSLOBLS2 |      0.844 |     0.381 | < 0.01         | 1.747 |
|              |                     |              |                  | MSLOBLS3 |      0.865 |      0.39 | < 0.01         | 1.902 |
|              |                     |              |                  | MSNFFE1  |      0.911 |     0.549 | < 0.01         | 1.774 |
| MSNFFE       |               1.529 |        -0.60 |             0.36 | MSNFFE2  |      0.911 |     0.549 | < 0.01         | 1.774 |

TABLE 13. Group judgement matrix of mitigation strategies (MS-SCD).

|         |   MS CD |      |   MS LMU |   MS DTU |   MS LOBLS |   MS NFFE |
|---------|---------|------|----------|----------|------------|-----------|
| MSCD    |    1.00 | 0.79 |     2.40 |     0.95 |       2.53 |      3.00 |
| MSLD    |    1.26 | 1.00 |     2.36 |     3.44 |       2.98 |      2.13 |
| MSLMU   |    0.42 | 0.40 |     1.00 |     0.94 |       0.70 |      2.03 |
| MSDTU   |    1.06 | 0.29 |     1.07 |     1.00 |       1.05 |      1.64 |
| MSLOBLS |    0.39 | 0.34 |     1.43 |     0.95 |       1.00 |      0.83 |
| MSNFFE  |    0.33 | 0.47 |     0.49 |     0.61 |       1.21 |      1.00 |

TABLE 14. Normalized matrix with CW for MS-SCD.

|         |   MS CD |   MS LD |   MS LMU |   MS DTU |   MS LOBLS |   MS NFFE |   CW |
|---------|---------|---------|----------|----------|------------|-----------|------|
| MSCD    |    0.22 |    0.24 |     0.27 |     0.12 |       0.27 |      0.28 | 0.23 |
| MSLD    |    0.28 |    0.30 |     0.27 |     0.44 |       0.31 |      0.20 | 0.30 |
| MSLMU   |    0.09 |    0.12 |     0.11 |     0.12 |       0.07 |      0.19 | 0.12 |
| MSDTU   |    0.24 |    0.09 |     0.12 |     0.13 |       0.11 |      0.15 | 0.14 |
| MSLOBLS |    0.09 |    0.10 |     0.16 |     0.12 |       0.11 |      0.08 | 0.11 |
| MSNFFE  |    0.07 |    0.14 |     0.06 |     0.08 |       0.13 |      0.09 | 0.10 |

The consistency of the MS-SCD matrix is accessed using Equations 1 and 2. So, λmax is calculated from the normalization of new priority weights, which are calculated by multiplying each row-element given in Table 13 by the initial criteria weights provided in Table 14 and adding them.

<!-- formula-not-decoded -->

The normalized weight for each mitigation strategy is:

<!-- formula-not-decoded -->

So that the mean λmax is:

<!-- formula-not-decoded -->

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000031_3a18491602031f75ee5028b2e720197bd7fa67cdbfbdff88e25575fa48f7bbb1.png)

Using Equation 1, the consistency index (CI) is calculated as follows:

<!-- formula-not-decoded -->

Using Equation 2, the consistency ratio (CR) is calculated as follows:

<!-- formula-not-decoded -->

As specified by Saaty [42], since 0.07 &lt; 0.10, the paired ratings are acceptable. Similarly, we have calculated the criteria weight (CW) to find out the priority of each mitigation technique and calculate the value of the consistency ratio (CR) of all other mitigation strategies (MSCD, MSLD, MSLMU, MSDTU, MSLOBLS, MSNFFE) in Table 15, 16, 17, 18, 19, and 20.

The local rank illustrates the contribution of a mitigation technique in its particular strategy. Based on the local weights provided in column 5 of Table 21, the local ranking of the mitigation techniques in a particular strategy was determined and illustrated in column 6 of Table 21. The global weight determines the contribution of a particular mitigation technique to the overall objective. The global weight of each mitigation technique is the product of local weight and weight of their respective strategy.

The summarized results given in Table 21 present that MSLD is the highest priority mitigation strategy with a weight value of 0.30. We further noted that MSCD is declared the second most crucial mitigation strategy that could reduce the negative effect of the socio-cultural distance issues in GSD. The taxonomy of mitigation strategies is presented in Figure 17. The given ranking presents the degree of importance to which the mitigation strategies help to minimize the potential effect of socio-cultural distance issues.

## V. DISCUSSION

This study identifies communication as the most significant challenge in GSD [12], [52]. The recent literature presented that ineffective communication is the leading cause of software project failure in GSD [6], [11]. Moreover, the communication challenges are divided into three main categories; Socio-Cultural Distance, Geographical D1istance, and Temporal Distance [12]. Authors in different studies [13], [14] discussed that socio-cultural distance is the most critical issue that affects communication among dispersed teams. Moreover, in recent studies, several authors suggested different mitigation strategies that reduce socio-cultural distance issues' potential effect in GSD. However, no one had empirically evaluated and prioritized those mitigation strategies. Therefore, this study identifies and evaluates socio-cultural distance risk mitigation strategies in GSDbased organizations. A total of six socio-cultural distance issues and their mitigation strategies are extracted by conducting SLR. In order to empirically evaluate the impact of mitigation strategies on socio-cultural distance issues, a conceptual framework has been proposed. Several GSD-based software organizations in Pakistan have been approached to collect information on mitigation strategies for socio-cultural distance issues.

The SLR was performed to address the RQ1. A total of 53 primary studies were selected for SLR, from which 6 critical issues were extracted from the literature that impacts socio-cultural distance. Based on SLR findings, 28 mitigation strategies were identified and classified into their respective categories to answer the RQ2. Furthermore, operationalization was performed to refine the socio-cultural distance issues and their mitigation strategies. Finally, the extracted 28 mitigation strategies were classified into six categories: Cultural differences, Language differences, Lack of mutual understanding, Different terminology usage, Lack of business language skills, and No frequent feedback exchange.

In this study, a formative second order framework is proposed to identify the impact of mitigation strategies on socio-cultural distance issues. The qualitative analysis had been performed to evaluate the hypotheses of the proposed framework. As the mitigation strategies are repeating, a strong correlation exists between variables(r&gt;0.85). The existence of a strong correlation among more than two exogenous variables is called multicollinearity. Multicollinearity is a serious issue in the formative model [49]. There should be no intercorrelation between variables in the formative constructs. High collinearity between variables affects the significance of overall results [48]. Therefore, the primary conceptual framework was divided into six sub-frameworks to investigate the impact of mitigation strategies on their relevant issue. Furthermore, the Analytical Hierarchy Process (AHP) was applied to prioritize the mitigation strategies based on their significance.

The results and findings of the empirical analysis illustrated that MSCD has a significant role in measuring overall mitigation practices for Socio-Cultural distance for GSD. In [50], the authors suggested that conducting group exercises provide opportunities for team members to know about each other cultural norms. The authors of another study [35] highlight that providing cultural training to distributed team members and encouraging frequent visits among distributed sites helps to decrease cultural differences. The results of this study present that the MSCD has a negative impact on CD, which satisfy our proposed hypothesis H1. Our findings seconds the results of [34], that implementing MSCD helps to improve communication in GSD teams.

The MSLD assists in decreasing the LD issue among dispersed team members working in a GSD environment [38]. In recent studies [28], [36], the researchers discussed the influence of asynchronous communication and language tools. They argue that the usage of language tools has decreased the language differences in distributed team members. Several studies claim that communication becomes effective as the language difference becomes reduced between GSD teams. Our research results show that the MSLD has a negative impact on the LD, which satisfies our proposed hypothesis H2. The above-discussed result

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000032_2dc031ae8bdd873610c9ec4bedf6c6e5fa01347fffef5d84bbe904b48787e91a.png)

TABLE 15. Group judgment matrix for MSCD along with CW.

|        |      |      |      |      |      |      |      |      |      |   &#124; MSCD1 &#124; MSCD2 &#124; MSCD3 &#124; MSCD4 &#124; MSCD5 &#124; MSCD6 &#124; MSCD7 &#124; MSCD8 &#124; MSCD9 &#124; MSCD10 &#124; |   CW |
|--------|------|------|------|------|------|------|------|------|------|---------------------------------------------------------------------------------------------------------------------------------------------|------|
| MSCD1  | 1.00 | 0.67 | 0.76 | 1.31 | 0.90 | 0.78 | 2.53 | 2.12 | 0.62 |                                                                                                                                        1.50 | 0.11 |
| MSCD2  | 1.48 | 1.00 | 1.46 | 1.34 | 1.63 | 0.28 | 2.54 | 0.86 | 0.40 |                                                                                                                                        1.37 | 0.11 |
| MSCD3  | 1.31 | 0.68 | 1.00 | 0.60 | 0.93 | 1.37 | 0.60 | 1.31 | 2.37 |                                                                                                                                        1.91 | 0.10 |
| MSCD4  | 0.76 | 0.75 | 1.59 | 1.00 | 1.65 | 2.20 | 0.63 | 1.65 | 2.57 |                                                                                                                                        0.72 | 0.12 |
| MSCD5  | 1.12 | 0.61 | 1.07 | 0.58 | 1.00 | 0.65 | 1.53 | 2.08 | 1.68 |                                                                                                                                        1.97 | 0.10 |
| MSCD6  | 1.28 | 3.62 | 0.73 | 0.46 | 1.46 | 1.00 | 0.75 | 0.95 | 3.50 |                                                                                                                                        1.12 | 0.12 |
| MSCD7  | 0.40 | 0.39 | 1.68 | 1.58 | 0.66 | 1.27 | 1.00 | 0.77 | 0.58 |                                                                                                                                        1.63 | 0.09 |
| MSCD8  | 0.47 | 1.16 | 0.76 | 0.61 | 0.48 | 1.05 | 1.30 | 1.00 | 0.92 |                                                                                                                                        1.42 | 0.08 |
| MSCD9  | 1.62 | 2.50 | 0.42 | 0.39 | 0.60 | 0.29 | 1.73 | 1.08 | 1.00 |                                                                                                                                        0.83 | 0.09 |
| MSCD10 | 0.67 | 0.73 | 0.52 | 1.38 | 0.59 | 0.76 | 0.61 | 0.70 | 1.21 |                                                                                                                                        1.00 | 0.07 |

TABLE 16. Group judgment matrix for MSLD along with CW.

|       |      |                                                  |   MSLD1 MSLD2 MSLD3 MSLD4 |      |   CW |
|-------|------|--------------------------------------------------|---------------------------|------|------|
| MSLD1 | 1.00 | 1.33                                             |                      2.62 | 1.06 | 0.32 |
| MSLD2 | 0.75 | 1.00                                             |                      3.16 | 2.33 | 0.35 |
| MSLD3 | 0.38 | 0.32                                             |                      1.00 | 1.06 | 0.14 |
| MSLD4 | 0.94 | 0.43 Note: A max = 4.156, CI = 0.052, CR = 0.058 |                      0.94 | 1.00 | 0.19 |

TABLE 17. Group judgment matrix for MSLMU along with CW.

|        |      |   MSLMU1 &#124; MSLMU2 &#124; MSLMU3 &#124; MSLMU4 &#124; |      |      |   CW |
|--------|------|-----------------------------------------------------------|------|------|------|
| MSLMU1 | 1.00 |                                                      1.09 | 2.88 | 1.33 | 0.33 |
| MSLMU2 | 0.92 |                                                      1.00 | 2.20 | 2.52 | 0.35 |
| MSLMU3 | 0.35 |                                                      0.46 | 1.00 | 0.94 | 0.14 |
| MSLMU4 | 0.75 |                                                      0.40 | 1.06 | 1.00 | 0.18 |

TABLE 18. Group judgment matrix for MSDTU along with CW.

|        |   MSDTU1 MSDTU2 MSDTU3 MSDTU4 MSDTU5 CW |      |      |      |      |      |
|--------|-----------------------------------------|------|------|------|------|------|
| MSDTU1 |                                    1.00 | 0.75 | 2.53 | 1.38 | 3.00 | 0.27 |
| MSDTU2 |                                    1.34 | 1.00 | 2.20 | 2.76 | 3.24 | 0.34 |
| MSDTU3 |                                    0.40 | 0.43 | 1.00 | 1.08 | 0.74 | 0.12 |
| MSDTU4 |                                    0.72 | 0.36 | 0.93 | 1.00 | 1.05 | 0.14 |
| MSDTUS |                                    0.33 | 0.31 | 1.35 | 0.95 | 1.00 | 0.12 |

TABLE 19. Group judgment matrix for MSLOBLS along with CW.

|                                                     |   MSLOBLS1 &#124; MSLOBLS2 &#124; MSLOBLS3 &#124; |      |      |   CW |
|-----------------------------------------------------|---------------------------------------------------|------|------|------|
| MSLOBLS 1                                           |                                              1.00 | 1.96 | 2.61 | 0.52 |
| MSLOBLS2                                            |                                              0.51 | 1.00 | 2.36 | 0.32 |
| MSLOBLS3 Note: Amax = 3.022, CI = 0.011, CR = 0.019 |                                              0.38 | 0.40 | 1.00 | 0.16 |

highlights that GSD organizations must pay attention to MSLD to minimize the language barrier.

The author in [52] discussed that in the GSD environment, team members engaged from various cultural backgrounds with their individual views and thoughts. Mutual understanding among team members in GSD may suffer due to misinterpretation of communication and lack of knowledge sharing [37]. The authors in [34] emphasize that team-building exercises help to reduce the lack of mutual

TABLE 20. Group judgment matrix for MSNFFE along with CW.

|                                   | MSNFFE1                           | MSNFFE2                           | CW                                |
|-----------------------------------|-----------------------------------|-----------------------------------|-----------------------------------|
| MSNFFE1                           | 1.00                              | 2.10                              | 0.68                              |
| MSNFFE2                           | 0.475                             | 1.00                              | 0.32                              |
| Note: ›max = 2.0, CI = 0, CR = NA | Note: ›max = 2.0, CI = 0, CR = NA | Note: ›max = 2.0, CI = 0, CR = NA | Note: ›max = 2.0, CI = 0, CR = NA |

understanding among team members. The findings of this study depict that the MSLMU decreases the potential effect of LMU. Therefore, the proposed hypothesis H3 is significantly supported.

In GSD based environment, developers belong to different countries and have different working cultures. According to [32], different terminologies usage between GSD teams creates critical technical problems and inconsistencies in requirements. In [38], the authors argue that terminology issues can be decreased by developing a special terminology dictionary. Similarly, the findings of our study present that MSDTU negatively affects the DTU issue, supporting hypothesis H4.

According to [16], business language skills are required to make profitable business deals among globally dispersed teams. LOBLS creates many communication issues in the GSD environment. The results of this study present that the MSLOBLS negatively impacts LOBLS. So the proposed hypothesis H5 is supported in this study.

In recent studies [32], [39], the authors claimed that coordination among team members in a GSD environment does not work well when there is limited feedback from remote locations. Lack of frequent feedback leads to project failure. In [27], the authors discussed that groupware applications enhance the frequency of feedback exchange rate. Moreover, the authors in [28] argue that informal communication improves the frequency of feedback exchange between team members. This study's results show that MSNFFE negatively impacts NFFE. Therefore, the proposed hypothesis H6 is statistically satisfied.

Based on the above discussion, socio-cultural mitigation practices significantly impact the socio-cultural distance among team members in GSD. Therefore, hypothesis H7 is significant. Authors in different studies [32], [35], [50] second that mitigation strategies for socio-cultural distance issues facilitate the GSD organization to reduce the negative impact of socio-cultural distance issues and ultimately increase the success rate of software projects.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000033_3a18491602031f75ee5028b2e720197bd7fa67cdbfbdff88e25575fa48f7bbb1.png)

TABLE 21. AHP based ranking of mitigation strategies.

| Mitigation Strategy   |   Weights |   Ranks | Items             | Local Weight   |   Local Ranking | Global Weight   |   Global Ranking |
|-----------------------|-----------|---------|-------------------|----------------|-----------------|-----------------|------------------|
| MSCD                  |           |       2 | MSCD1             | 0.106          |               4 | 0.0243          |               16 |
| MSCD                  |           |       2 | MSCD2             | 0.110          |                 | 0.0254          |               15 |
| MSCD                  |           |       2 | MSCD3             | 0.104          |                 | 0.0239          |               18 |
| MSCD                  |      0.23 |       2 |                   | 0.120          |                 | 0.0277          |               14 |
| MSCD                  |           |       2 | MSCD5             | 0.104          |                 | 0.0237          |                  |
| MSCD                  |           |       2 | MSCD6             | 0.125          |                 | 0.0287          |                  |
| MSCD                  |           |       2 | MSCD7             | 0.091          |                 | 0.0208          |                  |
| MSCD                  |           |       2 | MSCD8             | 0.079          |                 | 0.0181          |                  |
| MSCD                  |           |       2 | MSCD9             | 0.089          |                 | 0.0204          |                  |
| MSCD                  |           |       2 | MSCD10            | 0.073          |                 | 0.0167          |                  |
| MSLD                  |      0.30 |         | MSLD1             | 0.323          |                 | 0.0969          |                  |
| MSLD                  |      0.30 |         | MSLD2             | 0.351          |                 | 0.1054          |                  |
| MSLD                  |      0.30 |         | MSLD3             | 0.138          |                 | 0.0413          |                  |
| MSLD                  |      0.30 |         | MSLD4             | 0.188          |                 | 0.0564          |                  |
| MSLMU                 |           |       4 | MSLMU1            | 0.334          |                 | 0.0400          |                  |
| MSLMU                 |      0.12 |       4 | MSLMU2            | 0.347          |                 | 0.0416          |                  |
| MSLMU                 |           |       4 | MSLMU3            | 0.143          |                 | 0.0172          |                  |
| MSLMU                 |           |       4 | MSLMU4            | 0.176          |               3 | 0.0212          |                  |
| MSDTU                 |           |       3 | MSDTUI            | 0.273          |                 | 0.0383          |               10 |
| MSDTU                 |      0.14 |       3 | MSDTU2            | 0.344          |                 | 0.0482          |                  |
| MSDTU                 |           |       3 | MSDTU3            | 0.123          |                 | 0.0172          |                  |
| MSDTU                 |           |       3 | MSDTU4            | 0.138          |                 | 0.0193          |                  |
|                       |           |         | MSDTUS            | 0.122          |                 | 0.0170          |               27 |
|                       |           |         | MSLOBLS1          | 0.517          |                 | 0.0568          |                  |
| MSLOBLS               |      0.11 |       5 | MSLOBLS2 MSLOBLS3 | 0.320 0.163    |                 | 0.0352 0.0180   |                  |
| MSNFFE                |      0.10 |       6 | MSNFFEI           | 0.678          |                 | 0.0678          |                  |
| MSNFFE                |      0.10 |       6 | MSNFFE2           | 0.322          |                 | 0.0322          |                  |

FIGURE 17. Taxonomy of mitigation strategies.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000034_a09c271f2de19bd4676f392dc30fc13590841edb6e8377438aa3f92adc65b970.png)

Furthermore, the identified mitigation strategies are prioritized by applying AHP. The prioritization procedure determines the local and global weights of mitigation strategies. The local weight illustrates the ranking of each mitigation strategy in its particular category, while the global ranking presents the overall priority of a certain strategy. Based on rank order, the practitioners can implement the most appropriate and relevant strategies for socio-cultural distance issues.

This study contributes to the existing literature by identifying and empirically evaluating the six socio-cultural distance issues and their twenty-eight mitigation strategies. Moreover, an AHP approach is applied to prioritize the significant mitigation strategies. This prioritization illustrates that out of twenty-eight mitigation strategies, seven are the most influential, which may help practitioners reduce project failure.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000035_8d232a3268fda50976219be01cf4e903fd486b7e8e28a4cffe75f3d95bc15583.png)

## VI. STUDY LIMITATIONS

Generally, all research studies have limitations. This study also has a few limitations. First, we cannot generalize the results of the study. However, as the survey participants worked in the GSD environment, i.e., on projects outsourced from foreign countries, similar results may be produced when a similar study is conducted in different countries. Secondly, this study was cross-sectional as in surveys, data was collected at a single point in time, which may cause issues in measuring changes in the population. However, before conducting a survey, the issues and their mitigation strategies were identified from the literature. During the analysis of data, it was observed that there was no significant difference between researchers and practitioners. Another built-in limitation of a survey is missing data due to respondent failure to complete the survey. To prevent it from happening, we make each question mandatory in the online survey form.

Last, we identified the issues and mitigation strategies from existing literature. The primary studies were selected from a few electronic databases to determine characteristics that may cause significant articles to be absent. As earlier research [30] has shown, it is not a systematic problem. Further, we have used google scholar also to identify the maximum relevant studies.

## VII. CONCLUSION AND FUTURE WORK

For the last two decades, GSD has been a common practice for software companies to reach the global market. However, it is reported that socio-cultural distance issues significantly reduce communication in GSD and cause project failure. This study extracts six socio-cultural distance issues and their relevant mitigation strategies from the existing literature through SLR. To empirically identified the role of issues and the significance of mitigation strategies, a conceptual framework has been proposed and evaluated through an online survey. The results of this study illustrate that all mitigation strategies can significantly reduce the negative impact on socio-cultural distance issues. Finally, an AHP approach was applied to prioritize the identified mitigation strategies to assist the SME's GSD-based organization focus on the most effective strategies. According to the results of the AHP approach, a language difference mitigation strategy is the most effective strategy. Other than this, cultural difference mitigation and different terminology mitigation strategies are also effective strategies. This study has theoretical and practical implications. This study enriches the body of knowledge by identifying all socio-cultural distance issues and their mitigation strategies. This may help practitioners reduce the potential effect of socio-cultural distance issues faced by distributed team members working in a GSD

environment. Therefore, this study's findings may help practitioners increase the project's success.

In future there is a need to conduct similar studies in different countries to apply the results of this study to a broader context. In addition, the researchers may identify more mitigation strategies from GSD-based organizations through interviews. It would be helpful for GSD-based organizations to overcome the socio-cultural distance issues.

Furthermore, future researchers may conduct similar studies for large-size GSD-based organizations. Its benefits will be two folded. On the one hand, it would help the practitioners of large-size GSD-based organizations to overcome the socio-cultural distance issues; on the other hand, it would be helpful to do a comparative analysis of issues and mitigation strategies of SMEs and large size GSDbased organizations.

In this study, only AHP is used for prioritization. While in the future, the Fuzzy Analytic Hierarchy Process can be used to prioritize the mitigation strategies for socio-cultural distance issues. Moreover, common mitigation strategies for geographical, temporal, and socio-cultural distance issues will be needed to identify and prioritize. The practitioners may adopt a common mitigation strategy which is more convenient to implement than individual strategies for all the communication issues of GSD, as mentioned above.

## APPENDIX

The below link is the main questionnaire that we adapted to validate the extracted mitigation strategies for the sociocultural distance issues: https://drive.google.com/file/d/ 1cIyHwYeI0e3Ag3EmlPIiXV8RhqMLpPtP/view?usp= sharing

## ACKNOWLEDGMENT

The authors would like to thank the Qatar National Library for providing all the necessary support and open-access funding to conduct this research work.

## REFERENCES

- [1] A. A. Zafar, S. Saif, M. Khan, J. Iqbal, A. Akhunzada, A. Wadood, A. Al-Mogren, and A. Alamri, ''Taxonomy of factors causing integration failure during global software development,'' IEEE Access, vol. 6, pp. 22228-22239, 2018.
- [2] P. Kaur and S. Sharma, ''Agile Software Development in global software engineering,'' Int. J. Comput. Appl., vol. 97, no. 4, pp. 39-43, 2014.
- [3] M. A. Shah, R. Hashim, A. A. Shah, and U. F. Khattak, ''Communication management guidelines for software organizations in Pakistan with clients from Afghanistan,'' IOP Conf. Ser., Mater. Sci. Eng., vol. 160, no. 1, pp. 1-6, 2016.
- [4] A. Y. Gheni, Y. Y. Jusoh, M. A. Jabar, and N. M. Ali, ''Factors affecting global virtual teams' performance in software projects,'' J. Theor. Appl. Inf. Technol., vol. 92, no. 1, pp. 90-97, 2016.
- [5] A. Ali Khan, S. Basri, and F.-E.-A. Fazal-e-Amin, ''A survey based study on factors effecting communication in GSD,'' Res. J. Appl. Sci., Eng. Technol., vol. 7, no. 7, pp. 1309-1317, Feb. 2014.
- [6] Y. I. Alzoubi, A. Q. Gill, and A. Al-Ani, ''Empirical studies of geographically distributed agile development communication challenges: A systematic review,'' Inf. Manage., vol. 53, no. 1, pp. 22-37, Jan. 2016.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000036_3a18491602031f75ee5028b2e720197bd7fa67cdbfbdff88e25575fa48f7bbb1.png)

- [7] M. Schneider. (Jul. 11, 2018). Costs of Poor Communication Reach $37 Billion. Avoid Disconnects by Implementing These 2 Things. Inc.com. Accessed: Mar. 6, 2021. [Online]. Available: https://www.Inc. com/michael-schneider/the-extrovert-vs-introvert-dynamic-could-becosting-your-organization-millions-heres-how-to-bridge-communicationgap.html
- [8] H. Khalid, ''Root causes for the failure of communication in GSD,'' J. Inf. Technol. Softw. Eng., vol. 7, no. 3, pp. 1-8, 2017.
- [9] M. Shameem, C. Kumar, and B. Chandra, ''Communication related issues in GSD: An exploratory study,'' in Proc. 9th Int. Conf. Softw., Knowl., Inf. Manage. Appl. (SKIMA), Dec. 2015, pp. 1-5.
- [10] B. Ulziit, Z. A. Warraich, C. Gencel, and K. Petersen, ''A conceptual framework of challenges and solutions for managing global software maintenance,'' J. Softw., Evol. Process, vol. 27, no. 10, pp. 763-792, Oct. 2015.
- [11] S. U. Haq, M. Raza, A. Zia, andM. N. A. Khan, ''Issues in global software development: A critical review,'' J. Softw. Eng. Appl., vol. 4, no. 10, pp. 590-595, 2011.
- [12] V. Casey, ''Imparting the importance of culture to global software development,'' ACM Inroads, vol. 1, no. 3, pp. 51-57, Sep. 2010.
- [13] O. Tufekci, S. Cetin, and A. Arifoglu, ''Proposing a federated approach to global software development,'' in Proc. 4th Int. Conf. Digit. Soc., Feb. 2010, pp. 150-157.
- [14] J. Noll, S. Beecham, and I. Richardson, ''Global Software Development and collaboration,'' ACM Inroads, vol. 1, no. 3, pp. 66-78, 2010.
- [15] Y. I. Alzoubi, A. Q. Gill, and A. Al-Ani, ''Distributed agile development communication: An agile architecture driven framework,'' J. Softw., vol. 10, no. 6, pp. 681-694, Jun. 2015.
- [16] G. Ammad, U. I. Janjua, T. M. Madni, M. F. Cheema, and A. R. Shahid, ''An empirical study to investigate the impact of communication issues in GSD in Pakistan's IT Industry,'' IEEE Access, vol. 7, pp. 171648-171672, 2019.
- [17] M. J. Monasor, A. Vizcaíno, and M. Piattini, ''Cultural and linguistic problems in GSD: A simulator to train engineers in these issues,'' J. Softw., Evol. Process, vol. 24, no. 6, pp. 707-717, Oct. 2012.
- [18] N. Ka e nat, U. I. Janjua, and T. M. Madni, ''Geographical distance issues and their mitigation strategies in GSD: A systematic literature review towards conceptual framework,'' in Proc. 4th Int. Conf. Comput. Inf. Sci. (ICCIS), Nov. 2021, pp. 1-6.
- [19] A. Al-Zaidi andM. R. Qureshi, ''Global software development geographical distance communication challenges,'' Int. Arab J. Inf. Technol., vol. 14, no. 2, pp. 215-222, 2017.
- [20] A. A. Khan, J. Keung, S. Hussain, and K. E. Bennin, ''Effects of geographical, socio-cultural and temporal distances on communication in global software development during requirements change managementA pilot study,'' in Proc. 10th Int. Conf. Eval. Novel Approaches Softw. Eng., Apr. 2015, pp. 159-168.
- [21] A. Nguyen-Duc, D. S. Cruzes, and R. Conradi, ''The impact of global dispersion on coordination, team performance and software quality-A systematic literature review,'' Inf. Softw. Technol., vol. 57, pp. 277-294, Jan. 2015.
- [22] D. Florin, O. Dumitru, and M. Gabriela, ''Issues and strategy for agile global software development adoption,'' in Proc. World Multiconf. Appl. Econ., Bus. Develop., 2011, pp. 37-42.
- [23] R. Anwar, M. Rehman, K. S. Wang, and M. A. Hashmani, ''Systematic literature review of knowledge sharing barriers and facilitators in global software development organizations using concept maps,'' IEEE Access, vol. 7, pp. 24231-24247, 2019.
- [24] M. A. Akbar, A. Alsanad, S. Mahmood, A. A. Alsanad, and A. Gumaei, ''A systematic study to improve the requirements engineering process in the domain of global software development,'' IEEE Access, vol. 8, pp. 53374-53393, 2020.
- [25] Y. I. Alzoubi and A. Q. Gill, ''Agile global software development communication challenges: A systematic review,'' in Proc. Pacific Asia Conf. Inf. Syst., 2014, pp. 1-15.
- [26] Y. H. Shah, M. Raza, and S. Ulhaq, ''Communication issues in GSD,'' Int. J. Adv. Sci. Technol., vol. 40, pp. 69-76, Mar. 2012.
- [27] I. H. D. F. Junior, R. R. D. Azevedo, H. P. D.Moura, andD. S. M. D. Silva, ''Elicitation of communication inherent risks in distributed software development,'' in Proc. IEEE 7th Int. Conf. Global Softw. Eng. Workshops, Aug. 2012, pp. 37-42.
- [28] A. Iqbal and S. S. Abbas, ''Communication risks and best practices in global software development,'' M.S. thesis, Blekinge Inst. Technol., Sweden, Stockholm, Sweden, Jun. 2011.
- [29] G. Kiely, T. Butler, and P. Finnegan, ''Coordinating global virtual teams: Building theory from a case study of software development,'' in Proc. Int. Conf. Adv. Inf. Syst. Eng., 2010, pp. 281-295.
- [30] H. U. Rahman, M. Raza, P. Afsar, and H. U. Khan, ''Empirical investigation of influencing factors regarding offshore outsourcing decision of application maintenance,'' IEEE Access, vol. 9, pp. 58589-58608, 2021, doi: 10.1109/access.2021.3073315.
- [31] A. ur Rahman, U. I. Janjua, T. M. Madni, I. Kazim, M. Yaseen, and I. ur Rahman, ''The temporal distance issues and their mitigation strategies in (GSD): A systematic literature review,'' in Proc. 4th Int. Conf. Comput. Inf. Sci. (ICCIS), Nov. 2021, pp. 01-06.
- [32] Y. Y. Jusoh, R. N. H. Nor, B. A. Mahmood, M. T. Wafeeq, M. A. Ali, and M. N. B. Jusoh, ''Communication management in global software development projects,'' in Proc. 4th Int. Conf. Inf. Retr. Knowl. Manage. (CAMP), Mar. 2018, pp. 1-7.
- [33] H. A. He and E. M. Huang, ''A qualitative study of workplace intercultural communication tensions in dyadic face-to-face and computermediated interactions,'' in Proc. Conf. Designing Interact. Syst., Jun. 2014, pp. 415-424.
- [34] I. Nurdiani, R. Jabangwe, D. Smite, and D. Damian, ''Risk identification and risk mitigation instruments for global software development: Systematic review and survey results,'' in Proc. IEEE 6th Int. Conf. Global Softw. Eng. Workshop, Aug. 2011, pp. 36-41.
- [35] M. Marinho, A. Luna, and S. Beecham, ''Global software development: Practices for cultural differences,'' in Proc. Int. Conf. Product-Focused Softw. Process Improvement, 2018, pp. 299-317.
- [36] R. Jabangwe and I. Nurdiani, ''Global software development challenges and mitigation strategies a systematic review and survey results,'' Ph.D. dissertation, Blekinge Inst. Technol., Stockholm, Sweden, 2010, pp. 1-117.
- [37] T. Kamal, Q. Zhang, M. A. Akbar, M. Shafiq, A. Gumaei, and A. Alsanad, ''Identification and prioritization of agile requirements change management success factors in the domain of global software development,'' IEEE Access, vol. 8, pp. 44714-44726, 2020.
- [38] A. Abid, ''Mitigation of socio-culture distance risks during communication in GSD projects,'' Researchgate, pp. 1-6, Apr. 2016.
- [39] M. N. Acharya and N. Aslam, ''Coordination in global software development challenges, associated threats, and mitigating practices,'' Ph.D. dissertation, 2012, pp. 1-114.
- [40] H. Farooq, U. I. Janjua, T.M.Madni, A.Waheed,M. Zareei, andF. Alanazi, ''Identification and analysis of factors influencing turnover intention of Pakistan IT professionals: An empirical study,'' IEEE Access, vol. 10, pp. 64234-64256, 2022.
- [41] T. Raz and E. Michael, ''Use and benefits of tools for project risk management,'' Int. J. Project Manage., vol. 19, no. 1, pp. 9-17, Jan. 2001.
- [42] T. L. Saaty, ''Analytic network process,'' in Encyclopedia of Operations Research and Management Science, 2013, pp. 64-72.
- [43] M. Shameem, R. R. Kumar, C. Kumar, B. Chandra, and A. A. Khan, ''Prioritizing challenges of agile process in distributed software development environment using analytic hierarchy process,'' J. Softw., Evol. Process, vol. 30, no. 11, Nov. 2018, Art. no. e1979.
- [44] E. Albayrak and Y. C. Erensal, ''Using analytic hierarchy process (AHP) to improve human performance: An application of multiple criteria decision making problem,'' J. Intell. Manuf., vol. 15, no. 4, pp. 491-503, Aug. 2004.
- [45] M. A. Akbar, A. A. Khan, A. W. Khan, and S. Mahmood, ''Requirement change management challenges in GSD: An analytical hierarchy process approach,'' J. Software: Evol. Process, vol. 32, no. 7, Jul. 2020, Art. no. e2246.
- [46] N. Ahmad and P. Laplante, ''Software project management tools: Making a practical decision using AHP,'' in Proc. 30th Annu. IEEE/NASA Softw. Eng. Workshop, Apr. 2006, pp. 76-84.
- [47] O. U. Akaa, A. Abu, M. Spearpoint, and S. Giovinazzi, ''A group-AHP decision analysis for the selection of applied fire protection to steel structures,'' Fire Saf. J., vol. 86, pp. 95-105, Nov. 2016.
- [48] Statistics Solutions. N.D. Pearson's Correlation Coefficient Statistics Solutions. Accessed: Apr. 26, 2022. [Online]. Available: https://www. statisticssolutions.com/free-resources/directory-of-statisticalanalyses/pearsons-correlation-coefficient/
- [49] A. ur Rahman, ''The impact of mitigation strategies on geographical distance issues in GSD: An empirical evaluation,'' KIET J. Comput. Inf. Sci., vol. 5, no. 2, 2022.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000037_2dc031ae8bdd873610c9ec4bedf6c6e5fa01347fffef5d84bbe904b48787e91a.png)

- [50] J. Nicolás, J. M. C. De Gea, B. Nicolás, J. L. FernáNdez-Alemán, and A. Toval, ''On the risks and safeguards for requirements engineering in global software development: Systematic literature review and quantitative assessment,'' IEEE Access, vol. 6, pp. 59628-59656, 2018.
- [51] I. Ghani, A. Lim, M. Hasnain, andM. I. Babar, ''Challenges in distributed agile software development environment: A systematic literature review,'' KSII Trans. Internet Inf. Syst., vol. 13, no. 9, pp. 1-17, 2019.
- [52] A. A. Khan, S. Basri, and P. D. D. Dominc, ''A proposed framework for communication risks during RCM in GSD,'' Proc. Social Behav. Sci., vol. 129, pp. 496-503, May 2014.
- [53] N. K. Kamaruddin, N. H. Arshad, and A. Mohamed, ''Chaos issues on communication in agile global software development,'' in Proc. IEEE Bus., Eng. Ind. Appl. Colloq. (BEIAC), Apr. 2012, pp. 394-398.
- [54] M. A. Babar and C. Lescher, ''Global software engineering: Identifying challenges is important and providing solutions is even better,'' Inf. Softw. Technol., vol. 56, no. 1, pp. 1-5, Jan. 2014.
- [55] S. Deshpande, I. Richardson, V. Casey, and S. Beecham, ''Culture in global software development-A weakness or strength?'' in Proc. 5th IEEE Int. Conf. Global Softw. Eng., Aug. 2010, pp. 67-76.
- [56] A. A. Khan, S. Basri, and P. D. D. Dominic, ''Communication risks in GSD during RCM: Results from SLR,'' in Proc. Int. Conf. Comput. Inf. Sci. (ICCOINS), Jun. 2014, pp. 1-6.
- [57] T. Jaanu, M. Paasivaara, and C. Lassenius, ''Effects of four distances on communication processes in global software projects,'' in Proc. ACMIEEE Int. Symp. Empirical Softw. Eng. Meas., Sep. 2012, pp. 231-234.
- [58] C. Ebert, M. Kuhrmann, and R. Prikladnicki, ''Global software engineering: An industry perspective,'' IEEE Softw., vol. 33, no. 1, pp. 105-108, Jan. 2016.
- [59] D. A. Khan, S. U. Khan, and M. Niazi, ''Communication and coordination challenges mitigation in offshore software development outsourcing relationships: Findings from systematic literature review,'' in Proc. 10th Int. Conf. Softw. Eng. (ICSEA), 2015.
- [60] J. Portillo-Rodriguez, A. Vizcaino, C. Ebert, and M. Piattini, ''Tools to support global software development processes: A survey,'' in Proc. 5th IEEE Int. Conf. Global Softw. Eng., Aug. 2010, pp. 13-22.
- [61] S. Wu, ''Overview of communication in global software development process,'' in Proc. IEEE Int. Conf. Service Oper. Logistics, Informat., Jul. 2012, pp. 474-478.
- [62] M. Niazi, S. Mahmood, M. Alshayeb, M. R. Riaz, K. Faisal, N. Cerpa, S. U. Khan, and I. Richardson, ''Challenges of project management in global software development: A client-vendor analysis,'' Inf. Softw. Technol., vol. 80, pp. 1-19, Dec. 2016.
- [63] A. Owens, ''A case study of cross cultural communication issues for Filipino call centre staff and their Australian customers,'' in Proc. IEEE Int. Prof. Commun. Conf., Jul. 2008, pp. 1-10.
- [64] E. Diel, S. Marczak, and D. S. Cruzes, ''Communication challenges and strategies in distributed DevOps,'' in Proc. IEEE 11th Int. Conf. Global Softw. Eng. (ICGSE), Aug. 2016, pp. 24-28.
- [65] S. Beecham, J. Noll, and I. Richardson, ''Using agile practices to solve global software development problems-A case study,'' in Proc. IEEE Int. Conf. Global Softw. Eng. Workshops, Aug. 2014, pp. 5-10.
- [66] M. Nordio, H. C. Estler, B. Meyer, J. Tschannen, C. Ghezzi, and E. D. Nitto, ''How do distribution and time zones affect software development? A case study on communication,'' in Proc. IEEE 6th Int. Conf. Global Softw. Eng., Aug. 2011, pp. 176-184.
- [67] S. U. Haq, ''The context of global software development: Challenges, best practices and benefits,'' Inf. Manage. Bus. Rev., vol. 3, no. 4, pp. 193-197, Oct. 2011.
- [68] S. Nidhra, M. Yanamadala, W. Afzal, and R. Torkar, ''Knowledge transfer challenges and mitigation strategies in global software development-A systematic literature review and industrial validation,'' Int. J. Inf. Manage., vol. 33, no. 2, pp. 333-355, Apr. 2013.
- [69] S. R. Zaidi, S. Imtiaz, and S. A. Zaidi, ''Cultural distance-Validation of cultural distance parameters from the global software industry of Pakistan,'' Int. J. Modern Res. Manage., vol. 1, no. 1, pp. 34-41, 2017.
- [70] H. Holmstrom, E. Conchuir, P. Agerfalk, and B. Fitzgerald, ''Global software development challenges: A case study on temporal, geographical and socio-cultural distance,'' in Proc. IEEE Int. Conf. Global Softw. Eng. (ICGSE), Oct. 2006, pp. 3-11.
- [71] P. J. Ågerfalk, B. Fitzgerald, H. Holmström, B. Lings, B. Lundell, and E. Ó. Conchúir, ''A framework for considering opportunities and threats in distributed software development,'' in Proc. Int. Workshop Distrib. Softw. Develop., 2005, pp. 47-61.
- [72] M. W. Bhatti and A. Ahsan, ''Effective communication among globally distributed software development teams,'' J. Global Inf. Manage., vol. 25, no. 3, pp. 40-62, Jul. 2017.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000038_fa987d73f2adecb5b67a71edf8ac708e91459beb2989fdebc70dbe837b6c9953.png)

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000039_bbab08ed32cb2b4567f8480db1f83aa27ff7dbb62aa8331d652f2cf1025d4f54.png)

IMRAN JAVED received the master's degree in software engineering from COMSATS University Islamabad, Islamabad, Pakistan. His research interests include but are not limited to global software development, project management, software engineering, and AI.

UZAIR IQBAL JANJUA received the Ph.D. degree in information technology from Universiti Teknologi PETRONAS, Malaysia. He is currently an Assistant Professor in computer science with COMSATS University Islamabad, Islamabad, Pakistan. His total experience of software industry and academia is of more than 12 years. He is also a PI and a Co-PI of a few funded projects. His research has appeared in several reputable international venues. He is also serving as the

referee for numerous prestigious journals. His research interests include but are not limited to software engineering, project management, grounded theory, research methodology, and AI and VR.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000040_710c9d9f17303c01f94a9bab13d4774e87ab4aee23e437c41d7a9d0f05ba7384.png)

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000041_5c735b4d0121a0a0b7c769022849aab8c1e238011d8ac96e8d37978415c8389d.png)

SHAFI'I MUHAMMAD ABDULHAMID is currently an Assistant Professor with the Department of Information Technology, Community College of Qatar. His research interests include soft computing, machine learning, fog computing, and cloud computing security.

TAHIR MUSTAFA MADNI received the M.S. degree in interactive system engineering from the Royal Institute of Technology KTH, Stockholm, Sweden, and the Ph.D. degree from Universiti Teknologi PETRONAS, Malaysia. He is currently an Assistant Professor with the Department of Computer Science, COMSATS University Islamabad (CUI), Pakistan. The title of research was ''Design and Evaluation of ContentOrientation Techniques for Medical Applications

Using Multi-Touch Tabletop Displays.'' His research interests include interactive systems, medical image analysis, ubiquitous computing, and multimodal interfaces.

![Image](Javed%20et%20al.%20-%202023%20-%20The%20Impact%20of%20Mitigation%20Strategies%20for%20Socio-Cultural%20Distance%20Issues%20in%20GSD%20An%20Empirical%20Study_artifacts/image_000042_4e68b971133ee0a279a6e70db965f314e2f1604d3dd553e5283849c30f13642c.png)

ADNAN AKHUNZADA (Senior Member, IEEE) is currently a cybersecurity specialist and a consultant with extensive industrial experience and knowledge. He has over a decade of professional research and development experience with a proven track record of high-impact published research and innovations, such as U.S. patents, design and development of commercial cybersecurity products, and frameworks. He has advised some of largest companies in the world, assuring

security on multi-million projects. He has served in several industrial and academic positions with leading players in cyber security. His expertise lies in designing novel SIEM systems, IDS, IPS, threat intelligence platforms, secure protocols, AI for cybersecurity, secure future internet, adversarial and privacy preserving machine learning, and QoS/QoE of emerging computational and communication networks.

000
