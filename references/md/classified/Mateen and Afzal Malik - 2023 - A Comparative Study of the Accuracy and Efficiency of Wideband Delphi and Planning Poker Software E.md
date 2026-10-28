---
title: "A Comparative Study of the Accuracy and Efficiency of Wideband Delphi and Planning Poker Software Effort Estimation Techniques"
source: "references/classified/Mateen and Afzal Malik - 2023 - A Comparative Study of the Accuracy and Efficiency of Wideband Delphi and Planning Poker Software E.pdf"
type: "paper"
pages: 5
converter: "docling, ocr=regions"
converted: "2026-10-27"
---

# A Comparative Study of the Accuracy and Efficiency of Wideband Delphi and Planning Poker Software Effort Estimation Techniques

Muhammad Abdul Mateen FAST School of Computing NUCES Lahore, Pakistan

l217411@lhr.nu.edu.pk

Abstract-Estimating the effort required to develop a software project in an accurate and efficient manner is vital for software project managers. This research focuses on two well-known group-based effort estimation techniques i.e. Wideband Delphi and Planning Poker. A controlled experiment is designed and conducted to compare the estimation accuracy and efficiency of these two techniques. Two comparable teams of 5 practitioners each are formed for this purpose. One team is trained to use the Wideband Delphi process for estimation while the other is trained to follow the Planning Poker process. Both teams are asked to estimate the development effort of two different types of 10 real life software projects - 5 web apps and 5 mobile apps. Two well-known estimation accuracy metrics - MMRE and PRED(x) - are used to measure the estimation accuracy while the efficiency is measured in terms of the person hours (PH) consumed to complete the estimation process. Results of the comparison reveal that Wideband Delphi has a better estimation accuracy as compared to Planning Poker for both web and mobile apps. Planning Poker, however, is found to be more efficient for both types of apps.

Keywords- comparative study, effort estimation, estimation accuracy, group-based estimation, project planning, Planning Poker, software cost estimation, software project management, Wideband Delphi

## I. INTRODUCTION

Software project managers often face a challenging task at the inception of a software project. Project resources and development effort have to be estimated yet very little is known about the project. A number of effort estimation techniques [1] [2] have been proposed to address this problem.

Some estimation techniques like COCOMO II [3] are algorithmic in nature. They use a certain parametric estimation model (calibrated using past data) to estimate the effort required to develop a project. Other techniques such as analogy-based estimation rely on similar past projects (also called proxies) to estimate the effort of the current one. Yet other techniques use the judgment of experts [4]. This research focuses on this last type of techniques.

Expert judgment-based techniques rely on either a single human expert or a group of human experts and are often useful when relevant data from past projects is not available. Our focus is on group-based expert judgment techniques which are based on the premise that group-based judgments are better than solo judgments since a group has individuals with varying expertise and perspectives. Wideband

Ali Afzal Malik

FAST School of Computing NUCES Lahore, Pakistan

ali.afzal@nu.edu.pk

Delphi and Planning Poker are two such well-known structured group-based estimation techniques.

The Wideband Delphi estimation technique requires the work breakdown structure (WBS) of a project as a starting point [5]. A moderator presents and explains the tasks in the WBS to an estimation team consisting of three to seven members. Each team member separately estimates the effort of each of these tasks. The moderator then collects these individual estimates and presents them for discussion anonymously to the team. If there are significant deviations in these estimates, the team discusses the rationale for these deviations. Re-estimation is done (after each of the one or more further rounds of discussion) till the estimates converge or none of the team members is willing to further adjust their estimates.

The Planning Poker [6] estimation technique is widely used in agile software development. It gamifies the process of effort estimation by requiring team members to use a set of playing cards numbered in the Fibonacci sequence (1, 2, 3, 5, 8, 13, 21, etc.) or one of its variants. Each task (or user story) presented by the moderator (who may be the product owner) is first discussed by the team and then estimated simultaneously by the team members using one of the playing cards (from their own personal set of cards). If the estimates (shown on the cards) are significantly different then the team discusses the reasons for this difference and re-estimates this task (using one or more follow-up rounds) till a consensus is reached. This process is repeated for all tasks in the project.

Though the processes of Wideband Delphi and Planning Poker are different, they have a lot in common. Both, for instance, are iterative estimation techniques which require multiple rounds of group discussion. Similarly, both require a moderator and both aim for group consensus.

This research conducts a comparative study of these two groupbased estimation techniques in order to determine which performs better than the other. Performance is judged using both estimation accuracy and efficiency. 10 completed real life projects - 5 web apps and 5 mobile apps - are collected from the industry and given to two comparable teams of 5 practitioners each for effort estimation. One team uses the Wideband Delphi process while the other uses the Planning Poker process. Results of the experiment are analyzed to draw useful insights.

