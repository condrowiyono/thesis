---
title: "Assessing the Role of Human Factors in Software Effort Estimation: A Quantitative Study"
source: "references/candidates/slr-2026/Sami and Afzal Malik - 2025 - Assessing the Role of Human Factors in Software Effort Estimation A Quantitative Study.pdf"
type: "paper"
pages: 6
converter: "docling, ocr=regions"
converted: "2026-11-02"
---

# Assessing the Role of Human Factors in Software Effort Estimation: A Quantitative Study

National University of Computer and Emerging Sciences

Muhammad Mohsin Sami FAST School of Computing Lahore, Pakistan

mhmmdmohsinsami59@gmail.com

Abstract-Accurate effort and cost estimation is vital for software project success and even though human factors play a major role in estimation accuracy, they are often overlooked. This study explores the quantitative impact of some of these human factors by designing and conducting an effort estimation-related experiment involving 20 past real-life projects and 40 software industry professionals. Information about software development experience (total as well as project management-related) was obtained from each practitioner who was also asked to attempt the standard Five Factor Model personality test. These practitioners were then assigned to different four-member teams and each team was asked to estimate the software development effort (in person hours) for four different past projects using Planning Poker. The Weighted Team Homogeneity Index (WTHI) metric was used to quantitatively measure the homogeneity of these teams. Once all the estimation sessions had been completed, these teams were then clustered into different groups for determining the stand-alone impact of experience and team homogeneity on estimation accuracy. Estimation accuracy of all teams was measured using the widely-used mean magnitude of relative error (MMRE) metric. Experiment results reveal that, by and large, more experienced and more homogeneous teams come up with more accurate effort estimates. Thus, software project managers should consider both experience and homogeneity while staffing their teams at project inception.

Index Terms-Effort Estimation, Estimation Accuracy, Experience, Five Factor Model, Human Factors, Mean Magnitude of Relative Error (MMRE), Planning Poker, Team Diversity, Team Homogeneity Index (THI), Weighted Team Homogeneity Index (WTHI).

## I. INTRODUCTION

In the early days of software development, both technology and human factors were considered essential. However, as technology advanced, the focus gradually shifted towards technical aspects of software development often neglecting people-related factors such as interpersonal interactions and organizational structures. Research consistently highlights that human factors are crucial for software project success with team-related issues being a leading cause of project failures [1]. Even though modern agile software development methodologies like XP [2] and software cost estimation models like COCOMO II [3] consider human factors such as experience and abilities, much of the focus in software engineering has remained on technical aspects, often at the expense of human factors. This research tries to quantitatively examine the impact Ali Afzal Malik FAST School of Computing National University of Computer and Emerging Sciences Lahore, Pakistan ali.afzal@nu.edu.pk of some of these human factors on software effort estimation accuracy.

Software project managers often struggle with estimating resources, schedule, and effort at the start of a project due to limited information. Various techniques have been proposed to tackle this challenge [4]. Algorithmic models, analogy-based estimation, and expert judgment are some of the commonly used estimation approaches. Group-based expert judgment approaches like Wideband Delphi [5] and Planning Poker [6] are particularly valuable when relevant past project data is limited. However, these techniques are influenced by human factors such as communication, collaboration, and team dynamics, which can significantly impact estimation accuracy [7].

This study explores the impact of two human factors on effort estimation accuracy in software projects. In particular, it attempts to answer the following research questions (RQs):

RQ1 What is the impact of team experience on software effort estimation accuracy?

RQ2 What is the impact of team homogeneity on software effort estimation accuracy?

The next section presents related prior work while Section III provides a brief summary of the background concepts needed to understand this research. Section IV contains a detailed discussion of our research methodology. An analysis of our study results in the context of the RQs posed earlier is presented in Section V. Potential threats to validity of our findings along with their mitigation is discussed in Section VI. Finally, Section VII summarizes the key insights and provides recommendations for future work.

## II. RELATED WORK

Realizing that humans are the most important ingredient of software development and evolution, a number of researchers have tried to study the role played by human factors in various aspects of software development. Chagas et al. [8] conducted a systematic literature review to identify the human factors which play an important role in agile projects. Communication, collaboration, and trust were found to be the most cited human factors. The importance of communication and collaboration was further corroborated by a tertiary study conducted by Dutra, Diirr, and Santos [7] which revealed that knowledge and motivation were also among the most investigated human factors.

