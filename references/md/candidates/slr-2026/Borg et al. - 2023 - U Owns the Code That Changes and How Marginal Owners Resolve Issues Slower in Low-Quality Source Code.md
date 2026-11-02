---
title: "U Owns the Code That Changes and How Marginal Owners Resolve Issues Slower in Low-Quality Source Code"
source: "references/candidates/slr-2026/Borg et al. - 2023 - U Owns the Code That Changes and How Marginal Owners Resolve Issues Slower in Low-Quality Source Code.pdf"
type: "paper"
pages: 10
converter: "docling, ocr=regions"
converted: "2026-11-03"
---

# U Owns the Code That Changes and How Marginal Owners Resolve Issues Slower in Low-Quality Source Code

Markus Borg CodeScene AB and Lund University Malmö, Sweden

markus.borg@codescene.com

## ABSTRACT

[Context] Accurate time estimation is a critical aspect of predictable software engineering. Previous work shows that low source code quality increases the uncertainty in issue resolution times. [Objective] Our goal is to evaluate how developers' project experience and file ownership are related to issue resolution times. [Method] We mine 40 proprietary software repositories and conduct an observational study. Using CodeScene, we measure source code quality and active development time connected to Jira issues. [Results] Most source code changes are made by either a marginal or dominant code owner. Also, most changes to low-quality source code are made by developers with low levels of ownership. In low-quality source code, marginal owners need 45% more time for small changes, and 93% more time for large changes. [Conclusions] Collective code ownership is a popular target, but industry practice results in many dominant and marginal owners. Marginal owners are particularly hampered when working with low-quality source code, which leads to productivity losses. In codebases plagued by technical debt, newly onboarded developers will require more time to complete tasks.

## KEYWORDS

mining software repositories, source code quality, code ownership, issue resolution time, technical debt

## ACM Reference Format:

Markus Borg, Adam Tornhill, and Enys Mones. 2023. U Owns the Code That Changes and How Marginal Owners Resolve Issues Slower in Low-Quality Source Code. In Proceedings of the International Conference on Evaluation and Assessment in Software Engineering (EASE '23), June 14-16, 2023, Oulu, Finland. ACM, New York, NY, USA, 10 pages. https://doi.org/10.1145/3593434. 3593480

## 1 INTRODUCTION

Predictability is a crucial factor in successful software engineering. By allowing teams to plan and manage their work effectively, predictability helps organizations deliver high-quality products on time and within budget [13, 32, 35]. This is accomplished through the ability to estimate the time and resources required for a project, identify potential challenges and roadblocks, and make informed

Permission to make digital or hard copies of all or part of this work for personal or classroom use is granted without fee provided that copies are not made or distributed for profit or commercial advantage and that copies bear this notice and the full citation on the first page. Copyrights for components of this work owned by others than the author(s) must be honored. Abstracting with credit is permitted. To copy otherwise, or republish, to post on servers or to redistribute to lists, requires prior specific permission and/or a fee. Request permissions from permissions@acm.org.

Adam Tornhill CodeScene AB Malmö, Sweden

adam.tornhill@codescene.com Enys Mones CodeScene AB Malmö, Sweden enys.mones@codescene.com

decisions. Furthermore, predictability enables organizations to identify areas for improvement and implement changes to increase efficiency and productivity. Accurate time estimation is a critical aspect of predictable software engineering. Numerous researchers have proposed ways to provide estimates [25]. However, providing accurate estimates is notoriously difficult due to the inherent uncertainty of software development.

High source code quality decreases the uncertainty in issue resolution times. Our previous work highlights the substantial variability in issue resolution times in low-quality code [51]. In a largescale study of 39 proprietary codebases, we found that the average maximum resolution time in source code files with severe maintainability problems was nine times higher compared to high-quality counterparts. Based on this finding, we concluded that inadequate source code quality challenges issue resolution predictability.

In this paper, we investigate a possible reason for the variability. We hypothesize that the variability can partly be explained by the project experience and code ownership of the developer resolving the issue. Using the terminology from the Code Red paper [51], perhaps green developers suffer more from red code? We use CodeScene's Code Health metric to measure code quality and the tool's definition of time-in-development to measure issue resolution time. In this study, we study how Code Health and time-in-development relate to project experience and code ownership.

Our dataset comprises 48,644 touches 1 to 13,433 source code files from 40 proprietary projects. The data is augmented by 7,307 Jira issues used to calculate time-in-development. We find that the ownership distribution of touched source code files has a clear U-shape, explaining the title of this paper. Moreover, most changes to lowquality source code are made by developers with low ownership. Marginal owners also resolve issues slower in low-quality source code - the median time for small and large changes is 45% and 93% longer, respectively.

Our study brings a novel perspective on proprietary software engineering at a rare scale. Few repository mining studies target tens of closed-source projects and the distribution of programming languages contrasts most academic studies. Based on our largescale study, we make two main conclusions. First, we find that the agile practice of collective code ownership has limited influence on proprietary codebases. In line with previous work, we find a relationship between low ownership and poor source code quality. Second, we provide additional evidence that low-code quality hampers development productivity. The technical debt's interest is higher for developers working with less familiar source code. Thus, technical debt impacts the onboarding of developers and introduces predictability risks for anyone working on previously unfamiliar code. This makes it harder for organizations to actively manage knowledge distribution within development teams.

1 A touch is a modification to a single file [19], see Fig. 1.

The paper is organized as follows. Sec. 2 introduces the concept of collective code ownership and the two metrics Code Health and time-in-development. Sec. 3 shares related work on source code quality versus ownership and experience. Sec. 4 describes how we conduct repository mining and analyze the data. In Sec. 5 we present our results and discuss their implications. Sec. 6 elaborates on threats to validity before we conclude the paper in Sec. 7.

## 2 BACKGROUND

This section introduces the agile practice of collective code ownership, and the two metrics Code Health and time-in-development.

Collective code ownership is a key concept in agile software development [1]. The idea is to avoid the situation where every piece of source code has an "owner" responsible for its maintenance. According to the Agile Alliance's Agile Glossary, collective code ownership means that every developer "has a positive duty to make changes to any code file as necessary." This concept is suggested to mitigate the risk of critical knowledge loss when developers quit, reduce bottlenecks caused by unavailable developers, neutralize Conway's law [9], support knowledge transfer, and encourage developers to feel responsible for the quality of the entire system. Using grounded theory at Pivotal, Sedona et al. reported that collective code ownership is a feeling that goes beyond a policy to be decreed [47]. When the feeling is present, Pivotal's developers found it highly advantageous, leading to team cohesion and improved system understanding - and higher code quality.

Many researchers have proposed source code quality metrics [8, 44]. In a 2017 systematic literature review, Nunez-Varela et al. identified almost 300 metrics [38]. Object-oriented programming is by far the most studied paradigm in academic research and the most commonly used metrics are 1) the Chidamber and Kemerer metrics, 2) Lines of Code (LoC), 3) McCabe's cyclomatic complexity, and 4) the number of methods and attributes. In March 2021, the standard ISO/IEC 5055 Automated Source Code Quality Measures [24] was published as a way to evaluate the maintainability, reliability, security, and performance of systems already on the source code level, i.e., without executing the systems. The quality measures rely on counting occurrences of a controlled list of weaknesses, agreed upon as detrimental by the standardization initiative.