The next section summarizes related work done in this area. The main steps of our research methodology are presented in Section 3. Section 4 presents the results of our controlled experiment and discusses their salient aspects. Approaches used to mitigate the threats to validity of this research are presented in Section 5. Finally, the main findings are presented in Section 6 along with some directions for extending this work in the future.

## II. RELATED WORK

In the past, some researchers have tried to explore the estimation accuracy of Planning Poker. Mahniˇc and Hovelja [7], for instance, conducted a study to observe the accuracy of estimates generated through Planning Poker. This study involved 13 student teams which were given the task of developing a web-based student records information system. It was found that the student teams' estimates of user stories generated through Planning Poker were over-optimistic. However, the estimates of the same user stories generated by a group of experts using Planning Poker were much more accurate.

Similarly, Haugen et al. [8] analyzed 101 user story estimates made by an XP team for release planning. The team initially used a traditional group estimation process without Planning Poker, and later introduced the Planning Poker estimation process. Results showed that the introduction of Planning Poker improved the team's estimation performance in most cases. However, in extreme cases, it increased estimation errors.

Some researchers have also looked at the estimation accuracy of Wideband Delphi. Stochel [9], for instance, compared the estimation accuracy of Wideband Delphi with another group-based estimation technique called Wisdom of Crowds. The Wisdom of Crowds technique was found to be more accurate in predicting the distribution pattern of defects.

Gandomani et al. [10] looked at two case studies representing two different software development companies. One of these companies had adopted Wideband Delphi in addition to individual expert judgment while the other had adopted Planning Poker in addition to individual expert judgment. Analysis of the estimation data revealed that both techniques had been effective (in their respective organizations) in increasing the accuracy of software cost estimation and reducing underestimates. However, a comparison across the two companies indicated that the adoption of Planning Poker had brought more improvement as compared to the adoption of Wideband Delphi. This research, however, used a case study approach and did not conduct a controlled experiment using Planning Poker and Wideband Delphi on the same dataset.

To the best of our knowledge, no past research has done a direct comparison of the estimation accuracy of Wideband Delphi and Planning Poker using the same dataset (of projects). This research attempts to fill this gap by conducting a controlled experiment. Moreover, it looks at not just estimation accuracy but also the efficiency aspect as well. Furthermore, it performs this comparison using two different types of real-life projects i.e. web apps and mobile apps.

## III. RESEARCH METHODOLGY

Fig. 1 depicts the main steps of our research methodology along with their sequence. Each of these steps is briefly described in the following subsections.

### A. Questionnaire Design

Two different types of questionnaires were designed. The first questionnaire [11] was meant to gather the required information (e.g. project domain, actual software development effort, etc.) about the projects used in the effort estimation experiment. This questionnaire was also used to record a brief profile (e.g. employee strength, CMMI level, etc.) of the companies sharing the project data. The second questionnaire [12] was meant to record the profile (e.g. experience, qualification, etc.) of the practitioners who signed up for our experiments. This information was required to form similar teams for both types of estimation processes.

### B. Team Formation

Two teams - Team I and Team II - were formed. Each team comprised of 5 practitioners. Team I used the Wideband Delphi (WBD) process for effort estimation while Team II used the Planning Poker (PP) process. Both teams were balanced by using a similar mix of practitioners identified via their experience and qualification.

Fig. 1. Research Methodology.

![Image](Mateen%20and%20Afzal%20Malik%20-%202023%20-%20A%20Comparative%20Study%20of%20the%20Accuracy%20and%20Efficiency%20of%20Wideband%20Delphi%20and%20Planning%20Poker%20Software%20E_artifacts/image_000000_f46fb006c2cd357724625e98d36262b363421be4212d6c9c85cdef89ab97e01e.png)

### C. Team Training

Training was arranged for the practitioners who signed up for our experiments. This training was meant to familiarize the teams with the process of their respective estimation technique. Team I was provided training related to the WBD process while Team II received training related to the PP process. The duration of the training session for both teams was about 60 minutes. In these sessions, practitioners were encouraged to ask questions in case any clarification was required. This training was given to both teams once before the start of the pilot study.

### D. Pilot Study

A pilot study was also conducted before the actual experiment. A separate web-based project (P0) was used for this purpose. Team I used the WBD process while Team II used the PP process to estimate the development effort of this web app. The basic purpose of this pilot study was to ensure that both teams had fully understood the process of their respective estimation technique.

