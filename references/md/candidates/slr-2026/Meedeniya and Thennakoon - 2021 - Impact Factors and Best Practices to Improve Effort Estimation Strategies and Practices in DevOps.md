---
title: "Impact Factors and Best Practices to Improve Effort Estimation Strategies and Practices in DevOps"
source: "references/candidates/slr-2026/Meedeniya and Thennakoon - 2021 - Impact Factors and Best Practices to Improve Effort Estimation Strategies and Practices in DevOps.pdf"
type: "paper"
pages: 7
converter: "docling, ocr=regions"
converted: "2026-11-02"
---

# Impact Factors and Best Practices to Improve Effort Estimation Strategies and Practices in DevOps

Dulani Meedeniya Department of Computer Science and Engineering, University of Moratuwa Sri Lanka

dulanim@cse.mrt.ac.lk

## ABSTRACT

Effort estimation plays an important role in the software development process by supporting the decision-making process for the stakeholders. DevOps has become a widely used software engineering practice with the collaboration of the development and operational teams. This paper addresses the factors that affect the effort estimation strategies and practices in DevOps based software development in Sri Lanka. This study explains the research approach, generation of the conceptual model and the quantitative data analysis process in detail. A survey is conducted among the software professionals who are working in DevOps-based software development in the Sri Lanka IT industry and a detailed data analysis is performed using statistical techniques to identify the reliability, correlation and significance of the considered factors. With an extensive analysis the independent variables namely, exploration, communication, and technology stack are identified as highly impacted factors to the effort estimation in DevOps-based software development. We also provide recommendations for the effort estimation strategies and practices; hence the managerial decision can be made for the improvements of the development process.

## CCS CONCEPTS

· Software and its engineering; · Software creation and management; · Software development process management;

## KEYWORDS

Effort Estimation, DevOps, Best Practices, Managerial decisions

## ACM Reference Format:

Dulani Meedeniya and Harshanika Thennakoon. 2021. Impact Factors and Best Practices to Improve Effort Estimation Strategies and Practices in DevOps. In 2021 The 11th International Conference on Information Communication and Management (ICICM 2021), August 12-14, 2021, Tokyo, Japan. ACM, New York, NY, USA, 7 pages. https://doi.org/10.1145/3484399.3484401

## 1 INTRODUCTION

At present, software application development is one of the fastestgrowing industries in the world. With the growth of technology,

Permission to make digital or hard copies of all or part of this work for personal or classroom use is granted without fee provided that copies are not made or distributed for profit or commercial advantage and that copies bear this notice and the full citation on the first page. Copyrights for components of this work owned by others than ACM must be honored. Abstracting with credit is permitted. To copy otherwise, or republish, to post on servers or to redistribute to lists, requires prior specific permission and/or a fee. Request permissions from permissions@acm.org.

© 2021 Association for Computing Machinery.

Harshanika Thennakoon Department of Computer Science and Engineering, University of Moratuwa, Sri Lanka harshanika.18@cse.mrt.ac.lk

people are highly dependent on software applications for their daily routines and all the domains are beneficial from software products. Generally, a software product should deliver on time within the budget by fulfilling the requirements of the stakeholders. However, on-time delivery fails in many situations due to issues such as unplanned tasks and associated dependabilities. This motivates the research on well-defined strategies to estimate the effort accurately in the software development life cycle (SDLC). Development effort is one of the significant segments of software costs, time-line, and typically the most moving exertion to anticipate [1]. These effort estimation strategies and practices depend on different factors such as the software process, technologies, organization culture. Effort estimation methods can lead to overestimation or underestimation situations, which affects negatively the development process. Thus, it is significant to define well-defined guidelines and recommendations for the software effort estimation practices [2]. This may lead to benefits such as on-time project delivery, customer satisfaction, employee performance improvements and reduce associated costs.

The DevOps based software development is based on the collaborative effort of the development and operations teams. The process aims to fulfil stakeholder satisfaction through continuous integration and continuous delivery [3][4]. Therefore, it is important to estimate the effort using well-defined strategies and practices in a DevOps environment. This study addresses the influencing factors of the effort estimation in DevOps-based software development projects. As the main contribution, we propose a set of best practices and recommendations for the effort estimation strategies to support managerial decisions for the process improvements.

