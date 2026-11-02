---
title: "When should we (not) use the mean magnitude of relative error (MMRE) as an error measure in software development effort estimation?"
source: "references/candidates/slr-2026/Jorgensen et al. - 2022 - When should we (not) use the mean magnitude of relative error (MMRE) as an error measure in software development effort estimation.pdf"
type: "paper"
pages: 4
converter: "docling, ocr=regions"
converted: "2026-11-02"
---

![Image](Jorgensen%20et%20al.%20-%202022%20-%20When%20should%20we%20%28not%29%20use%20the%20mean%20magnitude%20of%20relative%20error%20%28MMRE%29%20as%20an%20error%20measure%20in%20software%20development%20effort%20estimation_artifacts/image_000000_e672017c65f9b5d12651de510a5827482cec89cb7ce9bdd7eb9887ed2574ad5b.png)

Contents lists available at ScienceDirect

# Information and Software Technology

[journal homepage: www.elsevier.com/locate/infsof](https://www.elsevier.com/locate/infsof)

![Image](Jorgensen%20et%20al.%20-%202022%20-%20When%20should%20we%20%28not%29%20use%20the%20mean%20magnitude%20of%20relative%20error%20%28MMRE%29%20as%20an%20error%20measure%20in%20software%20development%20effort%20estimation_artifacts/image_000001_10f4e3be5ad6821e56d6b823dbbea14aa25eecaa4dd3b4f7ef51aac81ff19a72.png)

## When should we (not) use the mean magnitude of relative error (MMRE) as an error measure in software development effort estimation?

![Image](Jorgensen%20et%20al.%20-%202022%20-%20When%20should%20we%20%28not%29%20use%20the%20mean%20magnitude%20of%20relative%20error%20%28MMRE%29%20as%20an%20error%20measure%20in%20software%20development%20effort%20estimation_artifacts/image_000002_24eac436a4be94f461ef6f205afa173d2846f0c78f0c2248918acfa9f7769090.png)

![Image](Jorgensen%20et%20al.%20-%202022%20-%20When%20should%20we%20%28not%29%20use%20the%20mean%20magnitude%20of%20relative%20error%20%28MMRE%29%20as%20an%20error%20measure%20in%20software%20development%20effort%20estimation_artifacts/image_000003_46c0cc0b2f2519f16e5d5b2a2adaef0cad545eaf0d18cfc227c20b44ff4d8b56.png)

Magne Jørgensen a,* , Torleif Halkjelsvik a , Knut Liestøl b

- a Simula Metropolitan, Center for Digital Engineering, P.O. Box 134 1325 Lysaker, Oslo 0167, Norway

b Department of Informatics, University of Oslo, Oslo 0316, Norway

![Image](Jorgensen%20et%20al.%20-%202022%20-%20When%20should%20we%20%28not%29%20use%20the%20mean%20magnitude%20of%20relative%20error%20%28MMRE%29%20as%20an%20error%20measure%20in%20software%20development%20effort%20estimation_artifacts/image_000004_e7d990f13679a65d673285a8586a2eee1e282f486ad2b9ba05a287a079f05cb3.png)

## A B S T R A C T

Context: The mean magnitude of relative error (MMRE) is an error measure frequently used to evaluate and compare the estimation performance of prediction models and software professionals.

Objective: This paper examines conditions for proper use of MMRE in effort estimation contexts.

Method: We apply research on scoring functions to identify the type of estimates that minimizes the expected value of the MMRE.

Results: We show that the MMRE is a proper error measure for estimates of the most likely (mode) effort, but not for estimates of the median or mean effort, provided that the effort usage is approximately log-normally distributed, which we argue is a reasonable assumption in many software development contexts. The relevance of the findings is demonstrated on real-world software development data.

Conclusion: MMRE is not a proper measure of the accuracy of estimates of the median or mean effort, but may be used for the accuracy evaluation of estimates of most likely effort.

## 1. Introduction

When comparing the error of effort estimation models and when evaluating the estimates of software professionals, it is common to use the measure MMRE (Mean Magnitude of Relative Error):

MMRE = 1 N ∑N i=1 |acti� esti | acti , where acti and esti are the actual and the estimated effort for task i.

The popularity of the use of MMRE in software effort estimation contexts may be due to its interpretation as the mean absolute per­ centage error. MMRE is scale-free, which means that it can be used for the aggregation of estimation errors from software development projects of very different sizes. While MMRE has no upper score limits for overestimation, under-estimation of effort will never give MMRE scores higher than one. In spite of this scoring asymmetry limitation, MMRE (MAPE) may be the most widely used estimation error measure in research and industry [1,2].

This paper aims at identifying when it is meaningful to use the MMRE as an effort estimation error measure. The main premises of the analyses in the paper are the following:

- The effort required to complete a software task is uncertain and can be described by a probability (density) distribution. The actual use of
- effort can be viewed as a value randomly sampled from this effort probability distribution.
- A single-point effort estimate should aim at estimating a specific point of the outcome distribution, i.e., it should have a probabilistic interpretation. Common points of the outcome distribution subject to software development effort estimation are the mode (the most likely), the median and the mean effort. For example, effort estimates by software developers of smaller tasks may frequently give what they believe is the mode (most likely) effort [3], the median effort may be prescribed as estimates for the planned or budgeted efforts [4], and the estimates given as output from linear regression-based (Optimized Linear Square) estimation models or the PERT (Pro­ gram Evaluation and Review Technique) approach aim at estimating the mean effort [5].
- A proper error measure, see for example [2], should give its lowest expected error when the estimated and actual point of the outcome distribution have the same probabilistic interpretation, e.g., when the estimated mean equals the actual mean of the effort usage dis­ tribution. In the (realistic) situation where the estimator does not know the probability distribution of the actual effort usage, the above criterion for a proper error measure, without changes in what is a proper measure, transforms into that of a match between what

* Corresponding author. E-mail addresses: magnej@simula.no (M. Jørgensen), torleif@simula.no (T. Halkjelsvik), knut@ifi.uio (K. Liestøl).

the estimator believes is the specified point of the effort distribution and the selected error measure [2].

- Not meeting the above criterion, either due to lack of match between type of estimate and error measure or due to evaluating estimates with unknown probabilistic interpretation, means that we will not be able to ensure a fair evaluation of the estimation error.

## 2. The MMRE minimizing type of estimate

The MMRE is the mean of a measure we can refer to as the magnitude of relative error (MRE), where MRE = |act� est| act . Any measure that mini­ mizes the expectation of MRE will, due to linearity of the mean, also minimize the expectation of the MMRE. For simplicity, we therefore omit the summation part of MMRE and focus on the MRE in the following.

As can be derived from [2, Theorem 5], the effort estimate that minimizes the expected value of MRE is the median of the effort proba­ bility distribution (f) with density proportional to 1 act f(act), that is, for a normalizing C, the median of a distribution C act f(act).

It is not intuitive what this result means in terms of finding the point of the effort distribution that minimizes the expected value of MRE, and consequently that of the MMRE. To facilitate the analysis of properties of MRE, we therefore introduce the assumption that the effort probability distribution f(act) is lognormally distributed. Lognormal distributions are right-skewed distributions with a minimum of zero, flexible and well-known to give a good fit to many real-world phenomena, including a fit to probability distributions of effort usage [6].

With f(act) being a lognormal distribution with mean μ and standard deviation σ of the corresponding normal distribution we have that:

<!-- formula-not-decoded -->

)

