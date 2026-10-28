---
title: "Systematic Literature Review of Software Estimation in Global Software Development"
source: "references/classified/Kasastra et al. - 2024 - Systematic Literature Review of Software Estimation in Global Software Development.pdf"
type: "paper"
pages: 6
converter: "docling, ocr=regions"
converted: "2026-10-27"
---

# Systematic Literature Review of Software Estimation in Global Software Development

1 st Arifia Kasastra Department of Electrical and Information Engineering Universitas Gadjah Mada Yogyakarta, Indonesia arifiakasastrar@mail.ugm.ac.id

2 nd Ridi Ferdiana Department of Electrical and Information Engineering Universitas Gadjah Mada Yogyakarta, Indonesia ridi@ugm.ac.id

3 rd Syukron Abu Ishaq Alfarozi Department of Electrical and Information Engineering Universitas Gadjah Mada Yogyakarta, Indonesia syukron.abu@ugm.ac.id

Abstract-Software development is always characterized by certain parameters. In the context of Global Software Development (GSD), one of the key challenges for software developers is predicting the development effort of a software system based on developer details, size, complexity, and other measures. When development teams are spread apart, it presents a number of challenges. Communication and coordination become more complex, leading to hidden costs associated with managing software development across different locations. Hence, the software estimation models used for co-located software development are not suitable for estimation in GSD. Software estimation in GSD has become a crucial area of research. This paper presents the findings of a systematic literature review on software estimation in the context of GSD, with the aim of providing researchers and practitioners with a comprehensive understanding of the current state of the art in this area. Over the last decade, only a handful of researchers have devoted their attention to estimating efforts in GSD. The results show that estimation methods in GSD have not been widely explored. The COCOMO-II method is the most widely adapted method for GSD, and Time Zone is the most agreed Cost Driver for GSD.

Keywords- Software Estimation, Global Software Development, Systematic Literature Review

## I. INTRODUCTION

Developing software in a highly global environment is undeniably a dominant trend in the software industry [1]; this managing setting of the software project is called Global Software Development (GSD). The term GSD refers to any aspect of software engineering that requires collaboration among teams located in various places (spread by significant distances [2] or expand to new frontiers beyond national boundaries [3]). This paves the way for digital services worldwide. However, many people are unaware that most of the software we use today is the product of extensive collaboration between project managers, architects, analysts, developers, testers, and others across the world [4].

The global distribution of software projects significantly influences both the quality of software products and the processes involved in software project management. Managing software in distributed environments presents considerable challenges [5]. The primary challenges of GSD include dealing with different time zones, languages, and cultural differences, which make communication and coordination much more difficult [6], [7]. These challenges could lead to the failure of software development projects due to a combination of poor risk management and unfavorable ecosystem conditions [8]. However, GSD also encourages organizations to utilize it for several reasons: (i) labor's minimal cost, (ii) international talent access, (iii) reduction of product cycle time, and (iv) innovation opportunities [6], [9]. Even though GSD has its own challenges, there are no defined standard methods for carrying out Software Estimation [10].

Many systematic literature reviews (SLRs) have been conducted on GSD. Dilani et al. [11] identified the importance of effort estimation and compared similar methods. Britto et al. [12] presented and identified the latest methods until 2014 with only 5 papers that were relevant, but then mentioned the different papers on each approach. In the same year, Bajta et al. [13] brought a systematic mapping of the software estimation but didn't extract the metric used for performance evaluation. The latest SLR came from Ahmed et al. [14] in 2023, which identified only the methods and cost drivers used in GSD. Therefore, an update of the SLR is necessary as new studies are available and their inclusion may impact the current conclusions [15].

This paper aims to identify the existing methods and all related parts used in GSD. To determine the current research literature gap, a thorough study was conducted. The paper is structured as follows: The review method is described in section II. The systematic literature review's results are presented in Section III, the conclusion in Section IV, the discussion in Section V, and the suggested future actions are discussed in Section V.

## II. REVIEW METHODOLOGY

The review process was carried out according to the Systematic Literature Review (SLR) Method defined by Kitchenham [16]. We define research methods as well as research questions, data sources, and main methods for conducting the review, as the summary is shown in Fig. 1 Below.

FIG. 1. STUDY SELECTION PROCESS