## 2 RESEARCHBACKGROUND

### 2.1 Overview of DevOps based Software Development

DevOps based software development is considered as a reliable software development practice that supports to deliver quality products by adapting to frequent changes of the stakeholders [5]. During the DevOps process, the stages of planning, coding, building and testing are done by the development team and the stages of releasing, deploying, operating and monitoring are done by the operations team [6-8]. The collaboration between the development and operational teams works towards the continuous integration and continuous delivery (CICD) process [4, 9]. This helps to avoid the associated risk and increase the productivity of the software product. The continuous development is supported by source-code management tools and build automation tools [10][11]. The continuous testing phase identifies the errors and flaws in the application and supported by the test automation tools [4, 12]. The continuous delivery phase supports the identification of the possible flaws by deploying in the real environment [7]. Continuous monitoring is also important to keep the application executes as expected [13]. Therefore, continuous integration is the core module in the DevOps process, that gets frequent source code commits [6, 9]. This is supported by tools such as Jenkins. It is important to identify the impact of each of the changes in the software artefacts and trace the affected artefacts and resolve the inconsistencies for the correct functioning of the application [8, 10].

Moreover, different roles are engaged in this process and differed from the organization's environment and its requirements. For example, the DevOps engineer coordinates the human resources by managing the automation, version control, configuration, and systemmaintenance [14]. Some of the other roles include release manager, automation expert, developer and quality assurance engineer [15]. Thus, the DevOps process is a collaboration of many tasks and personnel sharing responsibilities in different effort levels [16]. Currently, 300 and over IT (Information Technology) and BPM (Business Process Management) companies in different scales are operating in Sri Lanka. With the growth of these companies, it is important to identify the best practices and have well-defined guidelines for the effort estimation strategies in the software development process with DevOps practice.

### 2.2 Effort Estimation in DevOps practice

2.2.1 Overview of Effort Estimation Strategies and Practices. Several categorical types have been defined for the effort estimation strategies in the literature based on the project and organization type. Traditionally, effort estimation methods are categorized into two approaches, namely model-based and expert-based, where the predictions are made based on the previous data and human expertise, respectively [17]. Later, the effort estimation strategy types were defined as expert-based, algorithmic-based and artificial intelligence-based [18]. These methodologies face challenges such as scalability, characteristics and expert knowledge [19]. Moreover, the theoretical concepts such as COCOMO (Constructive Cost Model) model may not fully comply with some of the practical scenarios [20]. Thus, there is a deviation between the theoretical aspects of the effort estimation strategies and practical considerations in effort estimation [18]. The adjustments made for the theoretical concepts are considered as the effort estimation practices. Several studies have defined best practices based on the process. In early research in 2006, [17], made suggestions to expert-based methods such as evaluating the estimation accuracies, using previous task data, justify and validate the estimations. Moreover, recommendations have made for model-based estimations practices such as reusing regression parameters, local calibration, and variable selections [21].

2.2.2 Measurements in DevOps. Considering the effort estimation in DevOps, different factors affect the phases of the DevOps process as follows. These factors support the delivery of efficient and effective solution with the allocated resources and budget.

- Collaboration is a high-level priority practice that requires active participation, shared responsibilities and knowledge sharing [22]. The factors communication, co-operation, culture, and collaboration affect the effort estimation process

because the existing gaps lead to competition, team conflict, inordinate delays, and inefficiency of software systems.

- Organizational culture drives software delivery and organizational performance [23]. The employee attitude and job satisfaction support interactive collaboration, risk level acceptability and adaptability [24].
- Socio-technical aspects help to build confidence among the team. Proper technology, supportive tools and service agreements bridge the effective communication among the stakeholders [25].
- External pressure occurs due to market conditions and external change requests, thus, the effort required for the CICD in the DevOps pipeline [16].
- Monitoring and automation provide feedback to the developers to assess and refactor the product [26]. Thus, it is important to trace the activities during the execution of a software application [27].

### 2.3 Related Studies

We have identified the main factors and sub-factors after an extensive literature survey and preliminary interviews with the DevOps professionals as listed below. Each subfactor has an identifier within the main category and referred to the related work shown in Table 1