Magazinius and Feldt [9] conducted a qualitative study comprising 4 semi-structured interviews of experienced software project managers to explore the role of human and organizational factors in software cost estimation. They found multiple human aspects such as emotional attachment, pact building, and civil disobedience that could potentially affect cost estimates. Later, Lenarduzzi [10] also studied the impact of social factors on software effort estimation by conducting a qualitative study comprising semi-structured interviews of software developers working on projects following agile processes. Communication and work pressure were found to be very important social factors during the effort estimation stage.

As is evident from the aforementioned overview of previous work in this area, past research has identified the various human factors that influence different aspects of software development and maintenance. Similarly, qualitative studies exploring the impact of some of these human factors on software effort and cost estimation are also available. However, to the best of our knowledge, no previous research has explored the quantitative impact of team experience and team homogeneity on the accuracy of software effort estimates. This study aims to fill this gap.

## III. BACKGROUND CONCEPTS

The following subsections briefly summarize the main concepts and metrics used in this research.

### A. Average Experience

This is the average experience in years of all members in a team. It is calculated by summing the years of experience of each individual team member and then dividing that sum by the number of team members. Two types of average experience are calculated i.e. average total experience and average project management (PM) experience. Average total experience considers work experience in all software development roles while average PM experience considers work experience in the role of a project manager only.

### B. FFM

Five Factor Model (FFM) [11] also known as the Big Five model is a widely used trait-based personality model. It uses five personality traits i.e. openness, conscientiousness, extroversion, agreeableness, and neuroticism.

### C. WTHI

Qamar and Malik [12] introduced the Five Factor Model (FFM)-based Team Homogeneity Index (THI) metric to quantify the abstract notion of team homogeneity. They also looked at the impact of THI on software quality and team productivity. Later, Qamar and Malik [13] proposed an improved version of THI called the Weighted Team Homogeneity Index (WTHI). Unlike THI, WTHI was calculated by using weights for all five personality traits of the FFM. These weights were obtained by engaging practitioners via an industry survey. It was found that WTHI had a stronger correlation with software quality and team productivity.

THI is derived by comparing each team member's personality trait scores with those of others on the team. We use an open-source FFM-based personality test to obtain these traits. THI is calculated by determining the team's heterogeneity for each trait, taking the mean, and then subtracting this value from 1. To calculate WTHI, we multiply heterogeneity with weights before subtracting from 1.

### D. MRE and MMRE

Magnitude of Relative Error (MRE) [14] is an estimation accuracy metric computed by comparing the actual effort to the estimated effort of a single project. A related metric called the Mean Magnitude of Relative Error (MMRE) [15] is derived from MRE and is calculated by taking the mean of all MREs for multiple projects. MMRE is one of the most commonly used metrics for evaluating the performance of different software prediction models [16].

### E. Planning Poker

Planning Poker [17] is a group consensus-based estimation technique widely used in software projects following the agile Scrum process. Estimation team members using this technique employ a deck of playing cards often numbered using the Fibonacci sequence. Multiple estimation iterations are usually required before convergence and consensus is achieved on the estimated effort for a particular user story, feature, or project.

## IV. RESEARCH METHODOLOGY

In this study, we conducted an effort estimation-related experiment using 20 completed real-world projects and 40 practitioners. Ten teams of four practitioners each were formed and each team was assigned four unique projects for effort estimation using Planning Poker. The estimated efforts were then compared to actual efforts and the differences were analyzed with respect to variation in team experience and diversity. Fig. 1 shows the main steps of our research methodology and the following subsections describe the details of each step.

### A. Project Collection

Feature lists and actual effort data of 20 completed realworld projects were collected from the industry. As shown in Table I, these projects belonged to various domains such as health care, e-commerce and management.

### B. Form Design

This experiment required collection of two different types of data. Therefore, two different forms were designed.

1) Form 1: This form was designed to record information about individual participants [18]. It collected information like experience (years), qualification, designation, role, and personality traits (using FFM personality test).

2) Form 2: This form was designed to record the details of the estimations performed by the teams [19]. It collected information like effort estimate, number of iterations, and session duration.

