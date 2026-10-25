---
title: "Quality of Collaborative Learning Discovered by Data Mining and Visualization"
source: "references/unclassified/Wang et al. - 2025 - Quality of Collaborative Learning Discovered by Data Mining and Visualization.pdf"
type: "paper"
pages: 6
converter: "docling, ocr=regions"
converted: "2026-10-25"
---

# Quality of collaborative learning discovered by data mining and visualization

Yixuan Wang Suzhou, China

School of Advanced Technology Xi'an Jiaotong-Liverpool University

Yixuan.Wang2103@student.xjtlu.edu.cn

Nanlin Jin* Suzhou, China Nanlin.Jin@xjtlu.edu.cn *Corresponding author

Abstract-As collaborative work becomes increasingly important in various fields, cultivating teamwork skills is crucial for

investigates the impact of team allocation methods on student teamwork in the context of software engineering projects and explored how teachers can provide targeted guidance to fully utilize the strengths and advantages of team members. We use statistical analysis of assignment scores and data visualization techniques for survey questionnaires to understand the dynamics of team allocation and its impact on academic performance and teamwork experience. Our research findings indicate that students in self-organized teams not only outperform teams assigned by teachers, but also demonstrate excellent team cohesion, communication, and collaborative experiences. Therefore, educators should encourage students to form their own teams and track team dynamics in a timely manner to enhance the learning experience.

Index Terms-Collaborative learning, data mining

## I. INTRODUCTION

Collaborative learning facilitates knowledge sharing and the development of communication skills, promoting studentcentered learning in higher education [8]. Collaborative learning can be practiced in a group environment where students complete team work together. Moreover, collaborative learning forms collaborative groups [14] to enhance students' skills in planning, project management, and autonomy in learning. We investigate student collaboration in software development projects.

In the field of software development, teamwork is one of the key factors for project success. For efficient team operation, members must pay attention not only to team composition and participate in communication and coordination processes, but also to cultivate collective reactions to interpersonal aspects of team operation, such as cohesion, collective effectiveness and conflict management [6]. These factors make the collaboration among team members more complex and important. Because any failure in any aspect can affect the quality of team collaboration. In undergraduate courses, students complete software development projects through teamwork, which not only enhances their technical skills but also cultivates their communication skills. Through teamwork, students can learn to communicate with others, resolve conflicts, divide tasks, and work together to achieve goals.

School of Advanced Technology Xi'an Jiaotong-Liverpool University Ho-Pun Lam School of Advanced Technology Xi'an Jiaotong-Liverpool University Suzhou, China Ho.Lam@xjtlu.edu.cn

However, the quality of teamwork is influenced by various factors, such as team allocation methods, diversity of academic backgrounds among team members, meeting method, leadership styles, and task allocation work. To analyze collaborative learning and to identify the personalized needs remain challenging [13].

In recent years, extensive research has focused on how to optimize team collaboration processes to improve collaboration quality, but there is still a lack of research on team collaboration in specific contexts. Especially in undergraduate education, how to cultivate students' teamwork ability through curriculum design and teaching methods is still a topic worth exploring.

The purpose of this paper is to investigate the performance of student teamwork under different team allocation methods and other factors that affect the quality of teamwork. Specifically, the study implemented a new framework that integrates multichannel teaching information, including objective performance and subjective emotional experience. This framework enables us to have a comprehensive understanding of the students' teamwork process. In addition, to capture the dynamic changes of the team, we collected student teamwork experience and peer evaluations every week.

## II. RELATED WORK

Teamwork Quality (TWQ) is a key indicator for evaluating dynamic collaboration within a team and plays a crucial role in influencing team performance. Teamwork is defined as a social system composed of three or more individuals who collaborate with each other in a specific organizational environment to accomplish a task. Team Collaboration Quality (TWQ) is used to measure the quality of interaction among team members. Hoegl [5] presented six main parts of Teamwork Quality (TWQ): Communication, coordination, balanced contributions of members, peer support, effort, and cohesion. They have found a clear positive correlation between these dimensions and their relationship with such team performance as effectiveness and efficiency. And individual success of team members such as satisfaction and learning. Recent studies further contextualize TWQ in agile environments, demonstrating that organizational support for gender diversity not only enhances cohesion but also improves coordination and balanced contributions in software development teams. [1]

In addition, Hoegl's [5] study also revealed that there are differences in the perceptions of project success among different evaluators, including team members, leaders, and external managers, showing that different people can have different perspectives on the success of the project. This divergence can be mitigated through gamified reflection tools. For example, Volkswagen Group IT implemented a game-based approach to assess TWQ in agile teams, using scenario discussions to identify improvement actions and align stakeholder perceptions. [11]