- Collaboration: (1). Poor communication, (2). Natural communication
- Organization Culture: (1). Organization silos, (2). Empathy, (3). Inadequate test environment, (4). Information flow
- Socio-Technical: (1). Technology stack, (2). Skill and experience, (3). Knowledge sharing, (4). Critical importance of other tasks, (5). IT Operation not involved in RS
- External Pressure: (1). Client expectation, (2). Client Responsiveness, (3). Client's software usage
- Automation: (1). Deployment process, (2). Infrastructure as Code

Table 1 summarizes the factors considered by the related studies. Here, the grouping with multiple factors indicated within the brackets, state the factor identifier in each category. Accordingly, we have identified the factors communication, measurements, monitoring, technology-stack, knowledge sharing, skills and experience, deployment process play an important role in the effort estimation strategies and practices.

## 3 METHODOLOGY

### 3.1 Research Approach

This study aims to recommend best practices for effort estimation strategies and practices in DevOps based software development companies in Sri Lanka. Figure 1 shows the high-level mapping diagram of the research statement, objectives and main processing tasks.

We describe our study descriptively by expanding the knowledge on the existing issues via the data collection process, statistical validation and address the aspects of the research subject. This study follows a quantitative research approach and Figure 2 shows the followed tasks. First, we identified the problem and defined the objectives, then explored the related literature to identify the gaps between the theory and practice of effort estimation strategies and practices in DevOps based software development. With the identified factors that affect the effort estimation process, we conducted a series of interviews with 25 DevOps professionals as the secondary research instrument, to narrow the scope of factors by selecting the most influencing set of independent variables in the real environment. This interview consists of 10 questions and the job roles of the participants were selected to get an equal distribution for an unbiased response.

Table 1: Factors considered in related studies

| Related study   | Collaboration   | Monitoring   | Measurements   | Organizational Culture   | Socio- Technical   | External Pressure   | Automation   |
|-----------------|-----------------|--------------|----------------|--------------------------|--------------------|---------------------|--------------|
| [3]             | X(1)            | X            | X              | X(1,2,3,4)               | X(1,2,3,5)         | X(2,3)              | X(1,2)       |
| [11]            | X(1)            |              | X              | X(2)                     | X(1,2,3)           | X (3)               | X (1)        |
| [16]            | X(2)            | X            |                | X(1)                     | X(2)               |                     | X (1)        |
| [22]            | X(2)            | X            | X              | X(1,3)                   | X(1,2,3,4)         | X (1)               | X (1)        |
| [23]            | X(1)            |              | X              | X(1,3)                   | X(1)               |                     | X (1)        |
| [24]            | X(1,2)          |              | X              | X(1,2,4)                 | X(1,2,3)           | X(1,2,3)            | X(1,2)       |
| [26]            | X(2)            | X            | X              | X(1)                     | X(2,3)             | X(1,2)              | X(1,2)       |
| [28]            | X(2)            | X            | X              | X(1,4)                   | X(1,2,3,5)         |                     | X(1,2)       |
| [29]            | X(2)            |              |                | X(1,3,4)                 | X(1,4,5)           | X(1,2,3)            | X (1)        |
| [30]            | X(1,2)          | X            |                | X(1,3,4)                 | X(1,2,3,4)         | X (1,2)             | X (1)        |

Figure 2: Research Approach

![Image](Meedeniya%20and%20Thennakoon%20-%202021%20-%20Impact%20Factors%20and%20Best%20Practices%20to%20Improve%20Effort%20Estimation%20Strategies%20and%20Practices%20in%20DevOps_artifacts/image_000000_1d4870928f50a3dcb422a017ee44e7d7ae6ce15a441e0c2954e031af1c7b891e.png)

