---
title: "Effort estimation in large-scale software development_ An industrial case study"
source: "references/classified/Usman et al. - 2018 - Effort estimation in large-scale software development An industrial case study.pdf"
type: "paper"
pages: 20
converter: "docling, ocr=regions"
converted: "2026-10-27"
---

[Information and Software Technology 99 (2018) 21-40](https://doi.org/10.1016/j.infsof.2018.02.009)

![Image](Usman%20et%20al.%20-%202018%20-%20Effort%20estimation%20in%20large-scale%20software%20development%20An%20industrial%20case%20study_artifacts/image_000000_547edca4aa564ad2af673334b91108f95efc0844ca39bfcec6e4d75d48ec01dc.png)

Contents lists available at ScienceDirect

# Information and Software Technology

[journal homepage: www.elsevier.com/locate/infsof](https://www.elsevier.com/locate/infsof)

![Image](Usman%20et%20al.%20-%202018%20-%20Effort%20estimation%20in%20large-scale%20software%20development%20An%20industrial%20case%20study_artifacts/image_000001_5eb76d30f8b85b47da68aa9b80e4f65ac9b2b02dcc261dba3cb9f241e9e119b9.png)

## Effort estimation in large-scale software development: An industrial case study

Muhammad Usman ⁎,a , Ricardo Britto a , Lars-Ola Damm b , Jürgen Börstler a

a Department of Software Engineering, Blekinge Institute of Technology, Karlskrona 371 79, Sweden

b Ericsson, Sweden

![Image](Usman%20et%20al.%20-%202018%20-%20Effort%20estimation%20in%20large-scale%20software%20development%20An%20industrial%20case%20study_artifacts/image_000002_cbdb4932eae81e675fc69faab8eb2a0f739aaef1559e90d5199ae634caf97a9c.png)

## A R T I C L E I N F O

Keywords: Effort estimation Large-scale software development Global and agile software development

## A B S T R A C T

Context: Software projects frequently incur schedule and budget overruns. Planning and estimation are particularly challenging in large and globally distributed agile projects. While software engineering researchers have been investigating effort estimation for many years to help practitioners to improve their estimation processes, there is little empirical research about effort estimation in large-scale distributed projects involving agile teams. Objective: The objective of this paper is three-fold: i) To identify how effort estimation is carried out in largescale distributed agile projects; ii) to analyze the accuracy of the effort estimation processes in large-scale distributed agile projects; and iii) to identify and investigate the factors that impact the accuracy of effort estimates in large-scale distributed agile projects.

Method: We performed an exploratory longitudinal case study. The data collection was operationalized through archival research and semi-structured interviews.

Results: The main findings of the studied case are: 1) A two-stage estimation process, with re-estimation at the analysis stage, improves the accuracy of the effort estimates; 2) underestimation is the dominant trend; 3) less mature teams incur larger effort overruns; 4) requirements with larger size/scope incur larger effort overruns; 5) requirements developed in multi-site settings incur larger effort overruns as compared to requirements developed in a co-located setting; 6) requirements priorities impact the accuracy of the effort estimates.

Conclusion: A two-stage effort estimation process can improve effort estimation accuracy and seems to address some of the challenges in large-scale agile software development. To improve effort estimates one needs to consider team maturity, distribution as well as requirements size and priorities.

## 1. Introduction

Software is increasingly developed in globally distributed projects [1-4]. Large, globally distributed projects are subject to particular challenges, like geographical, temporal, and cultural distances [5,6], which make coordination and communication more difficult and may lead to more software defects [7] and schedule and budget overruns [8,9].

The literature indicates that practitioners have fallen short of providing accurate and reliable effort estimates in both co-located and distributed projects. A review of surveys on effort estimation by Moløkken and Jørgensen [9] revealed schedule and budget overruns in 60-80% of the covered projects. Inaccurate effort estimates may lead to unrealistic schedules and budgets and might, therefore, constitute a significant business risk.

Estimation and planning become more challenging in the context of large-scale distributed projects [10,11]. Project managers and analysts

⁎ Corresponding author.

E-mail addresses: muhammad.usman@bth.se (M. Usman), ricardo.britto@bth.se (R. Britto), lars-ola.damm@ericsson.com (L.-O. Damm), jurgen.borstler@bth.se (J. Börstler).

Available online 27 February 2018

0950-5849/ © 2018 Elsevier B.V. All rights reserved.

find it hard to create and estimate user stories in large-scale distributed projects [11]. In case of distributed agile teams, it becomes more difficult to achieve technical consistency due to the varying competence of the distributed teams [11]. Furthermore, multi-site development introduces additional issues related to communication and coordination [6,8,11]. There is a need to investigate how these challenges contribute to the effort overruns.

While a lot of research has covered effort estimation in software development projects in general [12-14], little research has been reported on effort estimation in large-scale distributed agile projects [11]. More research is, therefore, necessary to better understand the factors that affect effort estimation in large-scale distributed agile development. Jørgensen and Shepperd [14] also identified the need to conduct more studies on estimation methods frequently used (i.e., expert estimation) in the software industry.

To address this gap, we conducted a longitudinal exploratory industrial case study, to investigate how effort estimation is performed in large-scale distributed agile projects, and to analyze factors (cost drivers) impact the accuracy of the effort estimates. Identifying these factors would benefit managers at the case company, and in similar contexts, to improve their estimation and planning processes. For the context of this work, we adopt Dikert et al.'s definition of large-scale projects, i.e., projects that involve at least 50 people or more than ten teams [11]. The case is a large-scale distributed agile software project with a large amount of complex legacy code at Ericsson AB 1 , a Swedish company that develops telecommunication-related products.

In this case study, we address the following research questions. The context for all research questions is large-scale distributed agile projects comprising a large amount of complex legacy code.

- RQ1: How is effort estimation carried out?
- RQ2: How accurate are the effort estimates?
- RQ3: Which factors impact the accuracy of the effort estimates?
- RQ4: How do the identified factors impact the accuracy of the effort estimates?

The main contributions of this paper are described in the following:

- A description of a two-stage effort estimation process and its coordination in a large-scale distributed agile project.
- An analysis of the impact of re-estimation in a large-scale distributed agile project.
- An identification of the factors that affect effort estimation accuracy in a large-scale distributed agile project.
- An analysis of the factors that affect effort estimation accuracy in a large-scale distributed agile project.

The remainder of the paper is organized as follows. Related work is presented and discussed in Section 2. Section 3 describes the research methodology employed in this case study. The results of the case study are presented in Section 4 and discussed in Section 5. Threats to validity are discussed in Section 6. Finally, Section 7 presents our conclusions and view on future work.

## 2. Related work

Effort estimation has been on the agenda of software engineering researchers for many years. It becomes more challenging in the context of large-scale distributed projects involving coordination between several stakeholders and teams [11]. The teams may be geographically distributed, which adds delays due to communication and coordination challenges [15]. In context of large-scale agile development, long-term planning and estimation are more challenging [10,11]. To provide insight to the practitioners working in such contexts, there is a need to investigate how effort estimation process is carried out at different stages of development, and how factors related to scale affect effort estimation accuracy.

A review by Jørgensen [16] covering empirical research published 1990-2002, showed that expert estimation is the most commonly used estimation strategy in software projects. Jørgensen and Shepperd [14], furthermore noted that the proportion of studies on expert judgment based estimation is increasing and that the available evidence does not support that the use of formal estimation models improves the estimation accuracy. More recent reviews [12,13] on effort estimation in agile and global software development contexts also showed that the most frequently applied estimation methods are the ones that rely on subjective assessment by experts, such as planning poker, analogy, and use case points. In the case studied in this study as well, an expert judgment based approach is used to estimate development effort. However, the initial effort estimate is revised later at the analysis stage

