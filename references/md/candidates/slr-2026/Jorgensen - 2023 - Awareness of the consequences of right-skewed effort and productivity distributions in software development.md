---
title: "Awareness of the consequences of right-skewed effort and productivity distributions in software development"
source: "references/candidates/slr-2026/Jorgensen - 2023 - Awareness of the consequences of right-skewed effort and productivity distributions in software development.pdf"
type: "paper"
pages: 10
converter: "docling, ocr=regions"
converted: "2026-11-02"
---

# Awareness of the consequences of right-skewed effort and productivity distributions in software development

Magne Jørgensen Simula Metropolitan Center for Digital Engineering Oslo. Norway magnej@simula.no

Abstract- The available evidence suggests that many characteristics of software development are not symmetrically distributed but follow a right-skewed distribution, meaning that their value distributions have a long tail toward higher values. This right-skew may have important consequences for the effective management of software development work. In this paper, we focus on two right-skewed distributions relevant to software management processes, i.e., the right-skewed distributions of software development effort usage and productivity, and software professionals' awareness of important consequences of the right-skew. Our analysis, which is based on data from four empirical studies with software professionals, reveals that although most software professionals are aware of the right-skew of these two distributions, they may not fully appreciate several of the important management consequences of it. This includes its consequences for the communication of effort estimates, for the use of correct methods for adding effort estimates, and for team productivity. We argue that increasing the awareness of the management consequences of right-skewed distributions among software professionals may play a role in the improvement of software development management.

Keywords-Right-skewed distributions, effort estimation, productivity

## I. INTRODUCTION

A distribution is left-skewed if it has a longer tail toward lower values and right-skewed if it has a longer tail towards higher values. If the tails are similar, a distribution is symmetric (non-skewed). Fig 1 displays examples of the three types of distributions together with their connected central values mode, median, and mean.