### C. Individual's Information Collection

After form 1 was designed, it was later shared with interested software professionals. A total of 40 practitioners signed up for our experiment.

### D. Teams Formation and WTHI Calculation

After individuals' information was collected, participants were divided into 10 teams with 4 members each and WTHI was calculated for each team. A conscious effort was made to balance these 10 teams with respect to all other factors (e.g. qualification, gender, etc.) except experience and WTHI. Table II shows a list of these 10 teams along with values of their respective average total experience, average PM experience, and WTHI.

### E. Project Assignment

After teams were formed, 4 different projects (from the set of 20 industrial projects collected earlier) were randomly assigned to each team in such a way that each project's effort was estimated by exactly two different teams. Table III shows the projects assigned to each of the 10 teams.

### F. Planning Poker Estimation

Once the projects were assigned, each team used Planning Poker to estimate the development effort in person hours (PH) of their respective projects one by one.

### G. Estimates Compilation

Form 2 was used by teams to record the details of their estimation activities. Table III shows the effort (PH) estimated by each team for their respective projects along with the number of Planning Poker iterations used and the total duration (minutes) of all the estimation iterations.

### H. Comparing Actual and Estimated Effort

Project effort estimated by each team was compared with the actual effort of that project and MRE was calculated for each project-team combination. Once MRE values were available for all 4 projects assigned to a team, a separate MMRE value was calculated for each team. These MRE and MMRE values are shown in the last two columns of Table III.

## I. Analysis

To answer our two RQs posed earlier, teams were divided into two types of clusters. One type of clusters were formed using similar WTHI values while the other type of clusters were formed using similar average PM experience. Table IV and Table V show the details of these two types of clusters.

## V. ANALYSIS AND DISCUSSION

This section provides a comprehensive analysis of our study's findings in the context of the two RQs posed earlier.

Fig. 1. Research Methodology

![Image](Sami%20and%20Afzal%20Malik%20-%202025%20-%20Assessing%20the%20Role%20of%20Human%20Factors%20in%20Software%20Effort%20Estimation%20A%20Quantitative%20Study_artifacts/image_000000_17c85ad188f224e4ec4abd68ea3888d7da682ad6fcf1e0a415d92d19cdac4ada.png)

TABLE I PROJECTS

| Project ID   | Platform   | Domain         |   Actual Effort (PH) |
|--------------|------------|----------------|----------------------|
| P1           | Web        | Health care    |                   99 |
| P2           | Web        | Health care    |                   44 |
| P3           | Web        | Health care    |                   47 |
| P4           | Web        | Health care    |                  200 |
| P5           | Web        | Health care    |                  120 |
| P6           | Web        | Management     |                  213 |
| P7           | Mobile     | E-commerce     |                 1762 |
| P8           | Web        | E-commerce     |                 1228 |
| P9           | Web        | Editor         |                  228 |
| P10          | Mobile     | Transportation |                  114 |
| P11          | Web        | Analytics      |                   74 |
| P12          | Mobile     | E-commerce     |                  230 |
| P13          | Web        | Law            |                  112 |
| P14          | Web        | Management     |                   66 |
| P15          | Web        | Devops         |                   78 |
| P16          | Web        | Management     |                  210 |
| P17          | Web        | Communication  |                  148 |
| P18          | Web        | Health care    |                   88 |
| P19          | Web        | Health care    |                   92 |
| P20          | Web        | Management     |                  164 |

### A. RQ1: Impact of team experience on software effort estimation accuracy

The three clusters shown in Table IV have been formed in such a way that the WTHI values of teams within the same cluster are similar. This allows us to study the isolated impact of variation in team experience on effort estimation accuracy.

Figures 2 - 4 show the impact of average total experience on effort estimation accuracy for each of the three similar WTHI-based clusters. It is evident from these three figures that, by and large, average total experience and MMRE have a negative relationship. This indicates that, generally speaking, software teams with higher average total experience come up with more accurate project effort estimates. This confirms the intuition that experienced personnel are a valuable asset of any organization. The impact of average PM experience on effort estimation accuracy for each of the three similar WTHI-based clusters is shown in Figures 5 - 7. Two of these three clusters (Clusters 1 and 2) strongly support the notion that software teams with higher average PM experience are likely to come up with more accurate project effort estimates. One cluster (Cluster 3), however, appears to be an anomaly. This anomaly (see Fig. 7) could be due to the factors such as team dynamics and project context.