In addition, multiple studies have realized the importance of team allocation methods for teamwork quality. Exploring the effect of different team allocation methods on team members' performance and attitudes is important for optimising teaching practices. For example, Fenoll et al. [2]studied the influence of different team allocation methods, "exogenous and endogenous", in a gender mixing setting and concluded that gender diversity can promote innovation by bringing ideas from different perspectives and approaches. Emerging hybrid models combine self-selection with algorithmic optimization. Research in large-scale agile organizations shows that AIdriven team formation tools balancing skills and personality traits achieve higher TWQ scores than manual methods, particularly in complex projects requiring modular development. [11]

In the educational environment, team dynamics has a profound impact on students' learning outcomes. Post [10] compared the effects of two team building strategies: selfselection and teacher matching based on academic level. His study has found that teams assigned by teachers based on academic performance had significantly better average grades than teams formed by students themselves, although this allocation method had limited effectiveness in improving individual grades. Matching teams are significantly better than self-selected teams in multiple academic performance indicators. From mid semester to the end of the semester, although the satisfaction, enjoyment, and task orientation of both teams have decreased, the communication abilities of matching teams have gradually improved.

Contrastingly, longitudinal studies in STEM education reveal that self-selected teams exhibit stronger leadership structures (e.g., 70.8% of such teams naturally select leaders), which correlates with higher task orientation and conflict resolution capabilities. [1]

Pociask's [9] studied the effect of team allocation by assigning students into teams: student self selection, teacher assigned, and random allocation, and analyze the differences in individual performance, team performance, effort level, and attitude among students under different methods. Unlike Post, Pociask's research showed that there are no significant differences in individual and team performance. Student self selecting teams are inferior to other methods in terms of the average academic performance. Interventions such as conflict management training driven by artificial intelligence can bridge this gap. For example, using Large Language Models (LLMs) to simulate team scenarios (such as task imbalance) to guide reflective exercises can improve the coordination of self selected teams. [11]

In addition to team allocation method, some studies have shown that optimizing the collaboration process can improve the quality of teamwork. For example, Magana [6] proposed training on team collaboration conflict management through a big language model. Research has shown that the "LEARN, PRACTICE, and REFLECT" approach combined with the large language model is effective in enhancing students' conflict management abilities and confidence. The large language model can simulate real interpersonal interaction situations, allowing students to practice conflict resolution skills in a controlled environment and provide personalized feedback. During the simulation experiment, researchers found that styles of collaboration, compromise, and accommodating styles were more effective in resolving conflicts. However, large language models lack emotional depth and nonverbal cues when simulating human conversations, and may amplify social biases, so they can only serve as auxiliary tools.

## III. METHODOLOGY

Hoegl's TWQ model [5] includes six dimensions, namely communication, coordination, balanced member contributions, mutual support, effort, and cohesion. It was designed to measure team collaboration and performance under different scenarios. Similar to other environments, students' performance can be affected by many factors. In the educational environment, such as subject content, academic performance, peer review, and their emotional reactions towards different learning situationsas shown in Fig. 1.

Fig. 1. Our proposed method for quality of collaborative learning

![Image](Wang%20et%20al.%20-%202025%20-%20Quality%20of%20Collaborative%20Learning%20Discovered%20by%20Data%20Mining%20and%20Visualization_artifacts/image_000000_db4377883a487fd604949fc3dd90c17ffdb58b6d5990f5906d9efe96e1fe5576.png)

Fig. 1 illustrates our proposed method for understanding the quality of collaborative learning, using the undergraduate module"Software Engineering Group Project" as an example. It shows the planned digital role model for a multidimensional learning situation, involving emotions, work efficiency, and academic performance. For example, students may feel happy when working together but progress slowly, or feel negative emotions when working independently despite being able to fully grasp the knowledge points. Some students, although progressing quickly, may have deficiencies in their mastery of knowledge points. In addition, efficient teamwork and peer assessment have a significant impact on students' emotions and grades. In order to improve students' learning outcomes, teachers need to pay attention to the interaction of these factors and adopt appropriate teaching strategies to reconcile the students. Our data will greatly assist teachers in identifying students' weaknesses and enabling them to provide targeted guidance.

## IV. EXPERIMENTAL SETUP

The background of this study is a third year undergraduate module in "Software Engineering Group Project" taught in English language.