The questionnaire is one of the generally utilized methods to gather legitimate and consistent data in particular sociology research [31]. We have defined the conceptual model with the identified variables and defined the hypotheses. We have built the "Fivepoint Likert" scale-based research questionnaire to suppress all the relationships and areas between the independent and dependent variables. Next, we conducted a pilot survey and used the Cronbach's Alpha correlation technique to refine the questions based on their reliability and validity. Since we follow a quantitative approach, the survey questionnaire is with a close-ended question are defined to produce quantifiable data. Thus, the final questionnaire consists of 10 demographic questions to understand the user background, 30 Likert scale questions to gather data for the hypotheses testing based on the considered variables and two open-ended questions to support recommendations [32]. The survey was shared among over 350 DevOps based software professionals in the IT Industry of Sri Lanka, as the main research instrument. During the data analysis process, Pearson Correlation and ANOVA test are used to measure the strength of the linear association between the independent and dependent variables and the significance of the results, respectively. After deciding the hypotheses that have been accepted, we proposed a set of suggestions to practice during the effort estimation phase in the DevOps environment IT industry of the Sri Lankan. Although this study is based in Sri Lanka, the provided recommendations can be generalized with slight customizations.

### 3.2 Conceptual Model

A conceptual model clarifies the progressing sequence of the components and provides the design for the research problem exploration [40]. The relationships between the dependent factor with the independent factors according to the given application domain, have described in the conceptual framework from the statistical point of view. Based on the literature given in Table 1, 19 independent DevOps-based effort estimation factors were identified. Those are poor communication, natural communication, measurements, monitoring, organization silos, information flow in the organization, unsatisfactory test environment, technology stack, skilled and experience, empathy, knowledge sharing, programming language, the importance of the other tasks, customer expectation, customer usage of the software, responsiveness to customer needs, deployment process, infrastructure as code, IT operations not involved in requirement specification tasks. Accordingly, we have selected the most important 7 factors based on the literature and the preliminary interview responses. Each of these main variables includes sub-factors as given in Table 1. Here, "effort estimation practices in DevOps-based software development" is considered as the dependent variable. The independent variables are listed as follows.

- Communication: important to coordinate the tasks in a highly collaborative DevOps practice.
- Measurements: best match to represent the success of the software development.
- Monitoring: use for the CICD process.
- Technology Stack: directly involved in the performance of the software process.
- Skill and Experience: impact the effort required to complete a project.
- Knowledge Sharing: among the team for effective product development.
- Deployment Process: frequency of product release with the pipeline.

We defined hypothesis H1 and the corresponding null hypothesis H0, for each of the independent variables be i ∈ n; n={poor communication, measurements, monitoring, technology stack, knowledge sharing, skills and experience, deployment process} such that;

Hi1: There is a relationship between the independent variable i and effort estimation practices in DevOps.

Hi0: There is no relationship between the independent variable i and effort estimation practices in DevOps.

## 4 DATAANALYSIS

### 4.1 Data Source

The population of the data is referred to as a set of individuals or objects with the same characteristics that the researcher is interested in [34]. According to a survey conducted in 2019, [35], ICT companies have become the dominant employer with a share of 65.5% of the workforce of 146089. The ICT workforce composite of the several job categories like "Software Engineers", "Quality Assurance Engineers", "Business Analytics", "Project Managers" and "System Administrators/Engineers", and "Database Administrators" with 39%, 15%,6%, 4%, 5%, and 4%. of the workforce respectively. In this study, we considered the above job roles from the DevOps based software companies in Sri Lanka. In addition, there are 66% of the employees are involved in the DevOps practice among the entire workforce in the software companies in Sri Lanka [36]. Thus, we have derived the population size of this study as 47.049, by multiplying the entire ICT workforce by the percentage of DevOps workforce and the percentage summations of each of the considered job role. We have derived the sample size as 380 with a confidence level (3.841) and an error margin of 0.5 using Equation 1, Where s is the sample size, x 2 is the table value of chi-square for 1 degree of freedom at the desired confidence level (3.841), N is the population size, P is the population proportion (assumed to be .50 since this would provide the maximum sample size), d is the degree of accuracy expressed as a proportion (0.05) [31].

<!-- formula-not-decoded -->

### 4.2 Testing Results

Before applying the statistical testing for the descriptive analysis, we have performed data cleaning to resolve missing values and remove outliers to get a consistent set of sample data. According to the demographic question analysis, the user base consists of 57% married, 65% of 2-6 years of working experience, equal distribution of the job roles, 73% of degree level or above educational qualifications, 54% of working in companies with more than 100 employees, 91% product-based companies from the sample of 380 users. First, we applied Cronbach's alpha reliability test to calculate the internal consistency that determines the steadiness of a set of questions [37]. If the correlation values are high, α &gt; 0.7, then the questionnaire tends to be reliable. Our final questionnaire has obtained values greater than 0.7 for each category of tests, thus ensures the consistency of the questions.