Applying Theorem 5 from Gneiting [2] we know that the median (m) of C act f(act) minimizes the expected value of MRE. The median m is defined as the point of C act f(act) where the following is met:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

We remove the constant C/σ ̅̅̅̅̅ 2π √ , which occurs on both sides, and derive the following integral expression (by use of wolframalpha.com):

satisfy:

<!-- formula-not-decoded -->

erf(0) =0, this imply that ln m =μ � σ 2 and thus m =exp(μ � σ 2 ), which corresponds to the mode of the lognormal f. Due to the linearity of the expected values, the mode will also minimize the expected value of

MMRE.

In spite of the widespread use of MMRE (MAPE) we are unaware of any prior research pointing out this property, which in many real-world contexts may be central for proper measurement of estimation error.

Knowing that the mode values of the lognormal distributions are lower than the median and mean values, we also know that evaluating estimates of the median and mean effort using MMRE will not be fair. Instead of rewarding accurate estimates of the median or the mode, MMRE will reward the under-estimation of these types of estimates, as pointed out in previous, simulation-based research [7]. For strongly right-skewed effort distributions the MMRE-minimizing effort estimates, which in the case of log-normal distributions is the mode, may be sub­ stantially lower than the median and the mean effort. 1

## 3. Illustrating the relevance on real-world software development effort data