In this module, students will work in groups of 8 to 9 people to create a functional software system. There are three ways to form a team: students can form their own teams, staff can divide them into teams, and a mixture of the first two methods. Previous studies have shown that team formation methods have a significant impact on collaborative motivation, as self-selected teams often exhibit stronger cohesion due to pre-existing social relationships [9]. For example, Pociask's comparative analysis [9] suggests that self-selected teams tend to prioritize interpersonal compatibility, which is consistent with Hoegl's "cohesion" and "peer support" dimensions in the TWQ model. However, there is a risk of homogenization in the skill set of such teams, which may limit innovation [2]. On the contrary, teams assigned by staff may initially encounter difficulties in role negotiation and building trust while promoting academic diversity, which may hinder communication efficiency [10].

In this study, we assume that self selected teams outperform employee assigned teams in the TWQ dimension (such as balanced member contributions and effort), as members' familiarity with each other's strengths may lead to more effective task allocation. Meanwhile, due to structured role allocation, teams assigned by employees may perform well in coordination but lack organic peer support. Mixed teams can explore the balance between autonomy and directive composition. By comparing these three methods, we aim to empirically verify how pre-existing social relationships and externally imposed structures shape collaborative learning outcomes, thereby addressing the gap in team dynamics research in specific contexts [6].

A total of 45 groups were formed by the students themselves. 4 groups were randomly assigned by staff. 9 groups were formed using the mixture method. The scale and type of the project are suitable for development in a modular format, so teams are encouraged to design program structures that allow each team member to independently develop various parts of the code. As part of teamwork, students not only need to apply the knowledge gained in the past semester to specify, design, implement, test, and document their own code, but also collaborate with teammates to ensure that the entire project is completed on time and with high quality. In addition, each team is required to select a leader who is required to report work progress every week.

There are three assignments in this course, and Assignment 1 requires each student to submit five Product Backlogs (PBIs). It belongs to individual assignments, which reflect students' personal abilities. Assignment 2 is a group assignment that requires student teams to jointly develop a work software system, submit code, a work report, and a presentation. Assignment 3 requires students to write a personal report based on their previously completed software system, discussing the role of Scrum in the software development process, the design and implementation of PBI for personal development, change management, as well as legal, social, ethical, and professional issues encountered in the project. The report should also include lessons learned from the project and suggestions for future improvements.

### A. Experimental Result

1) Quantitative analysis: Academic performance is an important indicator for measuring the quality of student teamwork. Table 1 shows the relationship between the three assignments based on Pearson correlation:

TABLE I CORRELATION MATRIX

| Correlation   |   ASS1 |   ASS2 |   ASS3 |
|---------------|--------|--------|--------|
| ASS 1         |      1 |  0.606 |  0.739 |
| ASS 2         |        |      1 |  0.714 |
| ASS 3         |        |        |      1 |

As shown in the table, these three assignments are positively correlated with each other: the correlation coefficient between Assignment 1 and Assignment 2 is 0.606, 0.739 between Assignment 1 and Assignment 3, and 0.714 between Assignment 2 and Assignment 3. These indicate that achieving high scores in one of the assignments often means that the other two are also high scores. It is worth noting that there is the strongest correlation between Assignment 1 and Assignment 3.

Through hierarchical clustering analysis of students' three assignment grades and cross validation of team composition, we found that students' academic performance exhibited significant three-level differentiation characteristics. The low scoring group (Cluster 1) scored zero in both assignment 1 and assignment 3, which require independent completion, and only received an average score of 13.25 in team project ASS 2, all from staff-assigned teams (100%). This result is highly consistent with Pociask's [9] conclusion that external assignments lead to a lack of member responsibility - staffassigned teams may only maintain minimal participation in basic collaborative tasks due to a lack of prior trust and role consensus among members. The moderate group (Cluster 2) maintained stable performance in three assignments, with self-selected teams being the main component (58.3%). The high scoring group (Cluster 3) is mainly composed of self-organized teams (97.6%), and has maintained excellent performance in all three assignments (72.87-74.24 points), especially reaching a peak of 74.24 points in assignment 2 (team project). This indicates that forming a self-selected team is more conducive to student cooperation. Based on the above findings, teachers can implement targeted interventions according to the characteristics of different student groups.

TABLE II CLUSTER MEAN SCORES

|   Cluster |   ASS 1 |   ASS 2 |   ASS 3 |
|-----------|---------|---------|---------|
|         1 |   0.000 |  13.250 |   0.000 |
|         2 |  63.383 |  65.183 |  60.850 |
|         3 |  72.874 |  74.241 |  73.747 |