Table 2: Inference analysis results

|                       | Communication   | Measurements   | Monitoring   | Tech. stack   | Knowledge Sharing   | Skill & Experience   | Deployment Process   |
|-----------------------|-----------------|----------------|--------------|---------------|---------------------|----------------------|----------------------|
| Pearson's correlation | +0.700          | +0.496         | +0.469       | +0.760        | +0.639              | +0.682               | +0.598               |
| Correlation strength  | High            | Low            | Low          | High          | Moderate            | Moderate             | moderate             |
| P Value               | <0.01           | <0.01          | <0.01        | <0.01         | <0.01               | <0.01                | <0.01                |
| R-squared% (variance) | 48.9%           | 24.6%          | 22.0%        | 57.7%         | 40.8%               | 46.5%                | 35.7%                |
| ANOVA (F value)       | 362.2           | 123.2          | 106.3        | 516.0         | 260.6               | 328.0                | 209.9                |

We conducted the inferential analysis to conclude the strengths of the considered factors about a larger population based on the sample dataset. First, the Pearson coefficient is used to measure the linear relationship between two continuous random variables; hence we have considered Likert-scale data as interval &amp; ratio data. The strength of the relationship is denoted by coefficient correlation value (r), while P-value is representing the statistical significance of the experiment. Based on the magnitude of the correlation coefficients, we make conclusions about the relationship strength of the two variables. These highly, moderately and low correlated variables show a value greater than 0.7, between 0.7 and 0.5, between 0.5 and 0.3, respectively [37]. As shown in Table 2, all the Pearson correlation results of the dependent variable with each of the independent variable, the dependent variable has shown a positive correlation with all the independent variables. Thus, each of the considered factors has an impact on the effort estimation strategies and practices in DevOps based software development. Here, the factors communication and technology stack have a high impact on the dependent variable, whereas measurement and monitoring have a low impact.

Moreover, hypothesis testing is used to further analyze the significance between the independent and dependent variables. If the level of significance known as p-value is less than 0.05, then the null hypothesis becomes false. In our study, based on the results shown in Table 2, the p-value is less than 0.01 for all variables, which indicates the null hypothesis has been rejected. Thus, we accept the alternative hypotheses, indicating that there is a relationship between the independent variable and the dependent variable.

Further, we used regression analysis [37] to assess the strong relationship between a dependent variable and multiple independent variables. The proportion of the variance in the dependent variable which is predictable from the independent variable is given by the R-squared value. R2 ranges from 0 to 1 and represent as a presentation, as shown in the variance row in Table 2. R-squared of 100% denotes that the dependent variable is explainable by the independent variables. The analysis of variance (ANOVA) is used to determine whether there are any statistically significant differences between the means of two variables, if so, we reject the null hypothesis, concluding that the independent variable makes an impact on the dependent variable. As shown in Table 2, the F value in the ANOVA test states the significant difference of the variance between the means of the two populations. When the F value is close to 1.0, the null hypothesis becomes true. A high F value indicates that the variability of group means is large compared to the within group variability and high significance.

## 5 DISCUSSIONANDRECOMMENDATION

We suggest a set of best practices based on the identified high impact factors such as communication and technological stack for the effort estimation strategies and practices in DevOps based software development. The following practices can be considered for the managerial level decision-making process to improve the effort estimation process.

