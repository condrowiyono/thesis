---
title: "Improved measurement of software development effort estimation bias"
source: "references/candidates/slr-2026/Jorgensen - 2023 - Improved measurement of software development effort estimation bias.pdf"
type: "paper"
pages: 3
converter: "docling, ocr=regions"
converted: "2026-11-02"
---

![Image](Jorgensen%20-%202023%20-%20Improved%20measurement%20of%20software%20development%20effort%20estimation%20bias_artifacts/image_000000_e104a88b43e20fbb165e3da1fc6c8384a3af7eece411bbb9fe01506d5c97310e.png)

Contents lists available at ScienceDirect

# Information and Software Technology

[journal homepage: www.elsevier.com/locate/infsof](https://www.elsevier.com/locate/infsof)

![Image](Jorgensen%20-%202023%20-%20Improved%20measurement%20of%20software%20development%20effort%20estimation%20bias_artifacts/image_000001_10f4e3be5ad6821e56d6b823dbbea14aa25eecaa4dd3b4f7ef51aac81ff19a72.png)

## Improved measurement of software development effort estimation bias

## Magne Jørgensen

Simula Metropolitan Center for Digital Engineering, Oslo, Norway

![Image](Jorgensen%20-%202023%20-%20Improved%20measurement%20of%20software%20development%20effort%20estimation%20bias_artifacts/image_000002_e7d990f13679a65d673285a8586a2eee1e282f486ad2b9ba05a287a079f05cb3.png)

## A R T I C L E I N F O

Keywords: Effort estimation Bias

Measurement

## A B S T R A C T

Context: While prior software development effort estimation research has examined the properties of estimation error measures, there has not been much research on the properties of measures of estimation bias.

Objectives: Improved measurement of software development effort estimation bias.

Methods: Analysis of the extent to which measures of estimation bias meet the criterion that perfect estimates should result in zero bias.

Results: Recommendations for measurement of estimation bias for estimates of the mean, median, and mode software development effort. The results include the recommendation to avoid a commonly used measure of effort estimation bias.

Conclusion: Proper evaluation of estimation bias requires knowledge about the type of estimates evaluated, together with the selection of a measure of estimation bias that gives zero bias for perfect estimates of that type.

## 1. Introduction

Measures evaluating estimates of software development effort may be measures of error, such as measures reporting an average estimation error of X%, or measures of bias, such as measures reporting an average estimation overrun of Y%. This paper 1 is about the latter, i.e. measures of bias. While there is a substantial amount of previous work on challenges and proper use of measures of estimation error (see for example [1]), we have been unable to find much on measures of estimation bias (see, however, [2]). An unfortunate consequence of the current lack of knowledge about the properties of measures of estimation bias is that software development practitioners and researchers may select improper bias measures and lack an awareness of the importance of matching the type of estimates being evaluated to the measure of bias applied. As a consequence, it is difficult to know what, for example, a 30% effort overrun really means. In this paper we show, amongst others, that a commonly used measure of estimation bias does not give an ex­ pected estimation bias of zero for perfect estimates of the mean effort. Instead, it suggests a tendency towards effort under-runs. This implies that a person who systematically underestimates the mean effort may be evaluated as giving less biased estimates than a person with much more realistic estimates of the mean effort. It is our hope that the results in this paper will support a context-dependent choice of proper measures of estimation bias, which will reward unbiased effort estimates and enable meaningful interpretations of the measured estimation bias.

[E-mail address: magnej@simula.no.](mailto:magnej@simula.no)

1 The results in this paper were first presented at the 11th International Conference on Software Engineering and Applications (SEA 2022). The current paper is a more focused and improved version of that paper, with some new analyses added. The early (non-indexed) paper can be found at csitcp.net/abstract/12/126csit07.

## 2. Evaluation of the bias of effort estimates

The use of effort to complete software development work is typically uncertain and may be described through an effort usage probability distribution. When estimating the effort of software development work, we should specify which point of the effort outcome distribution, e.g. the mean effort, we are trying to estimate. Using the term 'estimate' without qualifying what the estimate is of (which is, unfortunately, common both in practice and research [3]), is not very meaningful and may lead to poor communication between those giving the estimate and those using it.

The points of the effort probability distribution typically used as estimates are the mean, the median and the mode. Estimates from linear regression-based (Optimized Linear Square) estimation models or the PERT (Program Evaluation and Review Technique) method aim at giv­ ing the mean effort [4]. Project estimation quality assurance schemes may prescribe the use of the median (P50) effort [5] and software de­ velopers may frequently be instructed to give the most likely (mode) effort [3]. These three types of single-point estimates are the subjects of analysis in this paper.

The use of a probabilistic view for effort estimation is not only important for proper communication, it also enables us to analyze the extent to which an important criterion for proper measurement is met, i. e. the criterion that perfect estimates of a specified point of the effort outcome distribution results should result in zero bias, when using a measure of estimation bias. We term this the matching criterion. If the matching criterion is not met, the estimation bias measure may give incentives for strategic misrepresentation of the estimates and may not reward those with the least biased effort estimates. The use of the matching criterion to evaluate measures of estimation bias conducted here is similar to our use of this criterion to evaluate measures of esti­ mation error in an earlier paper [6] and corresponds to the criteria for having a proper scoring rule [7].

## 3. Measures of the bias of effort estimates

The following steps are required, to ensure a fair evaluation of the bias of effort estimates:

- Identification of the type of estimates to be evaluated. In this paper, we evaluate estimates of the mean, median or mode effort of a set of tasks or projects (i = 1…N).
- Selection of an estimation bias evaluation measure that meets the matching criterion for the identified type of estimate; i.e. selection of

variables (see [8]) is as follows:

<!-- formula-not-decoded -->

Replacing X with the mean (μ i ), which is our estimate of the i th task, and Y with the random variable acti (which, by definition, has as its expected (mean) value μ i ) gives that, for all tasks i,

<!-- formula-not-decoded -->

We have that Cov(μ i , acti) = 0, since the expected correlation be­ tween the mean (μ i ) and the sampled values (acti) is zero. This implies that we should, for a perfect estimate of the mean effort, expect a bias towards over-estimation of effort of the size Var(acti) μi 2 , when using the mean REact as our measure of bias, i.e., the bias of the bias measure increases proportionally with the variance of the actual efforts.

If we divide by the estimated, rather than the actual, effort (i.e. we use the bias measure mean RelEstBiasest) we have an expected bias of zero when the mean efforts are used as the estimates, as shown below:

<!-- formula-not-decoded -->

a measure that gives zero bias for perfect estimates of the identified type of estimate. In this paper, we focus on two relative (scale-free) measures of bias, mean RelEstBiasact = 1 N ∑N i=1 (acti � esti ) acti and mean RelEstBiasest = 1 N ∑N i=1 (acti � esti ) esti , and one non-relative measure: mean EstBias = 1 N ∑N i=1 (acti � esti). We will also examine the use of the median version of these measures, i.e. the median of (acti� esti) acti , (acti� esti ) esti and (acti � esti). These measures are denoted median RelE­ stBiasact, median RelEstBiasest and median EstBias.

It should be noted that the above steps are not meant to be sufficient conditions for a meaningful evaluation of estimation bias. To identify the optimal bias measure for a given estimation context, one should address several other characteristics as well. It may, for example, be better to use relative measures of bias in contexts with a high variability of task sizes.

### 3.1. Assessment of estimates of the mean effort

Assuming that we have perfect estimates of the mean effort, i.e. our estimates (esti) are the true means (μ i ) of the effort distributions for a set of tasks i = 1…N, then the expected value of mean RelEstBiasact can, due to the linearity of the mean, be expressed as follows:

<!-- formula-not-decoded -->

An approximation of the expected value of a ratio of stochastic due to the independence of (acti � μ i ) and μ i .

Because of the linearity of the mean values and the expected mean of the estimates is the same as that for the actual effort of perfect estimates of the mean, we know that perfect estimates of the mean effort give an

expectation of zero bias for mean EstBias, i.e. E(1 N ∑N i=1 (acti � esti)) =

<!-- formula-not-decoded -->

In Section 3.2, we show that the median-based measures of bias have an expected value of zero for perfect estimates of the median. Conse­ quently, when the mean ∕= the median, the matching criterion is not met for any of the median-based measures of bias, when evaluating estimates of the mean. In the typical software effort usage case, where the mean &gt; the median, the use of these median-based measures for the evaluation of the bias of estimates of the mean would reward under-estimation.

### 3.2. Assessment of estimates of the median effort

Median-based measures, i.e. measures that report the median of (acti � esti ) acti , (acti� esti) esti and (acti � esti), for i = 1..N, have an expectation of zero bias for perfect estimates of the median effort. This is the case since the median, by definition, is the value that is just as likely to be exceeded as to not be exceeded, i.e. half of the observations will have positive deviations and the other half will have negative deviations between the actual and the estimated values. Dividing this deviation by the estimated or the actual value does not affect this relationship with the median. Consequently, all of the above measures do meet the matching criterion for perfect estimates of the median effort.

As before, the general case is that the mean ∕= the median. The finding in the previous section was that perfect estimates of the mean give an expectation of zero bias when using the measure mean RelEstBiasest and mean EstBias, which implies that perfect estimates of the median will not typically give zero bias for these measures. Instead, they will, for situations with the mean &gt; the median, give incentives towards over-estimation of the median effort.

For the bias measure mean RelEstBiasest, it has been shown that the unbiased estimate is the true mean effort minus the value Var(acti) μ i 2 . In the general case, the estimate leading to zero mean RelEstBiasest will not be the median. Whether it will be higher or lower will depend on the shape of the effort distribution.

### 3.3. Assessment of bias of estimates of the mode (most likely) effort

Applying bias measures that give zero bias for perfect estimates of the median or the mean effort, such as Mean RelEstBiasest or Median RelEstBiasact, will lead to misleading results when evaluating estimates of the mode effort. For the typical situation of a right-skewed effort probability distribution, perfect estimates of the mode would appear to show a tendency towards under-estimation of the effort when applying these measures.

The evaluation of estimates of the mode value of a distribution is challenging, both for estimation bias and accuracy [9, 10], and there may not be any type of measure of estimation bias that has an expected value of zero for perfect estimates of the mode. If we knew the actual distribution of effort usage, a measure may be possible. Unfortunately, this is not likely to be the case in software development contexts. A possible implicit evaluation of the estimated mode effort may be to ask for a low percentile (such as the 10% percentile) and a high percentile (such as the 90% percentile) estimates together with the estimate of the mode, i.e. request a three-point estimates. Then, the three-points esti­ mate, together with statistical methods (such as the PERT method), may be used to create an estimate of the mean, which may then be evaluated with regard to estimation bias.

## 4. Summary and implications

When evaluating bias of effort estimates, one should first identify the type of estimates to be evaluated. Then, a measure of bias among the bias measures that give zero bias for perfect estimates of the selected type of estimate should be selected. The findings in Section 3 give the following recommendations for this selection:

- In order to evaluate the bias of estimates of the mean effort, use the measures Mean RelEstBiasest or Mean EstBias.
- In order to evaluate the bias of estimates of the median effort, use the measures Median RelEstBiasact, Median RelEstBiasest, or Median EstBias.
- There may be no proper measure of the bias of estimates of the mode effort, but they may be indirectly evaluated by the use of three-pointestimates, followed by calculation and evaluation of the estimated mean effort.
- Perhaps the most commonly used effort estimation bias, i.e. the Mean RelEstBiasact, does not result in zero bias for perfect estimates of any of the common types of estimates. Instead, it gives zero bias for a value equal to Var(acti) μ i 2 subtracted from the mean of the effort proba­ bility distribution, i.e. a type of estimate which is hardly ever requested.

In many estimation bias evaluation contexts, the type of estimates to be evaluated may not have been explicitly described but are, instead, simply presented as 'effort estimates'. In those contexts, to enable fair and meaningful bias evaluations, one may have to make qualified guesses about what the estimates are meant to represent. Such qualified guesses may be derived from the optimization function used to derive the estimation model in use, the purpose of the estimate, or the esti­ mation instructions. If the estimates to be evaluated are believed to be of various types, they may either evaluate different types of estimates separately or evaluate the estimates based on the dominant type of es­ timate. If the above turns out to be difficult, one should acknowledge that the information for proper evaluation of estimation bias is not available. The reported degree of effort estimation bias will, in this case, be difficult to interpret, even if one includes measures of both the me­ dian and the mean bias.

To continue as before, with little or no reflection on the type of es­ timate or concerns about matching the type of estimate and evaluation measure, will result in continuing difficulties in interpreting how large the effort and cost overruns in software development really are.

## Credit author statement

This is a single authored paper, where the author had the original idea for the paper, selected the analysis method, did the analysis and did all the writing.

## Declaration of Competing Interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

## Data availability

No data was used for the research described in the article.

## References

- [1] [T. Foss, E. Stensrud, B. Kitchenham, I. Myrtveit, A simulation study of the model evaluation criterion MMRE, IEEE Trans. Softw. Eng. 29 (11) (2003) 985-995.](http://refhub.elsevier.com/S0950-5849%2823%2900011-3/sbref0001)
- [2] [M. Jørgensen, M. Welde, T. Halkjelsvik, Evaluation of probabilistic project cost estimates, IEEE Trans. Eng. Manage. (August 2021) 2021. In pressPublished online.](http://refhub.elsevier.com/S0950-5849%2823%2900011-3/sbref0002)
- [3] [M. Jørgensen, Communication of software cost estimates, in: Proceedings of the 18th International Conference on Evaluation and Assessment in Software Engineering, 2014, pp. 1-5.](http://refhub.elsevier.com/S0950-5849%2823%2900011-3/sbref0003)
- [4] [D. Golenko-Ginzburg, On the distribution of activity time in PERT, J. Oper. Res. Soc. 39 (8) (1988) 767-771.](http://refhub.elsevier.com/S0950-5849%2823%2900011-3/sbref0004)
- [5] [K.F. Samset, G.H. Volden, N. Olsson, E.V. Kvalheim, Governance schemes for major public investment projects: a comparative study of principles and practices in six countries. Ex Ante Akademisk Forlag, 2016.](http://refhub.elsevier.com/S0950-5849%2823%2900011-3/sbref0005)
- [6] [M. Jørgensen, Evaluating probabilistic software development effort estimates: maximizing informativeness subject to calibration, Inf. Softw. Technol. 115 (2019) 93-96.](http://refhub.elsevier.com/S0950-5849%2823%2900011-3/sbref0006)
- [7] T. Gneiting, Making and evaluating point forecasts, J. Am. Stat. Assoc. 106 (494) (2011) 746-762.
- [8] [A. Stuart, S. Arnold, J.K. Ord, A. O'Hagan, J. Forster, Kendall's Advanced Theory of Statistics, Wiley, 1994.](http://refhub.elsevier.com/S0950-5849%2823%2900011-3/sbref0008)
- [9] T. Gneiting, When is the mode functional the Bayes classifier? Stat 6 (1) (2017) 204-206.
- [10] C. Heinrich, The mode functional is not elicitable, Biometrika 101 (1) (2014) 245-251.