### E. Project Data Collection

Relevant data of past real life projects was collected from different software development companies. Project artifacts such as the software requirements specification (SRS) and/or feature lists were used to extract the high-level project features. The actual effort (person hours) required to completely implement these features was also obtained. In addition to the project used for the pilot study (P0), a total of 10 projects (anonymously labelled as P1 - P10) were used in this research. Half of these projects (P1 - P5) were web apps and half (P6 - P10) were mobile apps.

### F. Experiment

The experiment consisted of estimating the software development effort (person hours) of each of the 10 projects (5 web apps and 5 mobile apps) selected earlier using the assigned estimation technique. Team I used WBD while Team II used PP to estimate the development effort of both the web apps as well as the mobile apps. Team members were provided the required forms to record their estimates. Moreover, the time taken by each team member of both teams to perform the estimation was also noted.

### G. Comparison and Analysis

After the experiment, the estimation data related to each project was collected from both teams. Project effort estimates of both teams were compared with the actual project effort values obtained earlier from the software development companies. Estimation accuracy of WBD and PP was compared, separately, for both web apps and mobile apps using two estimation accuracy metrics i.e. mean magnitude of relative error (MMRE) [13] and percentage of predictions (PRED) [13] within x% (x = 10, x = 25). Time taken in performing WBD and PP estimation was also compared for both web apps and mobile apps.

## IV. EXPERIMENT RESULTS AND DISCUSSION

This section presents and compares the estimation results of both WBD and PP for both web apps and mobile apps.

### A. Web Apps

Tables 1 and 2 show the estimation results of WBD and PP, respectively, for the 5 web apps (P1 - P5). The second column of these tables shows the actual effort in person hours (PH) while the third column shows the estimated effort in PH. The fourth column shows the values of the magnitude of relative error (MRE) for each project. MRE values are required for calculating MMRE later. The last two columns indicate whether the project estimates lie within 10% or 25% of the actual. These values are required to calculate PRED (10) and PRED (25) later. In addition to PRED (25) [13] [14] which is commonly used , we have used PRED (10) as well for more thorough analysis.

Table 3 shows the time taken in person hours (PH) by both estimation techniques for each of the web apps. As is evident from this table, PP consumes less time as compared to WBD. More specifically, the time consumed by PP is about 55%-60% of the time consumed by WBD. This is most probably because the PP process is much simpler than that of WBD.

TABLE I WBD ESTIMATES FOR WEB APPS

| Project   |   Actual Effort (PH) |   Estimated Effort (PH) |   MRE | Within 10% ?   | Within 25% ?   |
|-----------|----------------------|-------------------------|-------|----------------|----------------|
| P1        |                  112 |                     111 | 0.009 | Yes            | Yes            |
| P2        |                  230 |                     227 | 0.013 | Yes            | Yes            |
| P3        |                  326 |                     324 | 0.006 | Yes            | Yes            |
| P4        |                  618 |                     580 | 0.062 | Yes            | Yes            |
| P5        |                  344 |                     305 | 0.113 | No             | Yes            |

Fig. 2 and Fig. 3 show a graphical comparison of the estimation accuracy of WBD and PP for web apps. As is clear from these figures, as compared to PP, WBD seems to provide more accurate effort estimates for web apps. The MMRE value in the case of WBD is almost half that of PP. Both techniques yield the same PRED (25) value. However, WBD performs better at the more fine grained level of PRED (10).

TABLE II PP ESTIMATES FOR WEB APPS

| Project   |   Actual Effort (PH) |   Estimated Effort (PH) |   MRE | Within 10% ?   | Within 25% ?   |
|-----------|----------------------|-------------------------|-------|----------------|----------------|
| P1        |                  112 |                     108 | 0.036 | Yes            | Yes            |
| P2        |                  230 |                     241 | 0.048 | Yes            | Yes            |
| P3        |                  326 |                     316 | 0.031 | Yes            | Yes            |
| P4        |                  618 |                     539 | 0.128 | No             | Yes            |
| P5        |                  344 |                     291 | 0.154 | No             | Yes            |

TABLE III EFFORT ESTIMATION TIME (PH) FOR WEB APPS

| Project   |   WBD |    PP |
|-----------|-------|-------|
| P1        | 17.50 | 10.00 |
| P2        | 24.25 | 13.75 |
| P3        | 28.75 | 16.25 |
| P4        | 31.75 | 18.75 |
| P5        | 27.25 | 15.00 |

Fig. 2. MMRE comparison for web apps.