Right-skewed distributions are common in both nature and in human endeavors [1], and present when there are stronger than additive combinations of the variables that generate the variation in the values of interests [2]. This is, for example, the case when there are multiplicative, rather than additive, effects of underlying variables that generate the effect of interest. The Matthew effect, which is documented amongst others in the creation of wealth and of receiving research funding [3], is an example of a mechanism that generates right-skewed distributions. Here an early advantage increases the likelihood of future success, and the wealth and the research funding aggregate in a multiplicative or even exponential manner. Purely additive mechanisms, which for example, seem to be the case for the combination of the majority of the genes determining the human height [4], will, on the other hand (and in accordance with the central limit theorem (see en.wikipedia.org/wiki/Central\_limit\_theorem), create a normal, i.e., a symmetric, distribution of values.

Fig. 1. Types of distributions skew with central values

![Image](Jorgensen%20-%202023%20-%20Awareness%20of%20the%20consequences%20of%20right-skewed%20effort%20and%20productivity%20distributions%20in%20software%20development_artifacts/image_000000_24cd07fb08c28cd3b6b432cb2c98092f7f1b093a93dc359823c51431976ab35c.png)

When a distribution is symmetric, such as the middle distribution in Fig 1, we have that the mode (the most likely value), the median (the middle value), and the mean (the expected value) are the same. Contexts with approximately symmetric distributions of variables, such as human height, may be simpler to understand and act on than contexts with right-skewed distributions since there is no need to separate the most likely outcome, the median outcome, and the mean value of the outcomes. Judgments may, however, get more complex when a distribution is skewed.

Assume, for example, that the right-skewed distribution in Fig 1 (which is a lognormal distribution with mean 0 and standard deviation 1) is a probability distribution of productivity among software developers (the distribution is, in fact, similar to several of the software development productivity distributions reported in [5]). This would imply that 70% of the developers would have productivity lower than the mean productivity, that the lower half of the developers (those below the median) would have a productivity of 60% of the mean productivity or less, and that the most commonly observed productivity (the mode) was only 20% of the mean productivity. Clearly, in this case, it would be necessary to know and communicate whether one reports or requests the mode, median, or mean productivity to enable meaningful communication. In addition, as discussed in more detail later in this paper, the mode, median, and mean have different properties that determine their suitability as input for different types of management judgments and decisions.

Potentially, people may be aware of the presence of rightskewed distributions of many characteristics, such as the distribution of wealth and income, but ignore or be unaware of the consequences of such distributions and make nonoptimal judgments and decisions. An illustration of this, which inspired the focus of this study, is the effect of a rightskewed return on investment on stocks at the stock exchanges. This right-skew is very strong and implies, for example, that the excess return (compared to the risk-free return on investments in treasury bills) from the entire US stock market since 1926 is caused by only 4% of the stocks [6] 1 . Performing better than the risk-free return (and the stock exchange index) by investing in risk-exposed stocks consequently requires a lot of luck or great skill in identifying the few stocks with a high return on investment. Unfortunately, this type of skill is known to be extremely rare, if at all present [7, 8]. The awareness of this consequence of the strongly right-skew of the distribution of returns on stocks, when judging by the number of investors and mutual funds selecting just a few stocks rather than much more diversified portfolios or the full index (index funds), seems to be low.

If sub-optimal behavior is present in a context with a right-skewed distribution where people invest their own money and the importance of good judgment is high, what about contexts where the stakes for the individuals making the judgments and decisions presumably may be lower, such as in software development contexts? This question motivated the studies and analyses presented in this paper.

There are several characteristics of software development that typically will be rights-skewed and where there is potential for sub-optimal judgments and decisions due to this right-skew. We selected with connected software management practice consequences, for our examination in this paper:

- ∞ The right-skewed distribution of software development effort, with consequences for how software development effort estimates should be communicated and added.
- ∞ The right-skewed distribution of individual software developer productivity, which consequences for team productivity and team composition.

We aim to empirically examine both software professionals' awareness of the right-skew of these distributions and the awareness of the selected consequences of them. Clearly, we do not have access to the full population of software professionals in the empirical studies used to examine awareness. We only have access to smaller samples, where we assume that they represent a larger population of software professionals. While this limits our ability to make claims about the awareness of the population of all software developers, we believe it will at least enable us to identify situations where the awareness is likely to be low and there is potential for substantial improvements. Notice that the main focus of this paper is not to point out some of the consequences of right-skewed effort and productivity distributions. The consequences are, from a statistical point of view, trivial. The main focus is on examining the awareness of these consequences, as manifested in judgments and practices.

1 The study is about the lifetime performance of the stocks. On a month-tomonth basis, more stocks will perform better than the index, although less than 50% of them. The study, nevertheless, explains why poorly diversified stock investment strategies will tend to underperform the market average.

The paper's focus on the right-skew of the distribution of effort usage and productivity is, to some extent, based on the availability of data to analyze, as there are many other essential software development characteristics that tend to be right-skewed. This includes a strong right-skew of distributions of errors in the software components [9], the size and the frequency of use of the open source components [10], and the distribution of the relative estimation error of software development projects [11]. The above distributions and other right-skewed software development-related distributions should be subject to future studies on awareness, consequences, and potential for improved practices.

Our two research questions may be formulated as follows:

RQ1: To what extent are software professionals aware of the right-skew of effort usage (RQ1a) and its consequences for how effort estimates should be communicated (RQ1b) and added (RQ1c)?

RQ2: To what extent are software professionals aware of the right-skew of the productivity of individual software developers (RQ2a) and its consequences for team productivity (RQ2b) and recruitment (RQ2c)?

To our knowledge, following an extensive search for relevant papers, there have been no prior studies addressing the above two research questions in software development contexts. Based on the results reported in [12] and the stock market results discussed above, we expected that the awareness of the right-skew of both distributions is reasonably high, but that the awareness of their consequences (as measured by the quality of judgments and practices) may be substantially lower.

The remaining part of the paper is organized as follows: Section II examines the presence, the consequences, and software professionals' awareness of a right-skewed distribution of software development efforts. Section III does the same for the right-skewed distribution of software development productivity. Section IV summarizes, points out possible means to improve management practices, and concludes.

## II. RIGHT-SKEWED DISTRIBUTION OF SOFTWARE DEVELOPMENT EFFORT (RQ1)

There is hardly any disagreement that distributions of effort usage by individual developers, teams, and companies tend to be strongly right-skewed. Fig 2 exemplifies this rightskew (with a lognormal distribution fitted to the data) of data from 494 software developers solving the same tasks using data using the first task of the data set presented in [13]. Several other studies report a similar type of right-skew, see for example [14].

There are two types of right-skewed distributions of software development efforts discussed in this section. The first, which is exemplified in Fig 2, is about the distribution of the actual efforts used by different software developers, teams, or companies to solve the same task. The second is about the probability distribution of the effort usage by the same developer, team, or company for a specified task, i.e., the effort outcome distribution if the same developer, team, or company completed the same task several times without learning effects. Not surprisingly, we may never be able to design studies that observe this distribution, i.e., inevitably, there will be a strong learning effect. A right-skew effort usage probability distribution will, however, result in a rightskewed distribution of the deviation between the actual and the estimated effort, assuming that the provided estimates are estimates of the most likely or the median efforts [15]. The finding of a strong right-skew of the estimation error distribution in, for example, [16] is consequently consistent with and strongly supports, the presence of a right-skew of the effort probability distributions.

Fig. 2. Effort distribution of developers solving the same task

![Image](Jorgensen%20-%202023%20-%20Awareness%20of%20the%20consequences%20of%20right-skewed%20effort%20and%20productivity%20distributions%20in%20software%20development_artifacts/image_000001_63eba5ecf5914cb669323086d18a85c5726176f071ef55c223a28e297caa5194.png)

We examine software professionals' expectations and awareness of their right-skewness of both types of effort distributions separately but treat them together when examining their consequences since they have similar consequences regarding consequences for effort estimation.

### A. Awareness of right-skewed effort distribution (RQ1a)

The awareness among software professionals about the right-skew of the effort used by different software developers to solve the same task is examined in the recently completed (January 2023) survey (Here termed Study A). The survey, which also included questions we use for later analyses in this paper, is described below.

## Study A: Survey design and participant characteristics

Recruitment of the survey participants. We recruited software professionals from companies offering team or project management services on the freelancer marketplace Upwork.com. The main inclusion criteria to qualify for participating in the survey were experience from the management of at least five software development teams and/or projects and good feedback from previous clients (at least 90% "success rate"). 178 invitations were sent to qualifying software professionals on Upwork.com. Of these, 75 were hired and paid (based on their ordinary hourly payment) for participation in the survey.

The survey questions. The survey was distributed as an online link to a questionnaire developed using Qualtrics (www.Qualtrics.com). The questions included many topics, but those of interest to this paper were about variance in effort usage and productivity, and the consequences of rightskewed distributions on team and organization productivity.

Nationalities of the respondents. The respondents represented companies from the following countries: Argentina, Armenia, Belarus, Brazil, Bulgaria, Canada, Colombia, Egypt, Estonia, France, Georgia, India, Macedonia, Moldova, Netherlands), Pakistan, Philippines, Romania, Serbia, South Africa, Taiwan, Turkey, UK, Ukraine, US, and Venezuela.

Experience. The respondents had (median numbers) 8 years of experience as software professionals, had completed 6 projects and participated in 8 teams as developers or programmers, and had had a management role in 10 projects or teams.

Education level. 46% of the respondents had a master's degree, 48% had a bachelor's degree and 6% had a college or similar degree.

The initial part of the survey in Study A addressed the awareness of the first type of right-skewed effort usage distribution, i.e., the distribution of actual effort of different developers completing the same task. In that part, the participants were asked to assume a team of seven software developers and a client who had requested the completion of a medium-complex software development task. They should also assume that the middle-most (median) developer of the team would need about 40 work hours to solve this task.

The question to the participant was: How many work hours would typically, based on your previous experience in similar situations, the least and the most productive of the seven developers need to complete the medium-complex task?

The median values of the responses and the median difference to the middle-most productive developer, which was assumed to need 40 work-hours to complete the task, were as follows:

- ∞ The least productive developer (high-effort) would need 65 work-hours.
- ∞ The most productive (low-effort) developer would need 25 work-hours.
- ∞ The calculated difference between the least productive and the middle-most developer is 25 work-hours (65-40=25 work-hours).
- ∞ The calculated difference between the middle-most developers and the most productive developer is 15 work-hours (40-25=15 work-hours).

The calculated median expected ratio of the effort of the least and the most productive developer in a team of seven developers is 2.6 (=65/25). This ratio is similar to what is reported from actual software development tasks (for example by simulating teams of seven developers applying the data sets presented in [5]), which suggests that the experience-based responses in the survey reflect the actual effort usage by other developers quite well.

The main result, for the purpose of this paper, is that most respondents expected a right-skewed effort usage distribution, i.e., the median effort of the least productive developer is further from that of the middle-most developer (25 work-hours difference) than the corresponding difference between the middle-most and the most productive developer (15 work-hours difference). There was, however, a substantial proportion (about 40%) of the developers who gave symmetric or left-skewed intervals, which indicates that the awareness (or experience) of right-skewed effort distributions is not always there.

We analyzed the awareness of the second type of rightskewed effort usage distribution, i.e., the effort usage probability distribution of a developer, team, or company solving a specified task, by a re-analysis of the data collected in [17] (Here termed Study B). In that study, we hired 42 software offshoring companies, mainly from Asia and Eastern Europe, to provide estimates of the same four small software development projects. After completing the estimation work, the companies were requested to judge the probability of spending less and more effort compared to what they had presented as their estimated use of effort. The mean judged probability of different levels of under- and over-estimation, (for the largest of the four systems estimated by the companies) is displayed in Table I.

TABLE I. PROBABILITY OF ACTUAL VS. ESTIMATED EFFORT

| Judged probability of actual effort being ...   | Judged probability of actual effort being ...   |
|-------------------------------------------------|-------------------------------------------------|
| >50% less than the estimated effort             | 1%                                              |
| 50-25% less than the estimated effort           | 4%                                              |
| 0-25% less than the estimated effort            | 27%                                             |
| 0-25% more than the estimated effort            | 46%                                             |
| 25-50% more than the estimated effort           | 13%                                             |
| 50-100% more than the estimated effort          | 7%                                              |
| >100% more than the estimated effort            | 2%                                              |

As can be seen in Table I, the companies judged that it was more likely to spend more rather than less effort than estimated, which suggests an awareness of a right-skew of the effort outcome probability distributions. For example, while the likelihood of spending 25% or less than estimated was low (5% = 4%+1%), the likelihood of spending more than 25% of the estimate was substantial (22% = 13%+7%+2%).

A few of the companies (28%) gave, however, a symmetric or left-skewed probability distribution, which suggests, similarly to the results from previously reported results (Study A), that the awareness of the right-skew of effort usage is not always there.

The empirical results in this section consequently suggest an awareness of the presence of right-skewed effort usage distributions, for both distribution types, among the majority of, but not all, software professionals (answering RQ1a).

### B. Consequences of right-skewed effort distributions

When estimating the required effort to complete the development of software, both types of the right-skew of effort may contribute to the right-skew of the distributions of effort. The first type contributes to a right-skewness due to variation in effort usage between developers, teams, and companies, and the second type due to the within-variation in effort usage of a developer, a team, and a company.

The combined right-skew of the two types has amongst others the following consequences for the estimation of software development effort:

Estimation consequence 1: The right-skew of the effort distributions implies a need to communicate what is meant by the effort estimates, i.e., it makes a substantial difference whether one estimates the most likely, the median, or the mean effort.

Three typical interpretations of software development effort estimates are that they represent the mode (most likely use of effort), the median (often denoted the P50-estimate of effort), or the mean (the expected value, which is the one OLS-based regression-based estimation will give as output) use of effort [18]. If the effort distribution were symmetric, these values would be the same and it would not be important to communicate whether the estimate is of the mode, the median, or the mean. If, however, the effort distribution is right-skewed, as documented earlier in this section, these three points of the distribution may be very different. If, for example, the estimated effort is meant to be the "most likely effort" (mode), there may be a quite high probability of experiencing the need for higher effort usage than estimated. This was illustrated in Fig 1 in the introductory section, where nearly 80% of the outcomes were higher than the most likely outcome. Consequently, if the most likely use effort is communicated to the project leader or client as the estimate (without communicating its interpretation) and used as the planned effort in a software project, that project is likely to experience an underestimation of effort which in turn may cause project problems [17].

The communication of what is meant by the estimates is also important for the evaluation of the accuracy of the estimates. If, for example, the estimates are meant to be estimates of the median effort (P50-estimates), the use of the error measure "mean absolute error" (MAE = abs(Actual effort - Estimated effort)) is appropriate, as the median is known to minimize the expected error using this measure [19]. If, however, the estimates are meant to be the most likely effort or the mean effort, this measure is not suitable and will typically reward overestimation and underestimation, respectively. Instead, other measures of estimation error, such as the mean square error (MSE) for estimates of the mean and the mean magnitude of relative error (MMRE) for estimation of the mode (assuming that effort usage is close to lognormally distributed), should be used [20].

The awareness of this estimation consequence is examined in sub-section C.

Estimation consequence 2: The right-skew of the effort distributions complicates the addition of the effort estimates unless interpreted as estimates of the mean effort.

The complexity of the addition of effort estimates is due to that estimates are probabilistic variables (distributions), which means that the addition of estimates becomes the addition of distributions.

The linearity of the mean values (en.wikipedia.org/wiki/Linearity) implies that we can meaningfully add mean values, assuming independence of the task efforts, of distributions to derive an estimate of the mean of the sum of the distributions. We can, however, not meaningfully add the most likely (mode) or the median effort when the underlying effort outcome distributions are not symmetric.