TABLE II TEAMS

| Team    |   Avg. Total Exp (Years) |   Avg. PM Exp (Years) |   WTHI |
|---------|--------------------------|-----------------------|--------|
| Team 1  |                     3.26 |                  0.75 |   0.41 |
| Team 2  |                     2.63 |                  0.50 |   0.32 |
| Team 3  |                     2.63 |                  0.50 |   0.59 |
| Team 4  |                     3.50 |                  0.63 |   0.35 |
| Team 5  |                     3.50 |                  0.88 |   0.47 |
| Team 6  |                     3.75 |                  0.38 |   0.67 |
| Team 7  |                     3.83 |                  0.75 |   0.67 |
| Team 8  |                     3.32 |                  0.88 |   0.48 |
| Team 9  |                     3.75 |                  0.25 |   0.32 |
| Team 10 |                     3.38 |                  0.75 |   0.48 |

TABLE III PROJECT-WISE ESTIMATES

| Team    | Project   | Estimate (PH)   | Itr.   | Dur. (Min)   | MRE       |   MMRE |
|---------|-----------|-----------------|--------|--------------|-----------|--------|
| Team 1  | P5        | 90              | 4      | 66           | 0.25      |  0.193 |
| Team 1  | P16       | 200             | 12     | 121          | 0.05      |  0.193 |
| Team 1  | P17       | 110             | 7      | 174          | 0.26      |  0.193 |
| Team 1  | P20       | 130             | 10     | 120          | 0.21      |  0.193 |
| Team 2  | P1        | 90              | 4      | 60           | 0.09      |  0.165 |
| Team 2  | P8        | 1000            | 18     | 120          | 0.19      |  0.165 |
| Team 2  | P9        | 150             | 7      | 60           | 0.34      |  0.165 |
| Team 2  | P10       | 110             | 8      | 120          | 0.04      |  0.165 |
| Team 3  | P7        | 1200            | 20     | 30           | 0.31      |  0.120 |
| Team 3  | P13       | 110             | 4      | 60           | 0.02      |  0.120 |
| Team 3  | P14       | 70              | 5      | 60           | 0.06      |  0.120 |
| Team 3  | P19       | 100             | 8      | 60           | 0.09      |  0.120 |
| Team 4  | P6        | 200             | 7      | 60           | 0.06      |  0.058 |
| Team 4  | P11       | 70              | 5      | 120          | 0.12      |  0.058 |
| Team 4  | P18       | 86              | 10     | 60           | 0.03      |  0.058 |
| Team 4  | P19       | 90              | 6      | 120          | 0.02      |  0.058 |
| Team 5  | P3        | 45              | 5      | 60           | 0.04      |  0.055 |
| Team 5  | P7        | 1750            | 20     | 75           | 0.01      |  0.055 |
| Team 5  | P9        | 200             | 6      | 60           | 0.12      |  0.055 |
| Team 5  | P10       | 120             | 6      | 70           | 0.05      |  0.055 |
| Team 6  | P1        | 96              | 6      | 120          | 0.03      |  0.061 |
| Team 6  | P4        | 205             | 12     | 60           | 0.03      |  0.061 |
| Team 6  | P13       | 100             | 9      | 60           | 0.17      |  0.061 |
| Team 6  | P16       | 205             | 10     | 60           | 0.02      |  0.061 |
| Team 7  | P5        | 100             | 5      | 45           | 0.17      |  0.105 |
| Team 7  | P8        | 1219            | 11     | 120          | 0.07      |  0.105 |
| Team 7  | P12       | 225             | 9      | 60           | 0.13      |  0.105 |
| Team 7  | P17       | 140             | 3      | 120          | 0.05      |  0.105 |
| Team 8  | P4        | 180             | 3      | 120          | 0.10      |  0.048 |
| Team 8  | P11       | 65              | 5      | 105          | 0.05      |  0.048 |
| Team 8  | P12       | 200             | 10     | 120          | 0.02      |  0.048 |
| Team 8  | P18       | 85              | 5      | 80           | 0.02      |  0.048 |
| Team 9  | P2        | 40              | 4      | 60           | 0.09      |  0.145 |
| Team 9  | P14       | 40              | 2      | 60           | 0.39      |  0.145 |
| Team 9  | P15       | 72              | 5      | 60           | 0.08      |  0.145 |
| Team 10 | P20       | 160             | 6      | 120          | 0.02      |        |
| Team 10 | P2 P3     | 45 30           | 4 3    | 60 120       | 0.02 0.36 |  0.105 |
| Team 10 | P6        | 210             | 7      | 120          | 0.01      |        |
| Team 10 | P15       | 76              | 5      | 100          | 0.03      |        |