ASS 1: Cluster mean score of Assignment 1;

ASS 2: Cluster mean score of Assignment 2;

ASS 3: Cluster mean score of Assignment 3.

TABLE III TEAM COMPOSITION BY CLUSTER

|   Cluster | Mixture   | Self-selected   | Staff-assigned   | Total   |
|-----------|-----------|-----------------|------------------|---------|
|         1 | 0.0%      | 0.0%            | 100.0%           | 100.0%  |
|         2 | 13.3%     | 58.3%           | 28.3%            | 100.0%  |
|         3 | 0.0%      | 97.6%           | 2.4%             | 100.0%  |

Mixture: Teams formed by combined method;

Self-selected: Teams formed by student self-organization;

Staff-assigned: Teams allocated by staff.

Then we calculated the score distribution of three assignments under three different team formation methods, and the results are shown in Figure 2. This chart contains three parallel histograms, each showing the distribution of scores for three different assignments (ASS 1, ASS 2, ASS 3). The horizontal axis represents the score range, and the vertical axis represents the number of students within that score range. The legend distinguishes three grouping methods: Self selected, random allocated by staff, and Mixture. It is evident that the distribution scores of self-selected grouping (green) in the three assignments are significantly higher than the other two grouping methods. This suggests that self-selection might help students get better grades. The score distribution of random grouping (orange) and mixed grouping (blue) is relatively small and mainly concentrated in the lower score range. This shows that these two grouping methods are not as effective as self-selection grouping in improving student performance.

In order to gain a deeper understanding of the impact of team allocation methods on students' performance and their correlation on different tasks, we calculated the correlation matrix of three assignment scores under three different team composition methods. In the case of students forming their own team, the correlation coefficient between ASS1 and ASS2 is 0.119, the correlation coefficient between ASS1 and ASS3 is 0.323, and the correlation coefficient between ASS2 and ASS3 is 0.345, all showing weak correlation. In the mixed group, the correlation coefficients between ASS1 and ASS2, ASS1 and ASS3, and ASS2 and ASS3 were -0.282, 0.257, and -0.206, respectively. This indicates a weak negative correlation between Assignment 2 and the other two assignments in the mixed group. It may reflect inherent tensions in hybrid team Score dynamics. Combining self-selection with external assignments could lead to role ambiguity or imbalanced task ownership. Such conflicts might divert focus from individual tasks (ASS1 and ASS3) to urgent team coordination (ASS2), resulting in weaker alignment between individual and group outcomes. When grouped by staffs, all three assignments shows strong positive correlations (0.749, 0.909, 0.851). This suggests that when team members are assigned by staffs based on specific criteria, it may promote higher collaboration, leading to a high correlation between task scores. In addition, * in the table is used to indicate statistical significance, with one * indicating that the result is significant at a 95% confidence level; Two * indicate that the result is significant at a 99% confidence level. The more asterisks there are, the stronger the statistical significance of the results.

![Image](Wang%20et%20al.%20-%202025%20-%20Quality%20of%20Collaborative%20Learning%20Discovered%20by%20Data%20Mining%20and%20Visualization_artifacts/image_000001_e5a1139ad03fdc58e665430d22387ba1b8e60c3f76081c036d7bccef7f5be7c5.png)

Fig. 2. Score distributions across self-selected, staff-assigned, and mixed teams

TABLE IV SELF-FORMED GROUPS CORRELATION MATRIX

|       |   ASS 1 | ASS 2   | ASS 3   |
|-------|---------|---------|---------|
| ASS 1 |       1 | .119*   | .323**  |
| ASS 2 |         | 1       | .345**  |
| ASS 3 |         |         | 1       |

TABLE V MIXED GROUPS CORRELATION MATRIX

|       |   ASS 1 |   ASS 2 |   ASS 3 |
|-------|---------|---------|---------|
| ASS 1 |       1 |   -.282 |    .257 |
| ASS 2 |         |       1 |   -.206 |
| ASS 3 |         |         |       1 |

In summary, we have found that the team composition has a significant impact on students' learning outcomes and task performance. Students who form teams by themselves generally perform better in teamwork. In addition, the sample size of mixed teams and staffing teams is relatively small, which may limit the generalizability and significance of the results. Future research could consider increasing the sample size of mixed teams and personnel allocation teams to further validate these findings.

TABLE VI ASSIGNED GROUPS CORRELATION MATRIX