[1 www.ericsson.com.](http://www.ericsson.com/)

22

in the light of additional information.

In a systematic literature review on effort estimation in global software development, Britto et al. [13] identified number of cost drivers that are relevant in the context of globally distributed projects, e.g., socio-cultural, geographical and temporal distances. However, none of the primary studies included in their SLR performed an in-depth investigation of the factors that impact the accuracy of the effort estimates. Furthermore, primary studies did not describe in detail the effort estimation process used in their contexts. The SLR managed to include only five primary studies and therefore stressed the need to conduct more empirical studies in the area.

Usman et al. [12] identified team skills and prior experience as the most frequently used cost drivers in studies on effort estimation in agile projects through a systematic literature review. However, none of the included primary studies were performed in the context of a large-scale distributed project involving multiple agile teams. Tanveer et al. [17] also showed that the accuracy of effort estimation in agile projects is affected by factors such as developers' knowledge and experience, and the complexity of changes. This study was based on observations and interviews with three agile teams working on three different web applications. It, however, did not involve collection and analysis of quantitative data (e.g., actual and estimated effort). Furthermore, In each project, only a single team was responsible for developing a web application. In a small agile project, Lenarduzzi et al. [18] replicated a case study on functional size measures and effort estimation. Their results show that the effort estimated by developers was more accurate than the estimates obtained through functional size measures.

Evbota et al. [10] investigated the challenges of scaling up the planning game to large-scale agile development through an interviewbased case study at Ericsson. The interviewees found it very challenging to arrive at long-term estimates, that are applicable for several months, due to a very large size of the product backlog items at that level. This also made them skeptical about effort estimation in general. The interviewees also suggested that it is important to monitor and manage the estimation sessions to avoid lengthy discussions without any progress. This study was based on interviews only and did not involve the collection and analysis of the quantitative data to analyze effort estimates. In another interview-based study on project management in global software development, Björndal et al. [15] identified that challenges related to the multi-site development (e.g., communication and coordination) result in delays due to extra work.

From the review of the existing literature, we identified that expert judgment based effort estimation is the most commonly used approach in the software industry. We have not found any empirical study in the context of a large-scale distributed project that has looked into the impact of re-estimation at a later stage on effort estimates. We have not found any work that has investigated effort estimation in a large software project, involving multiple agile teams at different levels of maturity, over a long time period. Previous empirical studies on estimation and planning in agile and global software development discussed above, such as [10,15,19], did not use quantitative data to triangulate the results based on interviews and observations.

This study fills the aforementioned gaps through a longitudinal exploratory case study, covering almost three years of project development, to study effort estimation from multiple perspectives, such as the impact of a multi-staged estimation process and various other factors (e.g., maturity of the agile teams involved, multi-site development, impact of size) on effort estimates. This study used a combination of quantitative and qualitative data to perform this investigation.

## 3. Research methodology

To address the research questions, we have conducted a longitudinal exploratory industrial case study [20]. In this section, we describe the case, the unit of analysis and the data collection, preparation, and analysis processes.

### 3.1. The case and unit of analysis

The case studied in this paper is a large-scale project with an increasing degree of global distribution during the studied period. The actual project was selected through convenience sampling in consultation with company representatives.

The project is concerned with the development and maintenance of a large telecommunication software product at Ericsson. The product originated in Sweden and has evolved for over 20 years and comprises a considerable amount of legacy code. Many technical and methodological changes were introduced during this time, such as changing the programming language from C++ to Java and changing the software development methodology from plan-driven to agile. The product is part of a large business solution that comprises other products.

During the period covered in this study, the case involved 188 employees (15 product-level architects, 134 developers working in 24 teams and 15 other supporting roles) distributed across Sweden (eight software development teams), India (eleven software development teams), Italy (one software development team), USA (one software development team), Poland (two software development teams) and Turkey (one software development team).

The offshore locations were added in response to the growing demands for resources and to implement market-specific customizations. The last expansion was to Poland, where two teams were on-boarded in early 2016. An expansion to India took place between late 2014 and late 2015, where ten teams were on-boarded in total. The site located in Turkey was decommissioned in 2014.

The developments teams are cross-functional and use agile practices in their daily work. Each team has from four to seven developers and a design lead, who is a senior developer. Due to the scale and level of distribution of the case, project managers use a mix of agile and plandriven practices to manage and coordinate the work of the software development teams.

All software development teams receive an end-to-end responsibility for designing and implementing a task, which can be product customizations, trouble report fixing, product improvements, standardizations of market features and business use cases. These types of tasks resemble independent projects; they have specific start and end dates, responsible teams (one or more) and expected results. They can also be substantial in extent; the duration of a product customization, for example, varies from one to six months.

Software architects located in Sweden support all teams by responding to questions related to the product software architecture and by providing feedback on the teams' work through code reviews. In urgent or particularly complex situations, the software architects also participate in actual coding.

### 3.2. Unit of analysis

The unit of analysis is the effort estimation process employed in the case to estimate the effort required to develop and test the Product Customization (PC) tasks. The effort estimation is performed at two stages in the case: at the quotation stage, and later at the analysis stage. The effort estimation process is described in detail in Section 4. In both stages, an expert judgment based approach is employed to estimate the effort required to develop and test the PC tasks.

### 3.3. Data collection

The data collected and analyzed in this paper is related to PC tasks, which are driven by Ericsson customers. PCs are negotiated as fixedprice contracts; failing to accurately estimate their effort may lead to budget overruns for the company. Accurate effort estimates for PC projects are therefore particularly important. The data collected and analyzed in this paper includes PC tasks carried out between 2013 and 2016 (approximately three years). This data constitutes a subset of the

23

Table 1 Description of semi-structured interviewee sample.

| Role                                                 | Approach                                                                                 | Duration                    | Years in Ericsson                 |
|------------------------------------------------------|------------------------------------------------------------------------------------------|-----------------------------|-----------------------------------|
| System manager Architect Project manager Design lead | face-to-face interview face-to-face interview face-to-face interview interview via Skype | 70 mins 45 mins 1 h 45 mins | 9 years 7 years 15 years 10 years |

data related to the case, which was made available for us by the company.

To support methodological and data triangulation [20], we used the following data collection methods:

- Archival research - We analyzed managerial documents (plans, progress reports, time reports, effort estimation spreadsheets, process descriptions and team setup reports) of 60 PCs involving 18 different teams in total (9 in India, 7 in Sweden, 1 in Italy and 1 in the USA). Time report of a PC contains the self-reported hours spent by each team member. We extracted the following data from these documents: effort estimation process description, effort estimates, actual effort (in hours) of all involved in the development of a PC from the relevant time report, teams involved, teammaturity, size of teams and customer type.
- Unstructured individual interviews - We held several unstructured interviews with a project manager to verify the consistence of the collected data.
- Semi-structured individual interviews - We interviewed a system manager, a project manager, a software architect, and a design lead (senior developer of the team having architectural knowledge) to collect details about the effort estimation process employed in the case. We also talked to them to clarify the results of our data analysis, such as the main reasons that lead to the identified effort overruns. The interviewee sample was selected by the unit manager, who was our contact person at Ericsson for this investigation. Unit manager ensured to include in the interviewee sample a representative from all roles involved in the estimation processes. More details about the interviews are presented in Table 1.

Table 2 maps the research methods to the research questions. Note that we used both data collection methods for each of the research questions.

### 3.4. Data preparation

We used a significant amount of data from different sources that were extracted using different data collection methods. To increase data reliability, we asked people involved with the data point (e.g., software architects or project managers) for clarification whenever we identified an issue or inconsistency with a data observation and corrected the data observation, if necessary.

Furthermore, before running the quantitative part of the data analysis, it was necessary to aggregate the collected data. To do so, we created R scripts 2 , which were used to create a unified data set.

### 3.5. Data analysis

To analyze the quantitative data (archival research), we calculated descriptive statistics, plotted charts to graphically identify trends in the data and employed inferential statistics (hypothesis testing and regression analysis) to answer RQ2-RQ4. To answer RQ1 and RQ3, we analyzed the qualitative data using lightweight qualitative analysis (coding) [21].

[2 cran.r-project.org.](http://www.cran.r-project.org/)

Table 2 Mapping RQs with the used data collection methods.

|   RQ | Main method       | Secondary method                                   |
|------|-------------------|----------------------------------------------------|
|    1 | Interviews        | Archival research Interviews Interviews Interviews |
|    2 | Archival research |                                                    |
|    3 | Archival research |                                                    |
|    4 | Archival research |                                                    |

Before analyzing the accuracy of the effort estimates, we analyzed existing accuracy metrics. Traditionally, the Magnitude of Relative Error (MRE) is frequently used to calculate estimation accuracy. However, during the last decade, MRE has been criticized [22-24] for its uneven treatment of under- and over-estimation. Balanced Relative Error (BRE) and Balanced Relative Error Bias (BREbias) are more balanced metrics, i.e., it evenly balances the over and underestimation. Due to this reason, BRE and BREbias have been used in many recent studies on software effort estimation [25,26]. BRE just calculates the magnitude of the estimation error, while BREbias measures both the size and the direction (over- or under-estimation) of the estimation error. Therefore, we used BRE (Eq. (1)) and BREbias (Eq. (2)) in our analysis of the effort estimates' accuracy and bias.

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Before selecting an appropriate statistical test to analyze our results, we applied a Shapiro-Wilk normality test on BRE and BREbias values, which indicated that the tested data are not from a normally distributed population. Therefore, we applied non-parametric tests Wilcoxon signed-rank test [27] for RQ2 and Kruskal-Wallis [28] and Mann-Whitney [29] for RQ4). For the same reason, we used a non-parametric measure of Cliff's delta [30] to measure effect size. Table 3 lists the tests applied, along with their purpose, in performing the data analysis.

## 4. Results

### 4.1. RQ1: How is effort estimation carried out?

RQ1 aims to explain how effort estimation processes are carried out in this very large distributed project. As shown in Figs. 1 and 2 several people in different roles work collaboratively to perform effort estimation. First, we briefly describe these roles and the tasks that they perform in the effort estimation processes.

- Customers: Ericsson customers demand new features in the product and have to approve the quoted price before development work on a product customization (PC) can begin.
- Customer Unit: Customer unit is part of Ericsson and is responsible

Table 3

Statistical tests used in data analysis.

|   No. | Test                                 | Purpose                                                                                                                                                                                                                                             |
|-------|--------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     1 | Normality tests [31]                 | To check for the normality of the data                                                                                                                                                                                                              |
|     2 | Wilcoxon singed-rank test [27]       | To test if the difference between the two estimates is statistically significant                                                                                                                                                                    |
|     3 | Kruskal-Wallis test [28]             | To test if the difference in estimation accuracy of four PC sizes is statistically significant                                                                                                                                                      |
|     4 | Mann-Whitney test [29]               | 1) To test if the difference in estimation accuracy of PCs of high and normal priority is statistically significant 2) To test if the difference in estimation accuracy of PCs developed by more and less mature teams is statistically significant |
|     5 | Cliff's delta [30]                   | To measure effect size                                                                                                                                                                                                                              |
|     6 | Durbin-Watson test [32]              | To check for the independence of residuals (regression assumption)                                                                                                                                                                                  |
|     7 | Breusch-Pagan and Koenker tests [33] | To check for the constant variance in residuals (regression assumption)                                                                                                                                                                             |
|     8 | Cook's distance [34]                 | To perform outliers diagnostics in regression analysis                                                                                                                                                                                              |

24

for negotiations with the customers. It initiates the request for a new PC by specifying the requirements received from customers.

- System Managers: As stated previously, the product is part of a larger system comprising several products. System managers work at the overall system level. They receive requests for new PCs from the customer unit, propose high-level solutions and coordinate with the project managers and the architects of each concerned product in the system.
- Project Manager: Each product has a project manager, who is responsible for managing development teams across different sites and for planning, scheduling and coordinating the work on the PCs.
- Software Architecture Team (SAT): Each product has a team of architects, which is responsible for managing the evolution and integrity of the architecture. Besides proposing an initial solution and estimates for the requested PCs, they also provide design support, when required, to the development teams.
- Development Team: The development team is responsible for actually implementing and verifying the PCs. Mature development teams have senior developers, who act as design leads. Design leads collaborate with the members of the SAT team during the estimation process.