![Image](Kasastra%20et%20al.%20-%202024%20-%20Systematic%20Literature%20Review%20of%20Software%20Estimation%20in%20Global%20Software%20Development_artifacts/image_000000_ab6b1dd93d0550191be1b07af823bec30e2bb106f42631fb806881e937a20b5e.png)

### A. Research Question

Research questions are crucial in deciding on search strategies, data extraction methods, and analytical methods while performing a systematic literature review. The research questions were constructed using the Population, Intervention, Comparison, Outcome, and Context, also known as PICOC criteria [17]. The PICOC is as follows:

- Population(P): Global Software Development Projects.
- Intervention(I): Effort Estimation Methods
- Comparison(C): Not Applicable
- Outcome(O): Insight from Software Estimation Methods.
- Context(C): Global Software Development Environment

Therefore, the formed research questions are:

1. What insight and findings does the existing research reveal about the method of software estimation in Global Software Development?

### B. Data Sources and Search Procedure

Several reputable electronic libraries, including Springer Link, IEEE Xplore, Science Direct, ACM Digital Library, and Scopus, were used as data sources. The strategy for searching includes the keywords that are relevant to our research.

The search string in this study used in the automatic search: ("software estimation" OR "cost estimation") AND ("global software development" OR "distributed software development" OR "distributed teams" OR "virtual teams" OR "global teams" OR "gsd project").

Because this study focuses on searching software estimation in Global or Distributed development, the use of these words is crucial to filter related papers. The results of the search procedure narrow the search to 1653 papers.

### C. Inclusion and Exclusion Process

Criteria for Inclusion and exclusion have been created to filter the relevance and useful information properly and which ones will not be used after the search process is complete of the existing literature. The Papers are checked for the given criteria:

## Inclusion:

1. Articles from Conferences and Journals,
2. Article in which the title or abstract includes (or is similar to) the Search String,
3. Article that has been published from 2001 to 2024.

## Exclusion:

1. Duplicate article,
2. Article that the full-text is not available,
3. Article in which the domain is Software Estimation but not Global Software Development related.

Upon consideration, the starting year was set to 2001 because that is the year when the term "GSD" was coined [3], thus encompassing all existing software evaluation methods. The results of this stage are 30 papers as primary studies.

### D. Quality Assessment

Although the papers were evaluated by qualified researchers directly associated with reputable publications and conferences and taken from quality databases. To ensure its quality, several Quality Assessments have been implemented to support the Research Questions, which are:

1. Are the aims of the research clearly stated?
2. Are the paper's descriptions of the applied techniques clearly stated?
3. Is the result clearly explained and discussed?

Unfortunately, this stage filtered most of the papers, resulting in 10 papers that met these qualities.

### E. Backward and Forward Snowballing

In this stage, the paper's references and the electronic library's citations are used to find additional studies relevant to the search's purpose. After conducting a quality assessment, Backward and Forward Snowballing was performed in this study. This process is carried out iteratively, which means that the identified references and citations are reintroduced into all stages of the selection process.

The remaining studies are snowballed until no new references are found. In this process, we found another 3 papers that were relevant to our reviews. Therefore, the total number of papers is 13, which will be discussed further below.

### F. Data Extraction

Eight important properties of information, which make this SLR different compared to the latest SLRs by Ahmed [14], were considered when determining the data extraction process to answer the defined research question. The following four properties are considered for extraction:

- 1) Publication Year
- 2) Research Approach
- 3) Method Approach
- 4) Contribution Type
- 5) Size Metric
- 6) Project Dataset
- 7) Cost Driver
- 8) Evaluation Metric

## III. RESULTS OF THE SYSTEMATIC LITERATURE REVIEW

The results of the review are stated in the form of answers to research questions.

### A. The Existing Methods (RQ1)

### 1) Publication Year

TABLE I presents the number of published research papers regarding the estimated GSD range publication efforts from 2004 to 2024, reflecting ongoing progress in this field. The observed chronological dispersion underscores the identification of either burgeoning methodologies designed to enhance the precision of estimations and navigate the intrinsic complexities of global software projects or methodologies that are deemed excessively challenging and uncertain, rendering them unfavourable.

### 2) Research Approach

We identified that there are only 2 research methodologies that are employed across various studies: experiments, and surveys, as summarized in TABLE II.