|       |   ASS 1 | ASS 2   | ASS 3   |
|-------|---------|---------|---------|
| ASS 1 |       1 | .749**  | .909**  |
| ASS 2 |         | 1       | .851**  |
| ASS 3 |         |         | 1       |

2) Qualitative analysis: The atmosphere within a team can affect the emotions of its members. Positive emotions can stimulate creativity [12], share knowledge and experience [7], and improve communication efficiency [4]. Whereas negative emotions can harm the progress of a team. At present, teachers mainly use observation methods to understand the actual process of group collaboration and the role of individuals inside a team [3], in addition to the peer review and questionnaire that will be used at the end of the semester. In our teaching, we have added peer review and questionnaire surveys. The questionnaire covers the understanding of students' emotions and feelings in team cooperation. Next, We use different visualizations to analyze these dynamic factors.

Fig. 3. Word cloud of student feelings towards team work

![Image](Wang%20et%20al.%20-%202025%20-%20Quality%20of%20Collaborative%20Learning%20Discovered%20by%20Data%20Mining%20and%20Visualization_artifacts/image_000002_602dfea03ae4fbd600f5c4ba8678c3f7be0fc75e1e96065e1a7e5c58d66c41c7.png)

Fig. 3 shows the word cloud about student feelings towards the team work. The results indicate that when teamwork is completed, team members feel tired but happy, and their emotions are mainly positive. This means that although teamwork may be challenging, most students derive satisfaction, happiness, and motivation from it.

Fig. 4 shows the results of relationship of teamwork allocation. It is shown here that self grouping scored the highest on the "Collaboration well" dimension, while scoring lower on the "Some collaboration" and "Don't want to be in this team again" dimensions. The group assigned by the staff scored the highest in the "Some collaboration" dimension, while scoring lower in the other two dimensions. The scores of mixed grouping are relatively low in all dimensions, but the distribution is relatively balanced. The results indicate that self selected teams have a better experience in team collaboration, significantly better than teams assigned by staff and mixture teams. Therefore, self grouping is more conducive to promoting collaboration among team members.

Fig. 4. Team allocation and collaboration performance

![Image](Wang%20et%20al.%20-%202025%20-%20Quality%20of%20Collaborative%20Learning%20Discovered%20by%20Data%20Mining%20and%20Visualization_artifacts/image_000003_a0a6d54109c78e4a103b2c8dea0bc41880eb3c741fd8616aaaa22456cd568abc.png)

Fig. 5 visualizes the survey results on the relationship between team grouping methods and leadership. The results indicate that self-organizing teams typically have a strong leader (70.8%), which suggests that they are more inclined to naturally form leadership structures. Under the staff allocation method, most teams (75%) tend to divide tasks into smaller groups to complete them. The leadership in mixed groups is relatively balanced.

In summary, the team grouping method not only affects the team's collaborative experience, but also influences the formation of leadership and the choice of collaboration methods. Strong leaders are beneficial for enhancing team collaboration experience and performance. This result prompts teachers to encourage students to form their own teams.

## V. CONCLUSION

This study explores the team allocation methods and other factors that affect the quality of student teamwork through a multidimensional learning model. On the emotional level, the atmosphere of teamwork has a significant impact on students' emotions, and self formed team members usually experience better teamwork. In terms of academic performance, we have found that students exhibit a certain degree of consistency in their performance across different tasks. It is worth noting that self-organized teams have significantly higher average scores than other teams in various tasks, indicating that students' autonomous selection of team members may be more helpful in improving the overall performance of the team. In addition, self-organized student teams not only perform better in course assignments, but also excel in collaborative skills, often accompanied by strong leadership, which has a positive impact on the overall performance of the team. This advantage may stem from existing social relationships among team members, which helps to enhance team cohesion and promote more effective communication. We have integrated AI driven tools such as real-time sentiment analysis through peer review and dynamic clustering of team interaction patterns, providing a new method for quantifying the quality of team collaboration. Teachers can adjust teaching strategies based on students' emotional experiences and team interactions. Therefore, in order to improve students' teamwork skills and academic performance, educators should encourage students to independently choose team partners, closely monitor various elements of the team collaboration process, and take effective measures to stimulate positive interaction within the team.

Fig. 5. Team allocation and leadership

![Image](Wang%20et%20al.%20-%202025%20-%20Quality%20of%20Collaborative%20Learning%20Discovered%20by%20Data%20Mining%20and%20Visualization_artifacts/image_000004_23315b475b16385c4fa116e68c1b8a6ea9edc3e5e4d9a778a18461a82d04695b.png)