The system managers, project managers, SAT and the development teams are part of the development unit. To fully understand the estimation processes in the case, we interviewed a representative from each of these roles. The interviewee sample (see Table 1) was selected by the unit manager, who was the contact person at Ericsson for this study.

Effort estimation is carried out at two levels in the case project, both using an expert judgment based estimation approach. First, a high-level quotation estimate is prepared when a request for a new PC is initially analyzed. At this stage, it is not known which development team will develop the PC. Next, in a more detailed analysis phase, a more refined analysis estimate and a solution is proposed. At this stage, the development team that is going to develop the PC is known in most cases. We describe these estimation processes in the following.

#### 4.1.1. Quotation estimate (QE)

QE process consists (depicted in Fig. 1) of the following steps:

1. The process starts when a new PC request is initiated by the customer unit. The customer unit interacts with customers and specifies the customer requirements.
2. The system manager scans the new PC requests for an initial analysis. The PCs are assigned to relevant system managers depending upon their availability. In this initial analysis step, the system manager performs the following tasks:
- The system manager selects PCs with relatively clear requirements for further analysis, and the remaining ones are sent back for further clarification.
- The system manager compares the selected PCs with the previously developed PCs to identify any potential for reuse. In case a PC request is identical to a previously developed PC, the customer

25

Fig. 1. QE process for PC (Product Customization) tasks.

![Image](Usman%20et%20al.%20-%202018%20-%20Effort%20estimation%20in%20large-scale%20software%20development%20An%20industrial%20case%20study_artifacts/image_000003_34548764483ab3514ab8d4844ac223a9f5e7677e5b609b406a6a0965b5818dcf.png)

unit is asked to order a resell instead of a new implementation. This step ensures the better utilization of the already developed

3. The assigned system manager analyzes the requirements and suggests a high-level solution. The solution is shared with the SAT of

product capabilities. the concerned product for further analysis.

4. The SAT is also required to provide the QE. Normally, One member

of the SAT leads this analysis. The QE is an interval estimate wherein the interval is marked by three points: min, max, and average most likely estimate in hours. These intervals represent the size and complexity of PCs and are referred as small, medium, large and extremely large. The min, max and average values for each interval are grounded in empirical evidence in the case, which has been going on for over 20 years. The SAT lead, instead of providing

26

Fig. 2. AE process for PC (Product Customization) tasks.

![Image](Usman%20et%20al.%20-%202018%20-%20Effort%20estimation%20in%20large-scale%20software%20development%20An%20industrial%20case%20study_artifacts/image_000004_3b9b0c59b9b2cef9f9504467692961523b092bfbbba881e8f6f078f477531387.png)

- a single point estimate in hours, classifies the assigned PC into one of these interval estimates.
5. The QE along with the high-level solution is shared with the customer unit.
6. The customer unit approves or disapproves the QE and the highlevel solution.
7. For the approved PC requests, system managers initiate the phase, i.e., preparation of the detailed solution proposal and the corresponding revised effort estimates.

This entire QE process, from the time customer unit, requests a new PC (step 1) till its approval (step 6), take up to four to five days. It is important to note that at the quotation stage the goal is to support the customer unit in deciding whether there is a strong business case in moving to the next phase of the PC development. The focus of effort estimation at this stage is on providing the best cost indication without spending too much time. Therefore, small estimation errors are not a problem at this stage.

#### 4.1.2. Analysis estimate (AE)

AE process (depicted in Fig. 2) consists of the following steps:

1. This process is initiated when a system manager selects a PC, whose quotation estimates have been approved by the customer unit, for this analysis phase.
2. The system manager asks the SAT for the relevant products to prepare their respective designs, and to provide effort estimates in person-hours.
3. One SAT member leads the work on each PC. At this point, it is usually known which development team is going to develop the PC.

Table 4 Accuracy distribution of the two estimates (QE and AE).

| Type   | No. of overestimated PCs by - Total   |   No. of overestimated PCs by - Above 100% |   No. of overestimated PCs by - 51-100% |   No. of overestimated PCs by - 26-50% | No. of accurately estimated PCs - within 25% error   |   No. of underestimated PCs by - 26-50% |   No. of underestimated PCs by - 51-100% |   No. of underestimated PCs by - Above 100% | No. of underestimated PCs by - Total   |
|--------|---------------------------------------|--------------------------------------------|-----------------------------------------|----------------------------------------|------------------------------------------------------|-----------------------------------------|------------------------------------------|---------------------------------------------|----------------------------------------|
| QE     | 18 (30%)                              |                                         10 |                                       3 |                                      5 | 20 (33.3%)                                           |                                       2 |                                        6 |                                          14 | 22 (36.7%)                             |
| AE     | 10 (16.7%)                            |                                          4 |                                       2 |                                      4 | 20 (33.3%)                                           |                                       6 |                                       11 |                                          13 | 30 (50%)                               |

The SAT lead specifies the design in detail. The SAT lead also estimates the effort, in person-hours, required to develop and verify the PC. The SAT lead collaborates with the design lead of the relevant development team if he/she has a good product and architectural knowledge (maturity level C and D, see Section 4.3 for details). The team's design lead provides his/her input on the solution proposal and the effort estimates.

4. The SAT lead presents the design and associated effort estimate to other SAT members for further discussion, and revise design and effort estimate if required. The revised estimate and design are shared with the project manager for his/her input.
5. The project manager reviews the estimate, and adjusts it, if required, based on the recent productivity and capacity of the concerned development team. The project manager has the knowledge of the teams' available capacity and recent performance. The revised estimate is shared with the system manager for finalizing it with the customer unit.
6. The system manager forwards the design solution proposal and corresponding effort estimate to the customer unit for approval.
7. The customer unit evaluates the design and the corresponding estimates to determine if the proposal can be approved.
8. The system manager receives the approved proposals from the customer unit and initiates the subsequent phases of the PC development.

### 4.2. RQ2: How accurate are the effort estimates?

The question aims to analyze the accuracy levels of the two estimates (i.e., QE and AE). This analysis is performed from the following two aspects:

- Overall trend analysis: To identify the dominant trends, we analyze how frequently the effort is over/under estimated corresponding to different estimation error levels (e.g., 25% to 50%). In this part, we do not use the mean or median of BRE and BREbias, as a single number (i.e., mean or median) does not fully convey the trend.
- Estimation error analysis: We analyze the accuracy of the effort estimates using BRE 3 and BREbias, and compare the accuracy of the two estimates (QE and AE) to establish whether the re-estimation at the analysis stage (AE) improves the estimation accuracy over the original estimate (QE).

#### 4.2.1. Overall trend analysis

As described in Section 4.1, the QE is an interval estimate. Our results show that actual effort falls within the estimated interval in 26.7% of the cases (16 PCs).

Table 4 summarizes for both estimates, the frequency of over/ under/accurately estimated PCs corresponding to different levels of estimation error expressed here as percentages. For QEs the PCs are almost evenly distributed in the three categories (over- (30%), under(36.7%) and accurately (33.3%) estimated PCs), while in case of AEs underestimation is more common (50% PCs) as compared to overestimation (16.7%). The gross overestimation instances are more common for QEs, where relatively fewer details about PCs are available, and the team that is going to develop the PC is not known.

3 For QE we used mid value, which is the most likely estimate, to compute BRE.

Table 5 Mean and Median BRE and BREbias for both estimates (QE and AE).

|                |   BRE QE |   BRE AE |   BREbias QE |   BREbias AE |
|----------------|----------|----------|--------------|--------------|
| Mean           |     1.26 |     0.81 |         0.25 |         0.41 |
| Median         |     0.69 |     0.49 |         0.05 |         0.26 |
| Std. deviation |     1.48 |     0.97 |         1.93 |         1.20 |

Table 6 Testing the two estimates (QE and AE) for significant differences.