Assume, for example, that we have a set of tasks and estimate the most likely effort usage for each of these tasks. The sum of these estimates of most likely effort will, for strongly right-skewed distribution, be much lower than the most likely total effort (sum of effort) of these tasks [21], and makes it likely that we strongly under-estimated the effort of software development work. While the sum of mean values of probabilistic variables is the mean of the sum, the sum of the most likely (or median) values of probabilistic variables is, in general, not the most likely (or median) is not the most likely sum.

The awareness of this estimation consequence is examined in sub-section D.

### C. The awareness of consequences for communicating what is meant by "estimated effort" (RQ1b)

To examine awareness of the importance of communicating what is meant by estimates of software development effort we re-analyzed data originally collected for a different purpose, see [17].

In that study (Here termed Study C) we paid 423 software professionals (developers and project managers), from outsourcing companies around the world, to estimate the effort they would need to complete a specified, relatively small, software development project. We did not specify any specific interpretation of "effort estimate", and, more importantly, none of the respondents requested one from us. The lack of requests to specify how to interpret "estimate" may be common in the software industry, but points nevertheless to a lack of awareness of its importance.

When the software professionals had submitted their effort estimates, we followed up with a request where we asked them to explain what they had meant by their effort estimates. They could use pre-defined categories of interpretations or use their own description.

Table II displays the categories and results. As can be seen by the variance in what the companies meant by their estimates, there is a strong need to be precise when requesting or providing an effort estimate. The interpretation of how the estimates should be interpreted varied from very optimistic (idealistic) estimates of the effort (37%), to estimates of the most likely use of effort (27%), to estimates of the median effort (5%) to risk-averse estimates of the effort (9%). In addition, there was a substantial part who responded with other categories, explained that their estimates were "expert judgments" or used other responses without clear statistical interpretation.

The results in Table II do, of course, not imply that there are no contexts where the awareness of the importance of requesting and/or communicating the meaning of effort estimates is higher. In our study of large public digitalization projects in Norway [22], the governmental guidelines requested estimates of the median effort (P50-estimates). This estimate type of estimate was given by all examined projects applying reasonable methods (typically three-point estimates and Monte Carlo simulations for the addition).

TABLE II. THE INTERPRETATIONS OF "EFFORT ESTIMATE"

| Question                                  |                                                                                                           | Statistical interpretation   | Percentage of responses   |
|-------------------------------------------|-----------------------------------------------------------------------------------------------------------|------------------------------|---------------------------|
| With my estimate I mean the effort that … | I will use given that I experience almost no problems                                                     | < Mode                       | 37%                       |
| With my estimate I mean the effort that … | I most likely will use                                                                                    | Mode                         | 27%                       |
| With my estimate I mean the effort that … | where it is about just as likely that I will use more as it is that I will use less effort than estimated | Median                       | 5%                        |
| With my estimate I mean the effort that … | where it is unlikely that I will use more than estimated                                                  | Risk averse > Median         | 9%                        |
| With my estimate I mean the effort that … | Other (expert judgment, just a guess, don't know)                                                         | No clear interpretation      | 22%                       |

The empirical results consequently suggest a low awareness of how right-skewed effort usage distributions affect the communication of estimates among software professionals (answering RQ1b).

### D. The awareness of consequences for proper addition of effort estimates (RQ1c)

To examine the awareness of the consequences of a rightskewed distribution on the addition of right-skewed effort distribution we use data collected from a context where we organized courses in software development effort estimation for a large international software company (Here termed Study D). In total, 51 experienced project and team leaders from Norway, Sweden, and Finland solved the same estimation task, which included a task where they should add estimates.

The estimation addition task given to the participants is described below. The estimation course included training in how to add estimates, but this training was given after completing this task.

## Adding of estimates

A company has categorized the size of its completed software development tasks into small, medium, and large tasks and created distributions of the effort they have spent on each of these categories of tasks. The proportion of the different levels of effort spent on medium-large tasks effort is displayed in the histogram below.

![Image](Jorgensen%20-%202023%20-%20Awareness%20of%20the%20consequences%20of%20right-skewed%20effort%20and%20productivity%20distributions%20in%20software%20development_artifacts/image_000002_207cd700e139ba12c62fccfc906890a1864c965702cf840044c3bc47c0cd9dab.png)

(The X-axis in the histogram shows the work-hours spent, and the Y-axis the proportion of tasks with that effort usage)

The distribution shows, for example, that the minimum effort previously spent on completing one medium-large task is about 10 work-hours (2% of the tasks), the maximum effort spent is 75 work-hours (2 % of the task), and the most frequent effort spent to solve a medium-large task is about 20 work-hours 28% of the tasks). Assume that the distribution of effort in the graph is representative of future use of effort of tasks categorized as medium large.

Based on the scenario, the participants were asked to answer the following two questions:

Q1: You are requested to estimate the effort of completing one medium-large task. The only information you have is that it is categorized as medium-large. What would you give as your effort estimate in work-hours?

Q2: You are also requested to give an estimate of the total effort of completing ten medium-large tasks. The only information you have is that all of the tasks are categorized as medium-large. What would you give as your effort estimate in work-hours? Assume that there are no dependencies, learning effects, or synergies between the ten tasks, e.g., that ten different developers solve the ten tasks independently of each other.

The participants were also instructed that their goal with the estimate should be to minimize the estimation error, i.e., to minimize the expected absolute deviation between the estimated and the actual effort.

Correct answer Q1: To minimize the deviation between the estimated and the actual effort for one task the normatively correct answer would be to use the median of the effort spent on previous tasks as the estimate of one task (which is approx. 30 work-hours, as may be derived as the middle-most observation of the distribution).

Results Q1: The analysis of the estimates of one task gives that the developers varied much in what they gave as the estimate of one task. 14% gave estimates lower than the mode of the previous tasks, 17% gave a value close to the mode or lower, 47% gave a value around the median (which is the normatively correct answer), and 24% gave a value close to the mean or higher. This result supports the previous result (see Section II.C) on the variation of what is meant by an effort estimate. The results are also consistent with that about half of the participants (47%) were aware that in a right-skewed distribution, it is not the mode or the mean that minimizes the expected deviation between the estimated and the actual effort, but values close to the median.