In conclusion, this study provides profound insight into educational practice, particularly in terms of team allocation methods and quality of teamwork. While our findings highlight the advantages of self-selected teams, the small sample sizes of staff-assigned teams (n=4) and mixed teams (n=9) may limit the generalizability of the results. Future studies should replicate this research with larger and balanced samples, particularly for staff-assigned and mixed team configurations to further validate the findings of this study. In addition, research can explore grouping based on students' academic performance rather than random grouping, in order to delve into more effective allocation methods for teamwork. Integrating AI-driven tools (e.g., dynamic role assignment algorithms) could further enhance team compatibility in externally assigned groups, as suggested by Magana [6]. Through these studies, we can gain a deeper understanding of the complex dynamics of teamwork and provide more precise strategies for enhancing students' teamwork abilities and the likelihood of project success.

## REFERENCES

- [1] Asli Y¨uksel Aksekili and Christoph Johann Stettina. Women in agile: The impact of organizational support for women's advancement on teamwork quality and performance in agile software development teams. In Adam Przybyłek, Jakub Miler, Alexander Poth, and Andreas Riel, editors, Lean and Agile Software Development, pages 3-23, Cham, 2021. Springer International Publishing.
- [2] Ainoa Aparicio Fenoll and Sarah Zaccagni. Gender mix and team performance: Differences between exogenously and endogenously formed teams. Labour Economics, 79:102269, 2022.
- [3] Jennifer Gerlach Katy Schroeder Clark D. Ausloos Zachary Bloom Kristopher M. Goodrich K. Michelle Hunnicutt Hollenbaugh Caitlyn Bennett, Ashley Blount and John Taylor. Standards of Care for Assessment in Group Work. Counseling Outcome Research and Evaluation, 12(2):73-78, 2021.
- [4] Ermal Hetemi, Olga Pushkina, and Vedran Zerjav. Collaborative practices of knowledge work in IT projects. International Journal of Project Management, 40(8):906-920, 2022.
- [5] Martin Hoegl and Hans Georg Gemuenden. Teamwork Quality and the Success of Innovative Projects: A Theoretical Concept and Empirical Evidence. Organization Science, 12(4):435-449, 2001.
- [6] Alejandra J. Magana, Theodora Amuah, Sakhi Aggrawal, and Devang A. Patel. Teamwork dynamics in the context of large-size software development courses. International Journal of STEM Education, 10(1):57, 2023.
- [7] Miia Martinsuo and Joana Geraldi. Management of project portfolios: Relationships of project portfolios with their contexts. International Journal of Project Management, 38(7):441-453, 2020. Actors, Practices and Strategy Connections in Multi-Project Management.
- [8] Jawaid Ahmed Qureshi Syed Ali Raza Muhammad Asif Qureshi, Asadullah Khaskheli and Sara Qamar Yousufi. Factors affecting students' learning performance through collaborative learning and engagement. Interactive Learning Environments, 31(4):2371-2391, 2023.
- [9] Sarah Pociask, David Gross, and Mei-Yau Shih. Does Team Formation Impact Student Performance, Effort and Attitudes in a College Course Employing Collaborative Learning? Journal of the Scholarship of Teaching and Learning, 17(3):19-33, 2017.
- [10] Martiqua L. Post, Anthony Barrett, Marlyse Williams, and Lauren Scharff. Impact of Team Formation Method on Student Performance, Attitudes, and Behaviors. Journal of the Scholarship of Teaching and Learning, 20(1):1-21, 2020.
- [11] Alexander Poth, Mario Kottke, and Mourine Schardt. Agile teamwork quality - reflect your team while playing and identify actions for empowerment. In Murat Yilmaz, Paul Clarke, Andreas Riel, and Richard Messnarz, editors, Systems, Software and Services Process Improvement, pages 16-29, Cham, 2023. Springer Nature Switzerland.
- [12] Jan B. Schmutz, Laurenz L. Meier, and Tanja Manser. How effective is teamwork really? The relationship between teamwork and performance in healthcare teams: a systematic review and meta-analysis. BMJ open, 9:e028280, Sep 2019.
- [13] Alyssa Friend Wise, Simon Knight, and Simon Buckingham Shum. Collaborative Learning Analytics, pages 425-443. Springer International Publishing, 2021.
- [14] Miguel ´Angel Herrera-Pavo. Collaborative learning for virtual higher education. Learning, Culture and Social Interaction, 28:100437, 2021.