Code Health is a metric calculated by the CodeScene tool. The metric is a numeric and absolute score ranging from 10 (code of superior quality) to 1 (terribly bad code quality). Code Health acknowledges the idea that the best approach to measuring source code complexity is by identifying and measuring a set of specific complexity attributes [17]. To meet this end, Code Health incorporates low-level elements from the ISO/IEC 5055 maintainability section, and complements them with design-level code smells 2 . Examples of included design smells are God Class, God Methods, and Duplicated Code [31]. Based on the Code Health scores, CodeScene categorizes source code files as either healthy (&gt; 8), warning (4-8), or alert (&lt; 4).

In this study, we are interested in development cycle times rather than lead times. In Jira terminology, cycle time is the time from the beginning to the end of a certain action, i.e., the time during which the issue has the status "In progress". Second, lead time covers the entire time from receiving a request for an action to the moment this action is completed, i.e., including the time in the queue. In this study, we represent cycle times using time-in-development as defined in our previous work [51], relying on a combination of transition timestamps in Jira and commit metadata from git. Cycle times differ from lead times by excluding the time involved in company-specific post-development steps, e.g., testing, release management, and deployment. As such, time-in-development eliminates several confounding factors that could influence the results of this study. What we measure as time-in-development is referred to as "In-Progress Time" in a recent study by Tawosi et al. [50].