TABLE I Publication Year

| #                   | 2006   | 2007   |   2008 | 2009   | 2010   |   2011 | 2012   | 2013   | 2014   | 2015   | 2016   |   …. | 2021   | 2024   |   # |
|---------------------|--------|--------|--------|--------|--------|--------|--------|--------|--------|--------|--------|------|--------|--------|-----|
| Springer Link       |        |        |        |        |        |        |        |        | [18]   |        |        |      |        |        |   1 |
| ACM Digital Library | [19]   |        |        |        |        |        |        |        |        |        | [20]   |      |        |        |   2 |
| IEEE Xplore         |        | [21]   |        | [22]   | [23]   |        | [24]   | [25]   | [26]   | [27]   | [28]   |      | [29]   |        |   9 |
| Science Direct      |        |        |        |        |        |        |        |        |        |        |        |      |        |        |   0 |
| Scopus              |        |        |        |        |        |        |        |        |        |        |        |      |        | [30]   |   1 |
| Total               | 1      | 1      |      0 | 1      | 1      |      0 | 1      | 1      | 2      | 1      | 2      |    0 | 1      | 1      |  13 |

While most of the studies conduct experiments, two of them [29], [30] uniquely combined empirical analysis with surveys, collecting comprehensive data and validating the results from industry professionals through questionnaires. These diverse methodologies highlight the importance of robust experimental design and comprehensive data collection, ensuring the proposed models and frameworks are reliable and applicable to real-world GSD scenarios.

### 3) Various Methods

Our systematic literature review of GSD software estimation methods reveals a diverse range of approaches, including hybrid, algorithmic, non-algorithmic, and calibrated techniques, see TABLE III. While some papers use a single model, there's also a study that uses a hybrid model. Hybrid models, such as the one combining COCOMO II and Artificial Neural Networks (ANN) [30], leverage both algorithmic and machine learning strengths to enhance cost estimation accuracy. Algorithmic models, like the amplified COCOMO-II [29] and Scheduling-Based Estimation (SBE) models [28], incorporate GSD-specific factors to improve reliability. Non-algorithmic methods, such as Case-Based Reasoning (CBR) [26], [27], use historical data to find similar past projects for better early-stage estimations. Calibrated techniques [20], which adjust existing models like COCOMO II and SLIM to reflect GSD characteristics, significantly enhance predictive capabilities.

Additionally, studies incorporating machine learning models, such as Linear Regression (LR) and Artificial Neural Networks (ANN) [18], or Regression Tree (RT) and ANN[24] provide robust tools for cost and duration estimation in distributed projects. A significant number of studies employed algorithmic methods, with the COCOMOII model being particularly prominent. For instance, one study [29] enhanced the traditional COCOMO-II by integrating additional GSD-specific cost drivers, while [19], [21], [22], [23] adapted it for modified and parametric cost modeling. There's also one study that focused on the Use Case Point (UCP) [25] Model tailored for global team environments. These varied methods collectively address the unique challenges of GSD, advancing the accuracy and reliability of software estimations.

### 4) Contribution Type

The contribution types, as in the TABLE IV, play a crucial role in understanding how each study adds to the body of knowledge and practice [31]. The reviewed papers highlight significant advancements in these areas. Most of the papers contribute to a new model for estimating, while others calibrate a specific part or propose a bigger area with a framework.

### 5) Size Metric

Size metrics are essential for accurate and reliable estimations [32]. As in TABLE V Lines of Code (LoC) is the most commonly used metrics, providing standardized measures of software size and complexity. Then, function points (FP) are used to quantify the functionality delivered to the user, in contrast to LoC, which measures the software's size based on the number of lines written. Studies like the hybrid model combining COCOMO II and ANN and the CBR model leverage these metrics to capture different software functionality and complexity aspects. Additionally, Scale Factors (SF) are used alongside these metrics to adjust estimates based on project attributes, enhancing the accuracy of models like COCOMO-II. Use Case Point (UCP) is used as a specific size metric by its model. While there's one paper [19] not mentioning the size metric, the integration of these mentioned size metrics allows for consistent and reliable comparisons across projects, facilitating better planning and resource allocation in GSD environments.

### 6) Project Dataset