As part of the study presented in [8], we collected the effort spent by twenty developers solving the same five tasks. Fig. 1 shows a histogram of the distributions of effort, with a lognormal distribution fitted to the effort data (numbers in minutes).

We use this data to simulate a situation where estimates for five different tasks are required, but the tasks have not yet been assigned to a specific developer. We assume that the estimator has access to historical data for each task, as presented in Fig. 1, and that these data properly reflect future software development effort for similar tasks in this company. Given the historical data, what should be stated as the intended type of estimate when evaluated by the MMRE? What about other estimates and error measures?

In Table 1, we illustrate the principle of matching the type of esti­ mate to the error measure, and demonstrate that the MMRE can be a reasonable error measures when estimates are intended to reflect the mode of the outcome distribution, given that the effort distribution is approximately lognormal.

The analysis is based on the following procedure:

- The estimates (esti(Mode)) of the mode values of the five tasks (i = 1..5) are derived from the mode from log-normal distributions fitted to the five effort distributions (using @risk). The estimates of the medians (esti(Median)) and the means (esti(Mean)) of the five tasks

<!-- formula-not-decoded -->

where erf is the Gauss error function.

Applying the integral expression in (III) on the equation in (II) and removing constants, the following must be true for m being the median of C act f(act):

<!-- formula-not-decoded -->

Since erf (-∞) = -1 and erf(∞) = 1, eq. IV implies that m must are calculated as the empirical median and mean values of the twenty actual efforts of each task.

1 The robustness of our finding was evaluated by simulating a variety of rightskewed distributions of the types: beta, gamma and triangular. For these dis­ tributions, even the mode values tended to be too high to minimize the MMRE. Even in these cases, however, the MMRE was lower for the mode than for the median or the mean. The implication that MMRE should mainly be used as a measure of mode-accuracy is consequently to some extent supported, even for non-lognormal, right-skewed distributions.

Fig. 1. Effort distributions of the five tasks with fitted log-normal distributions.

![Image](Jorgensen%20et%20al.%20-%202022%20-%20When%20should%20we%20%28not%29%20use%20the%20mean%20magnitude%20of%20relative%20error%20%28MMRE%29%20as%20an%20error%20measure%20in%20software%20development%20effort%20estimation_artifacts/image_000005_9c0a20fb69687b17fff40d3cdbd4c6625ce5641140fe6d85eba71b5c51ea06e1.png)

Table 1 Estimation error (best performing type of point estimate(s) in bold).

| Task (i)   | Type of estimate   |   Estimate |   MMRE |   MAE |   MARL |   RMSE |
|------------|--------------------|------------|--------|-------|--------|--------|
| Task 1     | Mode               |        303 |   0.32 |   119 |   0.34 |    159 |
|            | Median             |        355 |   0.34 |   110 |   0.31 |    145 |
|            | Mean               |        373 |   0.37 |   114 |   0.32 |    144 |
| Task 2     | Mode               |        176 |   0.33 |   120 |   0.45 |    178 |
|            | Median             |        233 |   0.31 |    98 |   0.34 |    149 |
|            | Mean               |        287 |   0.41 |   108 |   0.38 |    140 |
| Task 3     | Mode               |        494 |   0.31 |   289 |   0.41 |    408 |
|            | Median             |        622 |   0.34 |   262 |   0.36 |    347 |
|            | Mean               |        741 |   0.41 |   269 |   0.37 |    326 |
| Task 4     | Mode               |        305 |   0.41 |   135 |   0.41 |    169 |
|            | Median             |        326 |   0.43 |   133 |   0.40 |    162 |
|            | Mean               |        367 |   0.50 |   136 |   0.41 |    157 |
| Task 5     | Mode               |        200 |   0.51 |   312 |   0.83 |    393 |
|            | Median             |        505 |   0.48 |   192 |   0.40 |    239 |
|            | Mean               |        509 |   0.49 |   193 |   0.40 |    239 |

- We assume a situation where the actual effort (acti) of each developer has the same probability to be sampled for each task.
- The error measures are selected to include one scale-free measure with expected error minimized by the mode when assuming lognormal distributions (MMRE), one absolute measure minimized by the median (Mean absolute Error, MAE = 1 N ∑N i=1 |acti � esti|), one scale-free measure minimized by the median (Mean Absolute Rela­

tive Log-error, MARL = 1 N ∑N i=1 ⃒⃒⃒⃒lnacti lnesti ⃒⃒⃒⃒), and absolute measure mini­ mized by the mean (Root Mean Square Error, RMSE=1 N ̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅ ∑N i=1 (acti � esti)2 √ ) . See [2] for documentation about the minimizing types of estimates for different error measures.