[2 https://codescene.io/docs/guides/technical/code-health.html](https://codescene.io/docs/guides/technical/code-health.html)

## 3 RELATEDWORK

Several researchers have conducted surveys to explore how common different agile practices are in industry. In a survey of 109 experienced agile developers, Kurapati et al. report that roughly 50% of the respondents used collective code ownership [29]. In a similar survey of 79 agile developers in Pakistan, Rauf and AlGhagees found that 43% of the respondents use the practice [42]. On the contrary, in a larger study with 408 respondents in Finland, Rodriguez et al. found that collective code ownership was the least used of the 16 studied agile practices [46]. The survey research shows that collective code ownership is applied in the software industry, but it is not one of the most common agile practices.

Sindhgatta et al. conducted a case study at IBM investigating the evolution of an enterprise system adhering to agile methods [49]. A project team of 60 members was studied during 25 sprints over 15 months. Collective code ownership was studied as one out of several aspects. The authors found that ownership was successfully shared and 60% of the files were owned by more than one developer.

Bird et al. investigated the relationship between code ownership and software quality at Microsoft [12]. Analyzing the development history of Windows Vista and Windows 7, they found that the number of minor contributors to a Windows binary strongly correlates with defects, even when controlling for size, churn, and complexity. Assuming that minor contributors have less expertise related to the corresponding files, the authors recommend more careful code reviews and discussing proposed changes with developers with a higher degree of ownership.

Bird et al.'s study has been replicated twice. First, Foucault et al. replicated it for OSS development represented by four Apache projects and three Eclipse projects [18]. However, despite using blocking to eliminate the impact of size, the authors did not find a correlation between file-level ownership and defects. Instead, they report that source code metrics are better than ownership for defect prediction. Second, Greiler et al. conducted another replication, within Microsoft, investigating Office, Windows, Office365, and Exchange [22]. Compared to Bird et al., the analysis was done on file- and directory level. The results confirm the original study, i.e., weakly owned files and directories correlate with defect proneness.

The correlation between ownership and defect proneness has inspired work on defect prediction. Jureczko and Madeyski studied 35 systems (5 industrial, 13 OSS, and 17 academic) and found ownership to be a relevant factor in improving prediction accuracy [27].

Based on a study of nine OSS systems, Rajapaksha et al. found that ownership above 85% decreases the risk of a source code file being defective [41]. Hattori et al. challenges the predictive power of ownership by pointing at the imperfect memory of developers [23]: a developer who changed a file many times way back may be considerably less familiar with the source code compared to another developer who made few but recent changes. The authors mitigated the forgetting effect by refining the ownership metric by adding the time factor.

Rahman and Devanbu studied the impact of code ownership and experience on software quality [40]. They did not measure experience as a duration of time. Instead, they counted the total number of deltas committed by the author up to a particular point in time. Based on an analysis of four medium to large OSS projects, they found no association between experience and the number of bug resolutions addressing severe defects. In contrast to most previous work on ownership, we do not study the number of defects. Our work instead targets another downside of poor code quality and technical debt, i.e., longer issue resolution times.

Fritz et al. developed the degree-of-knowledge model to represent familiarity with source code elements based on a developer's authorship and interaction data [20]. The study shows that both constituents are important to correctly model how developers' expertise varies across systems over time. While the authorship information is available in the version control system, the authors developed tools to collect interaction data from the Eclipse development environment.

Baltes and Diehl developed a theory of software development expertise with a focus on programming [10]. Using grounded theory, they developed the theory based on a literature review and a mixed-methods survey with 335 developers. Various factors foster or hinder the formation of expertise, and it may also decline over time. The authors' data shows that experience is not necessarily related to expertise, which motivates us to study both experience and ownership in this work.

Ostrand et al. investigated whether files changed by certain developers systematically contained more faults [39]. They studied this longitudinally for 16 consecutive quarterly releases of a large AT&amp;T provisioning system implemented in Java. Their ambition was to improve the prediction accuracy of industrial defect prediction models, but adding individual developers' past performance did not add predictive power. On the other hand, they found evidence of persistent variation regarding fault proneness of developers' code contributions. Assuming that developers' system understanding increases over time, one might have guessed that the fault proneness should decrease. Ostrand et al. speculate that more seasoned developers might be assigned more difficult implementation tasks. Another possible explanation is that the system under development grows increasingly complex over time.

## 4 METHOD

This study follows the draft version of the empirical standard for repository mining 3 . Repository mining is the appropriate standard as we use automated techniques to extract data from source code repositories and issue management systems followed by quantitative analysis. As an observational study, our focus is on discovering meaningful patterns [7].

[3 https://github.com/acmsigsoft/EmpiricalStandards/blob/master/docs/](https://github.com/acmsigsoft/EmpiricalStandards/blob/master/docs/RepositoryMining.md)

RepositoryMining.md (2022-05-09, Latest commit dbe3ad1)

### 4.1 Research Questions and Variables

Our goal is to evaluate how developers' experience and ownership are related to issue resolution time in proprietary software development. We are particularly interested in the differences between high- and low-quality source code. To investigate this, we consider time-in-development as the dependent variable and the following three independent variables:

Project experience How long a developer has been involved in the development of the system. Experience increases over time and we measure it as the time since a developer made the first commit to the repository. To allow cross-project analysis, we normalize the measure across all repositories.

Code ownership The fraction of touches a developer has made to a source code file. Ownership can fluctuate over time. In parts of this study, we treat ownership as an ordinal variable with four levels:

- Marginal ownership [&lt; 0.1]
- Minor ownership [0.1-0.49]
- Major ownership [0.5-0.9]
- Dominant ownership [&gt; 0.9]

When a developer has a marginal/minor/major/dominant ownership of a file, we refer to the developer as a marginal/minor/major/dominant owner.

Code Health Measures the code quality of an individual file. We treat it as an ordinal variable using the categories provided by CodeScene, i.e., healthy, warning, and alert.

Based on our goal, we set out to explore three Research Questions (RQ) in the context of proprietary software development projects:

- RQ1 How is ownership distributed for evolving software?
- RQ2 How does a developer's project experience correlate with issue resolution times?
- RQ3 How do issue resolution times vary with code quality for changes made by marginal owners?

The rationales behind our RQs are as follows. RQ1 explores if collective code ownership, as recommended in agile development, is common in proprietary development. Measuring ownership is also a prerequisite for RQ3. RQ2 is motivated by the assumption that seasoned developers resolve issues faster. In this work, we explore whether a naive approach to measuring this supports this assumption. RQ3 originates in our assumption that marginal owners struggle more with code comprehension in the presence of technical debt. We hypothesize that it takes a longer time for a developer less acquainted with a source code file to resolve issues if the code itself is of low quality. Moreover, we expect to find a bigger difference for corrective maintenance, i.e., bug fixes, than software evolution, i.e., adding new features. The reason is that bug fixes represent unplanned work whereas feature implementation is planned - we believe that the differences in issue resolution times would be amplified by poor code quality when marginal owners need to make unprepared changes.

Figure 1: Overview of the data collection.

![Image](Borg%20et%20al.%20-%202023%20-%20U%20Owns%20the%20Code%20That%20Changes%20and%20How%20Marginal%20Owners%20Resolve%20Issues%20Slower%20in%20Low-Quality%20Source%20Code_artifacts/image_000000_207c541221f8f1135512da4b5f2376a5be899a53dd9c6bf64166eb9ba45afc52.png)

Inevitably, many confounding factors are at play in software engineering. For this study, we believe that the complexity of individual issues is the most important one to control. As we cannot measure the complexity directly, we use the size of the change that resolved the issue as a proxy. This is in line with previous work [6, 28, 33]. Based on the change size measured in LoC, we use blocking to mitigate the influence of complexity on the issue resolution time. We use the following three blocks: Small (&lt; 5 LoC), Medium (6-19 LoC), and Large (≥ 20 LoC).

### 4.2 Data Collection and Preprocessing

We selected 40 proprietary repositories from 18 companies for inclusion in this study. The sample contains data from a mix of CodeScene customers, representing a varied set of proprietary software engineering projects. For confidentiality reasons, we cannot disclose the exact selection criteria - but we stress that it is a different set compared to the Code Red paper [51]. Productivity data and defect numbers are sensitive, but we stress that all data owners have provided their consent for us to mine their repositories for the purpose of research studies, given that the companies remain anonymous and that the data cannot be tracked back to their specific codebase, product, or business entity.

Fig. 1 shows an overview of the data collection and the resulting csv-file that is publicly available in the replication package on GitHub [15]. All data originate in git repositories and Jira issue trackers. The magnifying glass and the dashed vertical line illustrates what constitutes rows in the csv-file, i.e., touches [19]. The example in Fig. 1 shows two developers making three commits, resulting in five touches as follows (starting from the top):

- (1) Dev A's touch of File 1 connected to Issue I.
- (2) Dev B's touch of File 1 connected to Issue III.
- (3) Dev B's touch of File 2 connected to Issue III.
- (4) Dev B's touch of File 3 connected to Issue III.
- (5) Dev A's touch of File 3 connected to Issue III.

Table 1: Summary statistics of the 40 studied repositories.

|                      |   Average |   Std |   25% |   75% |    Max |
|----------------------|-----------|-------|-------|-------|--------|
| Files                |     3,497 | 4,960 |   541 | 4,346 | 26,339 |
| Lines (in thousands) |       781 | 1,515 |    35 |   858 |  7,986 |
| Contributors         |        35 |    44 |     8 |    39 |    197 |
| Commits              |     6,038 | 9,052 | 1,017 | 6,943 | 37,173 |
| Jira issues          |     732.0 | 1,801 |    29 |   455 |  9,671 |
| Commits w. issues    |     2,623 | 5,754 |   153 | 1,949 | 30,366 |

The black horizontal arrow in Fig. 1 represents data processing done to augment the csv-file. First, the Code Health of individual source code files at commit time is added. Second, we calculate the developer's code ownership (for the specific file) at commit time. Third, we calculate the developer's project experience at commit time, scaled to the interval [0-1] across all repositories.

Table 1 shows an overview of the 40 development projects analyzed in this study. The table presents the average, standard deviation, lower quartile, upper quartile, and maximum value for the following six metrics:

- Size of the codebase measured in thousands of LoC.
- Number of files in the git repository.
- Number of developers who committed changes.
- Number of commits.
- Number of Jira issues.
- Number of commits connected to a Jira issue.

In total, the 40 studied software projects contain 139,869 files with 31,250,579 lines (not restricted to source code). Moreover, the total number of Jira issues is 29,279 and 1,414 developers have made 241,542 commits. Compared to the Code Red paper [51], the average codebase in our dataset is roughly five times larger whereas the average number of Jira issues per file is 20 times lower.

The raw dataset, containing 108,235 touches between 2019-09-10 and 2022-12-21, is publicly available as a csv-file [15]. As software repositories are known to be noisy [3, 5], we proceed with a number of filtering steps. An overview is presented below, and all details are described in the Jupyter Notebook provided in the replication package.

- (1) Removal of invalid data. We remove touches for which timein-development or change size is 0. [-7,006 touches]
- (2) Removal of outliers. Touches for which time-in-development or change size is not covered by three standard deviations are removed. [-2,590 touches]
- (3) Filter out issues connected to ≥ 50 touches to mitigate bias of very large issue resolutions. [-43,533 touches]
- (4) Filter out issues with time-in-development ≥ 10, 140 minutes to mitigate bias of very complex issues. This corresponds to a "mythical man month" in Sweden 2022, as a homage to Fred Brooks who recently passed away [16]. [-6,462 touches]

The cleaned dataset used for this study contains 48,644 touches by 457 developers connected to 7,307 Jira issues (2,428 bug reports, 4,879 feature requests). The touches target 13,433 source code files representing 23 programming languages. Fig. 2 shows the distribution of the most common languages. We find that C# is the most

## U Owns the Code That Changes

Figure 2: Distribution of the top-10 programming languages.

![Image](Borg%20et%20al.%20-%202023%20-%20U%20Owns%20the%20Code%20That%20Changes%20and%20How%20Marginal%20Owners%20Resolve%20Issues%20Slower%20in%20Low-Quality%20Source%20Code_artifacts/image_000001_5a512b2f6812085dded6f434f159303f8022ad0565fada8218d88bc17678279e.png)

common, followed by TypeScript, JavaScript, and Python. The distributions of the ordinal variables are as follows:

### 4.3 Data Analysis

We explore RQ1 by calculating the relative number of touches developers make to a file. The analysis is only based on descriptive statistics. RQ2 and RQ3, on the other hand, rely on the Python package Pingouin [52] and scikit-learn for statistical analysis.

We investigate correlations in RQ2 by calculating Spearman correlation coefficients (𝜌). The Spearman correlation is more robust than the Pearson counterpart, which is important due to how skewed our data is toward high values for the normalized project experience. The coefficients' absolute values are interpreted as small between 0.1 and 0.3, medium between 0.3 and 0.5, and large between 0.5 and 1.0. RQ2 is further explored using data visualizations available in the accompanying Jupyter Notebook [15].

We study RQ3 using inferential statistics and Kruskal-Wallis H tests. For readability, we state our null hypotheses related to similar time-in-development for different categories of Code Health in Sec. 5.3. When statistical differences are found at 𝛼 = 0.05, we conduct Dunn's post-hoc test to find out which specific groups' medians are different. Finally, we report effect sizes using Hedges' g, i.e., the mean difference between two groups divided by the pooled standard deviation. We interpret effect sizes as follows: small between 0.2 and 0.5, medium between 0.5 and 0.8, and large effects from 0.8.

## 5 RESULTS ANDDISCUSSION

This section reports our results and discusses their implications.

Figure 3: Distribution of time-in-development.

![Image](Borg%20et%20al.%20-%202023%20-%20U%20Owns%20the%20Code%20That%20Changes%20and%20How%20Marginal%20Owners%20Resolve%20Issues%20Slower%20in%20Low-Quality%20Source%20Code_artifacts/image_000002_042aab97ef04e56808d87ed5e017a5e5480c08a6ddb374d4563fdc9e5a09f8da.png)

Figure 4: Distribution of code ownership at the time of touch.

![Image](Borg%20et%20al.%20-%202023%20-%20U%20Owns%20the%20Code%20That%20Changes%20and%20How%20Marginal%20Owners%20Resolve%20Issues%20Slower%20in%20Low-Quality%20Source%20Code_artifacts/image_000003_54b4aa0e47a88324a172fee144aebe1c5d0cddbda38241c49bb8e9076e053e49.png)

### 5.1 RQ1: Ownership Distribution

Fig. 4 shows developers' ownership of the target file at change time for 48,644 touches. The data shows a bimodal distribution with modes at the endpoints, i.e., the distribution shows a clear "U shape" - more than 8,000 touches are covered in the first and last bins. Developers' touches frequently target source code files for which they have a marginal (≤ 0.1) or dominant (≥ 0.9) ownership. The distribution is roughly equal for intermediate levels of ownership, but a slight trough can be seen in the center. We capture this observation in an empirically-based rule of thumb:

![Image](Borg%20et%20al.%20-%202023%20-%20U%20Owns%20the%20Code%20That%20Changes%20and%20How%20Marginal%20Owners%20Resolve%20Issues%20Slower%20in%20Low-Quality%20Source%20Code_artifacts/image_000004_cf25033e49a41cb67d43336b3a588372635d013b03dfc2de2cce0ef154e2c7bf.png)

The colors in Figures 4 and 5 represent healthy, warning, and alert code quality, respectively. The corresponding distributions of ownership levels vary considerably (cf. Fig. 5). For healthy source code, i.e., a majority of the source code analyzed, the "U shape" is present. The largest bin is the rightmost, representing a level of ownership ≥ 0.96. For warning code, the picture is different. The lower end of marginal ownership (≤ 0.04) is by far the most common ownership. The pattern for alert code is heavily skewed toward marginal owners and there is no "U shape" to be seen.

We find that a majority of touches to files with low-quality source code are made by developers with low levels of ownership. For highquality source code files, the touches made by marginal owners are balanced by many touches by dominant owners. While we cannot claim any causal relationships, i.e., our data do not show that code quality turns low when there is a lack of touches by dominant owners, there are still reasons for development organizations to monitor such parts of the codebase. Several researchers report that low ownership is related to bug proneness [12, 22, 27, 41] - our findings are in line with these previous studies.

Previous self-assessment surveys show that the adoption of collective code ownership in the software industry varies [29, 42, 46]. Many respondents claim to use this practice, but it is clearly not one of the most common practices in the agile toolbox. Our findings corroborate this view, i.e., we find that collective code ownership is not the natural state in proprietary codebases. While we do not know to what extent the companies represented in our dataset strive for this practice, or agile development in general, we can safely say that reaching shared ownership requires a conscious effort. Our focus on touches rather than files also provides a novel perspective on ownership distributions, i.e., we study the most important parts of the codebases - the files that change. In an IBM case study, Sindghatta et al. found that 60% of the files in a project had multiple owners [49]. We show that most changes in 40 repositories happen in files with either a marginal or a dominant owner.

✗ ✖ RQ1. U owns the code that changes. Most touches target files with either a marginal or dominant owner. Most touches to files with low-quality source code are made by developers with low levels of ownership.

✔

✕

### 5.2 RQ2: Experience and Issue Resolution Time

Fig. 6 shows a scatter plot for the relative time since a developer made the first commit to the project vs. the time-in-development for an issue. There is no correlation in the data (𝜌 = -0.12). We also investigated subsets of the data representing different Code Health categories, levels of ownership, and bug fixes only. We found no indication that experience is connected to issue resolution time.

Do experienced developers work with more challenging issues? This could explain why we do not see any shorter resolution times for more seasoned developers. To explore this assumption, we use change size as a proxy for issue complexity. Fig. 7 presents the distribution of time-in-development for small, medium, and large issue resolutions. The data show that many small touches are fast and that the median resolution time for large touches is longer. However, the correlation between touches' number of added LoC and the time-in-development is only 𝜌 = 0.11. We conclude that the correlation between change size and issue resolution time is very low at best.

Despite questioning the validity of change size as a complexity proxy, we investigate whether experienced developers tend to make bigger touches. However, we find no correlation (𝜌 = -0.04) in the data. Could it be that experienced developers tend to be assigned to resolve issues in parts of the codebase with challenging technical debt, i.e., warning and alert code? Fig. 8 illustrates the relative experience of developers when making changes to source code of different levels of quality. We see no differences and conclude that nothing in our data can explain why developer experience is unrelated to issue resolution time. Software engineering is complex and there are certainly confounding factors at play that we do not capture in our dataset. The conclusion supports previous work that presents experience, without considering the development recency, as a naive measure with limited value [10, 23].

✎ ✍ RQ2. We find no relationship between developer experience and issue resolution times. Neither change size nor source code quality can explain the absence of the relationship.

☞

✌

### 5.3 RQ3: Ownership, Issue Resolution Time, and Code Health

Fig. 9 shows time-in-development per ownership category for different Code Health categories. We pose four null hypotheses: the time-in-development for different Code Health categories is the same for marginal (ℎ01), minor (ℎ02), major (ℎ03), and dominant (ℎ04) owners. Using Kruskal-Wallis H tests, we check if there are significant differences between healthy, warning, and alert source code for marginal, minor, major, and dominant owners, respectively. The tests reveal significant differences for marginal owners (𝑝 = 0.003) and dominant owners (𝑝 = 0.017) but not for minor owners (𝑝 = 0.536) and major owners (𝑝 = 0.06). As a result, we reject ℎ01 and ℎ04. In this study, we are particularly interested in the lowest level of ownership and focus our subsequent analysis on changes to files by marginal owners.

Fig. 10 presents the issue resolution time for touches made by marginal owners per touch size for different Code Health categories. Again, we pose null hypotheses accordingly: the time-indevelopment for touches made by marginal owners for different Code Health categories is the same for small (ℎ01𝑆), medium (ℎ01𝑀), and large (ℎ01𝐿) changes. Kruskal-Wallis H test lead us to reject ℎ01𝑆 (𝑝 = 0.005) and ℎ01𝐿 (𝑝 = 0.016). We proceed with post hoc tests accordingly.

For small changes, Dunn's test results in significant differences between healthy and alert code (𝑝 = 0.0049) and warning and alert source code (𝑝 = 0.015), with small effect sizes (Hedge's g is 0.30 and 0.28, respectively). Compared to healthy code, the median time that marginal owners need to make small touches to alert code is 45% longer. Considering only feature implementation issues, the difference is 96%. Comparing warning and alert code, the overall difference in median issue resolution time is 39% (88% for new feature implementation).

Looking at large touches, Dunn's test gives significant differences between warning and alert source code (𝑝 = 0.017) with a small effect size (Hedge's g is 0.43). Marginal owners need 93% more time to resolve issues in alert code compared to warning code (98% for new feature implementation).