![Image](Mateen%20and%20Afzal%20Malik%20-%202023%20-%20A%20Comparative%20Study%20of%20the%20Accuracy%20and%20Efficiency%20of%20Wideband%20Delphi%20and%20Planning%20Poker%20Software%20E_artifacts/image_000001_6ff7844690933d5074b1ad87bc124ca9fe1ce85433019544f681da3d46ac6119.png)

Fig. 3. PRED (10) and PRED (25) comparison for web apps.

![Image](Mateen%20and%20Afzal%20Malik%20-%202023%20-%20A%20Comparative%20Study%20of%20the%20Accuracy%20and%20Efficiency%20of%20Wideband%20Delphi%20and%20Planning%20Poker%20Software%20E_artifacts/image_000002_62326c66a840d57d6c875a52a1d8765608285cc88fd8f694c0efbb0a0c7dede1.png)

### B. Mobile Apps

Tables 4 and 5 show the estimation results of WBD and PP, respectively, for the 5 mobile apps (P6 - P10). The structure of these tables is similar to that of Tables 1 and 2.

TABLE IV WBD ESTIMATES FOR MOBILE APPS

| Project   |   Actual Effort (PH) |   Estimated Effort (PH) |   MRE | Within 10% ?   | Within 25% ?   |
|-----------|----------------------|-------------------------|-------|----------------|----------------|
| P6        |                  114 |                     109 | 0.043 | Yes            | Yes            |
| P7        |                   90 |                      86 | 0.044 | Yes            | Yes            |
| P8        |                  280 |                     277 | 0.012 | Yes            | Yes            |
| P9        |                  330 |                     318 | 0.036 | Yes            | Yes            |
| P10       |                  179 |                     165 | 0.078 | Yes            | Yes            |

TABLE V PP ESTIMATES FOR MOBILE APPS

| Project   |   Actual Effort (PH) |   Estimated Effort (PH) |   MRE | Within 10% ?   | Within 25% ?   |
|-----------|----------------------|-------------------------|-------|----------------|----------------|
| P6        |                  114 |                     107 | 0.061 | Yes            | Yes            |
| P7        |                   90 |                      88 | 0.022 | Yes            | Yes            |
| P8        |                  280 |                     264 | 0.057 | Yes            | Yes            |
| P9        |                  330 |                     303 | 0.082 | Yes            | Yes            |
| P10       |                  179 |                     153 | 0.145 | No             | Yes            |

TABLE VI EFFORT ESTIMATION TIME (PH) FOR MOBILE APPS

| Project   |   WBD |    PP |
|-----------|-------|-------|
| P6        | 25.00 | 15.00 |
| P7        | 18.00 | 10.00 |
| P8        | 29.25 | 16.25 |
| P9        | 25.25 | 11.25 |
| P10       | 22.50 | 12.50 |

Fig. 4. MMRE comparison for mobile apps.

![Image](Mateen%20and%20Afzal%20Malik%20-%202023%20-%20A%20Comparative%20Study%20of%20the%20Accuracy%20and%20Efficiency%20of%20Wideband%20Delphi%20and%20Planning%20Poker%20Software%20E_artifacts/image_000003_648590ec2078841843d4a1ef0d106f0ee59387b05011bc104587804c5c5287e6.png)

Table 6 shows the time taken in person hours (PH) by both estimation techniques for each of the mobile apps. Just like in the case of web apps, PP consumes less time as compared to WBD for mobile apps also. However, in the case of mobile apps, the time consumed by PP is about 45%-60% of the time consumed by WBD.

Fig. 5. PRED (10) and PRED (25) comparison for mobile apps.

![Image](Mateen%20and%20Afzal%20Malik%20-%202023%20-%20A%20Comparative%20Study%20of%20the%20Accuracy%20and%20Efficiency%20of%20Wideband%20Delphi%20and%20Planning%20Poker%20Software%20E_artifacts/image_000004_d9d678c66b41e6cb28fcaef1d4fb3e35682eaeae58d861e73acfa026a03ec8c2.png)

Fig. 4 and Fig. 5 show a graphical comparison of the estimation accuracy of WBD and PP for mobile apps. Again, similar to the case of web apps, WBD seems to provide more accurate effort estimates for mobile apps also.

These results have important implications for the software Managers. Since WBD provides more accurate estimates, it can be used for estimating the effort of large scale critical projects which require thorough planning. PP, on the other hand, can be employed for estimating the effort of small and medium sized non-critical applications when limited time is available for planning.

## V. THREATS TO VALIDITY