|                         | N                       | Mean rank               | Sum of ranks            | Z                       | P-value                 | Size effect (Cliff's delta)   |
|-------------------------|-------------------------|-------------------------|-------------------------|-------------------------|-------------------------|-------------------------------|
| BRE AE - BRE QE         | BRE AE - BRE QE         | BRE AE - BRE QE         | BRE AE - BRE QE         | BRE AE - BRE QE         | BRE AE - BRE QE         | BRE AE - BRE QE               |
| Negative ranks          | 34                      | 33.32                   | 1133                    |                         |                         |                               |
| Positive ranks          | 25                      | 25.48                   | 637                     |                         |                         |                               |
| Ties                    | 1                       |                         |                         | -1.87                   | 0.06                    | -0.15                         |
| Total                   | 60                      |                         |                         |                         |                         |                               |
| BREbias AE - BREbias QE | BREbias AE - BREbias QE | BREbias AE - BREbias QE | BREbias AE - BREbias QE | BREbias AE - BREbias QE | BREbias AE - BREbias QE | BREbias AE - BREbias QE       |
| Negative ranks          | 20                      | 30.80                   | 616                     |                         |                         |                               |
| Positive ranks          | 39                      | 29.59                   | 1154                    |                         |                         |                               |
| Ties                    | 1                       |                         |                         | -2.03                   | 0.04                    | 0.14                          |
| Total                   | 60                      |                         |                         |                         |                         |                               |

#### 4.2.2. Estimation error analysis

In this part, we analyze and compare the accuracy of the two effort estimates using BRE and BREbias measures. The results are displayed in Table 5. The QEs' magnitude of error (mean BRE 1.26, median BRE 0.69) is considerably higher than the AEs' magnitude of error. The mean and median BREbias values for both estimates show that the estimates are biased towards underestimation, i.e., optimism. The underestimation bias, however, is more significant for AEs (mean BREbias 0.41, median BREbias 0.26).

Table 6 displays the results of a Wilcoxon signed-rank test to see if the differences between the two estimates, for our sample of 60 PCs, are statistically significant. The statistical tests are conducted in SPSS, and we report all relevant data from SPSS, and also the effect size measure (Cliff's delta), when applicable. The results show a statistically significant difference (p = 0.04) between the BREbias of the two estimates with small to medium size effect (Cliff's delta 0.14). However, the pvalue of the test for the BRE of the two estimates is slightly over 0.05 (0.06) and therefore not statistically significant. The results in Tables 5 and 6 show that the AEs are more accurate (median BRE 0.49) than the QEs, but contain significantly higher optimism (i.e., underestimation) bias.

### 4.3. RQ3: Which factors impact the accuracy of the effort estimates?

Based on our initial scoping discussion with the unit manager, and later during interviews with the participants involved in the estimation

27

processes, we identified the following factors that potentially impact the accuracy of the two effort estimates:

- PC size - Understandably, the estimation of larger PCs is perceived to be more challenging. The interviewees observed that PC size, measured in the actual effort (work hours), beyond a certain level brings with it all the complexities of scale, and therefore impact the accuracy of the effort estimates. Using the actual effort spent, the PCs were classified based on the classification mechanism described in Section 4.1 into four types: small, medium, large and very large. Impact of project size on effort and schedule overruns has been investigated in other studies (cf., [35,36]) as well. In these studies also, the actual effort was used to classify projects into small and large sized projects.

In our regression analysis, the variable PC size is used as an ordinal variable with values 0 (small), 1 (medium), 2 (large) and 3 (very large).

- Customer priority - A set of PCs (26) in our sample belong to one large customer project. The case company ensures a dedicated team capacity for the implementation of these PCs, in return for the guarantee that the company will be paid for the work done on these PCs. The provision of dedicated capacity for these PCs is meant to prioritize them during the planning phase. They are not required to wait for the availability of capacity to start the work. Therefore, the work is initiated relatively quickly on most of the high priority PCs after the quotation approval by the customer unit.

These 26 PCs are categorized as PCs having a customer with high priority, while the remaining 34 as PCs from customers with a normal priority.

- Maturity of the development team - The development teams, working across the globe, have varying levels of maturity. As teams become more mature, they work more independently and need less support from the product level architects.

The maturity of the teams investigated in this paper was measured by the software architects involved in the case in one of our previous investigations [37]. They used the maturity matrix formalized in Britto et al. [37], which has the following levels:

- Maturity level A - Teams at level A have very little understanding of the product's code and architecture. Therefore, they need much support and guidance from the architects, even for less complex PC projects. Typically, newly on-boarded teams are at level A.
- Maturity level B - Teams at level B can implement non-complex tasks independently without much help from the product level architects. The architects still review most of the design and code.
- Maturity level C - Teams at level C have a good architectural understanding and can implement complex solutions. These teams perform code reviews and approvals independently. When critical components are affected, the product level architects are responsible for approval. The architects also support these teams with the design of the technical solution.
- Maturity level D - Teams at level D are very experienced, and can autonomously develop complex solutions that affect or include critical components. Their code does not need the approval from the product level architects.

In our sample of 60 PCs, 19 PCs were developed by level A teams, 12 by level B teams, 26 by level C teams, and three by level D teams. The variable team maturity is used as an ordinal variable in our regression analysis with the four values: 0 (maturity level A), 1 (maturity level B), 2 (maturity level C), 3 (maturity level D).

- Multi-site development - In our sample, six PCs were developed in a multi-site arrangement wherein development teams in different geographical locations collaboratively worked together to develop the PCs. Multi-site development is also perceived as a factor impacting the actual effort spent, and thus the accuracy of the effort estimates. However, we decided not to include this factor in our regression analysis for two reasons: 1) Very few PCs were in this

28

category, and 2) the multi-site PCs were particularly large. It would therefore not be possible to differentiate the impact of PC size and multi-site setting. We, however, analyze the impact of multi-site development in more detail in Section 4.4.4.

We performed multiple linear regression to investigate whether the factors identified above significantly impact the accuracy of the effort estimates. Our goal is not to predict the accuracy and bias of the two effort estimates. We used simple linear models to understand the relationship between the effort estimates' accuracy and bias with the factors described above. We applied stepwise regression in SPSS using backward elimination with an alpha value of 0.1 to remove variables.

#### 4.3.1. Regression model of quotation estimates (QEs)

The results of the regression analysis showed that PC size (p &lt; 0.005) and team maturity (p = 0.007) have a statistically significant relationship with BREbias of QEs (see Tables A.1 and A.2 in Appendix A for details), while PC priority (p = 0.863) has no such relationship.

Given the details in Table A.2, the regression model is described as:

<!-- formula-not-decoded -->

Model (3) suggests that the QEs are overestimated by 73% for the small size PCs (PC size = small = 0) and teams at lowest maturity level (Team Maturity = Level A = 0). However, increases in PC size increase the BREbias of QEs, i.e., underestimation bias, while increases in team maturity decrease the BREbias of QEs, i.e., overestimation bias. In other words, mature teams are more likely to complete the work within the estimated time. These factors are investigated in detail in Section 4.4 and are further discussed in Section 5.

Model (3) is the one with highest value (0.40) of adjusted R 2 (see Table A.3 in Appendix A). The value of adjusted R 2 does not necessarily increase when more predictors are added in the model, and thus is a suitable measure for identifying appropriate predictors for a model. Including variable PC Priority (p = 0.863) slightly reduces the value of adjusted R 2 .

#### 4.3.2. Regression model of analysis estimates (AE)

Our regression analysis showed that PC size (p = 0.001) and priority (p = 0.028) have a statistically significant relationship with BREbias of AEs, while team maturity (p = 0.929) has no such relationship. The regression details are shown in Tables B.1 and B.2 in Appendix B.

Given the details in Table B.2, the regression model is described as:

<!-- formula-not-decoded -->

Model (4) shows that for small-sized (PC size = small = 0) PCs with normal priority (customer priority = normal = 0), effort is slightly overestimated by 7%. An increase in PC size (PC size = medium = 1 or PC size = large = 2 or PC size = very large = 3) results in an increase in underestimation bias. However, the negative sign of priority in model (4) indicates that an increase in priority from normal to high (i.e. customer priority = normal = 0 to customer priority = high = 1) decreases the underestimation bias or leads to an overestimation bias. In other words, the high priority PCs incur lesser magnitudes of effort overruns with respect to the analysis stage estimates. However, PC size is still a huge factor even with high priority PCs. When PC size becomes large or very large, the overall result is still a considerable underestimation bias. These factors are further analyzed in detail in Section 4.4, and further discussed in Section 5. Team maturity is not significantly impacting BREbias of AEs since the estimators at the analysis stage are normally aware of which teams are going to develop a PC. Therefore, Team maturity already is accounted for in the analysis stage estimates.

Model (4) is the one with highest value (0.40) of adjusted R 2 (see Table B.3 in Appendix B). Including variable Team Maturity (p =

0.929) reduces the value of adjusted R 2 .

#### 4.3.3. Regression assumptions

The examination of the residuals of both models revealed that the regression assumptions are not violated, with one minor exception. The histograms and normal plots show some minor deviations from the normal distribution (see Figs. A.1,A.2,A.3 and B.1,B.2,B.3 in the Appendix A and B respectively). Besides visual analysis using these plots, we also tested these assumptions using relevant tests.

- Independence of residuals was tested using a Durbin-Watson test [32]. The results for both models were in the required range of 1.5 and 2.5 (2.01 for model (3) and 2.09 for model (4)).
- Constant variance in residuals (Homoscedasticity) was tested using a Breusch-Pagan and Koenker tests [33]. For both models, the null hypothesis of homoscedasticity was not rejected due to p-values &gt; 0.05: Breusch-Pagan (model (3), p = 0.08; model (4), p = 0.41), Koenker (model (3), p = 0.28; model (4), p = 0.75).
- Normal distribution of residuals was tested using a Kolmogorov-Smirnov test [31]. For both models the tests showed that the residuals are normally distributed, i.e. the null hypothesis of normality could not be rejected (model (3), p = 0.20; model (4), p = 0.08). According to a Shapiro-Wilk test, the residuals of model (3) are normally distributed (p = 0.17), but not the residuals of model (4) (p = 0.003).

Furthermore, tolerance values (see Table A.2 and B.2 in Appendix A and Appendix B respectively) show the absence of multicollinearity for both models. As for the outliers diagnostics, only one observation was outside the three sigma limit in case of model (3). The maximum Cook's distance [34] for any observation was 0.11 (much less than the critical value of 1), indicating that there are no highly influential observations. Likewise for model (4), there is only one observation that is outside the three sigma limit, and the maximum Cook's distance was 0.31.

Besides BREbias, we also attempted to apply regression analysis using BREs of both QEs and AEs. In case of BRE of QEs, regression assumptions of homoscedasticity and normality were violated. For AEs, the analysis did not reveal any significant relationship between the outcome and independent variables.

### 4.4. RQ4: How do the identified factors impact the accuracy of the effort estimates?

This question aims to investigate in detail how the factors, identified as statistically significant above, impact the accuracy of the effort estimates.

The 60 PCs included in this study are of varying sizes in terms of actual effort spent. These PCs are divided into four categories (see Table 7) using the intervals of QEs (see Section 4.1). This question aims to investigate in depth how PC size impacts the accuracy of the two effort estimates.

Quotation estimate (QE). Fig. 3 depicts the QEs' BREbias (vertical axis) for all 60 PCs that are sorted from left to right in increasing order of

Table 7 Mean and median actual effort for all 60 PCs in work hours grouped by PC size.