Our results provide evidence that resolving issues in low-quality source code requires more time if done by developers with low ownership. The differences are significant for small and large code touches. Our findings support our assumption that developers less familiar with a source code file, such as a developer with low ownership, need additional time to comprehend it. This is in line with a large-scale program comprehension study by Xia et al. that investigated developer seniority [54]. Our work, on the other hand, shows similar results for ownership.

Figure 5: Distribution of code ownership at the time of the touch for healthy, warning, and alert code (from left to right).

![Image](Borg%20et%20al.%20-%202023%20-%20U%20Owns%20the%20Code%20That%20Changes%20and%20How%20Marginal%20Owners%20Resolve%20Issues%20Slower%20in%20Low-Quality%20Source%20Code_artifacts/image_000005_ea2c92443c98e9cde997e39c51e1129cb1298e7c9bae66a264fb67c78777a63b.png)

Figure 6: Normalized developer experience vs. time-indevelopment.

![Image](Borg%20et%20al.%20-%202023%20-%20U%20Owns%20the%20Code%20That%20Changes%20and%20How%20Marginal%20Owners%20Resolve%20Issues%20Slower%20in%20Low-Quality%20Source%20Code_artifacts/image_000006_c94bd89b1daf077c11d118f3d5497608ea1e97a0daefacabfe8e5417d3ad4d35.png)