- Allocate sufficient time for effective communication during the effort estimation process: this can be achieved by convincing the importance and consideration of communication skills at the recruitment interviews, schedule frequent brainstorm sessions on effort estimation within a team, encourage each team member to communicate their views on effort estimation, peer feedback, encourage lunchtime meetings and entertainment events.
- Maintain the measurements and matrices of the effort estimation: this can be supported by increase the awareness of the effort estimation process and guideline via posters, schedule workshops on effort estimation strategies and metrics, maintain a log of effort metrics of each employee for each task, identify the performance gap between employees.
- Introduce the latest changemonitoring toolswith user guidelines: this can be achieved by conducting sessions to introduce technology-enhanced tools, create small video clips on the usage of new monitoring tools and share in the network, scheduling interactive sessions among teams to present the usage of the latest tools.
- Enable a technology supportive environment: this task can be supported by having interactive sessions to present the technological advancements, allocate sufficient funds to purchase the required technical resources, frequently update with the latest technologies.
- Establish knowledge sharing and a fully skilled platform: this can be achieved by encouraging to create blogs, videos on new technical concepts and applications, encourage knowledge sharing between employees using tech talks, have a common forum for technological discussions.
- Automate the repetitive activities: this task is supported by configuring automated tools for continuous integration, configure traceability management tools to identify the change impact of software artefacts and visualize them, configure

automated feedback tools for employee performance monitoring.

The research findings can be incorporated into the next era of DevOps, with the rapid increase of use of data engineering and data science techniques. MLOps, which stands for Machine Learning Operation, brings the machine learning models that are developed and tested in remote settings to a production system of a DevOps environment [38]. Similar to DevOps, MLOps aims to enhance the automation and quality of the solution, together with managerial decisions. Since MLOps addresses continuous development with continuous integration and continuous delivery (CICD) and continuous training (CT) for machine learning system [39], the suggested best practices can be refined as future research extensions.

## 6 CONCLUSION

This paper addresses the factors that affect the effort estimation strategies and practices followed in DevOps based software development in Sri Lankan IT industry. We have explored the possible factors that could impact the effort estimation process to bridge the gap between theoretical and practical aspects. After identifying the main factors with their sub-categories we have defined the conceptual model for the study. As the research instrument, we have done a survey and interviews to gather data from the sample size. We have analyzed the data statistically to identify the reliability, correlation and significance of the variables. As the main contribution of this study, we recommended a set of best practices to be followed by the organizations to improve their effort estimation process in a DevOps environment. This study can be extended with case studies to assess the effort estimation strategies and practices followed in different DevOps based applications and evaluated the impact of the organization scale on the effort estimation process.

## ACKNOWLEDGMENTS

We acknowledge the support received from the Conference &amp; Publishing Grant, University of Moratuwa, Sri Lanka for the publication.

## REFERENCES

- [1] El Bajta, M. (2015). Analogy-based software development effort estimation in global software development. 10th International Conference on Global Software Engineering Workshops (ICGSEW), pp. 51-54. DOI: 10.1109/ICGSEW.2015.19
- [2] Phannachitta, P. (2018). Robust comparison of similarity measures in analogybased software effort estimation. International Conference on Software, Knowledge Information, Industrial Management and Applications (SKIMA). Malabe, Sri Lanka, pp. 1-7. DOI: 10.1109/SKIMA.2017.8294126
- [3] Lwakatare, L. E., Kuvaja, P., &amp; Oivo, M. (2016). An Exploratory Study of DevOps Extending the Dimensions of DevOps with Practices. 11th International Conference on Software Engineering Advances (ICSEA), pp. 91-99.
- [4] Rubasinghe, I., Meedeniya, D., &amp; Perera, I. (2018). Automated Inter-artefact Traceability Establishment for DevOps Practice. 17th IEEE/ACIS International Conference on Computer and Information Science (ICIS 2018), Singapore, pp. 211-216. DOI: 10.1109/ICIS.2018.8466414
- [5] Rubasinghe, I., Meedeniya, D., &amp; Perera, I. (2018). Traceability Management with Impact Analysis in DevOps based Software Development. International Conference on Advances in Computing, Communications, and Informatics (ICACCI), pp. 1956-1962. DOI: 10.1109/ICACCI.2018.8554399
- [6] Palihawadana, S., Wijeweera, C. H., Sanjitha, M. G. T. N., Liyanage, V. K., , Perera, I., &amp;Meedeniya, D. (2017). Tool support for traceability management of software artefacts with DevOps practices. Moratuwa Engineering Research Conference (MERCon), Colombo, Sri Lanka, pp. 129-134. DOI: 10.1109/MERCon.2017.7980469
- [7] Meedeniya, D., Rubasinghe, I., &amp; Perera, I. (2019). Software Artefacts Consistency Management towards Continuous Integration: A Roadmap. International Journal of Advanced Computer Science and Applications, 10(4), 100-110.