Current research highlights several datasets utilized to validate and refine estimation models; see TABLE VI. Studies leverage both specific industrial datasets and public repositories, such as the NASA 93 dataset, which provides extensive historical project data for testing hybrid models. The ISBSG dataset is commonly used by studies that utilize CBR models due to its comprehensive repository of global project data. Industrial datasets obtained through surveys and questionnaires offer real-world project details crucial for models like the amplified COCOMO-II and SBE models. These datasets are refined through rigorous data preparation processes to ensure accuracy and relevance, as seen in studies employing either LR or ANN frameworks.

However, in one study [21], dummy data is used to illustrate the application of a parametric cost modeling approach, highlighting the flexibility of their model in various GSD scenarios. And there's one study [25] that didn't mention the data used as it is still in the modeling phase. The studies achieve robust validation by integrating these varied datasets, ensuring their models' accuracy and reliability in real-world GSD scenarios.

### 7) Cost Driver

Choosing the wrong attributes could result in a negative result in estimation accuracy [33]. Various attributes were identified throughout the study that are critical to accurately estimating effort in a distributed environment. Studies identified attributes, as in TABLE VII, such as language differences, cultural differences, time zone differences, geographic distance, communication, and project management effort, highlighting their importance in managing distributed teams. Other significant attributes include client involvement, competence level, team trust, and vendor selection, which are essential for projects involving multiple stakeholders.

Additionally, specific studies focus on attributes like geographical, temporal, and socio-cultural differences, emphasizing the need to address scheduling and coordination challenges. Attributes such as project type, business unit, project difficulty, and domain are also relevant for understanding project distribution and complexity in a global context. It is important to note that some papers do not explicitly state whether the attributes are solely for GSD or part of a broader dataset. Overall, these selected attributes underscore the importance of communication, coordination, cultural, and temporal factors to enhance the accuracy and reliability of software estimations in GSD projects.

### 8) Evaluation Metric

While an estimation method cannot be evaluated without using appropriate metrics to measure its accuracy [34], evaluation metrics in software development effort estimation have not been discussed much in the last few years [35]. Studies commonly state that Mean Relative Error (MRE), Mean Magnitude of Relative Error (MMRE), and Mean Squared Error (MSE) is used to measure how closely estimated values match actual project data. For example, the hybrid model combining COCOMO II and ANN uses these metrics to validate its cost estimation accuracy. Other studies, like the SBE model, use deviation to quantify differences between estimated and actual efforts, addressing the unique challenges of GSD.

Additionally, some models incorporate expert opinions to ensure practical applicability and industry relevance. Metrics like Prediction at level 25 (PRED(25)) are also utilized to evaluate early-stage estimation accuracy, particularly in CBR models. However, not only do some studies not mention the nominal value of accuracy, but also some do not even mention the evaluation metrics used.

Nevertheless, these evaluations metrics are essential for refining estimation techniques and improving predictive accuracy in global software development's complex and distributed environment. See TABLE VIII.

## IV. DISCUSSION

The review revealed that hybrid models, such as the combination of COCOMO II and Artificial Neural Networks [30], leverage both algorithmic and empirical data-driven approaches, providing enhanced accuracy by utilizing historical data and machine learning patterns. Algorithmic models like the amplified COCOMO-II [29] and scheduling-based models [28] incorporate GSD-specific factors such as client involvement, cultural differences, and scheduling complexities to better reflect the unique characteristics of global projects. Non-algorithmic methods, such as analogy-based reasoning [27], utilize historical project data for early-stage estimations, offering a practical approach to estimating effort by finding similarities with past projects.

The review also highlighted the importance of calibrated techniques [20], which adjust existing parametric models like COCOMO II and SLIM to fit GSD project characteristics better, significantly enhancing predictive capabilities. Various datasets were used to validate these models, including public repositories like NASA 93 and ISBSG, as well as specific industrial datasets obtained through questionnaires and surveys. Although COCOMO-II based estimation is a widely used method, no method is perfect without shortcomings. Several studies have shown that COCOMO-II has weaknesses that affect its accuracy due to the complexity of the model and the need for detailed input data [36], [37], [38].