From Table 1, we observe that the estimates of the mode gave better MMRE for Tasks 1, 3 and 4, but not for Tasks 2 and 5 (although close to the best). By inspecting the distributions in Fig. 1, we observe that the shapes of the effort distributions for Tasks 1, 3 and 4 are similar to those of lognormal distributions, whereas those of Tasks 2 and 5 deviate more. While a lognormal distribution is flexible, it may not be optimal fit for all effort outcome distributions.

The theoretically minimizing types of estimates for MMRE (mode for lognormal distributions), MAE (median), MARL (median) and RMSE (mean), correspond well with what is actually minimized in Table 1. This support the use of different types of accuracy measures for different types of estimates, and underlines the importance of knowing what types of estimates one is evaluating and select a proper error measure. Evaluating estimates of the mean effort using MMRE will typically not enable a fair evaluation, while evaluating estimates of the most likely (mode) may frequently be acceptable.

While the estimates of the mode, the median and mean effort in Table 1 tend to be quite different (the mode is for example on average only 66% of the mean effort), the MMRE-values are deviating less (the MMRE of the mode is on average 86% of the mean effort). This obser­ vation, does not imply that the use of the MMRE can safely be extended to be used for the evaluation of estimates of the median or the mean effort. The MMRE may in other contexts differ substantially more. 2 In addition, it is unfortunate to create estimation situations that reward underestimation.

2 As an illustration of a situation where the MMRE may differ more, we applied the Cocomo81-dataset and built an OLS-based linear regression model (which aims at estimating the mean effort). The MMRE of the effort estimates of this model was compared with estimates of the mode, assuming that the mode was the same as the proportion of the mean effort as in Table 1, i.e., 66%. The use of the estimates of the mode gave in this case a reduction of the MMRE as high as 33%.

## CRediT authorship contribution statement

Magne Jørgensen: Conceptualization, Formal analysis, Writing - original draft. Torleif Halkjelsvik: Conceptualization, Validation, Writing - review &amp; editing. Knut Liestøl: Conceptualization, Validation, Writing - review &amp; editing.

## Declaration of Competing Interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

## References

- [1] [A. Idri, M. Hosni, A. Abran, Systematic literature review of ensemble effort estimation, J. Syst. Softw. 118 (2016) 151-175.](http://refhub.elsevier.com/S0950-5849%2821%2900226-3/sbref0001)
- [2] T. Gneiting, Making and evaluating point forecasts, J. Am. Stat. Assoc. 106 (494) (2011) 746-762.
- [3] [M. Jørgensen, Communication of software cost estimates, in: Proceedings of the 18th International Conference on Evaluation and Assessment in Software Engineering, 2014.](http://refhub.elsevier.com/S0950-5849%2821%2900226-3/sbref0003)
- [4] [K.F. Samset, et al., Governance Schemes For Major Public Investment Projects: A comparative Study of Principles and Practices in Six Countries, Ex ante akademisk forlag, 2016.](http://refhub.elsevier.com/S0950-5849%2821%2900226-3/sbref0004)
- [5] [D. Golenko-Ginzburg, On the distribution of activity time in PERT, J. Oper. Res. Soc. 39 (8) (1988) 767-771.](http://refhub.elsevier.com/S0950-5849%2821%2900226-3/sbref0005)
- [6] [T. Halkjelsvik, M. Jørgensen, Time Predictions: Understanding and Avoiding Unrealism in Project Planning and Everyday Life, 5, Springer, 2018.](http://refhub.elsevier.com/S0950-5849%2821%2900226-3/sbref0006)
- [7] [T. Foss, et al., A simulation study of the model evaluation criterion MMRE, IEEE Trans. Softw. Eng. 29 (11) (2003) 985-995.](http://refhub.elsevier.com/S0950-5849%2821%2900226-3/sbref0007)
- [8] [M. Jørgensen, T.M. Gruschke, The impact of lessons-learned sessions on effort estimation and uncertainty assessments, IEEE Trans. Softw. Eng. 35 (3) (2009) 368-383.](http://refhub.elsevier.com/S0950-5849%2821%2900226-3/sbref0008)