![Image](Borg%20et%20al.%20-%202023%20-%20U%20Owns%20the%20Code%20That%20Changes%20and%20How%20Marginal%20Owners%20Resolve%20Issues%20Slower%20in%20Low-Quality%20Source%20Code_artifacts/image_000007_f875ba2620ad1e123b5550e3eacd6657a45adf7260c392164816fb67b33ca58e.png)

We expected unplanned work, i.e., fixing bugs, to be penalized more than planned work. Our results, however, showed the opposite to be true. The differences when implementing new features is larger than for bug fixes. It is possible that inexperienced developers with low levels of ownership are assigned very simple bugs, perhaps as part of project onboarding activities [30]. If the bugs are cherry-picked to be particularly easy to solve, then the differences in resolution times could be small despite the overall code quality of the file. On the other hand, the implementation of new features might rarely have such "mentoring" Jira issues. Future work should be designed to explain this result.

Figure 7: Time-in-development for different touch sizes.

Our findings add to the growing body of empirical evidence showing the hidden costs of poor code quality [4, 11, 43]. The vast literature on technical debt, which includes tertiary studies [26, 45], reports that source code debt increases bug proneness and slows down development speed. Moreover, technical debt has a negative impact on developers' job satisfaction [21] and it is correlated with security vulnerabilities [48]. In this study, we present another downside: developers with low levels of ownership resolve issues in low-quality source code slower. This has implications for project onboarding, which might require additional time. Furthermore, for organizations struggling with high technical debt, this is particularly troublesome. If the developer churn rate is high because employees quit to instead work with healthier codebases elsewhere, onboarding newcomers must happen more frequently - and that will require more time.

Figure 8: Developers' experience at the time of touch per Code Health category.

![Image](Borg%20et%20al.%20-%202023%20-%20U%20Owns%20the%20Code%20That%20Changes%20and%20How%20Marginal%20Owners%20Resolve%20Issues%20Slower%20in%20Low-Quality%20Source%20Code_artifacts/image_000008_6218154add48ff012f9a7c129e12901da96bd0dcb309a007e7a07047a7ebe37b.png)