Correct answer Q2: To minimize the estimation error for the total (the sum of ten tasks) one should use a value around ten times the mean of the previous tasks [22]. The mean of the tasks is approx. 35 work-hours, which means that the estimated effort of ten tasks should be around 350 work-hours. Fig 3 displays a simulation of the frequency distributions of sums of tent asks, based on 10.000 randomly drawn sets of ten tasks from the distribution of task efforts.

As can be seen in Fig 3, an estimate of the total effort of, for example, 240 work-hours or less is highly likely to be overrun, and to spend 200 work-hours or less is extremely unlikely. Notice also that the distribution is close to normally distributed (where the mode, median and mean are the same value). This is, similarly to what we discussed in the introduction of this paper, a result of the central limit theorem assuming independence between the factors added and a sufficiently high number of factors added. We assumed in the tasks description that the ten tasks were independent (and there were no learning effects), but if there had been positive correlations between the tasks (such as a problem completing one task would lead to problems with other tasks) the resulting distribution would have been rightskewed as well (but with the same mean value). While this may have represented a more realistic context, this would make the addition even more complex and, potentially, the underestimation of the mean effort even stronger.

Fig. 3. Simulated outcomes of the total effort (in work-hours) of ten tasks

![Image](Jorgensen%20-%202023%20-%20Awareness%20of%20the%20consequences%20of%20right-skewed%20effort%20and%20productivity%20distributions%20in%20software%20development_artifacts/image_000003_af185fd413a872ca6a45049329569779fd358f6573d7036082424a92f981bef2.png)

We did not expect the participants to be able to identify the exact mean, as this is hard to derive from the task distribution. Estimates close to or lower than 10 times the median, i.e., lower than 300 work-hours, would, however indicate a lack of awareness of how to add estimates with right-skewed outcome distributions.

Results Q2: The estimates of the software professionals when estimating the total effort of completing ten tasks, with no learning effects, are displayed in Fig 4.

Fig. 4. Distribution of estimates of the total effort (in work-hours) of ten tasks

![Image](Jorgensen%20-%202023%20-%20Awareness%20of%20the%20consequences%20of%20right-skewed%20effort%20and%20productivity%20distributions%20in%20software%20development_artifacts/image_000004_c50e8dbeadb46e01119f42321f8deafe8ca9f190b2fac60b027b4874b7f69e22.png)

Fig 4 shows that the great majority of the respondents gave much too low effort estimates. There was, for example, as many as 55% of the software professionals who gave estimates lower than 240 work-hours, which has less than 5% of the outcomes of the total effort of ten tasks, as indicated in Fig 3. Few of the respondents gave estimates around the normatively correct 350 work-hours.

The results suggest that most developers are not aware of the consequences of the right-skewed distribution for adding effort estimates (answering RQ1b). This lack of awareness may be one reason (but hardly the only one) for the observed tendency to underestimate software development effort [16].

## III. SOFTWARE DEVELOPER PRODUCTIVITY (RQ2)

The presence of right-skew of distributions of individual productivity is extensively documented. The comprehensive study reported in [2] analyses 229 productivity data sets from a wide set of domains and finds that the great majority (80%) of the productivity data displayed best fit with right-skewed types of distribution, such as power-law with an exponential cut-off, exponential, lognormal, and pure power-law. Less than 5% showed the best fit with a normal distribution.

Although not much empirical evidence is available for software development contexts, there are good reasons to expect that productivity distribution is strongly right-skewed there, as well. For example, the study in [23] compared the output (tasks solved on the same system of the same company) of more than 200 programmers and reported that ".. the top 27% of programmers did 78% of the work" and that ".. a single programmer … did eight percent of the work."

We may also use the right-skew of the distribution of software developers' effort usage to strengthen the belief in right-skewed software productivity distributions. If, for example, the distribution of effort on the same task is lognormally distributed, we will have that the individual productivities (measured as 1/Effort for each developer) will also be lognormally distributed. 2

At first sight, it may seem contradictory that we both claim a long tail toward higher use of effort (toward low productivity) in Section II and toward high productivity in this section. This apparent contradiction is, however, easily solved when recognizing that these two distributions are valid in different contexts. There is a right-skew toward low productivity (higher effort usage) when we keep the task the same for all developers and observe their effort usage, and there is a right-skew toward high productivity (more tasks solved) when we keep the effort the same for the developers and observe the number of tasks solved.

### A. Awareness of a right-skewed distribution (RQ2a)

In Study A (see description in Section II), we included a question about differences in productivity among software developers. The two productivity difference questions applied were designed to examine the awareness of a rightskewed productivity distribution and were formulated as follows:

- ∞ Q1: Assume that you are the team lead (manager) of a team of seven software developers. The team has a long list (product backlog) of tasks of similar size and medium complexity to be solved. Assume that the

2 Assume that the effort (E) follows a lognormal distribution with a mean m and standard deviation s, where m and s refer to the parameters of the corresponding normal distribution, and that the productivity is defined as 1/E. We have that log(1/E) = log(1) - log(E) = -log(E). This shows that 1/E is also lognormal with the same standard deviation s, but now with a mean of -m.

middle-most (median) productive developer of the team typically completes about 40 tasks per year. How many tasks do you think, based on your experience in similar situations and/or other relevant experience, the most and the least productive developer would complete per year?

- ∞ Q2: Assume an organization with more than 100 software developers. The organization maintains and improves a large software application for a client. All development tasks are similar in size and complexity. Based on your experience, how large proportion of the tasks do you believe would be solved by the 20% most productive developers? Assume that the amount of other types of work completed by the developers, such as supporting other developers and user support, is similar among all the developers.

As in the previous survey question, the participants were asked to base their answers on their previous experience. The median values of the responses are displayed in Table III.

Table III shows an expectation of a right-skewed distribution of productivity within a team of seven developers (Q1). While the difference between the most and the middlemost productive developer was 25 tasks, the difference between the middlemost and least productive was only 15 tasks. The expectation of a right-skewed productivity distribution was perhaps even stronger when asked about the expected proportion of tasks solved by the most productive 20% (Q2). Here the top 20% of the developers (20 out of 100) were expected to solve as much as 50% of the tasks.