Performance evaluation metrics were crucial in assessing the accuracy and reliability of the software. Key attributes identified across the studies include language and cultural differences, time zone differences, geographic distance, communication, project management effort, team trust, process model, requirement legibility, competence level, team size, client involvement, and vendor selection. These attributes address the complexities of managing distributed teams and varying working conditions across regions, emphasizing the need to consider communication, coordination, cultural, and temporal factors in software estimation models.

The results also highlight the critical role of Lines of Code (LoC) and Function Points (FP) as the most commonly used size metrics in software estimation for GSD. LoC is widely adopted due to its straightforward approach in quantifying the size and complexity of software based on the number of lines written. This metric provides a standardized measure that facilitates easy comparison across different projects. However, LoC primarily captures the physical size of the code, which may not fully represent the software's functionality. In contrast, Function Points (FP) offer a more user-centered perspective by quantifying the functionality delivered to the user, focusing on the software's ability to meet user requirements rather than just its size. This approach is particularly valuable in GSD projects, where user requirements can vary significantly across different regions and cultures.

Moreover, choosing the wrong attributes can negatively impact estimation accuracy [33], highlighting the need for careful selection of attributes like language differences, cultural differences, time zone differences, geographic distance, and communication, all of which are crucial for managing distributed teams. Additionally, attributes such as client involvement, competence level, team trust, vendor selection, and project-specific factors like project type, business unit, and project difficulty are essential for understanding project distribution and complexity in a global context. These selected attributes underscore the importance of considering communication, coordination, cultural, and temporal factors to enhance the accuracy and reliability of software estimations in GSD projects.

## V. CONCLUSION

We have presented an objective and focused systematic literature review on estimating efforts for global software development. This paper aims to present the current state of the art on software estimation in the context of GSD to inform researchers and practitioners. It is widely recognized that the software estimation approaches identified are wellestablished within similar project contexts. The key distinction lies in the cost drivers employed. Due to the absence of a standard software estimation approach, assessing the accuracy of the observed approaches is challenging, as not all studies utilize the same accuracy metrics. This systematic literature review (SLR) identifies several cost drivers, with the majority of primary research highlighting those associated with cultural, language, and time zone variances. These factors directly impact globally executed software projects, rendering their fulfillment more complex. The primary studies selected show that studies related to Software Estimation in the GSD field mostly use algorithmic models, like COCOMO-II. However, even though there is a machine learning approach, it only appears within a framework or a hybrid method, not an independent method.

In conclusion, the systematic literature review underscores the importance of integrating various methodologies and key attributes to develop robust and accurate software estimation models for GSD. By addressing the specific challenges of global software projects, these models and techniques contribute to better planning, resource allocation, and overall project management in distributed environments.

TABLE II RESEARCH APPROACH

| Research Approach   | Literature                                                                   |
|---------------------|------------------------------------------------------------------------------|
| Experiment          | [18], [19], [20], [21], [22], [23], [24], [25], [26], [27], [28], [29], [30] |
| Survey              | [29], [30]                                                                   |

TABLE III VARIOUS METHOD

| Method Name                | Literature                                     |
|----------------------------|------------------------------------------------|
| COCOMO-II based model      | [19], [20], [21], [22], [23], [28], [29], [30] |
| SLIM                       | [20], [22], [23], [28]                         |
| Artificial Neural Networks | [18], [24], [30]                               |
| Case-based Reasoning       | [24], [26], [27]                               |
| Scheduling-based           | [20], [28]                                     |
| Linear Regression          | [18]                                           |
| Use-case Point Model       | [25]                                           |

TABLE IV CONTRIBUTION TYPE

| Contribution Type   | Literature                                                 |
|---------------------|------------------------------------------------------------|
| Model               | [19], [21], [23], [24], [25], [26], [27], [28], [29], [30] |
| Technique           | [20], [22]                                                 |
| Framework           | [18]                                                       |

TABLE V SIZE METRIC

| Metric Name    | Literature                                                       |
|----------------|------------------------------------------------------------------|
| Line of Code   | [18], [20], [21], [22], [23], [24], [26], [27], [28], [29], [30] |
| Function Point | [18], [20], [27], [30]                                           |
| Scale Factor   | [28], [29], [30]                                                 |
| Use-case Point | [25]                                                             |
| Not Mentioned  | [19]                                                             |

TABLE VI PROJECT DATASET