| PC size    |   No. |   Mean (hours) |   Median (hours) |   Std. deviation (hours) |
|------------|-------|----------------|------------------|--------------------------|
| Small      |    10 |          284.9 |              290 |                    76.10 |
| Medium     |    28 |          833.1 |              699 |                    416.2 |
| Large      |    12 |         1931.8 |             1561 |                    661.9 |
| Very large |    10 |         5735.5 |           4811.5 |                   3362.3 |

29

actual effort spent. The bars below 0 represent overestimated PCs (i.e. estimate &gt; actual), while above 0 are underestimated PCs (i.e. estimate &lt; actual).

The results clearly show a contrasting pattern with respect to overand underestimation; smaller PCs tend to be overestimated, while larger PCs tend to be underestimated.

Grouping BREbias by PC size shows that an increase in size seems to be related to an increase in estimation error and underestimation bias (see Fig. 4). We, therefore, applied a Kruskal-Wallis test [28] to see whether there are statistically significant differences between the QE's BREbias of the four PC sizes. The results show that the BREbias of QEs correlates significantly with PC size (p &lt; 0.0001 at = α 0.05).

4.4.1.1. Analysis estimate (AE). AEs show a similar trend, though the division of over- and underestimated PCs is not that clear (see Fig. 5). Some smaller PCs are underestimated, and a few larger PC are slightly overestimated. However, underestimation becomes more frequent as we move to large and very large PCs.

Fig. 6 shows AEs' BREbias grouped by PC size. The results show that underestimation bias increases with the increase in PC size. A Kruskal-Wallis test showed that there are statistically significant differences between the BREbias of different PC sizes (p &lt; 0.0022 at = α 0.05).

Table 8 lists the mean and median BREbias of the two estimates for the four PC sizes. The results show two trends: 1) For both QEs and AEs, an increase in size is related to an increase in underestimation bias. The increase in bias is larger for QEs, indicating that PC size impacts QEs more strongly; 2) For almost all PC sizes, the magnitude of estimation error decreases as we move from QEs to AEs, i.e., the re-estimation at the analysis stage (AE) improves the accuracy of the effort estimates.

For both estimates (QE and AE), there are statistically significant differences in BREbias values across four PC sizes, i.e., increase in size from small and medium to large, and very large PCs significantly increases the magnitude of effort overruns.

#### 4.4.2. Customer priority

Our dataset comprises 26 PCs with high priority (one small, ten medium, seven large, eight very large) and 34 PCs with normal priority (nine small, 15 medium, seven large, three very large). To make the samples and the results comparable, we excluded the small PCs, since there was only one small PC with high priority. The mean and median BREbias of the remaining 50 PCs (25 PCs each with high and normal priority) are summarized in Table 9. These results show the following interesting patterns:

- The estimation accuracy improves considerably as we move from quotations (QE) to analysis (AE) stage estimation for high priority PCs. However, for normal priority PCs, it is other way around.
- At the quotation stage, the estimates (QE) of normal priority PCs are more accurate as compared to the high priority PCs.
- At the analysis stage, however, the estimates (AE) of the high priority PCs are more accurate

These results indicate that there is a relation between customer priority and estimation accuracy. However, a Mann-Whitney test [29] did not detect a statistically significant difference in the distributions of BREbias of QEs and AEs across the two priorities (p &lt; 0.46 for QEs and p &lt; 0.23 for AEs; = α 0.05).

#### 4.4.3. Team maturity

The PCs in our sample are developed by teams at varying levels of maturity (see Section 4.3 for the description of the maturity levels). For the PCs developed at each maturity level, we computed the mean and median BREbias for both estimates (see Table 10). The results show a decrease in underestimation bias with the increase in the team maturity level from A to D. It indicates that the teams at low maturity level are more likely to incur larger magnitude of effort overruns. However, a

30

![Image](Usman%20et%20al.%20-%202018%20-%20Effort%20estimation%20in%20large-scale%20software%20development%20An%20industrial%20case%20study_artifacts/image_000005_9382a98053973fc99873b2c25cd73dc06985d873362d7925e00206683d20ffdc.png)

## PCs arranged from smallest to largest (-&gt;) on actual effort

Fig. 3. BREbias of QEs of PCs arranged on actual effort.

![Image](Usman%20et%20al.%20-%202018%20-%20Effort%20estimation%20in%20large-scale%20software%20development%20An%20industrial%20case%20study_artifacts/image_000006_b2e3bf60538e186f949be638f56f981678ac4b4daa99cc364168ff6c5241f4a4.png)

Fig. 4. BREbias boxplots by size for QE.

Kruskal-Wallis [28] test did not detect a statistically significant difference in the distribution of QEs and AEs' BREbias across four team maturity levels.

Team maturity varies from level A (lowest level) to level D (highest level), see Section 4.3. The data points, with respect to size and number of PCs, has an uneven distribution across the four maturity levels (see Column 2 of Table 10).

Thus, accounting for all maturity levels when conducting the hypothesis testing would lead to meaningless results. On the other hand, the maturity levels are clearly grouped into two categories: teams that require mentoring to do their tasks (A and B); teams that are independent (C and D). Thus, to enable analyzing the impact of maturity on the accuracy of effort estimates, we categorized teams at levels A and B as less mature teams and teams at levels C and D as more mature teams. PCs of all sizes are developed by these two types of teams, as follows:

- Number of PCs by less mature teams: small (six), medium (14), large

(seven), very large (four).

- Number of PCs by more mature teams: small (four), medium (14), large (five), very large (six).

Table 11 shows that the mean BREbias is better for mature teams, Information and Software Technology 99 (2018) 21-40

![Image](Usman%20et%20al.%20-%202018%20-%20Effort%20estimation%20in%20large-scale%20software%20development%20An%20industrial%20case%20study_artifacts/image_000007_d8468feefe00430317b98b398ff4f615c38fe7de66e71c3932eba5bc31e3c1fc.png)

## PCs arranged from smallest to largest (-&gt;) on actual effort

Fig. 5. BREbias of AEs of PCs arranged on actual effort.

![Image](Usman%20et%20al.%20-%202018%20-%20Effort%20estimation%20in%20large-scale%20software%20development%20An%20industrial%20case%20study_artifacts/image_000008_dd632fdbe20a656c40d7f1ce193773304287e0d28afcceafb24b76047383b9b3.png)

Fig. 6. BREbias boxplots by size for AE.

but quite similar for the medians. As for the estimation bias, the results show a considerable reduction in the underestimation bias for mature teams. Together, it means that less mature teams are more likely to incur larger effort overruns as compared to the more mature teams. However, a Mann-Whitney test did not show any statistically significant

31

Table 8 Mean and median BREbias for both estimates (QE and AE) grouped by PC size.

| PC size    |   Mean (QE) |   Mean (AE) |   Median (QE) |   Median (AE) |
|------------|-------------|-------------|---------------|---------------|
| Small      |       -1.18 |       -0.40 |         -0.99 |         -0.23 |
| Medium     |       -0.34 |        0.35 |         -0.21 |          0.34 |
| Large      |        1.31 |        0.76 |          0.40 |          0.29 |
| Very large |        2.10 |        0.97 |          1.30 |          0.56 |

Table 9 Mean and median BREbias for both estimates (QE and AE) grouped by PC priority.

| Customer priority   |   Mean (QE) |   Mean (AE) |   Median (QE) |   Median (AE) |
|---------------------|-------------|-------------|---------------|---------------|
| High                |        0.68 |        0.31 |          0.32 |          0.20 |
| Normal              |        0.41 |        0.84 |          0.10 |          0.54 |

differences in the distributions of BREbias for QEs and AEs across two groups of teams.

#### 4.4.4. Multi-site development

Six PCs in our dataset were developed by geographically distributed teams (referred here as multi-site development), while the remaining 54 were developed by co-located teams with remote support provided by software architects located in Sweden. The development of these six PCs is led by a team at one site. The teams in other sites contribute by developing relatively smaller and specific parts due to special competencies at these sites. The multi-site development could also have an impact on the accuracy of the effort estimates.

The six multi-site development PCs have mainly large sizes (very large: three, large: two, medium: one), whereas the PCs developed in a co-located setting have all types of sizes. To make a fair comparison, we excluded all small PCs, leaving behind 44 PCs of medium, large and very large size for the co-located case. Table 12 summarizes effort estimation accuracies for co-located and multi-site PCs and shows that both mean and median BREbias are higher for multi-site PCs.

These results indicate that multi-site development in the case leads to relatively larger effort overruns. However, a Mann-Whitney test did not find the differences in the distribution of the BREbias for both QEs and AEs (44 co-located PCs and six multi-site PCs) to be statistically significant across two types of PCs, i.e., co-located and multi-site. This may be due to the very small number of the PCs in the multi-site category.

Moreover, in order to see whether multi-site development phenomena has a statistically significant impact on the results of the statistical tests reported in 4.2 (Table 6), Section 4.4.1, 4.4.2 and 4.4.3, we removed the multi-site PCs from our sample, and re-performed these tests. All tests returned similar results with minor changes in the resulting p-values. The changes were so insignificant that they did not lead to any reversal in the corresponding null hypotheses testing results.

### 4.5. Results from the interviews

Besides understanding the effort estimation processes used in the case, the interviews were also used to discuss the results with the

Table 10 Mean and median BREbias for both estimates (QE and AE) across all maturity levels.

| Team maturity   | No. and sizes of PCs             |   Mean (QE) |   Mean (AE) |   Median (QE) |   Median (AE) |
|-----------------|----------------------------------|-------------|-------------|---------------|---------------|
| A               | 19 (S: 3 , M: 8 , L: 4 , VL: 4)  |        0.90 |        0.60 |          0.14 |          0.55 |
| B               | 12 (S: 3 , M: 6 , L: 3 , VL: 0)  |        0.35 |        0.26 |         -0.27 |          0.04 |
| C               | 26 (S: 4 , M: 13 , L: 5 , VL: 4) |       -0.22 |        0.40 |         -0.02 |          0.26 |
| D               | 3 (S: 0 , M: 1 , L: 0, VL: 2)    |       -0.09 |       -0.08 |          0.32 |         -0.01 |