Figure 9: Time-in-development per ownership level for different Code Health categories.

![Image](Borg%20et%20al.%20-%202023%20-%20U%20Owns%20the%20Code%20That%20Changes%20and%20How%20Marginal%20Owners%20Resolve%20Issues%20Slower%20in%20Low-Quality%20Source%20Code_artifacts/image_000009_677195743a15372aa75b13f07df5ffc7d597299311d7a2110aa00c840922d8e2.png)

✗ ✖ R3. Marginal owners need a longer time to resolve issues in low-quality source code. Making small and large changes to alert code is 45% and 93% slower, respectively. Feature implementation is hampered more than bug fixes.

✔

✕

## 6 THREATS TOVALIDITY

We discuss the threats to validity organized into construct validity, internal validity, conclusion validity, and external validity [53].

Construct validity refers to the extent to which the studied measures represent what the researchers are considering. Code Health is a proprietary metric that is not entirely transparent. While it has been successfully used in previous research on security vulnerabilities [2] and technical debt [51], the metric is biased toward a particular perspective on source code quality. Time-in-development, described in our previous work [51], is used to measure active development time during issue resolution. It is more fine-granular than lead times, but it cannot capture small variations during the development, e.g., context switches, coffee breaks, and recreational web surfing. However, the averaging effects at play in our large dataset support the robustness of our measurements. Finally, we are aware that experience is a questionable proxy for expertise [10]. Thus, we put more emphasis on code ownership in this study. While we identify significant results based on a simple ownership metric, i.e., the fraction of touches, it is possible that more complex metrics from the literature [22], including forgetting effects [23] would have resulted in larger differences. Finally, measuring ownership as the fraction of touches will never tell the whole story - work practices such as pair programming and discussions between developers cannot be detected in git logs.

Figure 10: Marginal owners' time-in-development per touch size for different Code Health categories.

![Image](Borg%20et%20al.%20-%202023%20-%20U%20Owns%20the%20Code%20That%20Changes%20and%20How%20Marginal%20Owners%20Resolve%20Issues%20Slower%20in%20Low-Quality%20Source%20Code_artifacts/image_000010_00b63786ec17edd8004aeaa9b00e528d33d561b1c707c8abe40f550cba5eb002.png)

Internal validity concerns whether unknown factors might have affected the outcome of the analysis. As this is an observational repository mining study, its design is inappropriate for drawing causal conclusions [7]. Still, we discuss confounding factors that might influence the measured time-in-development. As described in Sec. 4.1, we use blocking to mitigate the impact of change size on issue resolution. However, our measure of touch size is simple and considers only modified LoC in the same file. More complex alternatives capturing deltas across files [6] could be explored in future work. Furthermore, the thresholds we use for blocking into Small, Medium, and Large changes were selected to obtain blocks of roughly equal size. Other thresholds could lead to other results.

Large-scale software engineering is among the most complex collaborative activities humans undertake; thus many other confounders surely exist. To strengthen the validity of our findings, we highlight two factors that could be evaluated in future work. First, code churn [34, 36] is often correlated with source code quality and often provides valuable predictive power related to defect proneness. Second, the organizational structure can be related to software quality [37]. Both these two factors could potentially confound our results. Finally, how we filtered our dataset to roughly 50% of its original size biases our results. We carefully motivate all filtering steps and, as a sensitivity analysis, we verified that similar patterns are present in the unfiltered dataset.

Conclusion validity is the degree to which the conclusion we reach is credible and believable. It encompasses both the assumptions we use as part of inferential statistics and whether our interpretations regarding relationships are reasonable. Could it be that we missed relationships in RQ2 or that RQ3 involve fluke findings? Regarding the former, the normalization of developers' project experience across projects resulted in a data skew toward 1.0 - suggesting truncation effects as can be seen in Fig. 6. The many data points at 1.0 could mean that some repositories were initialized with a large chunk of simultaneous commits. Perhaps a relationship could be found if the data were processed differently.

We found statistically significant differences in RQ3. While there is no registered report available, we embarked on the research with a clear idea to study ownership and code quality. The number of hypotheses was kept small to avoid fishing for p-values lower than the selected confidence level. As a non-parametric test, KruskalWallis does not require neither normality of the dependent variables nor homogeneity of variance. However, the test does assume of random sampling and independence of samples. The independence is violated when mining software repositories for many reasons, e.g., issues are connected [14] and developers work in teams.

External validity refers to what extent it is possible to generalize the findings. In this study, we are mainly interested in how our conclusions generalize to proprietary software development at large. The 40 repositories analyzed in this study all come from CodeScene customers, which might bias the sample toward organizations that are particularly inclined to value source code quality. While the distributions of code quality in other repositories are different, there is enough alert code in our dataset to detect meaningful patterns. Our sample is obviously very small in relation to the entire proprietary software engineering landscape, but we believe that few academic studies match the number of development contexts represented in our study. Our dataset is cross-organizational, contains both back-end and front-end code implemented in a diverse set of programming languages, and originates in different application domains. Compared to our previous study [51], dominated by C++, our new dataset leans more toward front-end development given our distribution of languages (cf. Fig. 2).

While we are focusing our research on proprietary software development, we did analyze whether the rule of thumb "U owns the code that changes" generalizes to OSS repositories. Based on an ownership analysis of 301,870 touches extracted from a diverse set of OSS projects, we confirm the presence of the "U-shape" - the endpoints are even more pronounced than in Fig. 4. The rule appears largely general, but we do abstain from extrapolating it to best-in-class agile development organizations. We recommend future studies to evaluate whether projects that explicitly claim to apply collective code ownership display another distribution.

## 7 CONCLUSIONS AND FUTUREWORK

Cross-organizational repository mining of proprietary codebases is rare in software engineering research. Our work sheds new light on two phenomena: code ownership and issue resolution. Compared to previous work on ownership, we do not study all repository files but how they change, i.e., the source code that matters the most when pursuing predictable software evolution.

First, most changes target files with either a marginal or dominant owner. We find a very clear U-shape in the ownership distribution, giving rise to the rule of thumb: "U owns the code that changes". While many organizations strive for collective code ownership, the data show low industry adoption of this agile practice. We recommend organizations that actively seek shared ownership to actively measure how it manifests in the codebase. Furthermore, future research could replicate our work and investigate how ownership is distributed in organizations that claim to practice collective code ownership.

Second, we conclude that marginal owners resolve issues slower in low-quality source code. On a similar note, we find that a majority of commits to poor source code are made by marginal owners. The findings have implications for onboarding new developers to codebases with technical debt. While previous research shows how productivity decreases in low-quality code, our work highlights that technical debt impedes marginal owners more. Knowledge distribution through shared code ownership can be a desirable goal, but it will come with a higher cost in low-quality codebases. Future work should complement our work on code ownership, entirely based on raw touch ratios, with more advanced ownership metrics as well as other approaches to measuring knowledge distribution in software engineering.