| Dataset            | Literature                                     |
|--------------------|------------------------------------------------|
| Industrial Dataset | [18], [19], [20], [23], [24], [26], [28], [29] |
| NASA 93 Dataset    | [22], [24], [30]                               |
| ISBGSG Dataset     | [20], [27]                                     |
| Dummy              | [21]                                           |
| Not Mentioned      | [25]                                           |

TABLE VII SELECTED ATTRIBUTE

| Attribute Name                                                                                                          | Literature                               |
|-------------------------------------------------------------------------------------------------------------------------|------------------------------------------|
| Time Zone                                                                                                               | [20], [22], [23], [26], [28], [29], [30] |
| Language, Cultural                                                                                                      | [20], [22], [28], [30]                   |
| Process compliance, Communication, Geographic distance, Team trust, Process model, Competence level, Client involvement | [29], [30]                               |
| Shared resources, Development productivity, Travel cost, Task Allocation, Work pressure, Delay response                 | [30]                                     |
| Client Involvement, Competence Level, Team trust, Process Model, Process Maturity, Process Compliance                   | [29]                                     |
| How Methodology Acquired, Adjusted Function Points, Adjusted Elapsed Time                                               | [27]                                     |
| Project type, Project Business Unit, Project difficulty                                                                 | [18]                                     |
| Outsourcing Experience, Outsourcer's Fit, Project Management, Team Spirit                                               | [20]                                     |
| Overlaps of working time, Asynchronous communication, Remote infrastructure, Contract negotiation                       | [19]                                     |
| Personnel factors, Local Currencies Rate Labor calendars, Labor categories                                              | [21]                                     |
| Team size, Software complexity, Intensity, Fragmentation, Computer platform, Concurrency, Site characteristics          | [24]                                     |
| Work Dispersion, Range of Parallel-Sequential Work Handover, Team Culture, etc.                                         | [26]                                     |
| Global team trust, Global team composition, Culture value                                                               | [25]                                     |
| Delay in Response, Unavailability of Concerned, Personal Trust                                                          | [23]                                     |

TABLE VIII EVALUATION METRIC

| Metric Name                       | Literature                   |
|-----------------------------------|------------------------------|
| Mean Magnitude of Relative Error  | [18], [22], [24], [27], [30] |
| Mean Relative Error               | [26], [27], [29], [30]       |
| Deviation/Comparative             | [18], [20], [23], [28]       |
| Prediction at level 25 (PRED(25)) | [18], [27]                   |
| Mean Squared Error                | [30]                         |
| Expert Opinion                    | [29]                         |
| Mean Absolute Error               | [22]                         |
| Not Mentioned                     | [19], [21], [25]             |

VI. FUTURE ACTION

The Software Estimation domain is not only a technical domain but also a business domain; expanding the current search to include grey literature may significantly increase the number of methods covered and thus improve understanding of the current state of practice. Future research should continue to refine these models and explore new approaches to enhance the predictive accuracy and practical applicability of software estimation in GSD. Future SLR could include a multivocal literature study to enhance the results of this review. According to [39], there may be a lack of SLR results in the substantial published research.

## REFERENCES