Overall, these findings suggest that software development and project management experience should be a vital consideration while assembling estimation teams during the initial project planning activities. A more experienced team of practitioners is likely to come up with more accurate estimates of project effort.

TABLE IV SIMILAR WTHI-BASED CLUSTERS

| Team      |   Avg. Total Exp (Years) |   Avg. PM Exp (Years) |   WTHI |   MMRE |
|-----------|--------------------------|-----------------------|--------|--------|
| Cluster 1 |                          |                       |        |        |
| Team 2    |                     2.63 |                  0.50 |   0.32 |  0.165 |
| Team 4    |                     3.50 |                  0.63 |   0.35 |  0.058 |
| Team 9    |                     3.75 |                  0.25 |   0.32 |  0.145 |
| Cluster 2 |                          |                       |        |        |
| Team 1    |                     3.26 |                  0.75 |   0.41 |  0.193 |
| Team 8    |                     3.32 |                  0.88 |   0.48 |  0.048 |
| Team 10   |                     3.38 |                  0.75 |   0.48 |  0.105 |
| Team 5    |                     3.50 |                  0.88 |   0.47 |  0.055 |
| Cluster 3 |                          |                       |        |        |
| Team 3    |                     2.63 |                  0.50 |   0.59 |  0.120 |
| Team 6    |                     3.75 |                  0.38 |   0.67 |  0.061 |
| Team 7    |                     3.83 |                  0.75 |   0.67 |  0.105 |

TABLE V SIMILAR AVERAGE PM EXPERIENCE-BASED CLUSTERS

| Team      |   Avg. PM Exp (Years) |   WTHI |   MMRE |
|-----------|-----------------------|--------|--------|
| Cluster 1 |                       |        |        |
| Team 1    |                  0.75 |   0.41 |  0.193 |
| Team 5    |                  0.88 |   0.47 |  0.055 |
| Team 8    |                  0.88 |   0.48 |  0.048 |
| Team 10   |                  0.75 |   0.48 |  0.105 |
| Team 7    |                  0.75 |   0.67 |  0.105 |
| Cluster 2 |                       |        |        |
| Team 9    |                  0.25 |   0.32 |  0.145 |
| Team 2    |                  0.50 |   0.32 |  0.165 |
| Team 3    |                  0.50 |   0.59 |  0.120 |
| Team 6    |                  0.38 |   0.67 |  0.061 |

### B. RQ2: Impact of team homogeneity on software effort estimation accuracy

The two clusters shown in Table V have been formed in such a way that the average PM experience of teams within the same cluster is somewhat similar. This allows us to study the isolated impact of variation in WTHI on effort estimation accuracy.

Figures 8 and 9 show the impact of WTHI on effort estimation accuracy for both similar average PM experience-based clusters. It is evident from these two figures that WTHI and MMRE have a negative relationship. This indicates that, generally speaking, homogeneous software teams having members with similar personalities come up with more accurate project effort estimates. This confirms the intuition that teams with compatible personalities perform better as compared to teams with conflicting personalities.

## VI. THREATS TO VALIDITY

Selection of experiment participants may introduce bias if the selection process favors individuals with certain characteristics. To mitigate this threat, participants were selected from different software development companies. Additionally, these participants were involved in different roles in their respective companies. This ensured diversity in organizational background and job function. To further enhance the generalizability of our results, projects belonging to different domains and platforms were used in this study.

Fig. 2. Impact of Avg. Total Experience on Estimation Accuracy - Cluster 1