TABLE III. DIFFERENCE AND RIGHT-SKEW IN PRODUCTIVITY

| Questions                                                                                                                                                |                                                            |                                                            |                                                            |                                                            | Median response   |
|----------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------|------------------------------------------------------------|------------------------------------------------------------|------------------------------------------------------------|-------------------|
| Q1: Tasks solved in a year by the most and least productivity developers in teams of seven, where the middle-most productivity developer solves 40 tasks | Tasks solved productive                                    | by                                                         | the                                                        | most                                                       | 65 tasks          |
| Q1: Tasks solved in a year by the most and least productivity developers in teams of seven, where the middle-most productivity developer solves 40 tasks | Tasks solved productive                                    | by                                                         | the                                                        | least                                                      | 20 tasks          |
| Q1: Tasks solved in a year by the most and least productivity developers in teams of seven, where the middle-most productivity developer solves 40 tasks | Difference between the most and the middle-most productive | Difference between the most and the middle-most productive | Difference between the most and the middle-most productive | Difference between the most and the middle-most productive | 25 tasks          |
| Q1: Tasks solved in a year by the most and least productivity developers in teams of seven, where the middle-most productivity developer solves 40 tasks | Difference middlemost productive                           | between and the                                            | between and the                                            | the least                                                  | 15 tasks          |
| Q2: Proportion of tasks solved by the 20% most productivity developers                                                                                   | Median solved by productive of seven developers            | percentage the developers                                  | of 20% in                                                  | tasks most teams                                           | 50%               |

These results suggest an awareness of right-skewed productivity distributions for the majority of the developers (answering RQ2a). There was, however, a small proportion of the developers (7%) that expected a left-skewed and a notable proportion (30%) who expected a symmetric productivity distribution in teams of seven developers. While we believe the data, connected with previous empirical data, strongly support the dominance of right-skewed productivity distributions, we cannot exclude that several project and team leaders have experience situations with symmetric or even left-skewed productivity distributions.

Notice that the awareness questions are only about individual task-solving productivity. Team and organizational productivity may be a more complex phenomenon that requires more research to examine differences and distributional shapes. A right-skewed distribution of individual task productivity is, however, not without importance, as much of the work in teams and projects is completed individually by developers.

### B. Consequences

We selected two topics related to the consequences of right-skewed productivity distributions for examination in this paper. These topics were mainly selected as means to illustrate non-obvious consequences of a right-skew of productivity, and not so much on their importance for software development, and concerns the following:

- ∞ How much can a high-productivity developer compensate for developers with lower productivity?
- ∞ How is the mean productivity of an organization affected when a (random) software developer leaves?

The first topic is examined in Section C and the second in Section D. For both sections, we use responses to questions included in the survey given to the 75 project managers and team leaders as part of Study A (see previous study description in Section II).

### C. The awareness of consequences for team productivity (RQ2b)

As suggested by the results earlier in this section, the most productive developers tend to complete much more than their share of tasks, e.g., the 20% most productive may produce 50% of the output. While the awareness of this right-skew in productivity may be high, the awareness of some of the practical consequences may be low.

The practical consequence we examined here is related to how well software professionals translate the awareness of a right-skew of software development productivity into a selection task where they are asked to select between a team with a high variance in productivity, with one very productive and one less productive developer, and a team with low variance in productivity among the team members. The task is designed so that the average productivity per developer (in work-effort per task) is higher in the lowvariance team, but the very high productivity of one of the developers in the high variance team makes the output productivity (per time unit) higher for that team.

The task given to the participants is described below.

## Task: Team selection

Assume that a client wants to hire a team of four software developers and that the client can choose between Team A and Team B. Both teams consist of four software developers. The client tested the productivity of all the team members in both teams on the same programming task, with the following results:

Team A: The four developers in Team A varied much in their performance, with one very productive developer completing the task very quickly and one very slow developer spending many work-hours to complete the task. The work-hours spent solving the test task of the four developers in Team A were 4 work-hours (Developer A1), 10 work-hours (Developers A2 and A3) and 20 work-hours (Developer A4). The average number of work-hours on the test task for Team A was consequently 11 work-hours ((4+10+10+20)/4=11).

Team B: The four developers in Team B varied little in their performance on the test task. Work-hours spent solving the test task of the four developers in Team B were 10 workhours for all developers (Developers B1, B2, B3 and B4 all spent 10 work-hours each). The average number of workhours on the test task for Team B is consequently 10 workhours ((10+10+10+10)/4=10).

Assume that the teams are very similar in all other characteristics than the variance in average productivity within the team. Also, assume that all the tasks by the client are similar, both regarding complexity and size, to the task used as a test task. This means that the best prediction of how much effort a developer will need to solve a future task is the number of work-hours he/she spent on the test task.

Q1: Which of the teams should the client select if the client has four tasks to be completed and plan to give one task to each of the developers in the team? Assume that the client wants to minimize the number of work-hours (and consequently the cost) she will have to pay for.

Q2: Which of the teams should the client select if the client wants to hire a team more permanently? For example, if the client wants to hire a team to work full-time for a year. Assume that the client wants to get as much value (output) as possible from the team in the hired period.

In addition to answering the above two questions, the survey participants were also asked to explain what their answers were based on, e.g., whether the answers were based on analysis of the above information, experience from similar contexts, a combination of analysis and experience, just guessing, or other types of reasoning.

Correct answer for Q1: The normatively correct answer on Q1 is that Team B has the lowest expected number of work-hours on solving the four tasks, i.e., Team B would have an expected work-effort of 40 work-hours (10+10+10+10) and Team B would have an expected workeffort of 44 work-hours (4+10+10+20).

Results Q1: As this was (relatively) easy to derive from the provided information, the majority (67%) of the participants answered this correctly. Those who did not give the correct answer were nearly all (all but 2 responses) relying on experience rather than analysis.