This study required the formation of two teams - one for WBD (Team I) and one for PP (Team II). Differences in team composition and membership could pose a threat to the internal validity of this research. These threats were mitigated by making these two teams as similar as possible using the data related to the experience and qualification of the team members. This data was obtained from one of the two questionnaires designed at the start of this study. Furthermore, both teams were given the same briefing at the same time about each project before the start of the estimation exercise. This further leveled the playing field by providing the same project information to both teams.

The generalizability of the results of this research was improved by using real life projects instead of academic projects. Moreover, threats to the external validity of this research were also mitigated by using two different types of real life projects i.e. mobile apps and web apps.

## VI. CONCLUSIONS AND FUTURE WORK

This research is the first attempt at comparing the software development effort estimation accuracy and efficiency of Wideband Delphi and Planning Poker using the same dataset. A carefully designed controlled experiment was conducted for this purpose using two comparable teams consisting of 5 practitioners each and 10 real life projects - 5 web apps and 5 mobile apps. Results have shown that Wideband Delphi provides more accurate effort estimates as compared to Planning Poker for both web and mobile apps. Planning Poker, however, was found to be more efficient in terms of time consumption. These findings can be of immense help to project managers at the early stages of the software development life cycle when the project plan is being prepared. Wideband Delphi can be used for estimating the effort of large business/mission/safety critical projects while Planning Poker can be employed for smaller less critical projects having tight timelines.

This work can be extended in a number of different directions. A bigger dataset, for instance, comprising of more projects of different sizes and domains may be used in the future. It would also be worthwhile to compare other group-based estimation techniques like Wisdom of Crowds with Wideband Delphi and Planning Poker using the same dataset. Studying the performance (in terms of estimation accuracy and efficiency) of these group-based techniques on projects built for other platforms (e.g. desktop) may also provide further valuable insights.

## VII. ACKNOWLEDGMENTS

We would like to thank the relevant software houses for providing the required projects-related data for this research. Without their cooperation it would not have been possible to conduct this research. We would also like to thank the practitioners who spared their valuable time to participate in our group-based estimation experiment.

## REFERENCES

- [1] A. Trendowicz and R. Jeffery, "Software project effort estimation," Foundations and Best Practice Guidelines for Success, Constructive Cost Model-COCOMO pags, vol. 12, pp. 277-293, 2014.
- [2] J. G. Borade and V. R. Khalkar, "Software project effort and cost estimation techniques," International Journal of Advanced Research in Computer Science and Software Engineering, vol. 3, no. 8, 2013.
- [3] B. Boehm, "Cost estimation with cocomo ii," 2002.
- [4] O. Helmer, "Systematic use of expert opinions," 1967.
- [5] A. Stellman and J. Greene, Applied software project management. " O'Reilly Media, Inc.", 2005.
- [6] J. Grenning, "Planning poker or how to avoid analysis paralysis while release planning," Hawthorn Woods: Renaissance Software Consulting, vol. 3, pp. 22-23, 2002.
- [7] V. Mahniˇc and T. Hovelja, "On using planning poker for estimating user stories," Journal of Systems and Software, vol. 85, no. 9, pp. 2086-2095, 2012.
- [8] N. C. Haugen, "An empirical study of using planning poker for user story estimation," in AGILE 2006 (AGILE'06). IEEE, 2006, pp. 9-pp.
- [9] M. G. Stochel, "Reliability and accuracy of the estimation processwideband delphi vs. wisdom of crowds," in 2011 IEEE 35th Annual Computer Software and Applications Conference. IEEE, 2011, pp. 350-359.
- [10] T. J. Gandomani, K. T. Wei, and A. K. Binhamid, "A case study research on software cost estimation using experts' estimates, wideband delphi, and planning poker technique," International Journal of Software Engineering and its applications, vol. 8, no. 11, pp. 173-182, 2014.
- [11] M. Mateen, "Organization's data form." [Online]. Available: https://docs.google.com/forms/d/1oyzJFxO tSfLLjtkb2OCEWpekPLWvOe uka5nrFggfc/edit
- [12] --, "Personnel profile form." [Online]. Available: https://docs.google. com/forms/d/1qOqKosN2ANtydIHSZPfIu6e51Ea7WPrc1zalWJSjLJE/ edit
- [13] M. Korte and D. Port, "Confidence in software cost estimation results based on mmre and pred," in Proceedings of the 4th international workshop on Predictor models in software engineering, 2008, pp. 63-70.
- [14] M. Fern´andez-Diego, E. R. M´endez, F. Gonz´alez-Ladr´on-De-Guevara, S. Abrah˜ao, and E. Insfran, "An update on effort estimation in agile software development: A systematic literature review," IEEE Access, vol. 8, pp. 166768-166800, 2020.