S = Small, M = Medium, L = Large, VL = Very Large

32

Table 11 Mean and median BREbias for both estimates (QE and AE) for two groups of teams.

| Team maturity     |   No. of PCs |   Mean (QE) |   Mean (AE) |   Median (QE) |   Median (AE) |
|-------------------|--------------|-------------|-------------|---------------|---------------|
| Less mature teams |           31 |        0.68 |        0.60 |          0.03 |          0.33 |
| More mature teams |           29 |       -0.20 |        0.26 |          0.08 |          0.25 |

Table 12 Mean and median BREbias for both estimates (QE and AE) for co-located and multi-site PCs.

| PC type    |   Mean (QE) |   Mean (AE) |   Median (QE) |   Median (AE) |
|------------|-------------|-------------|---------------|---------------|
| Co-located |        0.41 |        0.41 |          0.09 |          0.34 |
| Multi-site |        1.51 |        1.79 |          1.28 |          1.18 |

participants. Information about the four interviewees are provided in Table 1 in Section 3. The interviewees were asked about the following: i) their background and experience in the company and the case, ii) their role in the effort estimation processes, iii) how various factors impact the accuracy of the effort estimates, and iv) the main reasons for effort overruns. The information will be used in the discussion section to further explain the results presented above.

## 5. Discussion

Table 13 presents the summary of results for each research question. In this section we further discuss the results presented in Section 4 in the light of our discussion with interviewees.

### 5.1. Effort estimation processes (RQ1)

Our interviews show that it is mainly the scale of a PC project that makes it challenging to estimate and plan. The scale includes many factors beyond PC size, such as the number of sites involved, the number of stakeholders involved in the process, the size and complexity of the legacy code, etc. The coordination between different types of stakeholders involved in the estimation processes also introduces challenges (see Section 4.1 for stakeholders details). Research shows that coordination challenges exacerbate issues in multi-team projects [11]. Despite these challenges, a reasonable proportion of PCs (1/3, see Table 4) are accurately estimated within a 25% error margin at both quotation and analysis stages.

The involvement of the mature teams in the analysis stage estimation process is an important practice. The interviewed architect and project manager both suggested that it helps in arriving at better estimates. Previous studies [38,39] found that the involvement of the development team members in the estimation process improves estimation accuracy. Whenever possible, the teams should provide their input in the estimation process.

Table 13 Summary of results.

| Research Question                            | Results                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|----------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| RQ1: Effort estimation process               | Factors related to scale (e.g., PC size, number of sites/teams involved, size and complexity of legacy code) makes estimation and planning more challenging. The involvement of the development teams in the estimation process helps in arriving at better estimates                                                                                                                                                                                                                                                                                                                                                                                                                         |
| RQ2: Accuracy of estimates                   | Overall, underestimation is the dominant trend. Re-estimation at the analysis stage improves estimation accuracy. However, it increases the overoptimism bias. Requirements related issues (such as lack of details and changes) are the main reason for effort overruns.                                                                                                                                                                                                                                                                                                                                                                                                                     |
| RQ3 and RQ4: Factors affecting the estimates | It is much more challenging to estimate large PC tasks. PCs of large size were found to have larger magnitude of effort overruns. Less mature teams are more likely to incur larger magnitude of effort overruns. Late changes in requirements for high priority PCs, after quotation approval stage, reduces the accuracy of the QEs. On the other side early start and dedicated capacity of teams improves the accuracy of AEs of high priority PCs. PCs developed in multi-site development setting have larger magnitude of effort overruns than PCs developed in co-located setting. It should be noted that only six PCs in our sample of 60 PCs were developed in multi-site setting. |

### 5.2. Accuracy of estimates (RQ2)

Our analysis showed that, overall, underestimation is the dominant trend at both quotation and analysis stages. This is in line with the results of other estimation studies [9]. The interviewees attributed the inaccuracies in the effort estimates mainly to the following challenges that they encounter in this very large-scale distributed agile project:

- Requirements related issues such as lack of details and changes in the requirements.
- Lack of expertise of newly on-boarded teams results in delays.
- Dependencies (such as for code reviews) on specific human resources (e.g., product architects) introduce delays.
- Project scale and distribution across multiple sites.
- Underestimating the technical complexity of some large PCs.

All interviewees stressed the importance of better requirements to be able to estimate more effectively. In a survey of 300 software professional, Grimstad et al. [40] found that the frequently changing, new and lack of well-defined requirements commonly contribute to estimation inaccuracy.

Our results show that the AEs are more accurate than the QEs. However, underestimation bias increases at the analysis stage. The interviewees suggest that the availability of more detailed information and knowledge of the teams and their input at the analysis stage might have increased the estimators' optimism, resulting in relatively higher underestimation. Underestimation bias is relatively less evident at quotation stage, where in 30% of the PCs the effort is overestimated (see Table 4). At quotation stage, the estimators are more conservative in their estimates mainly due to a high level of uncertainty, lack of detail in the requirements, and that the PCs have not yet been assigned to a development team (i.e., the development team's maturity level is unknown).

### 5.3. Factors affecting the effort estimates (RQ3 and RQ4)

We identified four factors that impact the accuracy of the effort estimates (Section 4.3) and analyzed how these factors affect the effort estimates (Section 4.4). We now discuss these factors in the light of the interview results.

We found statistically significant differences in the distribution of BREbias, for both types of effort estimates (QE and AE), across PCs of different sizes. For smaller PCs, there is a tendency to overestimate, while for large and very large PCs our results show a large

33

underestimation bias. The interviewees attribute this to the inherent difficulty in estimating large PCs, whereby estimators underestimate the likely complexities and technical challenges. Moreover, the development of large PCs involves more unanticipated challenges and risks related to project management, coordination, design, and architecture, resulting in potentially large delays. It is more challenging to estimate large projects due to their inherent complexity [41].

Moløkken-Østvold and Furulund [35] also identified a tendency of larger effort overruns for projects of large size. They used actual effort spent to classify projects into big and small ones. We also used actual effort spent to classify PCs into four categories to see if the PC size has any impact on the effort overruns. Ropponen and Lyytinen [36] found that project size has an impact on the scheduling and timing risks. They noted that larger projects, in terms of person months and actual cost, perform significantly worse than smaller projects.

#### 5.3.2. Team maturity

Team maturity also impacted the effort estimates. Our results show that PCs developed by mature teams have more accurate effort estimates. In the present case, 11 teams were on-boarded relatively recently. They are the least mature teams in our dataset and are incurring higher effort overruns than the more mature teams. Tanveer et al. [19] also found that the developer's knowledge and experience affect the accuracy of the effort estimates. Team related factors, such as team's skill level and prior experience, are considered as important drivers of the development effort [42]. To mature, newly on-boarded teams require a lot of time and mentoring support from product architects in Sweden [37]. The mentoring support provided by the product architects is critical to achieving technical consistency, which otherwise is hard to maintain in such projects that scale up involving several agile teams at different levels of maturity [11].

The interviewees suggested that mature teams perform better than quotation estimates due to a better understanding of the product architecture and the high technical competence. At the analysis stage estimation, team maturity is not a significant factor according to our regression analysis (see Section 4.3). This might be because the team's maturity is already accounted for in the AEs, as the estimators are aware of the team which is going to work on the PC being estimated.

#### 5.3.3. Customer priority

Customer priority was also identified as a factor impacting the effort estimates' accuracy. The results show a contrasting pattern, i.e., effort estimates of PCs with high priority are more accurate at analysis stage (AE) and less accurate at quotation stage (QE), while it is the other way around in case of PCs with normal priority. The interviews revealed that for high priority PCs there is relatively more emphasis to shorten lead

times by ensuring dedicated capacities for these high priority PCs. Moreover, as the work is initiated relatively quickly on most of the high priority PCs, more is known when the estimation at the analysis stage is performed. More information implies less uncertainty, which could be a reason for the relatively better analysis stage estimates (AE). The interviewees attributed the relatively higher inaccuracy of QEs for high priority PCs mainly to the late changes in requirements after the quotation stage, which is much more common in case of high priority PCs.

#### 5.3.4. Multi-site development

Six PCs in our dataset were developed in multi-site settings. It is a too small number to perform a generalizable quantitative analysis. Nevertheless, in our limited sample the multi-site PCs have a stronger underestimation bias than co-located PCs, i.e., they incur larger effort overruns (as compared to the estimates). The interviewees attribute this to the inherent difficulties related to communication and coordination present in multi-site arrangements. Global barriers related to time, distance and culture in multi-site development have been identified as important cost contributors in other studies as well [43]. Herbsleb and Mockus [8] found that multi-site development introduces significant delays during the task development. Dikert et al. [11] identified that managers in several organizations find it challenging to create and estimate user stories in large-scale distributed agile projects. This impact of multi-site development on effort estimation needs to be further investigated, preferably with a larger dataset.

## 6. Threats to validity

For our discussion, we use the classification of threats to validity by Runeson and Hȵst [20]. Furthermore, we also discuss conclusion validity [44].

Reliability is related to the repeatability of a study and how data is collected and analyzed [20]. To minimize this threat, we designed and followed an explicit, detailed case study protocol, following the guidelines by Runeson and Höst [20]. Furthermore, several researchers were involved in the design and execution of our investigation to minimize dependencies based on particular individuals. In addition, our observations and findings were verified with the company representatives to avoid false interpretations.