![Image](Sami%20and%20Afzal%20Malik%20-%202025%20-%20Assessing%20the%20Role%20of%20Human%20Factors%20in%20Software%20Effort%20Estimation%20A%20Quantitative%20Study_artifacts/image_000001_a2dd2b341a201bf383e337fa1f02d0a39e56211d15ee5c39ebbaeb08032f2b1f.png)

![Image](Sami%20and%20Afzal%20Malik%20-%202025%20-%20Assessing%20the%20Role%20of%20Human%20Factors%20in%20Software%20Effort%20Estimation%20A%20Quantitative%20Study_artifacts/image_000002_a034fa105b9251f2c78d64b56d711f4002c88a5a67497880784f0cca32ed627c.png)

Fig. 4. Impact of Avg. Total Experience on Estimation Accuracy - Cluster 3

![Image](Sami%20and%20Afzal%20Malik%20-%202025%20-%20Assessing%20the%20Role%20of%20Human%20Factors%20in%20Software%20Effort%20Estimation%20A%20Quantitative%20Study_artifacts/image_000003_1b78769dfbe83939966f2a389ea0ae3d1118ad8b738f9f64d378253b6bcffafd.png)

Fig. 3. Impact of Avg. Total Experience on Estimation Accuracy- Cluster 2

![Image](Sami%20and%20Afzal%20Malik%20-%202025%20-%20Assessing%20the%20Role%20of%20Human%20Factors%20in%20Software%20Effort%20Estimation%20A%20Quantitative%20Study_artifacts/image_000004_03368433f57217912d3e1864237101482fd3c299f75afe525d38d52ad3c4d202.png)

Systematic biases may also be introduced while grouping the participants into estimation teams. An effort was made to prevent this from happening by randomly assigning participants to teams while keeping the teams balanced with respect to factors such as gender and qualification.

In order to study the impact of change in one of these two human factors (i.e experience and homogeneity) in isolation, clusters were formed. These clusters were of two different types, one type of clusters had similar WTHI values within a cluster. The other type of clusters had similar average PM experience values within a cluster. This allowed us to investigate the impact of a change in one of these two human factors while keeping the other almost constant.

## VII. CONCLUSIONS AND FUTURE WORK

This study examined the effects of team experience and homogeneity on software effort estimation accuracy by designing and conducting an experiment involving 20 industrial projects and 40 practitioners. Findings show that, by and large, teams with members having more experience as well as teams with members having similar personalities come up with more accurate estimates. These insights can help managers in assembling and composing project teams at the time of project inception.

Fig. 5. Impact of Avg. PM Experience on Estimation Accuracy - Cluster 1

Future research could explore how team experience and homogeneity impact teams with larger size (i.e. more members). The variation in the impact of these two human factors on estimation accuracy could also be explored using different cultural contexts (e.g. region, country, etc.). Longitudinal studies could also be used to track the interplay between these two human factors and team dynamics over time. Last, but not the least, the impact of other important human factors such as communication skills, cultural differences, and motivation on the accuracy of effort estimation could also be investigated.

Fig. 6. Impact of Avg. PM Experience on Estimation Accuracy - Cluster 2

![Image](Sami%20and%20Afzal%20Malik%20-%202025%20-%20Assessing%20the%20Role%20of%20Human%20Factors%20in%20Software%20Effort%20Estimation%20A%20Quantitative%20Study_artifacts/image_000005_0ac9c68e1e5d3a74858220ce526a0e950c296ccc533c3560e3580560cf8c5353.png)

Fig. 7. Impact of Avg. PM Experience on Estimation Accuracy - Cluster 3

![Image](Sami%20and%20Afzal%20Malik%20-%202025%20-%20Assessing%20the%20Role%20of%20Human%20Factors%20in%20Software%20Effort%20Estimation%20A%20Quantitative%20Study_artifacts/image_000006_fd53ec479ffb5240f6bcfeeb8f45a7b8392aae65b7a24ad4a88432be7171d11e.png)

![Image](Sami%20and%20Afzal%20Malik%20-%202025%20-%20Assessing%20the%20Role%20of%20Human%20Factors%20in%20Software%20Effort%20Estimation%20A%20Quantitative%20Study_artifacts/image_000007_b885b431fe00440384848e96a518957b88d75fdda0312ff0f9cae00de90ab659.png)