- [8] Rubasinghe, I., Meedeniya, D., &amp; Perera, I. (2020). Tool Support for Software Artefact Traceability in DevOps Practice: SAT-Analyser. Pendyala, V., (Eds)., in Tools and Techniques for Software Development in Large Organizations, ch. 5, 130-167. Hershey, PA: IGI Global. DOI: 10.4018/978-1-7998-1863-2.ch005
- [9] Rubasinghe, I., Meedeniya, D., &amp; Perera, I. (2017). Towards Traceability Management in Continuous Integration with SAT-Analyzer. 3rd International Conference on Communication and Information Processing (ICCIP 2017), Tokyo, Japan, pp. 77-81. DOI: 10.1145/3162957.3162985
- [10] Meedeniya, D., Rubasinghe, I., &amp; Perera, I. (2020). Artefact Consistency Management in DevOps Practice: A Survey. Pendyala, V., (Eds)., in Tools and Techniques for Software Development in Large Organizations, ch. 4, 98-129. Hershey, PA: IGI Global. DOI: 10.4018/978-1-7998-1863-2.ch004
- [11] Erich, F. M. A., Amrit, C., &amp; Daneva, M. (2017). A qualitative study of DevOps usage in practice. Journal of Software: Evolution and Process, 29(6), 1-20. DOI: 10.1002/smr.1885
- [12] Riungu-Kalliosaari, L., Mäkinen, S., Lwakatare, L. E., Tiihonen, J., &amp;Männistö, T. (2016). DevOps adoption benefits and challenges in practice: A case study. International Conference on Product-Focused Software Process Improvement (PROFES). LNCS 10027, 590-597. DOI: 10.1007/978-3-319-49094-6\_44
- [13] Pérez, J. F., Wang, W., &amp; Casale, G. (2015). Towards a DevOps approach for software quality engineering. ACM/SPEC Workshop on Challenges in Performance Methods for Software Development (WOSP-C), pp.5-10. DOI: 10.1145/2693561.2693564
- [14] Meedeniya, D., Rubasinghe, I., &amp; Perera, I. (2019). Traceability Establishment and Visualization of Software Artefacts in DevOps Practice: A Survey. International Journal of Advanced Computer Science and Applications (IJACSA), 10(7), 66 - 76. DOI: 10.14569/IJACSA.2019.0100711
- [15] Senapathi, M., Buchan, J., &amp; Osman, H. (2018). DevOps capabilities, practices, and challenges: Insights from a case study. 22nd International Conference on Evaluation and Assessment in Software Engineering, pp. 57-67, DOI: 10.1145/3210459.3210465
- [16] Chung, S. (2017). Object-oriented programming with DevOps. 18th Annual Conference on Information Technology Education (SIGITE), 65. 10.1145/3125659.3125670
- [17] Menzies, T., Chen, Z., Hihn, J., &amp; Lum, K. (2006). Selecting best practices for effort estimation. IEEE Transactions on Software Engineering, 32(11), 883-895. DOI: 10.1109/TSE.2006.114
- [18] Britto, R., Mendes, E., &amp;Wohlin, C. (2016). A specialized global software engineering taxonomy for effort estimation. 11th IEEE International Conference on Global Software Engineering (ICGSE), PP. 154-163. DOI: 10.1109/ICGSE.2016.11
- [19] Fávero, E. M. D. B., Pereira, R., Pimentel, A. R., &amp; Casanova, D. (2018). Analogybased Effort Estimation: A Systematic Mapping of Literature. Infocomp, 17(2), 7-22.
- [20] Khan, K., &amp; Araghinejad, S. (2010). The Evaluation of Well-known Effort Estimation Models based on Predictive Accuracy Indicators. Measurement, 213-251. DOI: 10.1007/978-94-007-7506-0\_7
- [21] Idri, Ali, Abnane, I., &amp; Abran, A. (2018). Support vector regression-based imputation in analogy-based software development effort estimation. Journal of Software: Evolution and Process, 30(12), 1-23. DOI: 10.1002/smr.2114
- [22] Hemon, A., Fitzgerald, B., Lyonnet, B., &amp; Rowe, F. (2020). Innovative Practices for Knowledge Sharing in Large-Scale DevOps. IEEE Software, 37(3), 30-37. DOI: 10.1109/MS.2019.2958900
- [24] Perera, P., Bandara, M., &amp; Perera, I. (2017). Evaluating the impact of DevOps practice in Sri Lankan software development organizations. 16th International Conference on Advances in ICT for Emerging Regions (ICTer), pp. 281-287. DOI: 10.1109/ICTER.2016.7829932
- [25] Garusinghe, A., Perera, I., &amp;Meedeniya, D. (2017). Service oriented product lines - managed service level agreements for better quality of service. International Journal on Advances in ICT for Emerging Regions (ICTer), 10(2), 1-11. DOI: 10.4038/icter.v10i2.7184
- [26] Debbiche, F. Wrang, M., &amp; Sinkala, K. (2019). Accelerating Software Delivery in the context of Requirements Analysis and Breakdown for DevOps: A multiplecase study Bachelor. Thesis, University of Gothenburg.
- [27] Chen, B. (2019). Improving the software logging practices in DevOps. IEEE/ACM 41st International Conference on Software Engineering: Companion, pp. 194-197. DOI: 10.1109/ICSE-Companion.2019.00080
- [28] Leite, L., Rocha, C., Kon, F.,Milojicic, D., &amp;Meirelles, P. (2019). AsurveyofDevOps concepts and challenges. ACM Computing Surveys, 52(6). DOI: 10.1145/3359981
- [29] Díaz, J., Almaraz, R., Pérez, J., &amp; Garbajosa, J. (2018). DevOps in practice - An exploratory case study. ACM International Conference Proceeding Series, Part F1477, 18-20. DOI: 10.1145/3234152.3234199
- [30] Jones, S., Noppen, J., &amp; Lettice, F. (2016). Management challenges for DevOps adoption within UK SMEs. 2nd International Workshop on Quality-Aware DevOps (QUDOS), pp. 7-11. DOI: 10.1145/2945408.2945410