Internal validity is related to factors that researchers are unaware of or cannot control regarding their effect on the variables under investigation [20]. The effort estimates' accuracy, how the estimates are obtained (estimation process) and actual effort in projects are constructs influenced by different factors, such as team maturity. It is therefore difficult to identify causal relationships between them since there are many confounding factors. The factors accounted for in our investigation do not constitute an exhaustive list of factors that impact effort estimation. They were identified through our discussions with the interviewees and the unit manager. Further, reliable data was available about these factors only. Nevertheless, the investigated factors are reported by related literature and also by the interviewees. Regarding the qualitative part of our research (semi-structured interviews), the main internal validity threats are investigator bias and interviewee bias. To mitigate these threats, three researchers were involved with the design of the interview guides (investigator triangulation). We mitigated interviewee bias by interviewing people with different roles (data triangulation). However, our interview sample consists of only one person in each of the roles relevant to the effort estimation process. It is possible that their views and explanations are not shared by other people involved in the case project. The interviewees are working in the case company for a long time (see Table 1) and are involved in the estimation process, and therefore have a good understanding of the estimation process and the factors investigated in this study.

Construct validity reflects how well the measures used actually represent the constructs the study intends to measure [20]. The main threat of this category related to our investigation is the mono-method

34

bias (only one method to measure a construct). Although just one measurement method was used to measure each construct, we crosschecked different documents to increase the reliability of the collected data, with the special focus on the collected actual effort. For example, we compared the data on progress reports and time reports to see whether the hours reported were in line with the number of people working in a given week in a particular task. Finally, we also conducted unstructured interviews with a project manager to further verify the consistency of the collected data.

External validity is concerned with the generalizability of the findings [20]. Since we employed the case study method, our findings are strongly bounded by the context of our study. In addition, the investigated case involved only one project in one company. We investigated the impact of four factors on effort estimation. However, considering the above-mentioned limitations, we believe that it is important to investigate their impact in other cases. To mitigate this threat, we attempted to detail the context of our study as much as possible, complying with corporate confidentiality concerns. To mitigate this threat, we attempted to describe the context of our study in as much detail as possible. This makes it easier to relate the present case to similar cases.

Conclusion validity is concerned with the correctness of conclusions regarding relationships in the analyzed data [44]. The main threats of this category related to our investigation are the low reliability of measures due to noise and low statistical power. To mitigate the first threat, we conducted an unstructured interview with a project manager to verify the consistency of the collected data. Regarding statistical power, we investigated the largest number of tasks possible. However, it is important to emphasize that it is just a sample and does not cover all product customization tasks carried in the investigated case.

## 7. Conclusion

This study reports the results of a case study conducted in Ericsson AB with the aim to investigate the effort estimation in a large-scale distributed project. The case is related to a large telecommunication product, which is being evolved for over 20 years by geographically distributed agile teams. We used archival research to collect data about 60 Product Customization (PC) tasks involving 18 different teams in Sweden, India, Italy, and USA.

RQ1: Effort estimation process: Effort estimation process is carried out at two stages in the case: quotation and analysis. At the quotation stage, the system manager along with the SAT prepares the QE to support the customer unit in deciding whether there is a business case in approving the PC for development. At the analysis stage, a more detailed analysis is performed of those PCs whose QEs have been approved by the customer unit. The assigned SAT member leads this analysis to propose a solution and effort estimate of the PC.

RQ2: Accuracy of the effort estimates: The results showed that underestimation is the more frequent trend at both quotation and analysis stages. The estimates at the analysis stage (AEs) were found to be more accurate than the QEs. However, they have significantly higher optimism bias as compared to QEs.

RQ3 and RQ4: Factors impacting effort estimates: Based on our analysis of 60 PCs from one project within one organization, we identified PC size, team maturity, customer priority and multi-site development as factors that impact the accuracy of the effort estimates. The results indicate that PC size has a strong influence on the effort estimates' accuracy and bias, i.e., increase in PC sizes were found to be strongly related to the rise in the underestimation bias. We also identified that the mature teams, due to their experience and technical competence, are less likely to incur large delays. Furthermore, PCs with high priority in terms of having dedicated capacity have better analysis stage estimates mainly due to the early start of work on them. Furthermore, the results also indicated that the multi-site PCs have a larger magnitude of effort overruns as compared to the co-located PCs. The identified correlations between effort estimates and these factors (e.g., PC size, team maturity, customer priority and multi-site development) needs to be further investigated before drawing any conclusions.

These results have important implications for practice. Software practitioners, working in similar contexts, should consider the following aspects when estimating:

- As underestimation is the more dominant trend, it is important to consider factors (e.g., PC size, team maturity, etc.) that could potentially add delays in the project. The identification and consideration of these factors would be helpful in reducing over-optimism bias.
- It is important to involve all concerned stakeholders (e.g., system managers, project manager, architects, design lead) in the estimation process. Specifically, software architects have a pivotal role in the estimation process due to their understanding of the product's architecture, which allows them to effectively perform an impact analysis of new requirements/tasks at the system level.
- Re-estimation at the analysis stage improves the effort estimates. At this stage, estimators know more about the requirements and the assigned team(s). These refined estimates at the analysis stage support project managers in monitoring the progress on the task development.

## Appendix A. BREbias QE regression model details and plots

Table A.1

BREbias QE regression analysis: ANOVA.

Table A.2

|            |   Sum of Squares |   df |   Mean Square |     F |   Sig |
|------------|------------------|------|---------------|-------|-------|
| Regression |            93.21 |    2 |         46.60 | 20.98 | 0.000 |
| Residual   |           126.61 |   57 |          2.22 |       |       |
| Total      |           219.82 |   59 |               |       |       |

BREbias QE regression coefficients' details.

Table A.3

|               |   Unstd. coeffs. B |   Std. error |   Std. coeffs. B |     t |   Sig |   Tolerance |
|---------------|--------------------|--------------|------------------|-------|-------|-------------|
| Constant      |              -0.73 |         0.41 |                  | -1.78 |  0.08 |             |
| Team Maturity |              -0.56 |         0.20 |            -0.28 | -2.78 | 0.007 |       0.996 |
| PC Size       |               1.22 |         0.20 |             0.61 |  6.01 | 0.000 |       0.996 |

BREbias QE regression models' summary.

|   Variables |   R 2 | Adjusted R 2   | PC size   | PC priority   | Team maturity   |
|-------------|-------|----------------|-----------|---------------|-----------------|
|           3 |  0.42 | 0.39 0.40      | ✓ ✓       | ✓             | ✓ ✓             |
|           2 |  0.42 |                |           | ✓             |                 |

35

- PC size was found to be strongly related to the effort estimates' accuracy and bias. Large sized requirements/tasks are more likely to incur large effort overruns.
- Mature teams should be involved in the effort estimation process as they have architectural knowledge and expertise.
- Less mature teams need more time to complete the tasks, and hence are more likely to incur effort overruns.
- Multi-site development, wherein geographically distributed teams collaboratively work on a task, exacerbates the underestimation bias.

As for research, the identified factors need to be further investigated in other contexts. The practitioners in the investigated case use expert judgment to estimate the software development effort. Expert judgment is the most widely used estimation technique [16]. We plan to investigate how the explicit consideration of relevant factors with the help of a checklist supports experts in arriving at better and informed effort estimates.

## Acknowledgments

This research work is partially supported by the Swedish Knowledge Foundation under the grant Nr. 2012/0200 (2013-2016) and Ericsson Software Research.

Fig. A.1. Histogram of residuals.

![Image](Usman%20et%20al.%20-%202018%20-%20Effort%20estimation%20in%20large-scale%20software%20development%20An%20industrial%20case%20study_artifacts/image_000009_3503ee12277194c331e4be278dbdf237cde8ae4a4475a2defcf82cf2d3ad7ecc.png)

Fig. A.2. Normal PP Plot of regression standardized residuals.

![Image](Usman%20et%20al.%20-%202018%20-%20Effort%20estimation%20in%20large-scale%20software%20development%20An%20industrial%20case%20study_artifacts/image_000010_bf87a5da0afc0cad27be718e02b73ba1ef2a9ca14234de46b5d560246c4d8b29.png)

36

Fig. A.3. Scatter plot standardized residuals and predicted values.

![Image](Usman%20et%20al.%20-%202018%20-%20Effort%20estimation%20in%20large-scale%20software%20development%20An%20industrial%20case%20study_artifacts/image_000011_05a4d358c4d2d93f40bcdf2ad1d80bd45675eb10cf3eec1e57938ac6db792bd6.png)

## Appendix B. BREbias AE regression model details and plots

Table B.1

BREbias AE regression: ANOVA.

Table B.2

|            |   Sum of squares |   df |   Mean square |    F |   Sig |
|------------|------------------|------|---------------|------|-------|
| Regression |            16.36 |    2 |          8.18 | 6.79 | 0.002 |
| Residual   |            68.69 |   57 |          1.21 |      |       |
| Total      |            85.05 |   59 |               |      |       |

BREbias AE regression coefficients' details.

Table B.3

|             |   Unstd. coeffs. B |   Std. error |   Std. coeffs. B |      t |   Sig. |   Tolerance |
|-------------|--------------------|--------------|------------------|--------|--------|-------------|
| Constant    |              -0.07 |         0.25 |                  |  -0.27 |   0.79 |             |
| PC Priority |              -0.69 |         0.31 |            -0.29 | -2.251 |  0.028 |       0.862 |
| PC Size     |               0.57 |         0.16 |             0.45 |   3.54 |  0.001 |       0.862 |

BREbias AE regression models' summary.

|   Variables |   R 2 | Adjusted R 2   | PC size   | PC priority   | Team maturity   |
|-------------|-------|----------------|-----------|---------------|-----------------|
|           3 |  0.19 | 0.15 0.16      | ✓ ✓       | ✓ ✓           | ✓               |
|           2 |  0.19 |                |           |               |                 |

37

Fig. B.1. Histogram of residuals.