## DATA AVAILABILITY

The anonymized dataset and Jupyter Notebook are available on Zenodo [15].

## REFERENCES

- [1] Jose Fortuna Abrantes and Guilherme Horta Travassos. 2011. Common Agile Practices in Software Processes. In Proc. of the 5th International Symposium on Empirical Software Engineering and Measurement. 355-358.
- [2] Abdullah Al-Boghdady, Khaled Wassif, and Mohammad El-Ramly. 2021. The Presence, Trends, and Causes of Security Vulnerabilities in Operating Systems of IoT's Low-End Devices. Sensors 21, 7 (2021), 2329.
- [3] KhaledWalid Al-Sabbagh, Miroslaw Staron, and Regina Hebig. 2022. Improving Test Case Selection by Handling Class and Attribute Noise. Journal of Systems and Software 183 (2022), 111093.
- [4] Areti Ampatzoglou, Alexandros Michailidis, Christos Sarikyriakidis, Apostolos Ampatzoglou, Alexander Chatzigeorgiou, and Paris Avgeriou. 2018. A Framework for Managing Interest in Technical Debt: An Industrial Validation. In Proc. of the 1st International Conference on Technical Debt. 115-124.
- [5] Jorge Aranda and Gina Venolia. 2009. The Secret Life of Bugs: Going Past the Errors and Omissions in Software Repositories. In Proc. of the 31st Int'l. Conference on Software Engineering. 298-308.
- [6] David L. Atkins, Audris Mockus, and Harvey P. Siy. 2000. Measuring Technology Effects on Software Change Cost. Bell Labs Technical Journal 5, 2 (2000), 7-18.
- [7] Claudia Ayala, Burak Turhan, Xavier Franch, and Natalia Juristo. 2022. Use and Misuse of the Term "Experiment" in Mining Software Repositories Research. IEEE Transactions on Software Engineering 48, 11 (2022), 4229-4248.
- [8] Robert Baggen, José Pedro Correia, Katrin Schill, and Joost Visser. 2012. Standardized Code Quality Benchmarking for Improving Software Maintainability. Software Quality Journal 2 (2012), 287-307.
- [9] Sabrina E. Bailey, Sneha S. Godbole, Charles D. Knutson, and Jonathan L. Krein. 2013. A Decade of Conway's Law: A Literature Review from 2003-2012. In Proc. of the 3rd International Workshop on Replication in Empirical Software Engineering Research. 1-14.
- [10] Sebastian Baltes and Stephan Diehl. 2018. Towards a Theory of Software Development Expertise. In Proc. of the 26th ACM Joint Meeting on European Software Engineering Conference and the Symposium on the Foundations of Software Engineering. 187-200.

- [11] Terese Besker, Antonio Martini, and Jan Bosch. 2019. Software Developer Productivity Loss Due to Technical Debt: A Replication and Extension Study Examining Developers' Development Work. Journal of Systems and Software 156 (2019), 41-61.
- [12] Christian Bird, Nachi Nagappan, Brendan Murphy, Harald Gall, and Premkumar Devanbu. 2011. Don't Touch My Code! Examining the Effects of Ownership on Software Quality. In Proc. of the the 8th Joint Meeting of the European Software Engineering Conference and the Symposium on The Foundations of Software Engineering.
- [13] BarryW. Boehm. 1983. Seven basic principles of Software Engineering. Journal of Systems and Software 3, 1 (1983), 3-24.
- [14] Markus Borg, Dietmar Pfahl, and Per Runeson. 2013. Analyzing Networks of Issue Reports. In Proc. of the 17th European Conference on Software Maintenance and Reengineering. 79-88.
- [15] Markus Borg, Adam Tornhill, and Enys Mones. 2023. U Owns the Code, Replication Package. https://doi.org/10.5281/zenodo.7852985
- [16] Frederick Brooks. 1995. The Mythical Man-Month: Essays On Software Engineering. Pearson Education.
- [17] Norman Fenton. 1994. SoftwareMeasurement: ANecessary Scientific Basis. IEEE Transactions on Software Engineering 20, 3 (1994), 199-206.
- [18] Matthieu Foucault, Jean-Rémy Falleri, and Xavier Blanc. 2014. Code Ownership in Open-Source Software. In Proc. of the 18th International Conference on Evaluation and Assessment in Software Engineering. 1-9.
- [19] Matthieu Foucault, Cedric Teyton, David Lo, Xavier Blanc, and Jean-Remy Falleri. 2015. On the Usefulness of Ownership Metrics in Open-Source Software Projects. Information and Software Technology 64 (2015), 102-112.
- [20] Thomas Fritz, Gail C. Murphy, Emerson Murphy-Hill, Jingwen Ou, and Emily Hill. 2014. Degree-of-Knowledge: Modeling a Developer's Knowledge of Code. ACM Transactions on Software Engineering and Methodology 23, 2 (2014), 14:1-14:42.
- [21] Daniel Graziotin, Fabian Fagerholm, Xiaofeng Wang, and Pekka Abrahamsson. 2017. On the Unhappiness of Software Developers. In Proc. of the 21st International Conference on Evaluation and Assessment in Software Engineering. 324-333.
- [22] Michaela Greiler, Kim Herzig, and Jacek Czerwonka. 2015. Code Ownership and Software Quality: A Replication Study. In Proc. of the 12th Working Conference on Mining Software Repositories. 2-12.
- [23] Lile Palma Hattori, Michele Lanza, and Romain Robbes. 2012. Refining Code Ownership With Synchronous Changes. Empirical Software Engineering 17, 4 (2012), 467-499.
- [24] International Organization for Standardization. 2021. Information Technology - Software Measurement - Software Quality Measurement - Automated Source Code Quality Measures. Technical Report ISO/IEC 5055:2021. International Organization for Standardization.
- [25] Magne Jorgensen and Martin Shepperd. 2007. A Systematic Review of Software Development Cost Estimation Studies. IEEE Transactions on Software Engineering 33, 1 (2007), 33-53.
- [26] Helvio Jeronimo Junior and Guilherme Horta Travassos. 2022. Consolidating a Common Perspective on Technical Debt and its Management Through a Tertiary Study. Information and Software Technology 149 (2022), 106964.
- [27] Marian Jureczko and Lech Madeyski. 2015. Cross-Project Defect Prediction with Respect to Code Ownership Model: An Empirical Study. e-Informatica Software Engineering Journal 9, 1 (2015).
- [28] Oleksii Kononenko, Olga Baysal, and Michael W. Godfrey. 2016. Code Review Quality: How Developers See It. In Proc. of the 38th International Conference on Software Engineering. 1028-1038.
- [29] Narendra Kurapati, Venkata Sarath Chandra Manyam, and Kai Petersen. 2012. Agile Software Development Practice Adoption Survey. In Agile Processes in Software Engineering and Extreme Programming (Lecture Notes in Business Information Processing), Claes Wohlin (Ed.). Springer, Berlin, Heidelberg, 16-30.
- [30] Adriaan Labuschagne and Reid Holmes. 2015. Do Onboarding Programs Work?. In Proc. of the 12th Working Conference on Mining Software Repositories. 381-385.
- [31] Guilherme Lacerda, Fabio Petrillo, Marcelo Pimenta, and Yann Gael Gueheneuc. 2020. Code Smells and Refactoring: A Tertiary Systematic Review of Challenges and Observations. Journal of Systems and Software 167 (2020), 110610.
- [32] Onkar Malgonde and Kaushal Chari. 2019. An Ensemble-Based Model for Predicting Agile Software Development Effort. Empirical Software Engineering 24, 2 (2019), 1017-1055.
- [33] Manish Motwani, Sandhya Sankaranarayanan, Rene Just, and Yuriy Brun. 2018. Do Automated Program Repair Techniques Repair Hard and Important Bugs?