Correct answer for Q2: The normatively correct answer on Q2 is more challenging to derive analytically. To do so, one may first find the number of tasks solved per time unit, for example per 100 work-hours. This would be for Team A 100/4 + 2*100/10 + 100/20 = 25+2*10+5 = 50 tasks, and for Team B 4*100/10 = 40. This shows that Team A has an output of 50/40 = 120% of Team B. This relative increase in output does, of course, not change if we instead use a workyear as our timeframe, i.e., the normatively expected production of the team with a right-skewed distribution of output production (Team A) is substantially higher than the team with lower average effort per task (Team B). As can be seen, this is a result of the right-skew of the productivity distribution, when productivity is measured as tasks solved per time unit.

Results Q2: The responses by the participants were distributed as follows:

- ∞ 35% gave the correct answer that the selection of Team A would give the highest expected output.

- ∞ 57% gave the answer that the selection of Team B would give the highest expected output.
- ∞ 8% gave the answer that it would not make any difference in selected output whether one selected Team A or Team B.

As can be seen, only about one-third (35%) gave the normatively correct answer, and even among these responses, the reasoning for giving the answer was not always related to the benefits of the inclusion of the highproductivity developer, i.e., due to the right-skew of the productivity within the team. One of the correct responses emphasized, for example, the improvement potential of the low-productivity developer. A similar variance was present among those with incorrect answers, where for example, the disadvantage of including a low-productivity developer, who would require support from the other team members, was emphasized. The variance in more or less rational explanations for the provided responses makes it hard to make strong claims regarding the reason for not responding with the normatively correct answer, i.e., to know whether incorrect answers were caused by a lack of awareness of the effect of a right-skewed productivity distribution of Team A or something else. The results are, nevertheless, consistent with a lack of awareness of the strongly compensating effect of the high-productivity developer, as the expected output of Team A would be as much as 25% higher than that of Team A.

### D. The awareness of consequences for recruitment (RQ2c)

In the introduction, we described the situation with a right-skew of stock return where selecting one stock only has a very high likelihood of giving a return lower than the mean of all stocks (or the index). The "inverse" situation is when an investor has all the stocks and sells one (random) stock. In that case, the right-skew of return means that the investor has a higher than 50% probability of a return on investment (slightly) higher than the index of the remaining stocks. Translated to an organizational context, this corresponds to a more than 50% likelihood of (slightly) increasing productivity when one developer leaves a team or an organization. With many developers included, the effect will be small, but with fewer developers, it may be noticeable.

To test the awareness of this effect, which is the inverse of the effect of recruitment, on productivity from a rightskew, we used the context and questions described below.

## Task: Productivity effects of a developer leaving the company

A company has 20 developers who solve tasks for different clients. The tasks are similar in size, and the management has measured the productivity of each of the developers as the number of tasks solved per year. The productivity varies a lot between the developers, as shown in the table below.

|   Productivity (approximate number of tasks per year) |   Number of developers with this productivity |
|-------------------------------------------------------|-----------------------------------------------|
|                                                   100 |                                               |
|                                                   200 |                                             4 |
|                                                   300 |                                               |
|                                                   400 |                                               |
|                                                   500 |                                               |
|                                                   600 |                                               |
|                                                   700 |                                               |
|                                                   800 |                                               |
|                                                   900 |                                               |
|                                                  1000 |                                               |
|                                                  1200 |                                               |

The average productivity (=total tasks solved by the 20 developers/20) of all developers, as calculated from the numbers in the above table, is 450 tasks per year.

Sometimes software developers quit the company. An analysis found that all developers had the same probability of quitting.

The question we asked was as follows: Assume that one developer quits the company (and that it is random who that is). What is the likely effect of the average productivity of the remaining 19 developers?

The response alternatives were the following ones:

- ∞ The average productivity of the remaining 19 developers is just as likely to get higher as it is to get lower
- ∞ The average productivity of the remaining 19 developers is more likely (more than 50% likely) to get higher
- ∞ The average productivity of the remaining 19 developers is more likely (more than 50% likely) to get lower

To find the correct answer, the respondents might, simply, have used the data in the task description and examined the number of developers with an output higher and lower than the mean output (450 tasks per year). As can be seen, 12 of the developers (60%) have lower and 8 developers (40%) have higher productivity than the mean productivity of 450 tasks, i.e., there is a right-skewed productivity distribution. This implies that the normatively correct answer is that it is more likely (60% likely) that a random developer quitting leads to higher productivity than the productivity of the original 20 developers.

Results: The actual responses were distributed as follows:

- ∞ 29% responded that the average productivity was just as likely to get higher as it to get lower.
- ∞ 33% responded with the normatively correct response that productivity was more likely to be higher.
- ∞ 37% responded that productivity was more likely to get lower.

While the expected improvement in mean productivity is low (it can be shown that it only moves from 450 to 455 tasks per year), the inability of most survey participants to use the output information in the table, where it is fairly easy to see that most developers have lower than mean productivity, suggests a low awareness of the implications of removing, randomly one observation (here developer) from a right-skewed distribution. This also implies, we believe, a low awareness of the effect of a right-skew on recruiting a developer (RQ2c). In the recruitment situation, recruiting a random developer, e.g., recruiting without proper skill evaluation, would most likely decrease the average productivity, i.e., the consequence of a right-skew on recruitment and quitting are based on the same type of awareness.

## IV. CONCLUSIONS

Many important things in life are right-skewed, i.e., the possible outcomes often have a longer tail toward higher rather than lower values. This includes key characteristics and outcomes in software development contexts. This paper, which includes data from four studies, is, to our knowledge, the first which examines the awareness of the right-skew of important distributions and, more importantly, the awareness of the consequences of this right-skew among software professionals. While some of the consequences of rightskewness may, from a statistical viewpoint, be said to be trivial, the paper documents that software professionals' awareness of them seems to be low, leading to non-optimal judgment and practices.

The software development-related right-skewed distributions examined in this paper are the distribution of software development effort to complete tasks or projects, and the distribution of software development productivity of developers, teams, or organizations.