![Image](Usman%20et%20al.%20-%202018%20-%20Effort%20estimation%20in%20large-scale%20software%20development%20An%20industrial%20case%20study_artifacts/image_000012_01189a7ae78cca37abe9d3612a358de2b5ac7b6b5119e9c36b238578df9fba56.png)

Fig. B.2. Normal PP Plot of regression standardized residuals.

![Image](Usman%20et%20al.%20-%202018%20-%20Effort%20estimation%20in%20large-scale%20software%20development%20An%20industrial%20case%20study_artifacts/image_000013_6a8e824a0dafc952744d31d258a9019531418d240cce9a7ffcb42f2ef48ee57c.png)

38

## References

- [1] [N. Ramasubbu, M. Cataldo, R.K. Balan, J.D. Herbsleb, Configuring global software teams: a multi-company analysis of project productivity, quality, and profits, Proceedings of the 33rd International Conference on Software Engineering - ICSE'11, (2011), pp. 261-270.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0001)
- [2] [E. Conchúir, P.J. Agerfalk, H.H. Olsson, B. Fitzgerald, Global software development: where are the benefits? Commun. ACM 52 (8) (2009) 127-131.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0002)
- [3] [A.B. Bondi, J.P. Ros, Experience with training a remotely located performance test team in a quasi-agile global environment, Proceedings of the Fourth IEEE International Conference on Global Software Engineering, IEEE Computer Society, (2009), pp. 254-261. Washington, DC, USA](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0003)
- [4] J.D. Herbsleb, D. Moitra, Global software development, IEEE Softw. 18 (2) (2001) 16-20.
- [5] [D.C. Gumm, Distribution dimensions in software development projects: a taxonomy, IEEE Softw. 23 (5) (2006) 45-51.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0005)
- [6] [H. Holmström, E.O. Conchúir, J. Agerfalk, B. Fitzgerald, Global software development challenges: a case study on temporal, geographical and socio-cultural distance, First IEEE International Conference on Global Software Engineering (ICGSE'06), (2006), pp. 3-11.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0006)
- [7] [J.A. Espinosa, N. Nan, E. Carmel, Do gradations of time zone separation make a difference in performance? a first laboratory study, Second IEEE International Conference on Global Software Engineering (ICGSE'07), (2007), pp. 12-22.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0007)
- [8] [J.D. Herbsleb, A. Mockus, An empirical study of speed and communication in globally distributed software development, IEEE Trans. Softw. Eng. 29 (6) (2003) 481-494.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0008)
- [9] [K. Moløkken, M. Jørgensen, A review of software surveys on software effort estimation, Proceedings of the 2nd International Symposium on Empirical Software Engineering, IEEE, (2003), pp. 223-230.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0009)
- [10] [F. Evbota, E. Knauss, A. Sandberg, Scaling up the Planning Game: Collaboration Challenges in Large-scale Agile Product Development, Lecture Notes in Business Information Processing, (2016), pp. 28-38.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0010)
- [11] [K. Dikert, M. Paasivaara, C. Lassenius, Challenges and success factors for large-scale agile transformations: a systematic literature review, J. Syst. Softw. 119 (2016) 87-108.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0011)
- [12] [M. Usman, E. Mendes, F. Weidt, R. Britto, Effort estimation in agile software development: a systematic literature review, Proceedings of the 10th International Conference on Predictive Models in Software Engineering, PROMISE'14, (2014), pp. 82-91.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0012)
- [13] [R. Britto, V. Freitas, E. Mendes, M. Usman, Effort estimation in global software development: a systematic literature review, 2014 IEEE 9th International Conference on Global Software Engineering, (2014), pp. 135-144.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0013)
- [14] [M. Jørgensen, M. Shepperd, A systematic review of software development cost estimation studies, IEEE Trans. Softw. Eng. 33 (1) (2007) 33-53.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0014)
- [15] [P. Björndal, K. Smiley, P. Mohapatra, Global Software Project Management: A Case Study, Software Engineering Approaches for Offshore and Outsourced](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0015)

39

Fig. B.3. Scatter plot standardized residuals and predicted values.

![Image](Usman%20et%20al.%20-%202018%20-%20Effort%20estimation%20in%20large-scale%20software%20development%20An%20industrial%20case%20study_artifacts/image_000014_4705e5337bf896253363933fe984f1c6a8e7b90392fefba24026c97a62985964.png)

- [Development: 4th International Conference, SEAFOOD 2010, Proceedings, Springer Berlin Heidelberg, Berlin, Heidelberg, St. Petersburg, Russia, June 17-18, 2010, 2010, pp. 64-70.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0015)
- [16] [M. Jørgensen, A review of studies on expert estimation of software development effort, J. Syst. Softw. 70 (1) (2004) 37-60.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0016)
- [17] [B. Tanveer, L. Guzmán, U.M. Engel, Understanding and improving effort estimation in agile software development: an industrial case study, Proceedings of the International Workshop on Software and Systems Process, ICSSP '16, (2016), pp. 41-50.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0017)
- [18] [V. Lenarduzzi, I. Lunesu, M. Matta, D. Taibi, Functional Size Measures and Effort Estimation in Agile Development: A Replicated Study, Lecture Notes in Business Information Processing volume 212, (2015), pp. 105-116.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0018)
- [19] [B. Tanveer, L. Guzmán, U.M. Engel, Effort estimation in agile software development: case study and improvement framework, J. Softw. 29 (11) (2017) 1-14.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0019)
- [20] [P. Runeson, M. Höst, A. Rainer, B. Regnell, Case Study Research in Software Engineering: Guidelines and Examples, John Wiley &amp; Sons, 2012.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0020)
- [21] [M. Patton, Qualitative Research &amp; Evaluation Methods: Integrating Theory and Practice, SAGE Publications, 2014.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0021)
- [22] [M. Shepperd, M. Cartwright, G. Kadoda, On building prediction systems for software engineers, Empirical Softw. Eng. 5 (3) (2000) 175-182.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0022)
- [23] [B.A. Kitchenham, L.M. Pickard, S.G. MacDonell, M.J. Shepperd, What accuracy statistics really measure, IEE Proc. Softw. 148 (3) (2001) 81-85.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0023)
- [24] [M. Jørgensen, A critique of how we measure and interpret the accuracy of software development effort estimation, First International Workshop on Software Productivity Analysis and Cost Estimation, (2007), pp. 15-21.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0024)
- [25] [V. Mahnič, T. Hovelja, On using planning poker for estimating user stories, J. Syst. Softw. 85 (9) (2012) 2086-2095.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0025)
- [26] [K. Moløkken-Østvold, N.C. Haugen, H.C. Benestad, Using planning poker for combining expert estimates in software projects, J. Syst. Softw. 81 (12) (2008) 2106-2117.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0026)
- [27] F. Wilcoxon, Individual comparisons by ranking methods, Biometrics Bull. 1 (6) (1945) 80-83.
- [29] [H.B. Mann, D.R. Whitney, On a test of whether one of two random variables is stochastically larger than the other, Annals Math. Stat. (1947) 50-60.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0029)
- [30] [N. Cliff, Ordinal Methods for Behavioral Data Analysis, Lawrence Erlbaum Associates, Inc., 1996.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0030)
- [31] A.N. Kolmogorov, Sulla determinazione empirica di una legge di distribuzione, 1933.
- [32] [J. Durbin, G.S. Watson, Testing for serial correlation in least squares regression: i, Biometrika 37 (3/4) (1950) 409-428.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0031)
- [33] [T.S. Breusch, A.R. Pagan, A simple test for heteroscedasticity and random coefficient variation, Econometrica (1979) 1287-1294.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0032)
- [34] [R.D. Cook, Detection of influential observation in linear regression, Technometrics 19 (1) (1977) 15-18.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0033)
- [35] [K. Moløkken-Østvold, K.M. Furulund, The relationship between customer](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0034)

[collaboration and software project overruns, Agile Conference (AGILE), 2007, IEEE, (2007), pp. 72-83.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0034)

- [36] [J. Ropponen, K. Lyytinen, Components of software development risk: how to address them? a project manager survey, IEEE Trans. Softw. Eng. 26 (2) (2000) 98-112.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0035)
- [37] R. Britto, D. Smite, L.O. Damm, Software architects in large-scale distributed projects: an ericsson case study, IEEE Softw. 33 (6) (2016) 48-55, http://dx.doi.org/ 10.1109/MS.2016.146.
- [38] [M. Jørgensen, An attempt to model software development effort estimation accuracy and bias, Proceedings of Conference on Empirical Assessment in Software Engineering-2003 (EASE 2003), (2003), pp. 117-128.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0037)
- [39] [A.L. Lederer, J. Prasad, Information systems software cost estimating: a current assessment, J. Inf. Technol. 8 (1) (1993) 22-33.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0038)
- [40] [S. Grimstad, M. Jorgensen, K. Molokken-Ostvold, The clients' impact on effort](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0039)

40

[estimation accuracy in software development projects, Software Metrics, 2005. 11th IEEE International Symposium, IEEE, (2005), p. 10.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0039)

- [41] [S. Grimstad, M. Jørgensen, A framework for the analysis of software cost estimation accuracy, Proceedings of the 2006ACM/IEEE international symposium on Empirical software engineering, ACM, (2006), pp. 58-65.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0040)
- [42] [M. Usman, E. Mendes, J. Börstler, Effort estimation in agile software development: a survey on the state of the practice, Proceedings of the 19th International Conference on Evaluation and Assessment in Software Engineering, EASE'15, (2015), pp. 12:1-12:10.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0041)
- [43] [R. Britto, E. Mendes, J. Börstler, An empirical investigation on effort estimation in agile global software development, 2015 IEEE 10th International Conference on Global Software Engineering, (2015), pp. 38-45.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0042)
- [44] [W. Trochim, J.P. Donnelly, K. Arora, Research Methods, The Essential Knowledge Base, Cengage, 2015.](http://refhub.elsevier.com/S0950-5849%2818%2930032-6/sbref0043)