- [31] Taherdoost, H. (2017). Determining sample size; How to calculate the survey sample size. International Journal of Economics and Management Systems, 2(2), 237-239. DOI: http://www.iaras.org/iaras/journals/ijems
- [32] Tennakoon, T. M. (2020). Effort Estimation Strategies and Practices of DevOps Based Software Development In Sri Lanka, Survey form. [online: https://docs.google.com/forms/d/e/ 1FAIpQLSeXJV7wUyC0MTbrzwazNp5dKulkxRDQ2iV02Gl4GlvEh0aVtg/ viewform?usp=sf\_link]
- [33] Adom, D., &amp; Hussain, E. K. and Joe, A. (2018). Theoretical and Conceptual Framework: Mandatory Ingredients of a Quality Research. International Journal of Scientific Research, 7(1), 93-98.
- [34] Jilcha Sileyew, K. (2020). Research Design and Methodology. In Cyberspace, pp. 1-12. DOI: 10.5772/intechopen.85731
- [35] ICTA. (2019). National IT-BPMWorkforce Survey 2019. National IT - BpmWorkforce Survey, https://nvq.gov.lk/LMI\_Bulletin/2019\_Vol\_I/files/basic-html/page1. html.
- [36] Perera, P., Silva, R., &amp; Perera, I. (2017). Improve software quality through practising DevOps. 17th International Conference on Advances in ICT for Emerging Regions (ICTer), pp. 13-18. DOI: 10.1109/ICTER.2017.8257807
- [37] de Smith,M. J. (2018). Statistical AnalysisHandbook: AComprehensiveHandbook of Statistical Concepts, Techniques and Software Tools, The Winchelsea Press, Drumlin Security Ltd, Edinburgh.
- [38] Soh, J., Singh, P. (2020). Machine Learning Operations. In: Data Science Solutions on Azure. Apress, Berkeley, CA, 259-279.
- [39] Karamitsos, I., Albarhami, S., Apostolopoulos, C. (2020). Applying DevOps Practices of Continuous Automation for Machine Learning. Information. 11(7):363. DOI: 10.3390/info11070363