The results suggest that most, but far from all, software professionals are aware that these distributions are typically right-skewed. The awareness of the consequences of the right-skewed effort and productivity distributions seem, however, to be more limited, which may lead to unfortunate consequences. Potential unfortunate consequences documented in this paper include poor communication of effort estimates, incorrect addition of estimates leading to underestimation of the total effort, non-optimal team composition due to under-estimation of the high effect of the total output from high-productivity developers, and incorrect predictions about productivity change.

As the awareness of the right-skew seems to be there for most software professionals, the improvement focus should be on improving the awareness of the consequences of the right-skew and the training in the use of methods and processes that take the right-skew into account. In particular, we believe that our results point to a need for:

- ∞ Training in the use of probabilistic effort estimates, i.e., estimates that give information about its intended position on the effort outcome distribution. The use of probabilistic estimates enables precision in communicating the meaning of the effort estimate, e.g., whether the estimate is meant to be an estimate of the most likely, the median, or the mean effort.
- ∞ Training in the use of proper methods for adding effort estimates. Such methods assume precision in what is meant by the estimates, i.e., the use of probabilistic effort estimates.
- ∞ Increased awareness of how the large productivity variance among software developers affects the importance of the skill evaluation methods used, e.g., work sampling testing rather than the use of unstructured interviews, and the cost-benefit of spending much recruitment effort to identify the most productivity developers.

Training in and better use of such tools and methods, building upon awareness and proper understanding of the consequences of right-skewed distributions, may be important to improve software development management practices.

## REFERENCES

- [1] S. A. Frank, "The common patterns of nature," Journal of evolutionary biology, vol. 22, no. 8, pp. 1563-1585, 2009.
- [2] H. Joo, H. Aguinis, and K. J. Bradley, "Not all nonnormal distributions are created equal: Improved theoretical and

measurement precision," Journal of Applied Psychology, vol. 102, no. 7, p. 1022, 2017.

- [3] T. Bol, M. de Vaan, and A. van de Rijt, "The Matthew effect in science funding," Proceedings of the National Academy of Sciences, vol. 115, no. 19, pp. 4887-4890, 2018.
- [4] D. F. Gudbjartsson et al., "Many sequence variants affecting diversity of adult human height," Nature genetics, vol. 40, no. 5, pp. 609-615, 2008.
- [5] M. Jørgensen, "Characteristics and generative mechanisms of software development productivity distributions," Information and Software Technology, vol. 159, July, 2023
- [6] H. Bessembinder, "Do stocks outperform treasury bills?," Journal of financial economics, vol. 129, no. 3, pp. 440-457, 2018.
- [7] K.-Y. Woo, C. Mai, M. McAleer, and W.-K. Wong, "Review on efficiency and anomalies in stock markets," Economies, vol. 8, no. 1, p. 20, 2020.
- [8] K. M. Cremers, J. A. Fulkerson, and T. B. Riley, "Challenging the conventional wisdom on active management: A review of the past 20 years of academic literature on actively managed mutual funds," Financial Analysts Journal, vol. 75, no. 4, pp. 835, 2019.
- [9] S. McIntosh, Y. Kamei, B. Adams, and A. E. Hassan, "An empirical study of the impact of modern code review practices on software quality," Empirical Software Engineering, vol. 21, pp. 2146-2189, 2016.
- [10] H. Sajnani, V. Saini, J. Ossher, and C. V. Lopes, "Is popularity a measure of quality? an analysis of maven components," in 2014 IEEE international conference on software maintenance and evolution, 2014: IEEE, pp. 231-240.
- [11] A. Budzier and B. Flyvbjerg, "Double whammy-how ICT projects are fooled by randomness and screwed by political intent," arXiv preprint arXiv:1304.4590, 2013.
- [12] T. Halkjelsvik and M. Jørgensen, "When 2+ 2 should be 5: The summation fallacy in time prediction," Journal of Behavioral Decision Making, 2021.
- [13] W. R. Nichols, "The end to the myth of individual programmer productivity," IEEE Software, vol. 36, no. 5, pp. 71-75, 2019.
- [14] L. Prechelt, The 28: 1 grant-sackman legend is misleading, or: How large is interpersonal variation really. Univ., Fak. für Informatik, Bibliothek (page.mi.fu-

berlin.de/prechelt/Biblio/varianceTR.pdf), 1999.

- [15] M. Jørgensen, "Looking back on previous estimation error as a method to improve the uncertainty assessment of benefits and costs of software development projects," in 2018 9th International Workshop on Empirical Software Engineering in Practice (IWESEP), 2018: IEEE, pp. 19-24.
- [16] B. Flyvbjerg, A. Budzier, J. S. Lee, M. Keil, D. Lunn, and D. W. Bester, "The Empirical Reality of IT Project Cost Overruns: Discovering A Power-Law Distribution," Journal of Management Information Systems, vol. 39, no. 3, pp. 607-639, 2022.
- [17] M. Jørgensen, "Communication of software cost estimates," in Proceedings of the 18th International Conference on Evaluation and Assessment in Software Engineering, 2014, pp. 1-5.
- [18] M. Jørgensen, "Evaluating probabilistic software development effort estimates: Maximizing informativeness subject to calibration," Information and Software Technology, vol. 115, pp. 93-96, 2019.
- [19] T. Gneiting, "Making and evaluating point forecasts," Journal of the American Statistical Association, vol. 106, no. 494, pp. 746762, 2011.
- [20] M. Jørgensen, T. Halkjelsvik, and K. Liestøl, "When should we (not) use the mean magnitude of relative error (MMRE) as an error measure in software development effort estimation?" Information and Software Technology, vol. 143, p. 106784, 2022.
- [21] M. Jørgensen, "Fallacies and biases when adding effort estimates," in 2014 40th EUROMICRO Conference on Software Engineering and Advanced Applications, 2014: IEEE, pp. 277284.
- [22] M. Jørgensen, M. Welde, and T. Halkjelsvik, "Evaluation of probabilistic project cost estimates," IEEE transactions on engineering management, 2021.
- [23] G. E. Bryan, "Not all programmers are created equalRedux©," in 2012 IEEE Aerospace Conference, 2012: IEEE, pp. 1-10.