Fig. 8. Impact of Team Homogeneity on Estimation Accuracy - Cluster 1

![Image](Sami%20and%20Afzal%20Malik%20-%202025%20-%20Assessing%20the%20Role%20of%20Human%20Factors%20in%20Software%20Effort%20Estimation%20A%20Quantitative%20Study_artifacts/image_000008_d97a5cb50fa06f4a93f0aa5e1fbc345883d93d7f37b325c1ed74af517a083eba.png)

## ACKNOWLEDGMENTS

We would like to express our sincere gratitude to all software houses which shared their past projects' data with us. We are also grateful to the industry professionals who participated in our experiment.

## REFERENCES

- [1] T. DeMarco and T. R. Lister, Peopleware: productive projects and teams. Pearson Education, 2013.
- [2] J. Drobka, D. Noftz, and R. Raghu, "Piloting xp on four mission-critical projects," IEEE Software, vol. 21, no. 6, pp. 70-75, 2004.
- [3] B. W. Boehm, C. Abts, A. W. Brown, S. Chulani, B. K. Clark, E. Horowitz, R. Madachy, D. J. Reifer, and B. Steece, Software cost estimation with COCOMO II. Prentice Hall Press, 2009.
- [4] J. G. Borade and V. R. Khalkar, "Software project effort and cost estimation techniques," International Journal of Advanced Research in Computer Science and Software Engineering, vol. 3, no. 8, 2013.
- [5] A. Stellman and J. Greene, Applied software project management. " O'Reilly Media, Inc.", 2005.

Fig. 9. Impact of Team Homogeneity on Estimation Accuracy - Cluster 2

- [6] N. Haugen, "An empirical study of using planning poker for user story estimation," in AGILE 2006 (AGILE'06), 2006, pp. 9 pp.-34.
- [7] E. Dutra, B. Diirr, and G. Santos, "Human factors and their influence on software development teams-a tertiary study," in Proceedings of the XXXV Brazilian Symposium on Software Engineering, 2021, pp. 442451.
- [8] A. Chagas, M. Santos, C. Santana, and A. Vasconcelos, "The impact of human factors on agile projects," in 2015 agile conference. IEEE, 2015, pp. 87-91.
- [9] A. Magazinius and R. Feldt, "Exploring the human and organizational aspects of software cost estimation," in Proceedings of the 2010 ICSE Workshop on Cooperative and Human Aspects of Software Engineering, 2010, pp. 92-95.
- [10] V. Lenarduzzi, "Could social factors influence the effort software estimation?" in Proceedings of the 7th international workshop on social software engineering, 2015, pp. 21-24.
- [11] C. J. Soto and J. J. Jackson, "Five-factor model of personality," Journal of Research in Personality, vol. 42, pp. 1285-1302, 2013.
- [12] N. Qamar and A. A. Malik, "Birds of a feather gel together: Impact of team homogeneity on software quality and team productivity," IEEE Access, vol. 7, pp. 96827-96840, 2019.
- [13] --, "Determining the relative importance of personality traits in influencing software quality and team productivity," Computing and Informatics, vol. 39, no. 5, pp. 994-1021, 2020.
- [14] M. Usman, E. Mendes, F. Weidt, and R. Britto, "Effort estimation in agile software development: a systematic literature review," in Proceedings of the 10th International Conference on Predictive Models in Software Engineering, ser. PROMISE '14. New York, NY, USA: Association for Computing Machinery, 2014, p. 82-91. [Online]. Available: https://doi.org/10.1145/2639490.2639503
- [15] M. Korte and D. Port, "Confidence in software cost estimation results based on mmre and pred," in Proceedings of the 4th international workshop on Predictor models in software engineering, 2008, pp. 63-70.
- [16] T. Foss, E. Stensrud, B. Kitchenham, and I. Myrtveit, "A simulation study of the model evaluation criterion mmre," IEEE Transactions on software engineering, vol. 29, no. 11, pp. 985-995, 2003.
- [18] M. M. Sami, "Individual information form," 2024, retrieved from https://forms.gle/FktfrvsH4R1ZwSfs8.
- [19] --, "Estimation collection," 2024, retrieved from https://forms.gle/morw6SKGrpvHZvJG9.