- [1] S. Yasser Chadli, A. Idri, J. Nicolás Ros, J. Luis Fernández-Alemán, J. M. Carrillo de Gea, and A. Toval, "Software project management tools in global software development: a systematic mapping study", doi: 10.1186/s40064-016-3670-7.
- [2] P. S. Taylor, D. Greer, P. Sage, G. Coleman, K. McDaid, and F. Keenan, "Do agile GSD experience reports help the practitioner?," 2006. doi: 10.1145/1138506.1138526.
- [4] A. Trendowicz and R. Jeff, "Software Project Effort Estimation Foundations and Best Practice Guidelines for Success."
- [5] J. M. Carrillo de Gea, J. Nicolás, J. L. Fernández-Alemán, A. Toval, and A. Idri, "Are the expected benefits of requirements reuse hampered by distance? An experiment," Springerplus, vol. 5, no. 1, p. 2097, Dec. 2016, doi: 10.1186/s40064-016-3782-0.
- [6] E. Ó. Conchúir, H. Holmström, P. J. Ågerfalk, and B. Fitzgerald, "Exploring the Assumed Benefits of Global Software Development," 2006.
- [8] A. Alami, "Why Do Information Technology Projects Fail?," Procedia Comput Sci, vol. 100, pp. 62-71, 2016, doi: 10.1016/j.procs.2016.09.124.
- [9] E. Ó. Conchuir, P. J. Ågerfalk, H. H. Olsson, and B. Fitzgerald, "Global software development: Where are the benefits?," Commun ACM, vol. 52, no. 8, 2009, doi: 10.1145/1536616.1536648.
- [10] R. Sangwan, M. Bass, N. Mullick, D. J. Paulish, and J. Kazmeier, Global Software Development Handbook. Auerbach Publications, 2006. doi: 10.1201/9781420013856.
- [11] D. Wickramaarachchi and R. Lai, "Effort estimation in global software development - a systematic review," Computer Science and Information Systems, vol. 14, no. 2, pp. 393-421, Jun. 2017, doi: 10.2298/CSIS160229007W.
- [12] R. Britto, V. Freitas, E. Mendes, and M. Usman, "Effort estimation in global software development: A systematic literature review," in Proceedings - 2014 IEEE 9th International Conference on Global Software Engineering, ICGSE 2014, Institute of Electrical and Electronics Engineers Inc., Oct. 2014, pp. 135-144. doi: 10.1109/ICGSE.2014.11.
- [13] M. El Bajta, A. Idri, J. Luis Fernández-Alemán, J. N. Ros, and A. Toval, "Software Cost Estimation for Global Software Development A Systematic Map and Review Study."
- [14] M. Ahmed, N. Ibrahim, W. Nisar, and A. Ahmed, "Systematic literature review on global software development based software cost estimation models and cost drivers," Indonesian Journal of Electrical Engineering and Computer Science, vol. 32, no. 3, pp. 1485-1494, 2023, doi: 10.11591/ijeecs.v32.i3.pp1485-1494.
- [15] E. Mendes, C. Wohlin, K. Felizardo, and M. Kalinowski, "When to update systematic literature reviews in software engineering," Journal of Systems and Software, vol. 167, p. 110607, Sep. 2020, doi: 10.1016/j.jss.2020.110607.
- [16] B. A. Kitchenham and S. Charters, "Guidelines for performing Systematic Literature Reviews in Software Engineering," no. EBSE 2007-001, Oct. 2007.
- [17] M. Petticrew and H. Roberts, Systematic Reviews in the Social Sciences: A Practical Guide. 2008. doi: 10.1002/9780470754887.
- [18] S. Laqrichi, F. Marmier, and D. Gourc, "Software cost and duration estimation based on distributed project data: A general framework," in Proceedings of the I-ESA Conferences, vol. 7, Springer International Publishing, 2014, pp. 213-224. doi: 10.1007/978-3-31904948-9\_18.
- [19] P. Keil, D. J. Paulish, and R. S. Sangwan, "Cost estimation for global software development," in Proceedings of the 2006 international workshop on Economics driven software engineering research, New York, NY, USA: ACM, May 2006, pp. 7-10. doi: 10.1145/1139113.1139117.
- [20] S. Ramacharan and K. Venu Gopala Rao, "Software effort estimation of GSD Projects Using Calibrated parametric estimation models," in ACM International Conference Proceeding Series, Association for Computing Machinery, Mar. 2016. doi: 10.1145/2905055.2905177.
- [21] Q. Wang, D. Pfahl, D. M. Raffo, and R. Madachy, "Distributed Global Development Parametric Cost Modeling," 2007.
- [22] M. El Bajta, A. Idri, J. N. Ros, J. L. Fernandez-Aleman, and A. Toval, "Estimation of Costs and Time for the Development of Distributed Software," 2017, pp. 25-42. doi: 10.1007/978-3-319-54325-3\_2.
- [23] M. Muhairat, S. Aldaajeh, and R. E. Al-Qutaish, "The Impact of Global Software Development Factors on Effort Estimation Methods," European Journal of Scientific Research, vol. 46, no. 2, pp. 221-232, 2010.
- [24] M. Humayun and C. Gang, "Estimating Effort in Global Software Development Projects Using Machine Learning Techniques," International Journal of Information and Education Technology, pp. 208-211, 2012, doi: 10.7763/IJIET.2012.V2.111.
- [25] M. Azzeh, "Software cost estimation based on use case points for global software development," in 2013 5th International Conference on Computer Science and Information Technology, IEEE, Mar. 2013, pp. 214-218. doi: 10.1109/CSIT.2013.6588782.
- [26] N. Ramasubbu and R. K. Balan, "Overcoming the challenges in cost estimation for distributed software projects," in 2012 34th International Conference on Software Engineering (ICSE), IEEE, Jun. 2012, pp. 91-101. doi: 10.1109/ICSE.2012.6227203.
- [27] M. El Bajta, "Analogy-based software development effort estimation in global software development," in Proceedings - 2015 IEEE 10th International Conference on Global Software Engineering Workshops, ICGSEW 2015, Institute of Electrical and Electronics Engineers Inc., Aug. 2015, pp. 51-54. doi: 10.1109/ICGSEW.2015.19.
- [28] S. Ramacharan and K. V. G. Rao, "Scheduling based cost estimation model: An effective empirical approach for GSD project," in 2016 Thirteenth International Conference on Wireless and Optical Communications Networks (WOCN), IEEE, Jul. 2016, pp. 1-5. doi: 10.1109/WOCN.2016.7759881.
- [29] J. A. Khan, S. U. R. Khan, T. A. Khan, and I. U. R. Khan, "An Amplified COCOMO-II Based Cost Estimation Model in Global Software Development Context," IEEE Access, vol. 9, pp. 8860288620, 2021, doi: 10.1109/ACCESS.2021.3089870.
- [30] M. Ahmed et al., "A Hybrid Model for Improving Software Cost Estimation in Global Software Development," Computers, Materials and Continua, vol. 78, no. 1, pp. 1399-1422, 2024, doi: 10.32604/cmc.2023.046648.
- [31] B. T. Adler, L. de Alfaro, I. Pye, and V. Raman, "Measuring author contributions to the Wikipedia," in Proceedings of the 4th International Symposium on Wikis, New York, NY, USA: ACM, Sep. 2008, pp. 1-10. doi: 10.1145/1822258.1822279.
- [32] M. Ronchetti, G. Succi, W. Pedrycz, and B. Russo, "Early estimation of software size in object-oriented environments a case study in a CMM level 3 software firm," Inf Sci (N Y), vol. 176, no. 5, pp. 475489, Mar. 2006, doi: 10.1016/j.ins.2004.08.012.
- [33] E. Khatibi and V. Khatibi Bardsiri, "Model to estimate the software development effort based on in-depth analysis of project attributes," IET Software, vol. 9, no. 4, pp. 109-118, Aug. 2015, doi: 10.1049/ietsen.2014.0169.
- [34] X. R. Li and Z. Zhao, "Evaluation of Estimation Algorithms Part I: Incomprehensive Measures of Performance."
- [35] Y. Swandari, R. Ferdiana, and A. E. Permanasari, "Research Trends in Software Development Effort Estimation", doi: 10.1109/EECSI59885.2023.10295716.
- [36] I. Attarzadeh and S. H. Ow, "Improving estimation accuracy of the COCOMO II using an adaptive fuzzy logic model," IEEE International Conference on Fuzzy Systems, pp. 2458-2464, 2011, doi: 10.1109/FUZZY.2011.6007471.
- [37] W. D. Sunindyo and C. Rudiyanto, "Improvement of COCOMO II Model to Increase the Accuracy of Effort Estimation," Proceedings of the International Conference on Electrical Engineering and Informatics, vol. 2019-July, pp. 140-145, Jul. 2019, doi: 10.1109/ICEEI47359.2019.8988909.
- [38] Y. Amelia Effendi, R. Sarno, and J. Prasetyo, "Implementation of Bat Algorithm for COCOMO II Optimization," Proceedings - 2018 International Seminar on Application for Technology of Information and Communication: Creative Technology for Human Life, iSemantic 2018, pp. 441-446, Nov. 2018, doi: 10.1109/ISEMANTIC.2018.8549699.
- [39] V. Garousi, M. Felderer, and M. v. Mäntylä, "The need for multivocal literature reviews in software engineering: Complementing systematic literature reviews with grey literature," in ACM International Conference Proceeding Series, Association for Computing Machinery, Jun. 2016. doi: 10.1145/2915970.2916008.
