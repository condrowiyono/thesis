---
title: "Dynamic Prediction of Delays in Software Projects using Delay Patterns and Bayesian Modeling"
source: "references/candidates/slr-2026/Kula et al. - 2023 - Dynamic Prediction of Delays in Software Projects using Delay Patterns and Bayesian Modeling.pdf"
type: "paper"
pages: 12
converter: "docling, ocr=regions"
converted: "2026-11-03"
---

# Dynamic Prediction of Delays in Software Projects using Delay Patterns and Bayesian Modeling

Elvan Kula

Delft University of Technology Delft, The Netherlands e.kula@tudelft.nl

Arie van Deursen Delft University of Technology Delft, The Netherlands arie.vandeursen@tudelft.nl Eric Greuter ING Amsterdam, The Netherlands eric.greuter@ing.com Georgios Gousios Delft University of Technology Delft, The Netherlands g.gousios@tudelft.nl management is delay prediction. Foreseeing delay risks enables project managers to take measures to assess and manage risks, make timely adjustments to the planning and reduce delay propagation. Global effort estimation models are the state-of-the-art in predicting overall delay for software projects [2]. Global models are trained upfront and estimate the entire project using predictor variables collected at the beginning of the project. These models have a static character: they capture the overall contribution of predictor variables to the total development effort and are unaware of changes occurring during project execution.

Figure 1: Global, global iterative and dynamic approaches to delay prediction over time

![Image](Kula%20et%20al.%20-%202023%20-%20Dynamic%20Prediction%20of%20Delays%20in%20Software%20Projects%20using%20Delay%20Patterns%20and%20Bayesian%20Modeling_artifacts/image_000000_e2457b2687f6b242720198344585f9becaca68ecc0931726b76e7ec8e04a67de.png)

Global models are reasonable for traditional, waterfall-like settings where common predictors are known at the beginning of the project and do not change much throughout the project. However, this is not the case for modern, agile projects. In agile settings, projects (referred to as "epics") are incrementally developed through short iterations to respond fast to changing markets and customer demands [19]. Predictors proposed in previous work [44, 71], such as user requirements and task dependencies, can vary in value and relative impact during the execution of agile projects. Global models are not able to incorporate these changes due to their static character. An existing alternative is to use global models in an iterative manner (so-called global iterative) [2]. That is, applying the global model at different prediction times throughout a project using updated predictor values. This may lead to an improvement

## ABSTRACT

Modern agile software projects are subject to constant change, making it essential to re-asses overall delay risk throughout the project life cycle. Existing effort estimation models are static and not able to incorporate changes occurring during project execution. In this paper, we propose a dynamic model for continuously predicting overall delay using delay patterns and Bayesian modeling. The model incorporates the context of the project phase and learns from changes in team performance over time. We apply the approach to real-world data from 4,040 epics and 270 teams at ING. An empirical evaluation of our approach and comparison to the state-of-the-art demonstrate significant improvements in predictive accuracy. The dynamic model consistently outperforms static approaches and the state-of-the-art, even during early project phases.

## CCS CONCEPTS

- Software and its engineering → Software development process management;

## KEYWORDS

agile methods, delay prediction, delay patterns, bayesian modeling

## ACM Reference Format:

Elvan Kula, Eric Greuter, Arie van Deursen, and Georgios Gousios. 2023. Dynamic Prediction of Delays in Software Projects using Delay Patterns and Bayesian Modeling. In Proceedings of the 31st ACM Joint European Software Engineering Conference and Symposium on the Foundations of Software Engineering (ESEC/FSE '23), December 3-9, 2023, San Francisco, CA, USA. ACM, New York, NY, USA, 12 pages. https://doi.org/10.1145/3611643.3616328

## 1 INTRODUCTION

Schedule delays constitute a major problem in the software industry. Software projects run, on average, around 30-40% overtime [30, 56]. Ineffective risk management is one of the main reasons for delays in software projects [22, 31]. An important activity involved in risk

![Image](Kula%20et%20al.%20-%202023%20-%20Dynamic%20Prediction%20of%20Delays%20in%20Software%20Projects%20using%20Delay%20Patterns%20and%20Bayesian%20Modeling_artifacts/image_000001_53340b870ef6a3ef1546f31f8a74303f2ef7c8d29fe5cda730a408aff25be07b.png)

[This work is licensed under a Creative Commons Attribution 4.0 International License.](https://creativecommons.org/licenses/by/4.0/)

ESEC/FSE '23, December 3-9, 2023, San Francisco, CA, USA

in predictive accuracy. However, the global iterative model is still not able to adapt to changes occurring during project execution. Agile projects call for the need of models with a dynamic character: models that are able to capture and adapt to changes in team performance and the impact of predictors during project execution.

In the field of transport, prediction of overall delay is an important requirement for proactive control of traffic and the feasibility of timetable realisation [20]. Previous research in railway traffic (e.g., [8, 34]) and air transport (e.g., [36, 59]) has found that delays develop or propagate following certain patterns over time. A similar pattern in historic data can provide an estimation for the future development of delays. These studies detect patterns on the fly and use them for improving predictions of overall delay. It is not yet known whether this concept of delay patterns is applicable in the context of software development.

In this paper, we propose a dynamic effort estimation model for continuously predicting overall delay in agile projects. As visualized in Figure 1, the dynamic model extends global approaches by incorporating the context of the project phase (referred to as "project milestone") and modeling delay patterns when making predictions. The dynamic model is updated after each milestone using the predictor values collected for that milestone and the development of delay up until that milestone. The model captures the milestonespecific contributions of predictors to the total development effort and follows changes in team performance over time.

To develop our dynamic model, we use a Bayesian modeling approach. Bayesian models are able to learn from changes in the relative impact of predictors by updating their beliefs. We train the Bayesian model on time series of predictors and intermediate delays recorded across the milestones of a project's timeline. Similar to prior work in transport, we apply time series clustering to identify recurrent delay patterns. We apply our dynamic approach to realworld data from 4,040 epics and 270 teams at ING, a large Dutch internationally operating bank with more than 15,000 developers. We compare the performance of the dynamic Bayesian model with global approaches and the state-of-the-art baselines in software effort estimation.

An empirical evaluation of our approach demonstrates significant improvements in predictive performance, achieving on average 66-92% Standardized Accuracy and 0.19-0.04 Mean Absolute Error over time. The dynamic model consistently outperforms global approaches and the state-of-the-art, even during early milestones (i.e., 10-30% of project duration). The predictions of the dynamic model become substantially more certain and accurate over time.

The main contributions of this paper are:

- A new approach to predict delay using delay patterns and Bayesian modeling (Section 4)
- An application of the approach at ING identifying four recurrent delay patterns (Section 5)
- An empirical evaluation of the approach and comparison to the state-of-the-art, clearly demonstrating a significant improvement in predictive accuracy (Section 6)

## 2 RELATEDWORK

Effort estimation models. Prior work has been done in building models for estimating effort of the entire project (e.g., [52, 61, 66]), a single iteration (e.g., [2, 15, 33]) and a single software task (e.g., a user story [16, 46] or issue report [12-14]). Existing models that estimate the total development effort are called global [2] and have a static character. They make a single prediction using predictors collected at the start of the development phase. Global models can be applied in an iterative manner to obtain estimates at different prediction times throughout development. Choetkiertikul et al. [14] demonstrated this by applying their model for predicting delay risk at three different prediction times. They showed that the predictions become more accurate at later times since more information becomes available. Another study [12] identified patterns of abnormal behaviors causing project delays and used these patterns to predict the delay risk of issues. The patterns are derived as combinations of threshold-exceeding risk factors that can lead to schedule overruns.

Effort drivers. Previous research [70] divided factors affecting the software development effort into four categories: personnel (i.e., team skills and experience [37, 51, 69, 73]), process (i.e., tools and methods used [1, 58]), project (i.e., project management [35, 40]) and product characteristics (i.e., design and implementation [4]). Agile teams rely on documentation [62] and expert judgement of team- and project-related factors [21, 72] for estimation of software tasks and iterations. Kula et al. [44] identified the most relevant factors and their interactions affecting the effort of epics.

Delay patterns in transport. Previous research in railway traffic (e.g., [8, 34]) and air transport (e.g., [36, 59]) has shown that delays develop or propagate following recurrent patterns over time. These patterns can provide information on the future development of delays. Artan and Sahin [8] used Markov chains to model patterns of delay deterioration, recovery and state keeping in train running times. Huang et al. [34] used a clustering technique to identify four types of delay patterns in train operations: decreasing delays, unchanged delays, small increasing delays and large increasing delays. They built a Bayesian Network model that uses the patterns in previous train stations to predict delay for upcoming stations. Oreschko et al. [59] detected specific delay patterns in flight arrival times with respect to the time of day and airport category. Jiang et al. [36] uses patterns of flight delay as input for a machine learningbased approach to delay prediction.

While delay patterns have been proven useful for delay prediction in transport, they remain unexplored in the context of software development. It is unclear whether and how delay patterns can be employed in software projects. Our study complements prior work by modeling delay patterns and using them as input for a dynamic approach to predict overall delay in software projects.

## 3 BACKGROUND

Agile software development. In agile settings, user requirements are expressed based on Leffingwell's five-level hierarchy [48]. The strategic themes of a company are divided into epics that represent high-level product requirements [19]. Epics are large pieces of functionality that can be split into features, which in turn can be split into user stories. Stories are short requirements written from the perspective of an end user [18]. Agile teams use a product backlog to keep track of the status and priority of these work items [67].

Agile teams start with a high-level release plan (typically 2-6 months) that centers on epics [18], which encompass multiple teams across multiple iterations. An iteration is a fixed, short period of time (typically 1-4 weeks) in which a single development team delivers a set of user stories. Iteration planning focuses on selecting and estimating the user stories that need to be delivered in the next iteration. Agile teams rely on expert judgement to estimate the effort of a user story in story points [19, 72]. They usually do this in structured group meetings (e.g., using Planning Poker [29]). At the end of every iteration, teams review which user stories are completed and which ones need to be delayed to the next iteration. These progress updates can be leveraged to refine release/epic plans during execution.

Epics at ING. We performed an evaluation of our dynamic prediction approach at ING TECH, the IT department that is responsible for the main banking applications used by millions of customers. The department has significant variety in terms of products, size and application domain. Teams at ING follow Scrum [11] as agile methodology and work in iterations of 1 to 4 weeks. They usually deliver epics in a time span of three to 12 months. Developers use Planning Poker [29] and a fixed Fibonacci sequence of values for estimating story points. The teams estimate user stories in working hours and then convert them into story points. The rule of thumb at ING TECH is that a one-point story should take about half a day of work (4 hours). A two-point story should be twice as much effort, that is, one day of work (8 hours). This makes the story points additive and comparable between teams.

Bayesian data analysis. Recent works [26, 27, 68] identified the potential of Bayesian statistical techniques in software engineering research. Bayesian models are flexible, easy to interpret and provide a detailed probability distribution [26]. They are based on a uniform framework that applies Bayes' theorem to update prior beliefs about model parameters based on observed data. Bayesian models consist of three components [53]:

- Likelihood: A function that represents the probability of observing the data given a set of model parameters. It reflects the underlying data generation process. In the context of delay prediction, the likelihood captures the probability of observing a specific delay value or a set of delay values.
- Priors: Probability distributions that represent the initial beliefs or assumptions about the model parameters before observing the data. Priors allow incorporating existing knowledge about the effects of predictors.
- Posterior: The updated probability distribution that incorporates both the prior information and the likelihood of the observed data. It is obtained by repeatedly sampling values from the priors and applying Bayes' theorem using the likelihood. The posterior is used to make predictions about future observations.

## 4 APPROACH

Our overall research goal is to extract delay patterns and build a dynamic model that incorporates the patterns and the context of the project phase for continuously predicting the overall delay of an epic. This requires dividing an epic's timeline into designated milestones (Section 4.1) and tracking of intermediate delay and predictors across these milestones. The milestones should match the work pace of the organization and can be set accordingly at fixed time intervals or fractions of the planned project duration.

It is a very common practice of agile teams to record the delivery status of their work items in a backlog management tool. Backlog data can be used to extract intermediate delay and predictors over milestones in the form of time series (Section 4.2).

To identify delay patterns, the time series of delay values over milestones need to be partitioned into groups of similar elements using clustering (Section 4.3). Hierarchical clustering or K-means can be used to identify and discriminate different recurrent patterns. The dynamic prediction model is learned using the time series data of the clustering output and predictor values (Section 4.4.1). For the Bayesian model, it is important to select the likelihood and tune the priors based on the dataset being used (Section 4.4.2). At each milestone, the updated variables are fed into the model to obtain a new, refined estimate and update the model's beliefs. This way the model learns and evolves with the epic over time.

### 4.1 AUnified Timeline of Project Milestones

To incorporate the context of the project phase, we present the timeline of an epic delivery as a sequence of regularly-spaced milestones. It is important to use a unified timeline so that delay values measured at the milestones can be aggregated across epics for pattern identification. Since teams working on an epic can follow different iteration lengths, we cannot use iterations or fixed time intervals. Instead, we define the milestones based on completion rate to evenly space them out along deliveries. The completion rate is based on the number of iterations completed compared to the total number of iterations planned. For example, an epic that consists of 20 iterations will achieve its 10% milestone after completing the initial two iterations. The total number of milestones used will determine the granularity of the collected time series and, therefore, the identified patterns. As progress updates are given at the end of every iteration, target milestones that cover the iteration length used (usually 2-4 weeks [11]).

Milestones at ING. The average iteration length in our dataset at ING is 16 days. We performed our analysis with 10 milestones, which breaks most epics at ING down into intervals of two to three weeks with an average duration of 17 days. In total, 17% of the epics at ING consist of less than 10 iterations; we excluded those from our dataset to keep only the epics that have at least one iteration update available at every milestone (see Section 4.2.2). Each epic is divided into 10 milestones: every milestone is scored as 10% of the planned duration, so when a team reaches the third milestone of a task, their completion rate is equal to 30% and so on. When an epic's total number of iterations is not divisible by 10, we round the milestones off to the last completed iteration of their time frame. For example, when an epic consists of 18 iterations, its sixth milestone ( 6 10 × 18 = 10.8) will be measured at the end of the 10u1D461ℎ iteration. The milestones are connected by the corresponding iterations and occur in a fixed sequence u1D457 →u1D458, where u1D458 = u1D457 + 1, u1D457 = 1, 2, ..., 10.

### 4.2 Data Collection

4.2.1 Backlog Data. To track changes in the intermediate delay and predictors over time, we need a backlog dataset that contains the history of epics. For each epic, this dataset has to include the identification number, creation date, planned start date, actual start date, planned delivery date and actual delivery date. At ING, we extracted log data from the backlog management tool ServiceNow. This dataset contained 7,463 epics delivered by 418 teams between January 01, 2017 and January 01, 2022.

4.2.2 Data Cleaning. To eliminate noise and missing values, epics with a status other than 'Completed' need to be removed. Epics that are not assigned to any team or have empty Planned Delivery Date and Actual Delivery Date fields also need to be filtered out. At ING, we chose to exclude the epics that consist of less than 10 sprints to keep only the epics that have at least one sprint update available at every milestone. In addition, we removed epics that exceed two standard deviations from the mean overall schedule delay of all epics. After linking and cleaning the data, the final ING dataset was reduced to 4,040 epics from 270 teams.

4.2.3 Delay Factors. The predictor variables can be obtained over milestones by extracting their values at the end of the last iteration that corresponds to a milestone. We extracted 13 predictor variables that represent factors affecting delays in epic deliveries. We identified these factors in previous work [44]. We used the same procedure to extract the predictor variables. Table 1 provides an overview of the predictors we collected and the influential factors they correspond to. For example, we model the delay factor team familiarity using the predictor variable team-existence that measures the amount of time teammembers have worked together in their current composition.

4.2.4 Measuring ScheduleDeviation. Wemeasure the overall schedule delay at the end of an epic using Balanced Relative Error (BRE) [55] as error measure. BRE has been recommended as an unbiased alternative to the commonly used Mean of Magnitude of Relative Error and Prediction at level l [25, 42, 63]. BRE is defined as:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

where u1D434u1D450u1D461 is the actual delivery date and u1D438u1D460u1D461 is the planned delivery date of an epic. u1D434u1D450u1D461 -u1D438u1D460u1D461 calculates the schedule deviation in days: a positive difference corresponds to a delay (u1D434u1D450u1D461 is later than u1D438u1D460u1D461 ) and a negative value corresponds to on-time delivery (u1D434u1D450u1D461 is before u1D438u1D460u1D461). Actual duration is the difference (in days) between the actual delivery date and start date of an epic. Planned duration is the difference (in days) between the planned delivery date and start date of an epic.

To measure the intermediate delay of an epic at a given milestone, we select the last iteration corresponding to that milestone and calculate the total number of story points that are delayed to the next iteration/milestone. The total number of delayed story points represents the workload of user stories a team was unable to complete or resolve.

### 4.3 Clustering for Delay Pattern Discovery

To identify delay patterns, the time series of intermediate delay values recorded across milestones need to be clustered into groups of similar elements. In agile settings, intermediate delay can be measured based on the number of delayed user stories or story points. We measure the number of Delayed Story Points (DSP) as it is a more specific measure of the delayed workload. We calculate the delayed story points at a given milestone u1D456 as the number of story points that are delayed to the next milestone u1D456 + 1. DSP represents the delayed workload at a particular milestone and is thus not cumulative. We normalize the DSP values per epic to make sure that the range of story point values cannot influence the clustering results. We divide the DSP values by the maximum number of story points that are delayed along the timeline of an epic.

Figure 2: Elbow method and WSS curve for selecting the optimal number of clusters

![Image](Kula%20et%20al.%20-%202023%20-%20Dynamic%20Prediction%20of%20Delays%20in%20Software%20Projects%20using%20Delay%20Patterns%20and%20Bayesian%20Modeling_artifacts/image_000002_dfcbfcf06eaa26096668962152cfeb2e86a53deee8c6719b518d1076c0efb137.png)

To partition the time series data, we use hierarchical clustering with Dynamic Time Warping (DTW) as distance measure [57]. This approach has been shown to be appropriate for short time series [3]. DTW is a shape-based distance measure that finds optimal alignment between two time series that do not necessarily match in time or length. This makes DTW particularly suitable for epics that can differ in duration and sprint length, which is the case at ING. We use the Elbow method to select the optimal number of clusters k. This method calculates the total Within Cluster Sum of Squares (WSS) [32] for each k. The point of inflection on the WSS curve indicates the optimal number of clusters. Figure 2 presents the WSS curve for ING data and shows that a u1D458 value of 4 is optimal.

The application of our clustering approach to ING data resulted in four patterns that are discussed in Section 5. To characterize the clusters in terms of risk factors, we applied the Wilcoxon Signed Rank Test [7] for pairwise comparisons. This is a non-parametric test that makes no assumptions about underlying data distributions.

### 4.4 BayesianModel Development

The main goal of our prediction model is to infer a probability distribution of BRE values across milestones. We use Bayesian statistical analysis to infer the probabilities and build the model in global and dynamic modes for comparison.

- 4.4.1 Different Modes of Model Development. We build and compare the Bayesian model using global, global iterative and dynamic modes of development. The differences between the models are visualized in Figure 1 and can be explained as follows:
- The global model solely uses the predictor variables as input and does not have a sense of time. It makes a single prediction of the overall delay based on predictors collected at the start of the project and does not update its BRE estimate throughout the project.

Table 1: The 13 extracted predictor variables representing factors from [44] that affect delays in epic deliveries. The Description column provides a description of each variable.

| Risk factor                                                                           | Predictor variable                                                                                                                     | Description                                                                                                                                                                                             |
|---------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Task dependencies Organizational Team stability Skills and knowledge Team familiarity | 1. out-degree 2. changed-leads 3. stability-ratio 4. dev-age-ing 5. team-existence 6. hist-performance 7. dev-workload 8. nr-incidents | Number of outgoing dependencies of an epic on other epics Number of changed tribe leads during the current and previous epic Median of the ratio of team members that did not change during the current |
| stability                                                                             |                                                                                                                                        |                                                                                                                                                                                                         |
|                                                                                       |                                                                                                                                        | and previous epic                                                                                                                                                                                       |
|                                                                                       |                                                                                                                                        | Median of the number of years the developers working on the epic have been working at ING                                                                                                               |
|                                                                                       |                                                                                                                                        | Median of the number of years teams have existed in their current composition of teammembers                                                                                                            |
| Team commitment                                                                       |                                                                                                                                        | Median of the ratio of on-time delivered epics over all teams working on the epic                                                                                                                       |
| Work in progress                                                                      |                                                                                                                                        | Median of the number of story points assigned to a developer per sprint                                                                                                                                 |
| Bugs or incidents                                                                     |                                                                                                                                        | Number of incidents that occurred during the development phase of the epic                                                                                                                              |
|                                                                                       | 9. unplanned-stories                                                                                                                   | Number of unplanned stories (related to bug fixes or incidents) that have been added to the epic                                                                                                        |
| Project size                                                                          | 10. nr-stories                                                                                                                         | Number of planned stories assigned to the epic                                                                                                                                                          |
|                                                                                       | 11. nr-sprints                                                                                                                         | Number of sprints assigned to the epic                                                                                                                                                                  |
|                                                                                       | 12. team-size                                                                                                                          | Median team size in the epic                                                                                                                                                                            |
| Project security                                                                      | 13. security-level                                                                                                                     | The ratio of user stories in the epic that need to pass a security testing process                                                                                                                      |

- The global iterative model is the global model used in an iterative manner (i.e., over milestones). We apply the global model at each milestone to obtain a new estimate of the overall delay based on the predictor values of that milestone. The model itself is not updated.
- The dynamic model is learned using the time series data of the clustering output and predictor values collected over milestones. This model incorporates the context of the milestone and thus has a sense of time. At each milestone u1D456, the clustering model classifies the set of delay values across previous milestones 1 to u1D456 - 1 into one of the four identified groups of patterns (producing a pattern label). To mimic a real prediction scenario, we set the values for future milestones u1D456 + 1 to u1D45B to zero (unknown) in the input data for the clustering model. At each milestone, the pattern label and updated predictor variables are fed into the dynamic model to obtain a new estimate of the overall delay and update the model's posterior distribution.

4.4.2 Bayesian Modeling. We use Bayesian regression analysis to infer the probabilities that quantify delay risk and propagate uncertainty over time. We implemented our models in the statistical framework Stan 1 . We designed the models following the steps and guidelines for Bayesian data analysis in software engineering research [26, 27, 68]:

Step 1. Selecting a likelihood. The choice of a likelihood function depends on the type of data. The BRE values are proportional numbers between 0 and 1. In total, 42% of the BRE values in the ING dataset are zero (corresponding to on-time delivered epics). The data does not contain BRE values of one; the maximum BRE in our dataset is 0.83. A common choice for modeling proportional data is the Beta distribution likelihood [24]. Beta models are highly flexible and can take on all sorts of different shapes. To account for the zero values in the ING dataset, we selected the Zero-Inflated Beta distribution [60], relating predictors to outcome, as shown in Eq. 1. The Zero-Inflated Beta distribution depends on a mean u1D707 and precision u1D719, like in a regular Beta, but it may produce a BRE of zero with probability u1D6FC in each draw from the distribution. We used a logit function for u1D707 and u1D6FC to translate them back to the log-odds scale of the (0,1) scale. We assume that all predictor variables may affect the parameters of the model (Eq. 2-4).

1 https://mc-stan.org/

Step 2. Setting priors. To apply Bayes' theorem, we need to define priors for the model's parameters. A common approach, which works well in most cases, is a weakly informative prior [49], such as a normal distribution with zero mean and moderate standard deviation, as shown in Eq. 5 and 7. Such a prior does not bias the effect that the predictors may have towards positive or negative values, and it still allows for a wide range of parameter values. We set a Cauchy distribution (Eq. 6) for the u1D6FDu1D719 parameters, which is a common choice for dispersion parameters [28]. To check what the combination of priors implies on our outcome, we sample from the priors only. This is called prior predictive checks (see Figure 3a).

<!-- formula-not-decoded -->

The 'pattern' predictor in Eq. 2-4 stands for the delay pattern label as classified by the clustering model. The global and global iterative models follow the same design, except that they do not include the milestone and pattern label as predictors.

Figure 3: Density overlays of predictive prior and posterior draws (visualized as light blue lines) versus the real data (shown as the dark blue line). The combination of our priors (left plot) shows that we assign more probability mass to low and high BRE values. After making use of the data (right plot) we see a good model fit: the light blue lines are covering the dark blue line.

![Image](Kula%20et%20al.%20-%202023%20-%20Dynamic%20Prediction%20of%20Delays%20in%20Software%20Projects%20using%20Delay%20Patterns%20and%20Bayesian%20Modeling_artifacts/image_000003_cfdf159b90928b2b6516819ed2c34aac4e3f1e9c909da59d34b570c9bf88654f.png)

Step 3. Sampling. For sampling, we used the Hamiltonian Monte Carlo implementation that Stan provides. To improve the efficiency of sampling, we centered and scaled all predictor variables. Once the model has been sampled, we check diagnostics to ensure that we have reached a stationary posterior distribution. No warnings regarding divergent transitions and low E-BFMI values were reported [9]. Moreover, the ˆ u1D445 diagnostic was consistently less than 1.01 and the ESS value was higher than 0.2. This indicates that the Markov chains mixed well [75]. To check if the model fits the data, we sample from the priors with data. This is called posterior predictive checks (see Figure 3b). A summary of the model can be found in the supplemental material [43]. On the 95% level, all predictors have a significant effect.

Step 4. Model checking. To check for overfitting, we test whether any model making simpler assumptions about the data performs comparably or better than our model with the Zero-Inflated Beta distribution (u1D440u1D44Du1D43Cu1D435). We compare u1D440u1D44Du1D43Cu1D435 with simpler models in terms of expected log predictive density (ELPD) using leave-futureout cross-validation [10, 74]. The models are conditioned on two years of historical data (covering the epics from 2017 to 2019) using the recommended threshold of 0.7 for the Pareto u1D458 estimates [74]. The results of our analysis can be found in the supplemental material [43]. The results show that u1D440u1D44Du1D43Cu1D435 performs significantly better than other, simpler models and thus fits the data better while avoiding overfitting.

## 5 DELAY PATTERNS AT ING

Using the Elbow method, we determined u1D458 = 4 as the optimal number of clusters (see Fig. 2). Therefore, we obtained four clusters representing delay patterns in epics at ING. Figure 4 visualizes the centroids and the 25th and 75th percentiles of the cluster delay distributions. The epics are grouped together with low mean variance (Var) around the cluster centroids (Var u1D4361 = 0.07, Var u1D4362 = 0.11, Var u1D4363 = 0.08, Var u1D4364 = 0.12), highlighting recurrent patterns.

Figure 4: Four clusters of delay profiles representing recurrent delay patterns across milestones in epic deliveries at ING: 25th percentile: dotted; centroid: solid; and 75th percentile: dashed.

![Image](Kula%20et%20al.%20-%202023%20-%20Dynamic%20Prediction%20of%20Delays%20in%20Software%20Projects%20using%20Delay%20Patterns%20and%20Bayesian%20Modeling_artifacts/image_000004_4b93c0d0b92901a61cfc84a243b094794efd2942138284cae98285e01f04cd4a.png)

Table 2: Characteristics of delay profile clusters: Cluster 1 (C1), Cluster 2 (C2), Cluster 3 (C3), Cluster 4 (C4). ∗ indicates that a cluster is significantly different from all other clusters for the corresponding predictor variable (pairwise Wilcoxon tests with Bonferroni correction).

| Predictor         |   Median - C1 |   Median - C2 |   Median - C3 |   Median - C4 | Significance - C1   | Significance - C2   | Significance - C3   | Significance - C4   |
|-------------------|---------------|---------------|---------------|---------------|---------------------|---------------------|---------------------|---------------------|
| nr-sprints        |            13 |            15 |            14 |            11 |                     |                     |                     | ∗                   |
| out-degree        |             7 |             3 |             4 |             4 | ∗                   |                     |                     |                     |
| hist-performance  |          0.69 |          0.67 |          0.74 |          0.61 |                     |                     |                     |                     |
| dev-age-ing       |          2.49 |          2.61 |          2.92 |          2.84 |                     |                     |                     |                     |
| team-existence    |          1.30 |          1.53 |          1.29 |          1.42 |                     |                     |                     |                     |
| team-size         |             8 |             7 |             6 |             7 |                     |                     | ∗                   |                     |
| security-level    |          0.56 |          0.77 |          0.53 |          0.36 |                     | ∗                   |                     | ∗                   |
| unplanned-stories |          0.11 |          0.16 |          0.10 |          0.08 |                     | ∗                   |                     |                     |
| changed-leads     |             3 |             2 |             3 |             2 |                     |                     |                     | ∗                   |
| stability-ratio   |          0.73 |          0.81 |          0.64 |          0.72 |                     | ∗                   |                     |                     |
| nr-stories        |            52 |            43 |            39 |            45 | ∗                   |                     |                     |                     |
| nr-incidents      |             8 |            12 |             8 |             6 |                     | ∗                   |                     |                     |
| dev-workload      |            15 |            12 |            10 |             8 | ∗                   |                     |                     | ∗                   |
| BRE               |          0.23 |          0.17 |          0.11 |          0.09 | ∗                   | ∗                   | ∗                   | ∗                   |

Characteristics of clusters. Table 2 summarizes the statistics of the predictor variables for each cluster's epics. The confidence intervals are included in the supplemental material [43]. We used the Wilcoxon test for pairwise comparisons (Bonferroni corrected) to identify the factors for which clusters are significantly different from the other three clusters (highlighted with an ∗ in Table 2). These factors characterize the epics exhibiting one of the four recurrent patterns. Even though we cannot reason about causal links between the factors and patterns, the results of the analysis enable us to form hypotheses on the causes of delays. Testing such hypotheses could lead to actionable insights and suggest delay mitigation measures. The clusters can be described as follows:

- Cluster 1 (C1) consists of 1388 (36%) epics. These deliveries start out with a delay peak, followed by multi-phase recovery, and end with delay that continues beyond the planned delivery date. The epics of C1 have a significantly higher number of outgoing dependencies and developer workload, likely causing issues at the start of the delivery.
- Cluster 2 (C2) makes up the largest group, containing 1706 (44%) epics that are punctual up until the last fewmilestones. The epics of C2 have a significantly higher security level and team stability, possibly explaining the consistent start. They also run into more incidents and unplanned work, likely causing the delay at the end of the delivery.
- Cluster 3 (C3) contains 540 (14%) epics that exhibit an upward trend (i.e., delay increase) in the first section of the delivery followed by resilient recovery. The epics of C3 involve significantly smaller teams, suggesting that teams with fewer members may need some buildup time to respond to delay.
- Cluster 4 (C4) contains 232 (6%) epics that exhibit a fluctuating pattern of delay increase and recovery over the course of the delivery. The epics of C4 have a significantly higher stability and lower security level, developer workload and number of sprints. These characteristics might possibly explain the consistent recovery of delay over time.

Patterns are indicative of overall delay. The bottom row of Table 2 provides the descriptive statistics of the overall delay, measured in terms of BRE values, for each cluster. The epics assigned to Cluster 1 suffer the largest overall delay with a median BRE of 0.23. The epics in Cluster 2 are associated with the second largest overall delay (median BRE of 0.17). Clusters 3 and 4 consist of epics that end up with small overall delays with a median BRE of 0.11 and 0.09, respectively. Using the the Wilcoxon test for pairwise comparisons, we found that the differences in the BRE values of the clusters are statistically significant at a confidence level of 95%. This means that the patterns are indicative of the overall epic delay.

## 6 EVALUATION

### 6.1 Research Questions

The empirical evaluation of the dynamic model aimed to answer the following research questions:

- RQ1. Benefits of dynamic prediction: Does the dynamic model provide more accurate estimates than its global and global iterative modes? To study the benefits of the proposed dynamic model, we evaluate the performance of the Bayesian model in global, global iterative and dynamic settings.
- RQ2. Benefits of delay patterns: Does the use of delay patterns have a positive impact on the predictive performance? We compare the performance of the dynamic Bayesian model learned with and without the delay patterns.
- RQ3. Comparison with SoTA baselines: How does our dynamic Bayesian model compare to the state-of-the-art baselines? To determine whether our dynamic Bayesian model improves the state-of-the-art (SoTA) baselines in effort estimation, we
- compare it with the Decision Tree model of Choetkiertikul et al. [12] and the Random Forests model of Choetkiertikul et al. [14]. We perform the comparison with the models in their original, global mode using features from Choetkiertikul et al. and in dynamic mode using our set of features.
- RQ4. Impact of prediction time: How does the moment of prediction affect the informativeness of the predictions of the dynamic model? Previous work [38, 39] has shown that statistical models should be evaluated in terms of both accuracy and informativeness (i.e., width of the prediction interval). We analyze how the informativeness of the predictions of the dynamic model evolves with the time of prediction (early versus late in the epic).

### 6.2 SoTA Baselines

We implemented two models representing the SoTA baselines in their original, global mode and dynamic mode for comparison with our dynamic Bayesian model. For comparison in global mode, we implemented the global Decision Tree model of Choetkiertikul et al. [12] using the five issue-level features presented in the paper. We mapped the features to the epic-level and extracted them from ING data. An overview of all variables and their mapping to the epic-level can be found in the supplemental material [43]. We also implemented the global iterative Random Forests model of Choetkiertikul et al. [14] using 16 out of 19 features from the paper. We were not able to extract the variables 'number of fix versions', 'changing of fix versions' and 'number of affect versions' as they are specific to the context of issue reports. We converted the features to the epic-level, as described in the supplemental material. For comparison in dynamic mode, we implemented both models of Choetkiertikul et al. following the dynamic setup described in Section 4.4.1. The models were learned using our features from Table 1 and the delay patterns.

### 6.3 Experimental Setup

We performed experiments on the 4,040 epics in the ING dataset. To mimic a real prediction scenario, in which observed epics are used to inform predictions for future epics, we sorted the epics and their milestones based on their start date. For training and evaluation, we used time-based 10-fold cross-validation. The time-based variant of cross-validation ensures that in the k-th split, the epics in the first k folds (training set) are created before the epics in the (k+1)th fold (test set). The successive training sets are thus supersets of previous ones. This allows for the sequential updating of models based on past knowledge.

The Bayesian model estimates a probability distribution of BRE values. For evaluation, we selected the median of the posterior distribution as the predicted BRE value. This is a common approach when the goal of the model is to minimize the absolute or relative estimation error [38]. For the SoTA baselines, we applied the Decision Tree and Random Forests regressors to obtain a BRE estimate.

### 6.4 Performance Measures

We used the Mean Absolute Error (MAE) and the Standardized Accuracy (SA) as error measures; both have been recommended to compare the performance of effort estimation models [47, 66]. MAE

![Image](Kula%20et%20al.%20-%202023%20-%20Dynamic%20Prediction%20of%20Delays%20in%20Software%20Projects%20using%20Delay%20Patterns%20and%20Bayesian%20Modeling_artifacts/image_000005_677e8c8abc11faa0dbf148f3d2e018b1f16f8eb4fe47aa2e53d568940f4f8547.png)

![Image](Kula%20et%20al.%20-%202023%20-%20Dynamic%20Prediction%20of%20Delays%20in%20Software%20Projects%20using%20Delay%20Patterns%20and%20Bayesian%20Modeling_artifacts/image_000006_2b45ac4d5a34eb8338db7309cd5d1ed5bf5645b66027dee1a8e4ff2d8e2ea5c2.png)

(a) Standardized Accuracy over time

(b) Mean Absolute Error over time

Figure 5: Evaluation results obtained by the global, global iterative and dynamic Bayesian models over milestones (RQ1); dynamic with and without delay patterns (RQ2).

is defined as:

<!-- formula-not-decoded -->

where u1D441 is the number of epics used for evaluation, u1D434u1D450u1D461u1D462u1D44Eu1D459 u1D435u1D445u1D438u1D456 is the actual delay measured in BRE, and u1D438u1D460u1D461u1D456u1D45Au1D44Eu1D461u1D452u1D451 u1D435u1D445u1D438u1D456 is the predicted BRE value, for an epic u1D456 . SA is based on MAE and compares an effort estimation model against random guessing:

<!-- formula-not-decoded -->

where u1D440u1D434u1D438 is defined as the MAE of the model that is being evaluated and u1D440u1D434u1D438u1D45Fu1D454 is the MAE of a large number of random guesses. SA represents how much better the model performs than random guessing. We used the unbiased exact calculation of u1D440u1D434u1D438u1D45Fu1D454 as proposed by Langdon et al. [47]. A lower u1D440u1D434u1D438 and higher u1D446u1D434 imply better predictive performance.

To evaluate informativeness of the predictions of the Bayesian model (RQ4), we measured the relative width (u1D445u1D44Au1D456u1D451u1D461ℎ90) of the 90% credible intervals [39]. A narrower interval (i.e. lower u1D445u1D44Au1D456u1D451u1D461ℎ90) is more informative.

To compare model performance, we tested the statistical significance of the evaluation results using the Wilcoxon Signed Rank Test [7]. We applied the non-parametric Vargha and Delaney's ˆ u1D43412 statistic [7], which is commonly used as effect size measure in effort estimation [66].

### 6.5 Results

RQ1: Benefits of dynamic prediction. Figure 5 presents the evaluation results of the global, global iterative and dynamic modes of the Bayesian model for predicting the overall delay (in BRE) over milestones. Averaging across epics, the dynamic mode achieves 6692% SA and 0.19-0.04 MAE over milestones. Over time, the dynamic mode consistently outperforms the global mode by 12-57% (SA) and 16-81% (MAE), and the global iterative mode by 12-44% (SA) and 16-78% (MAE). The Wilcoxon test shows that the improvements achieved by the dynamic mode are significant (u1D45D &lt; 0.001) with medium to large effect sizes ( ˆ u1D43412 = [0.65, 0.81]). This indicates that the dynamic mode significantly improves global and global iterative modes right from the first milestone on.

RQ2: Benefits of delay patterns. The dashed lines in Figure 5 present the evaluation results of the dynamic Bayesian model learned with and without delay patterns as input feature. At the first two milestones, the dynamic model learned using patterns provides the same estimations as the dynamic model learned without patterns. This is caused by the fact that the pattern clustering label becomes available from the third milestone on (i.e., when there is a series of two or more previous milestones to classify). Then, from the third milestone on, the dynamic model learned using patterns consistently improves the dynamic model without patterns by 9-20% (SA) and 19-66% (MAE). The improvements achieved by using delay patterns are significant with medium effect size ( ˆ u1D43412 = [0.64, 0.69]). This indicates that the use of delay patterns leads to significant improvements in predictive performance, from the third milestone on.

RQ3: Comparison with SoTA baselines. Figure 6 presents the results of our dynamic Bayesian model compared to the SoTA baselines, represented by the Decision Tree [12] and Random Forests [14]

Figure 6: Comparison of our dynamic Bayesian model with SoTA baselines in global and dynamic modes (RQ3). 'Global DT' and 'Global Iterative RF' are the global Decision Tree [12] and global iterative Random Forests [14] learned using features from related work. 'Dynamic DT' and 'Dynamic RF' are the dynamic Decision Tree and dynamic Random Forests learned using our features from Table 1.

![Image](Kula%20et%20al.%20-%202023%20-%20Dynamic%20Prediction%20of%20Delays%20in%20Software%20Projects%20using%20Delay%20Patterns%20and%20Bayesian%20Modeling_artifacts/image_000007_093570bbebce25eeadebab11d4341627e2a5fdecbed6af0df99e8f60df62649b.png)

models, in global and dynamic modes. The solid lines show the results of the Decision Tree and Random Forests models in their original, global mode using features from Choetkiertikul et al. [12, 14]. The dashed lines show the results of the models in dynamic mode using our features from Table 1.

The dynamic Bayesian model consistently outperforms the SoTA baselines in both global and dynamic modes. Over time, dynamic Bayesian improves the global Decision Tree by 74-144% (SA) and 44-87% (MAE), and the global iterative Random Forests by 56-71% (SA) and 34-84% (MAE). The Wilcoxon test shows that the improvements achieved by dynamic Bayesian over the global SoTA baselines are significant with large effect size ( ˆ u1D43412 &gt; 0.84). Dynamic Bayesian also outperforms the dynamic Decision Tree by 22-48% (SA) and 26-80% (MAE), and the dynamic Random Forests by 4-20% (SA) and 7-68% (MAE) over milestones. The improvements of dynamic Bayesian over the dynamic Decision Tree and Random Forests are significant with effect sizes greater than 0.58. This indicates that the dynamic Bayesian model achieves significant improvements over the SoTA baselines.

Overall, the models in dynamic mode substantially outperform their counterparts in global mode. This highlights the benefits of dynamic predictions across models. Bayesian achieves the highest predictive accuracy and the largest overall increase in performance compared to the SoTA baselines.

RQ4: Impact of prediction time. Figure 7 shows how the estimated BRE distributions of the dynamic Bayesian model evolve over milestones 2, 5, 7 and 10. The prediction intervals become more narrow and sharp over time. The average u1D445u1D44Au1D456u1D451u1D461ℎ90 of the prediction intervals decreases from 1.14 at milestone 2 to 1.01 at milestone 5, 0.94 at milestone 7, and 0.89 at milestone 10. The Wilcoxon test shows that the changes in u1D445u1D44Au1D456u1D451u1D461ℎ90 over time are significant (u1D45D &lt; 0.001) and the effect sizes are small to medium ( ˆ u1D43412 = [0.59, 0.68]). This indicates that the dynamic Bayesian model is convergent, i.e. the predictions of the model become more certain and informative over time.

## 7 DISCUSSION

### 7.1 Main Findings

Delay patterns as input feature. We found that the patterns identified at the case company are indicative of the overall project delay. This means that a similar pattern in historical data can provide an estimation for the future development of delay in an ongoing project. The patterns have shown their value in transport, and now in software development as well. They can be useful as input feature for delay prediction and rescheduling decisions. Our results demonstrate that the use of patterns leads to significant improvements of 9-20% (SA) and 19-66% (MAE) in the predictions of delay. The patterns in other organizations might differ from the four patterns identified at the case company. We expect that the number and shape of patterns will depend on the dataset being used. The patterns are essentially a reflection of recurring problems or abnormal behaviors that lead to delay in organizations.

Relationships with risk factors. We characterized the patterns in terms of risk factors, as shown in Table 2. Our statistical analysis reveals that the patterns show significant differences in various risk factors. Even though we cannot reason about causal links between the factors and patterns, the results of our factor analysis enable us to form hypotheses on the causes of delays. For example, the epics in Cluster 1 have a significantly higher number of outgoing dependencies, larger delivery scope and higher developer workload. We therefore hypothesize that large epics with many dependencies and overloaded developers are likely to exhibit a pattern similar to that of Cluster 1 and lead to major overall delay. Testing such hypotheses could lead to actionable insights and suggest delay mitigation measures. For a comprehensive view, we recommend the use of both epic- and story-level risk factors to characterize the patterns. Epic-level risks can provide high-level insights into problems related to the environment that the delivery takes place in. Story-level risks can give lower-level insights into problematic software tasks and collaboration challenges (e.g., user stories that have an abnormal waiting time are an indication of lack of team cooperation [12]).

Figure 7: The estimated BRE distributions as updated by the dynamic Bayesian model across milestones (RQ4)

![Image](Kula%20et%20al.%20-%202023%20-%20Dynamic%20Prediction%20of%20Delays%20in%20Software%20Projects%20using%20Delay%20Patterns%20and%20Bayesian%20Modeling_artifacts/image_000008_c890e46576427be6b5885afb1f2c2710423b21b6f1703fe03fd5503853ae62f8.png)

Benefits of dynamic prediction. Our results show that dynamic models significantly outperform their global and global iterative counterparts. The dynamic Bayesian model achieves improvements of at least 12-44% (SA) and 16-78% (MAE) right from the first milestone on. It also substantially outperforms the SoTA baselines. This highlights the benefits of dynamic prediction methods and indicates that existing, static methods are less suited to predict long-term delay. Existing models are not able to adequately incorporate changes occurring during project execution. Dynamic methods can effectively incorporate dynamic phenomena, resulting in increasingly more accurate and reliable schedule estimates over time. Dynamic prediction can therefore help teams detect risks throughout the project life cycle and react to delays in a more prudent fashion. This is especially valuable in development settings that are subject to constant change and where schedule overruns are a critical factor.

Trade-off between prediction time and accuracy. Our evaluation results show that the predictions of the dynamic model become more accurate and informative over time. We acknowledge that predicting at later times (at 70-100% of the planned duration) may be less useful as it might be too late to change the outcome. However, the increased certainty may justify mitigation actions focused on handling a certain delay (e.g., postpone product launch, move features to other epic) instead of trying to catch up (by adding more resources). Furthermore, the dynamic approach achieves meaningful improvements right from the start of the project on. It improves the global and global iterative approaches by 12% (SA) and 16% (MAE) at 10% duration, 19% (SA) and 27% (MAE) at 20% duration and 29% (SA) and 41% (MAE) at 30% duration. The improvements add up to 34% (SA) and 37% (MAE) at 50% duration. The improvements obtained during the first half of the project are notable and can enable teams to take early measures against delay.

Benefits of Bayesian methods. In our comparison of the SoTA baselines in dynamic mode, Bayesian performs better than the Decision Tree and Random Forests models. Bayesian also achieves the largest overall increase in accuracy over time. This suggests that Bayesian is more effective in quantifying and updating the uncertainty of predictions over time. The results of RQ4 confirm this observation: the predictions of the Bayesian model become substantially more certain and informative over time. Unlike the other models, Bayesian provides detailed information about the uncertainty of an estimate in the form of a probability distribution. This can help organizations raise confidence in project plans.

### 7.2 FutureWork

Causal inference. To improve the implementation of delay countermeasures, there is a need to better understand the causes of delays and delay patterns. An interesting direction for future research is to investigate why risk factors and delay patterns are related. This could be assessed by causal inference on individual patterns. Causal discovery (e.g., [65]) could be used to learn a causal graph from the time series and identify the underlying causes of trends or fluctuations in the patterns. This can help software organizations to identify the causes of specific delays and estimate the effects of corrective actions beforehand. Another opportunity for future work is to map recurring peak moments in patterns onto development activities to identify key drivers of delay. Initial work in this direction has been carried out by Kerzazi and Khomh [41] and Kula et al. [45]. Both studies found that testing is one of the most time consuming activities and likely to result in delay.

Systematic patterns. The identified delay patterns might be affected by systematic effects that are calendar-related. Previous work (e.g., [17, 50]) has shown the existence of such effects in software development work. An interesting opportunity for future research is to test for seasonality and model the time dependency of delay patterns using pattern matching. This would allow generalization over delay patterns and support the identification of systematic effects at different levels of time granularity. For instance, withinweek dynamics due to day-of-the-week effects, and within-year dynamics affected by seasonal effects.

Event-driven prediction. Previous studies (e.g., [23, 44]) have found that software deliveries can be delayed by disruptive events, such as bugs and live incidents, that occur during project execution. Existing effort estimation models are static and therefore not able to incorporate such events into their predictions. Our dynamic model provides future research an opportunity to process incoming incidents as they occur. This would require updating of the model every time an incident or other notable event occurs. Previous studies [5, 6] have recognized the potential of event-driven models for improving re-planning strategies in software projects.

Delay propagation. Currently, our dynamic model considers each software delivery independently and does not capture the interactions between dependent deliveries. However, a single delayed software delivery may cause a domino effect of secondary delays over dependent teams and projects. Future work should model the (dynamic) interrelation and propagation of delays across software deliveries. This could lead to more accurate estimates and a better understanding of the effects of delay propagation on delay patterns. Initial work in this direction has been carried out by Choetkiertikul et al. [13]. They have shown that the use of networked data and collective classification leads to significant accuracy improvements.

## 8 THREATS TOVALIDITY

Construct validity. The data variables we consider may not capture the intended meaning of (concepts affecting) delay. This introduces possible threats to construct validity [64]. The delay measurements are derived from delivery dates and reported story points in the backlog management data. However, it might happen that teams do not take their delivery deadlines seriously and close their deliveries too early or too late. It is also possible that some teams do not follow the guidelines or principles for estimating story points. We tried to mitigate these threats by collecting real-world data from many epics and teams over a five year span.

Another potential threat to our study is related to the milestone division of epics. We split the epics into regularly-spaced milestones based on completion rate. However, the milestones may not be a good match with the work pace of some teams. This might have led to a mixture of project phases within milestones and across epics, which would affect the results for the patterns in some deliveries. In practice, it would be more appropriate to split the epics based on iterations.

Internal validity. The delay patterns that we condition our Bayesian model on may not reflect the situation in the test data. To mitigate this problem, we used time-based cross-validation to mimic a real prediction scenario. To compare models and verify our findings, we selected unbiased error measures and applied statistical tests [7, 54].

External validity. External threats are concerned with our ability to generalize our results. We have analyzed 4,040 epics from 270 teams, which differ significantly in size, composition and product domains. However, we acknowledge that our data may not be representative of software projects in other organizations and open source settings. In other contexts, software deliveries might have a different setup following different collaboration practices. Replication of our work is needed to validate the findings in other settings and reach more general conclusions.

## 9 CONCLUSIONS

Modern agile software projects are volatile due to their iterative and team-oriented nature. Changes in risk factors and team performance trigger the need to re-assess overall delay risk throughout the project life cycle. Existing effort estimation models are static and not able to capture changes occurring during project execution. In this paper, we have proposed a dynamic effort estimation model for continuously predicting overall delay using delay patterns and Bayesian modeling. The model incorporates the context of the project phase and is finetuned based on changes in delivery performance over time. We apply our approach to real-world data from thousands of epics, identifying four intuitive delay patterns at ING. The evaluation results demonstrate that:

- (1) Delay patterns are indicative of the overall delay and useful as input feature for dynamic prediction.
- (2) The dynamic model consistently outperforms global and global iterative approaches, and the SoTA baselines, even during early milestones (10-30% of project duration).
- (3) The predictions of the dynamic Bayesian model become substantially more certain and accurate over time.

Overall, our results highlight the benefits of dynamic prediction methods that are able to learn from the time-dependent characteristics of software project delays. We identified several research areas calling for further attention, including causal inference, systematic effects, and delay propagation. Progress in these areas is crucial to better understand and manage delays in software projects.

## 10 DATAAVAILABILITY

The empirical data and source code used for this paper cannot be made publicly available due to an NDA. To encourage replication, we have described our model design step-by-step, and made our model summary and evaluation available in a replication package [43].

## REFERENCES

- [1] Pekka Abrahamsson, Ilenia Fronza, Raimund Moser, Jelena Vlasenko, andWitold Pedrycz. 2011. Predicting development effort from user stories. In 2011 International Symposium on Empirical Software Engineering and Measurement. IEEE, 400-403.
- [2] Pekka Abrahamsson, Raimund Moser, Witold Pedrycz, Alberto Sillitti, and Giancarlo Succi. 2007. Effort prediction in iterative software development processesIncremental versus global prediction models. In First International Symposium on Empirical Software Engineering and Measurement (ESEM 2007). IEEE, 344-353.
- [3] Saeed Aghabozorgi, Ali Seyed Shirkhorshidi, and Teh Ying Wah. 2015. Timeseries clustering-a decade review. Information systems 53 (2015), 16-38.
- [4] Manish Agrawal and Kaushal Chari. 2007. Software effort, quality, and cycle time: A study of CMM level 5 projects. IEEE Transactions on software engineering 33, 3 (2007), 145-156.
- [5] Ahmed Al-Emran, Dietmar Pfahl, and Günther Ruhe. 2007. DynaReP: A discrete event simulation model for re-planning of software releases. In Software Process Dynamics and Agility: International Conference on Software Process, ICSP 2007, Minneapolis, MN, USA, May 19-20, 2007. Proceedings. Springer, 246-258.
- [6] David Ameller, Carles Farré, Xavier Franch, Danilo Valerio, and Antonino Cassarino. 2017. Towards continuous software release planning. In 2017 IEEE 24th International Conference on Software Analysis, Evolution and Reengineering (SANER). IEEE, 402-406.
- [7] Andrea Arcuri and Lionel Briand. 2014. A hitchhiker's guide to statistical tests for assessing randomized algorithms in software engineering. Software Testing, Verification and Reliability 24, 3 (2014), 219-250.
- [8] Mehmet Şirin Artan and İsmail Şahin. 2021. Exploring patterns of train delay evolution and timetable robustness. IEEE Transactions on Intelligent Transportation Systems 23, 8 (2021), 11205-11214.
- [9] Michael Betancourt. 2017. A conceptual introduction to Hamiltonian Monte Carlo. arXiv preprint arXiv:1701.02434 (2017).
- [10] Paul-Christian Bürkner, Jonah Gabry, and Aki Vehtari. 2020. Approximate leavefuture-out cross-validation for Bayesian time series models. Journal of Statistical Computation and Simulation 90, 14 (2020), 2499-2523.
- [11] H Frank Cervone. 2011. Understanding agile project management methods using Scrum. OCLC Systems &amp; Services: International digital library perspectives (2011).
- [12] Morakot Choetkiertikul, Hoa Khanh Dam, and Aditya Ghose. 2015. Thresholdbased prediction of schedule overrun in software projects. In Proceedings of the ASWEC 2015 24th Australasian Software Engineering Conference. 81-85.
- [13] Morakot Choetkiertikul, Hoa Khanh Dam, Truyen Tran, and Aditya Ghose. 2015. Predicting delays in software projects using networked classification (t). In 2015 30th IEEE/ACM International Conference on Automated Software Engineering (ASE). IEEE, 353-364.
- [14] Morakot Choetkiertikul, Hoa Khanh Dam, Truyen Tran, and Aditya Ghose. 2017. Predicting the delay of issues with due dates in software projects. Empirical Software Engineering 22 (2017), 1223-1263.
- [15] Morakot Choetkiertikul, Hoa Khanh Dam, Truyen Tran, Aditya Ghose, and John Grundy. 2017. Predicting delivery capability in iterative software development. IEEE Transactions on Software Engineering 44, 6 (2017), 551-573.
- [16] Morakot Choetkiertikul, Hoa Khanh Dam, Truyen Tran, Trang Pham, Aditya Ghose, and Tim Menzies. 2018. A deep learning model for estimating story points. IEEE Transactions on Software Engineering 45, 7 (2018), 637-656.
- [17] Maëlick Claes, Mika V Mäntylä, Miikka Kuutila, and Bram Adams. 2018. Do programmers work at night or during the weekend?. In Proceedings of the 40th International Conference on Software Engineering. 705-715.
- [18] Mike Cohn. 2004. User stories applied: For agile software development. AddisonWesley Professional.
- [19] Mike Cohn. 2005. Agile estimating and planning. Pearson Education.
- [20] Francesco Corman and Pavle Kecman. 2018. Stochastic prediction of train delays in real-time using Bayesian networks. Transportation Research Part C: Emerging Technologies 95 (2018), 599-615.
- [21] Emanuel Dantas, Mirko Perkusich, Ednaldo Dilorenzo, Danilo FS Santos, Hyggo Almeida, and Angelo Perkusich. 2018. Effort estimation in agile software development: an updated review. International Journal of Software Engineering and Knowledge Engineering 28, 11n12 (2018), 1811-1831.
- [22] Karel De Bakker, Albert Boonstra, and Hans Wortmann. 2010. Does risk management contribute to IT project success? A meta-analysis of empirical evidence. International Journal of Project Management 28, 5 (2010), 493-503.
- [23] Amany Elbanna and Suprateek Sarker. 2015. The risks of agile software development: Learning from adopters. IEEE Software 33, 5 (2015), 72-79.
- [24] Silvia Ferrari and Francisco Cribari-Neto. 2004. Beta regression for modelling rates and proportions. Journal of applied statistics 31, 7 (2004), 799-815.
- [25] Tron Foss, Erik Stensrud, Barbara Kitchenham, and Ingunn Myrtveit. 2003. A simulation study of the model evaluation criterion MMRE. IEEE transactions on software engineering 29, 11 (2003), 985-995.
- [26] Carlo A Furia, Robert Feldt, and Richard Torkar. 2019. Bayesian data analysis in empirical software engineering research. IEEE Transactions on Software Engineering 47, 9 (2019), 1786-1810.
- [27] Carlo A Furia, Richard Torkar, and Robert Feldt. 2022. Applying Bayesian analysis guidelines to empirical software engineering data: The case of programming languages and code quality. ACM Transactions on Software Engineering and Methodology (TOSEM) 31, 3 (2022), 1-38.
- [28] AndrewGelman. 2006. Prior distributions for variance parameters in hierarchical models (comment on article by Browne and Draper). Bayesian analysis 1, 3 (2006), 515-534.
- [29] James Grenning. 2002. Planning poker or how to avoid analysis paralysis while release planning. Hawthorn Woods: Renaissance Software Consulting 3 (2002), 22-23.
- [30] Torleif Halkjelsvik and Magne Jørgensen. 2012. From origami to software development: A review of studies on judgment-based predictions of performance time. Psychological bulletin 138, 2 (2012), 238.
- [31] Wen-Ming Han and Sun-Jen Huang. 2007. An empirical analysis of risk components and performance on software projects. Journal of Systems and Software 80, 1 (2007), 42-50.
- [32] John A Hartigan, Manchek AWong, et al. 1979. A k-means clustering algorithm. Applied statistics 28, 1 (1979), 100-108.
- [33] Peter Hearty, Norman Fenton, David Marquez, and Martin Neil. 2008. Predicting project velocity in xp using a learning dynamic bayesian network model. IEEE Transactions on Software Engineering 35, 1 (2008), 124-137.
- [34] Ping Huang, Thomas Spanninger, and Francesco Corman. 2022. Enhancing the understanding of train delays with delay evolution pattern discovery: A clustering and Bayesian network approach. IEEE Transactions on Intelligent Transportation Systems 23, 9 (2022), 15367-15381.
- [35] Irum Inayat, Siti Salwah Salim, Sabrina Marczak, Maya Daneva, and Shahaboddin Shamshirband. 2015. A systematic literature review on agile requirements engineering practices and challenges. Computers in human behavior 51 (2015), 915-929.
- [36] Yushan Jiang, YongxinLiu, Dahai Liu, andHoubing Song. 2020. Applyingmachine learning to aviation big data for flight delay prediction. In 2020 IEEE Intl Conf on

Dependable, Autonomic and Secure Computing, Intl Conf on Pervasive Intelligence and Computing, Intl Conf on Cloud and Big Data Computing, Intl Conf on Cyber Science and Technology Congress (DASC/PiCom/CBDCom/CyberSciTech). IEEE, 665-672.

- [37] Magne Jørgensen. 2004. A review of studies on expert estimation of software development effort. Journal of Systems and Software 70, 1-2 (2004), 37-60.
- [38] Magne Jørgensen. 2019. Evaluating probabilistic software development effort estimates: Maximizing informativeness subject to calibration. Information and software Technology 115 (2019), 93-96.
- [39] Magne Jørgensen, Morten Welde, and Torleif Halkjelsvik. 2021. Evaluation of probabilistic project cost estimates. IEEE Transactions on Engineering Management (2021).
- [40] Sungjoo Kang, Okjoo Choi, and Jongmoon Baik. 2010. Model-based dynamic cost estimation and tracking method for agile software development. In 2010 IEEE/ACIS 9th International Conference on Computer and Information Science. IEEE, 743-748.
- [41] Noureddine Kerzazi and Foutse Khomh. 2014. Factors impacting rapid releases: an industrial case study. In Proceedings of the 8th ACM/IEEE International Symposium on Empirical Software Engineering and Measurement. 1-8.
- [42] Barbara A Kitchenham, Lesley M Pickard, Stephen G. MacDonell, and Martin J. Shepperd. 2001. What accuracy statistics really measure. IEE Proceedings-Software 148, 3 (2001), 81-85.
- [43] Elvan Kula, Eric Greuter, Arie Van Deursen, and Gousios Georgios. [n. d.]. Supplemental material for Dynamic Prediction of Delays in Software Projects Using Bayesian Modeling, year = 2023, url = https://figshare.com/s/ 4672f25236520a2b4428.
- [44] Elvan Kula, Eric Greuter, Arie Van Deursen, and Gousios Georgios. 2021. Factors Affecting On-Time Delivery in Large-Scale Agile Software Development. IEEE Transactions on Software Engineering (2021).
- [45] Elvan Kula, Ayushi Rastogi, Hennie Huijgens, Arie van Deursen, and Georgios Gousios. 2019. Releasing fast and slow: an exploratory case study at ING. In Proceedings of the 2019 27th ACM Joint Meeting on European Software Engineering Conference and Symposium on the Foundations of Software Engineering. 785-795.
- [46] Elvan Kula, Arie van Deursen, and Georgios Gousios. 2021. Modeling Team Dynamics for the Characterization and Prediction of Delays in User Stories. In 2021 36th IEEE/ACM International Conference on Automated Software Engineering (ASE). IEEE, 991-1002.
- [47] William B Langdon, Javier Dolado, Federica Sarro, and Mark Harman. 2016. Exact mean absolute error of baseline predictor, MARP0. Information and Software Technology 73 (2016), 16-18.
- [48] Dean Leffingwell. 2007. Scaling software agility: best practices for large enterprises. Pearson Education.
- [49] Nathan P Lemoine. 2019. Moving beyond noninformative priors: why and how to choose weakly informative priors in Bayesian analyses. Oikos 128, 7 (2019), 912-928.
- [50] Chandra Maddila, Chetan Bansal, and Nachiappan Nagappan. 2019. Predicting pull request completion time: a case study on large scale cloud services. In Proceedings of the 2019 27th acm joint meeting on european software engineering conference and symposium on the foundations of software engineering. 874-882.
- [51] Viljan Mahnič and Tomaž Hovelja. 2012. On using planning poker for estimating user stories. Journal of Systems and Software 85, 9 (2012), 2086-2095.
- [52] Carolyn Mair, Gada Kadoda, Martin Lefley, Keith Phalp, Chris Schofield, Martin Shepperd, and Steve Webster. 2000. An investigation of machine learning based prediction systems. Journal of systems and software 53, 1 (2000), 23-29.
- [53] Richard McElreath. 2020. Statistical rethinking: A Bayesian course with examples in R and Stan. Chapman and Hall/CRC.
- [54] TimMenzies, Zhihao Chen, Jairus Hihn, and Karen Lum. 2006. Selecting best practices for effort estimation. IEEE Transactions on Software Engineering 32, 11 (2006), 883-895.
- [55] Y Miyazaki, M Terakado, K Ozaki, and H Nozaki. 1994. Robust regression for developing software estimation models. Journal of Systems and Software 27, 1 (1994), 3-16.
- [56] Kjetil Molokken and Magne Jorgensen. 2003. A review of software surveys on software effort estimation. In 2003 International Symposium on Empirical Software Engineering, 2003. ISESE 2003. Proceedings. IEEE, 223-230.
- [57] Meinard Müller. 2007. Dynamic time warping. Information retrieval for music and motion (2007), 69-84.
- [58] Danh Nguyen-Cong and De Tran-Cao. 2013. A review of effort estimation studies in agile, iterative and incremental software development. In The 2013 RIVF International Conference on Computing &amp; Communication Technologies-Research, Innovation, and Vision for Future (RIVF). IEEE, 27-30.
- [59] Bernd Oreschko, Thomas Kunze, Michael Schultz, Hartmut Fricke, Vivek Kumar, and Lance Sherry. 2012. Turnaround prediction with stochastic process times and airport specific delay pattern. In International Conference on Research in Airport Transportation (ICRAT), Berkeley.
- [60] Raydonal Ospina and Silvia LP Ferrari. 2012. A general class of zero-or-one inflated beta regression models. Computational Statistics &amp; Data Analysis 56, 6 (2012), 1609-1623.
- [61] Aditi Panda, Shashank Mouli Satapathy, and Santanu Kumar Rath. 2015. Empirical validation of neural network models for agile software effort estimation based on story points. Procedia Computer Science 57 (2015), 772-781.
- [62] Jirat Pasuksmit, Patanamon Thongtanunam, and Shanika Karunasekera. 2021. Towards Just-Enough Documentation for Agile Effort Estimation: What Information Should Be Documented?. In 2021 IEEE International Conference on Software Maintenance and Evolution (ICSME). IEEE, 114-125.
- [63] Dan Port and Marcel Korte. 2008. Comparative studies of the model evaluation criterions mmre and pred in software cost estimation research. In Proceedings of the Second ACM-IEEE international symposium on Empirical software engineering and measurement. 51-60.
- [64] Paul Ralph and Ewan Tempero. 2018. Construct validity in software engineering research and software metrics. In Proceedings of the 22nd International Conference on Evaluation and Assessment in Software Engineering 2018. 13-23.
- [65] Jakob Runge, Peer Nowack, Marlene Kretschmer, Seth Flaxman, and Dino Sejdinovic. 2019. Detecting and quantifying causal associations in large nonlinear time series datasets. Science advances 5, 11 (2019), eaau4996.
- [66] Federica Sarro, Alessio Petrozziello, and Mark Harman. 2016. Multi-objective software effort estimation. In 2016 IEEE/ACM 38th International Conference on Software Engineering (ICSE). IEEE, 619-630.
- [67] Ken Schwaber and Mike Beedle. 2002. Agile software development with Scrum. Vol. 1. Prentice Hall Upper Saddle River.
- [68] Richard Torkar, Carlo A Furia, Robert Feldt, Francisco Gomes de Oliveira Neto, Lucas Gren, Per Lenberg, and Neil A Ernst. 2021. A method to assess and argue for practical significance in software engineering. IEEE Transactions on Software Engineering 48, 6 (2021), 2053-2065.
- [69] Carlos Joaquín Torrecilla-Salinas, Jorge Sedeño, MJ Escalona, and Manuel Mejías. 2015. Estimating, planning and managing Agile Web development projects under a value-based perspective. Information and Software Technology 61 (2015), 124-144.
- [70] Adam Trendowicz and Ross Jeffery. 2014. Software project effort estimation. Foundations and Best Practice Guidelines for Success, Constructive Cost ModelCOCOMO pags (2014), 277-293.
- [71] Adam Trendowicz and Jürgen Münch. 2009. Factors influencing software development productivity-state-of-the-art and industrial experiences. Advances in computers 77 (2009), 185-241.
- [72] Muhammad Usman, Emilia Mendes, and Jürgen Börstler. 2015. Effort estimation in agile software development: a survey on the state of the practice. In Proceedings of the 19th international conference on Evaluation and Assessment in Software Engineering. 1-10.
- [73] Muhammad Usman, Emilia Mendes, Francila Weidt, and Ricardo Britto. 2014. Effort estimation in agile software development: a systematic literature review. In Proceedings of the 10th international conference on predictive models in software engineering. ACM, 82-91.
- [74] Aki Vehtari, Andrew Gelman, and Jonah Gabry. 2017. Practical Bayesian model evaluation using leave-one-out cross-validation and WAIC. Statistics and computing 27, 5 (2017), 1413-1432.
- [75] Aki Vehtari, Andrew Gelman, Daniel Simpson, Bob Carpenter, and Paul-Christian Bürkner. 2021. Rank-normalization, folding, and localization: an improved R for assessing convergence of MCMC (with discussion). Bayesian analysis 16, 2 (2021), 667-718.