Empirical Software Engineering 23, 5 (2018), 2901-2947.

- [34] J.C. Munson and S.G. Elbaum. 1998. Code Churn: A Measure for Estimating the Impact of Code Change. In Proc. of the International Conference on Software Maintenance. 24-31.
- [35] Martin Naedele, Hong-Mei Chen, Rick Kazman, Yuanfang Cai, Lu Xiao, and Carlos V. A. Silva. 2015. Manufacturing Execution Systems: A Vision for Managing Software Development. Journal of Systems and Software 101 (2015), 59-68.
- [36] Nachiappan Nagappan and Thomas Ball. 2005. Use of Relative Code Churn Measures to Predict System Defect Density. In Proc. of the 27th International Conference on Software Engineering. 284-292.
- [37] Nachiappan Nagappan, Brendan Murphy, and Victor Basili. 2008. The Influence of Organizational Structure on Software Quality. In Proc. of the 30th International Conference on Software Engineering. 521-530.
- [38] Alberto S. Nunez-Varela, Hector G. Perez-Gonzalez, Francisco E. Martinez-Perez, and Carlos Soubervielle-Montalvo. 2017. Source Code Metrics: A Systematic Mapping Study. Journal of Systems and Software 128 (2017), 164-197.
- [39] Thomas J. Ostrand, Elaine J. Weyuker, and Robert M. Bell. 2010. ProgrammerBased Fault Prediction. In Proc. of the 6th International Conference on Predictive Models in Software Engineering. 1-10.
- [40] Foyzur Rahman and Premkumar Devanbu. 2011. Ownership, experience and Defects: A Fine-Grained Study of Authorship. In Proc. of the 33rd International Conference on Software Engineering. 491-500.
- [41] Dilini Rajapaksha, Chakkrit Tantithamthavorn, Jirayus Jiarpakdee, Christoph Bergmeir, John Grundy, and Wray Buntine. 2022. SQAPlanner: Generating DataInformed Software Quality Improvement Plans. IEEE Transactions on Software Engineering 48, 8 (2022), 2814-2835.
- [42] Abdul Rauf and Mohammad AlGhafees. 2015. Gap Analysis between State of Practice and State of Art Practices in Agile Software Development. In 2015 Agile Conference. 102-106.
- [43] Rodrigo Reboucas de Almeida, Christoph Treude, and Uira Kulesza. 2019. Tracy: A Business-Driven Technical Debt Prioritization Framework. In Proc. of the 35th International Conference on Software Maintenance and Evolution. 181-185.
- [44] Mehwish Riaz, Emilia Mendes, and Ewan Tempero. 2009. A Systematic Review of Software Maintainability Prediction and Metrics. In Proc. of the 3rd International Symposium on Empirical Software Engineering and Measurement. 367-377.
- [45] Nicolli Rios, Manoel Gomes de Mendonça Neto, and Rodrigo Oliveira Spínola. 2018. A Tertiary Study on Technical Debt: Types, Management Strategies, Research Trends, and Base Information for Practitioners. Information and Software Technology 102 (2018), 117-145.
- [46] Pilar Rodríguez, Jouni Markkula, Markku Oivo, and Kimmo Turula. 2012. Survey on Agile and Lean Usage in Finnish Software Industry. In Proc. of the 6th International Symposium on Empirical Software Engineering and Measurement. 139-148.
- [47] Todd Sedano, Paul Ralph, and Cécile Péraire. 2016. Practice and Perception of Team Code Ownership. In Proc. of the 20th International Conference on Evaluation and Assessment in Software Engineering. 1-6.
- [48] Miltiadis Siavvas, Dimitrios Tsoukalas, Marija Jankovic, Dionysios Kehagias, and Dimitrios Tzovaras. 2022. Technical Debt as an Indicator of Software Security Risk: A Machine Learning Approach for Software Development Enterprises. Enterprise Information Systems 16, 5 (2022), 1824017.
- [49] Renuka Sindhgatta, Nanjangud C. Narendra, and Bikram Sengupta. 2010. Software Evolution in Agile Development: A Case Study. In Proc. of the International Conference Companion on Object Oriented Programming Systems Languages and Applications Companion. 105-114.
- [50] Vali Tawosi, Rebecca Moussa, and Federica Sarro. 2022. On the Relationship Between Story Points and Development Effort in Agile Open-Source Software. In Proc. of the 16th International Symposium on Empirical Software Engineering and Measurement. 183-194.
- [51] Adam Tornhill and Markus Borg. 2022. Code Red: The Business Impact of Code Quality - A Quantitative Study of 39 Proprietary Production Codebases. In Proc. of the 5th International Conference on Technical Debt. 11-20.
- [52] Raphael Vallat. 2018. Pingouin: Statistics in Python. Journal of Open Source Software 3, 31 (2018), 1026.
- [53] C. Wohlin, P. Runeson, M. Höst, M. Ohlsson, B. Regnell, and A. Wesslén. 2012. Experimentation in Software Engineering: A Practical Guide. Springer.
- [54] Xin Xia, Lingfeng Bao, David Lo, Zhenchang Xing, Ahmed E. Hassan, and Shanping Li. 2018. Measuring Program Comprehension: A Large-Scale Field Study with Professionals. IEEE Transactions on Software Engineering 44, 10 (2018), 951-976.
