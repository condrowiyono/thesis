---
title: "WISJHR502_whole book.indd"
source: "references/classified/Cameron and Miller - 2015 - A Practitioner's Guide to Cluster-Robust Inference.pdf"
type: "paper"
pages: 56
converter: "docling, ocr=regions"
converted: "2026-10-27"
---

# A Practitioner's Guide to Cluster- Robust Inference

### A. Colin Cameron Douglas L. Miller Cameron and Miller

## abstract

We consider statistical inference for regression when data are grouped into clusters, with regression model errors independent across clusters but correlated within clusters. Examples include data on individuals with clustering on village or region or other category such as industry, and state- year differences- in- differences studies with clustering on state. In such settings, default standard errors can greatly overstate estimator precision. Instead, if the number of clusters is large, statistical inference after OLS should be based on cluster- robust standard errors. We outline the basic method as well as many complications that can arise in practice. These include cluster- specifi c fi xed effects, few clusters, multiway clustering, and estimators other than OLS.

## I. Introduction

In an empiricist's day- to- day practice, most effort is spent on getting unbiased or consistent point estimates. That is, a lot of attention is given to the parameters ( ˆ𝛃). In this paper, we focus on getting accurate statistical inference, a fundamental component of which is obtaining accurate standard errors (se, the estimated standard deviation of ˆ𝛃). We begin with the basic reminder that empirical researchers should also really care about getting this part right. An asymptotic 95 percent confi - dence interval is ˆ𝛃 ± 1.96 ⋅ se, and hypothesis testing is typically based on the Wald "t- statistic" w = ( ˆ𝛃 - 𝛃0 ) / se. Both ˆ𝛃 and se are critical ingredients for statistical in-

Colin Cameron is a professor in the Department of Economics at UC- Davis. Doug Miller is an associate professor in the Department of Economics at UC- Davis. They thank four referees and the journal editor for very helpful comments and for guidance, participants at the 2013 California Econometrics Conference, a workshop sponsored by the U.K. Programme Evaluation for Policy Analysis, seminars at University of Southern California and at University of Uppsala, and the many people who over time have sent them cluster- related puzzles (the solutions to some of which appear in this paper). Doug Miller acknowledges fi nancial support from the Center for Health and Wellbeing at the Woodrow Wilson School of Public Policy at Princeton University. The data used in this article can be obtained beginning November 2015 through October 2018 from the authors.

[Submitted March 2013; accepted January 2014]

ISSN 0022- 166X E- ISSN 1548- 8004 © 2015 by the Board of Regents of the University of Wisconsin System ference, and we should be paying as much attention to getting a good se as we do to obtaining ˆ𝛃.

In this paper, we consider statistical inference in regression models where observations can be grouped into clusters, with model errors uncorrelated across clusters but correlated within cluster. One leading example of "clustered errors" is individual- level cross- section data with clustering on geographical region, such as village or state. Then model errors for individuals in the same region may be correlated while model errors for individuals in different regions are assumed to be uncorrelated. A second leading example is panel data. Then model errors in different time periods for a given individual (for example, person, fi rm, or region) may be correlated while model errors for different individuals are assumed to be uncorrelated.

Failure to control for within- cluster error correlation can lead to very misleadingly small standard errors, and consequent misleadingly narrow confi dence intervals, large t- statistics, and low p- values. It is not unusual to have applications where standard errors that control for within- cluster correlation are several times larger than default standard errors that ignore such correlation. As shown below, the need for such control increases not only with increase in the size of within- cluster error correlation, but the need also increases with the size of within- cluster correlation of regressors and with the number of observations within a cluster. A leading example, highlighted by Moulton (1986, 1990), is when interest lies in measuring the effect of a policy variable, or other aggregated regressor, that takes the same value for all observations within a cluster.

One way to control for clustered errors in a linear regression model is to additionally specify a model for the within- cluster error correlation, consistently estimate the parameters of this error correlation model, and then estimate the original model by feasible generalized least squares (FGLS) rather than ordinary least squares (OLS). Examples include random effects estimators and, more generally, random coeffi cient and hierarchical models. If all goes well, this provides valid statistical inference as well as estimates of the parameters of the original regression model that are more effi cient than OLS. However, these desirable properties hold only under the very strong assumption that the model for within- cluster error correlation is correctly specifi ed.

A more recent method to control for clustered errors is to estimate the regression model with limited or no control for within- cluster error correlation, and then, postestimation, obtain "cluster- robust" standard errors proposed by White (1984, pp. 134142) for OLS with a multivariate dependent variable (directly applicable to balanced clusters), by Liang and Zeger (1986) for linear and nonlinear models, and by Arellano (1987) for the fi xed effects estimator in linear panel models. These cluster- robust standard errors do not require specifi cation of a model for within- cluster error correlation but do require the additional assumption that the number of clusters, rather than just the number of observations, goes to infi nity.

Cluster- robust standard errors are now widely used, popularized in part by Rogers (1993), which incorporated the method in Stata, and by Bertrand, Dufl o, and Mullainathan (2004), which pointed out that many differences- in- differences studies failed to control for clustered errors, and those that did often clustered at the wrong level. Cameron and Miller (2011) and Wooldridge (2003, 2006) provide surveys, and lengthy expositions are given in Angrist and Pischke (2009) and Wooldridge (2010).

One goal of this paper is to provide the practitioner with the methods to implement cluster- robust inference. To this end, we include in the paper reference to relevant Stata commands (for Version 13) because Stata is the computer package most often used in applied microeconometrics research. And we will post on our websites more expansive Stata code and the data sets used in this paper. A second goal is presenting how to deal with complications such as determining when there is a need to cluster, incorporating fi xed effects, and inference when there are few clusters. A third goal is to provide an exposition of the underlying econometric theory as this can aid in understanding complications. In practice, the most diffi cult complication to deal with can be "few" clusters, see Section VI. There is no clear- cut defi nition of "few"; depending on the situation, "few" may range from less than 20 to less than 50 clusters in the balanced case.

We focus on OLS, for simplicity and because this is the most commonly used estimation method in practice. Section II presents the basic results for OLS with clustered errors. In principle, implementation is straightforward as econometrics packages include cluster- robust as an option for the commonly used estimators; in Stata it is the vce(cluster) option. The remainder of the survey concentrates on complications that often arise in practice. Section III addresses how the addition of fi xed effects impacts cluster- robust inference. Section IV deals with the obvious complication that it is not always clear what to cluster over. Section V considers clustering when different ways exist to do so and these ways are not nested in each other. Section VI considers how to adjust inference when there are just a few clusters as, without adjustment, test statistics based on the cluster- robust standard errors overreject and confi dence intervals are too narrow. Section VII presents extension to the full range of estimators-instrumental variables, nonlinear models such as logit and probit, and generalized method of moments. Section VIII presents both empirical examples and real- data based simulations. Concluding thoughts are given in Section IX.

## II. Cluster- Robust Inference

In this section, we present the fundamentals of cluster- robust inference. For these basic results, we assume that the model does not include cluster- specifi c fi xed effects, that it is clear how to form the clusters, and that there are many clusters. We relax these conditions in subsequent sections.

Clustered errors have two main consequences: They (usually) reduce the precision of ˆ𝛃, and the standard estimator for the variance of ˆ𝛃, ˆV[ˆ𝛃], is (usually) biased downward from the true variance. Computing cluster- robust standard errors is a fi x for the latter issue. We illustrate these issues, initially in the context of a very simple model and then in the following subsection in a more typical model.

### A. A Simple Example

For simplicity, we begin with OLS with a single regressor that is nonstochastic, and assume no intercept in the model. The results extend to multiple regression with stochastic regressors.

Let y i = 𝛃x i + u i , i = 1, . . . , N, where x i is nonstochastic and E[u i ] = 0. The OLS estimator ˆ𝛃 = 𝚺i x i y i / 𝚺i x i 2 can be reexpressed as ˆ𝛃 - 𝛃 = 𝚺i x i u i / 𝚺i x i 2 , so in general

<!-- formula-not-decoded -->

If errors are uncorrelated over i, then V[𝚺i x i u i ] = 𝚺i V[x i u i ] = 𝚺i x i 2 V[u i ]. In the simplest case of homoskedastic errors, V[u i ] = 𝛔2 and Equation 1 simplifi es to V[ˆ𝛃] = 𝛔2 / 𝚺i x i 2 . If instead errors are heteroskedastic, then Equation 1 becomes

<!-- formula-not-decoded -->

using V[u i ] = E[u i 2 ] since E[u i ] = 0. Implementation seemingly requires consistent estimates of each of the N error variances E[u i 2 ]. In a very infl uential paper, one that extends naturally to the clustered setting, White (1980) noted that instead all that is needed is an estimate of the scalar 𝚺i x i 2 E[u i 2 ], and that one can simply use 𝚺i x i 2 ˆu i 2 , where ˆu i = y i - ˆ𝛃x i is the OLS residual, provided N → ∞. This leads to estimated variance

<!-- formula-not-decoded -->

The resulting standard error for ˆ𝛃 is often called a robust standard error, though a better, more precise, term is heteroskedastic- robust standard error.

What if errors are correlated over i? In the most general case where all errors are correlated with each other,

<!-- formula-not-decoded -->

so

<!-- formula-not-decoded -->

The obvious extension of White (1980) is to use ˆV[ˆ𝛃] = (𝚺i𝚺 j x i x j ˆu i ˆu j ]) / (𝚺i x i 2 ) 2 but this equals zero since 𝚺i x i ˆu i = 0. Instead, one needs to fi rst set a large fraction of the error correlations E[u i u j ] to zero. For time series data with errors assumed to be correlated only up to, say, m periods apart as well as heteroskedastic, White's result can be extended to yield a heteroskedastic- and autocorrelation- consistent (HAC) variance estimate; see Newey and West (1987).

In this paper, we consider clustered errors, with E[u i u j ] = 0 unless observations i and j are in the same cluster (such as same region). Then

<!-- formula-not-decoded -->

where the indicator function 1[A] equals 1 if event A happens and equals 0 if event A does not happen. Provided the number of clusters goes to infi nity, we can use the variance estimate

<!-- formula-not-decoded -->

This estimate is called a cluster- robust estimate though, more precisely, it is heteroskedastic- and cluster- robust. This estimate reduces to ˆV het [ˆ𝛃] in the special case that there is only one observation in each cluster.

Typically ˆV clu [ˆ𝛃] exceeds ˆV het [ˆ𝛃] due to the addition of terms when i ≠ j. The amount of increase is larger (1) the more positively associated are the regressors across observations in the same cluster (via x i x j in Equation 3), (2) the more correlated are the errors (via E[u i u j ] in Equation 2), and (3) the more observations are in the same cluster (via 1[i, j in same cluster] in Equation 3).

There are several take- away messages. First there can be great loss of effi ciency in OLS estimation if errors are correlated within cluster rather than completely uncorrelated. Intuitively, if errors are positively correlated within cluster, then an additional observation in the cluster no longer provides a completely independent piece of new information. Second, failure to control for this within- cluster error correlation can lead to using standard errors that are too small, with consequent overly narrow confi dence intervals, overly large t- statistics, and overrejection of true null hypotheses. Third, it is straightforward to obtain cluster- robust standard errors, though they do rely on the assumption that the number of clusters goes to infi nity (see Section VI for the few clusters case).

### B. Clustered Errors and Two Leading Examples

Let i denote the i th of N individuals in the sample and g denote the g th of G clusters. Then for individual i in cluster g the linear model with (one- way) clustering is

<!-- formula-not-decoded -->

where x ig is a K ⋅ 1 vector. As usual, it is assumed that E[u ig |x ig ] = 0. The key assumption is that errors are uncorrelated across clusters while errors for individuals belonging to the same cluster may be correlated. Thus

<!-- formula-not-decoded -->

## 1. Example 1: individuals in cluster

Hersch (1998) uses cross- section individual- level data to estimate the impact of job injury risk on wages. As there is no individual- level data on job- injury rate, a more aggregated measure such as job injury risk in the individual's industry is used as a regressor. Then for individual i (with N = 5,960) in industry g (with G = 211)

<!-- formula-not-decoded -->

The regressor x g is perfectly correlated within industry. The error term will be positively correlated within industry if the model systematically overpredicts (or underpredicts) wages in a given industry. In this case, default OLS standard errors will be downward biased.

To measure the extent of this downward bias, suppose errors are equicorrelated within cluster, so Cor[u ig , u jg ] = 𝛒 for all i ≠ j. This pattern is suitable when observations can be viewed as exchangeable, with ordering not mattering. Common examples include the current one, individuals or households within a village or other geographic unit (such as state), individuals within a household, and students within a school. Then a useful approximation is that for the k th regressor the default OLS variance estimate based on s 2 ( ′ X X)-1 , where s is the standard error of the regression, should be infl ated by

<!-- formula-not-decoded -->

where 𝛒xk is a measure of the within- cluster correlation of x igk , 𝛒u is the within- cluster error correlation, and N g is the average cluster size. The result, Equation 6, is exact if clusters are of equal size ("balanced" clusters) and 𝛒xk = 1 for all regressors (Kloek 1981); see Scott and Holt (1982) and Greenwald (1983) for the general result with a single regressor.

This very important and insightful result is that the variance infl ation factor is increasing in

- (1) the within- cluster correlation of the regressor
- (2) the within- cluster correlation of the error
- (3) the number of observations in each cluster.

For clusters of unequal size replace (N g - 1) in (6) by ((V[N g ] / N g ) + N g - 1); see Moulton (1986, p. 387). Note that there is no cluster problem if any one of the following occur: 𝛒xk = 0 or 𝛒u = 0 or N g = 1.

In an infl uential paper, Moulton (1990) pointed out that in many settings the infl ation factor 𝛕 k can be large even if 𝛒u is small. It considered a log earnings regression using March CPS data (N = 18,946), regressors aggregated at the state level (G = 49), and errors correlated within state (ˆ𝛒u = 0.032). The average group size was 18,946 / 49 = 387, 𝛒xk = 1 for a state- level regressor, so Equation 6 yields 𝛕 k n � 1 + 1 ⋅ 0.032 ⋅ 386 = 13.3. The weak correlation of errors within state was still enough to lead to cluster- corrected standard errors being 13.3 = 3.7 times larger than the (incorrect) default standard errors!

In such examples of cross- section data with an aggregated regressor, the clusterrobust standard errors can be much larger despite low within- cluster error correlation because the regressor of interest is perfectly correlated within cluster and there may be many observations per cluster.

## 2. Example 2: differences- in- differences (DiD) in a

state- year panel

Interest may lie in how wages respond to a binary policy variable d ts that varies by state and over time. Then at time t in state s

<!-- formula-not-decoded -->

where we assume independence over states, so the ordering of subscripts (t, s) corresponds to (i, g) in Equation 4, and 𝛂s and 𝛅t are state and year effects.

The binary regressor d ts equals one if the policy of interest is in effect and equals zero otherwise. The regressor d ts is often highly serially correlated since, for example, d ts will equal a string of zeroes followed by a string of ones for a state that switches from never having the policy in place to forever after having the policy in place. The error u ts is correlated over time for a given state if the model systematically overpredicts (or underpredicts) wages in a given state. Again, the default standard errors are likely to be downward biased.

In the panel data case, the within- cluster (that is, within- individual) error correlation decreases as the time separation increases so errors are not equicorrelated. A better model for the errors is a time- series model such as an autoregressive error of order one that implies that Cor [u ts , u ′ t s ] = 𝛒t- ′ t . The true variance of the OLS estimator will again be larger than the OLS default although the consequences of clustering are less extreme than in the case of equicorrelated errors (see Cameron and Miller 2011, Section 2.3, for more detail).

In such DiD examples with panel data, the cluster- robust standard errors can be much larger than the default because both the regressor of interest and the errors are highly correlated within cluster. Note also that this complication can exist even with the inclusion of fi xed effects (see Section III).

The same problems arise if we additionally have data on individuals, so that

<!-- formula-not-decoded -->

In an infl uential paper, Bertrand, Dufl o, and Mullainathan (2004) demonstrated the importance of using cluster- robust standard errors in DiD settings. Furthermore, the clustering should be on state, assuming error independence across states. The clustering should not be on state- year pairs because, for example, the error for California in 2010 is likely to be correlated with the error for California in 2009.

The issues raised here are relevant for any panel data application, not just DiD studies. The DiD panel example with binary policy regressor is often emphasized in the cluster- robust literature because it is widely used and it has a regressor that is highly serially correlated, even after mean- differencing to control for fi xed effects. This serial correlation leads to a potentially large difference between cluster- robust and default standard errors.

### C. The Cluster- Robust Variance Matrix Estimate

Stacking all observations in the g th cluster, the Model 4 can be written as

<!-- formula-not-decoded -->

where y g and u g are N g ⋅ 1 vectors, X g is an N g ⋅ K matrix, and there are N g observations in cluster g. Further stacking y g , X g and u g over the G clusters then yields the model

<!-- formula-not-decoded -->

The OLS estimator is

<!-- formula-not-decoded -->

In general, the variance matrix conditional on X is

<!-- formula-not-decoded -->

with

<!-- formula-not-decoded -->

Given error independence across clusters, V[u|X] has a block- diagonal structure, and Equation 8 simplifi es to

<!-- formula-not-decoded -->

The matrix B clu , the middle part of the "sandwich matrix" Equation 7, corresponds to the numerator of Equation 2. B clu can be written as:

<!-- formula-not-decoded -->

where 𝛚ig, jg = E[u ig u jg |X g ] is the error covariance for the ig th and jg th observations. We can gain a few insights from inspecting this equation. The term B (and hence V[ˆ𝛃]) will be bigger when: (1) regressors within cluster are correlated, (2) errors within cluster are correlated so 𝛚ig, jg is nonzero, (3) N g is large, and (4) the within- cluster regressor and error correlations are of the same sign (the usual situation). These conditions mirror the more precise Moulton result for the special case of equicorrelated errors given in Equation 6. Both examples in Section II had high within- cluster correlation of the regressor, the DiD example additionally had high within- cluster (serial) correlation of the error and the Moulton (1990) example additionally had N g large.

Implementation requires an estimate of B clu given in Equation 9. The cluster- robust estimate of the variance matrix (CRVE) of the OLS estimator is the sandwich estimate

<!-- formula-not-decoded -->

where

<!-- formula-not-decoded -->

and ˆu g = y g - X g ˆ𝛃 is the vector of OLS residuals for the g th cluster. Formally, Equation 10 and Equation 11 provides a consistent estimate of the variance matrix if G -1𝚺g=1 G ′ X g ˆu g ˆ′ u g X g - G -1𝚺g=1 G E[ ′ X g u g ′ u g X g ]→p 0 as G → ∞. Initial derivations of this estimator, by White (1984, pp. 134-42) for balanced clusters, and by Liang and Zeger (1986) for unbalanced, assumed a fi nite number of observations per cluster. Hansen (2007a) showed that the CRVE can also be used if N g → ∞, the case for long panels, in addition to G → ∞. Carter, Schnepel, and Steigerwald (2013) considers unbalanced panels with either N g fi xed or N g → ∞. The sandwich formula for the CRVE extends to many estimators other than OLS; see Section VII.

Algebraically, the estimator Equation 10 and Equation11 equals Equations 7 and 9 with E[u g ′ u g ] replaced with ˆu g ˆ′ u g . What is striking about this is that for each cluster g, the N g ⋅ N g matrix ˆu g ˆ′ u g is bound to be a very poor estimate of the N g ⋅ N g matrix E[u g ′ u g ]-there is no averaging going on to enable use of a Law of Large Numbers. The "magic" of the CRVE is that despite this, by averaging across all G clusters in Equation 11, we are able to get a consistent variance estimate. This fact helps us to understand one of the limitations of this method in practice-the averaging that makes ˆV[ ˆ𝛃] accurate for V[ˆ𝛃] is an average based on the number of clusters G. In applications with few clusters, this can lead to problems that we discuss below in Section VI.

Finite- sample modifi cations of Equation 11 are typically used to reduce downward bias in ˆV clu [ˆ𝛃] due to fi nite G. Stata uses c ˆu g in Equation 11 rather than ˆu g , with

<!-- formula-not-decoded -->

In general c � G / (G - 1), though Section IIIB addresses an important exception when fi xed effects are directly estimated. Some other packages such as SAS use c = G / (G - 1), a simpler correction that is also used by Stata for extensions to nonlinear models. Either choice of c usually lessens, but does not fully eliminate, the usual downward bias in the CRVE. Other fi nite- cluster corrections are discussed in Section VI but there is no clear best correction.

### D. Feasible GLS

If errors are correlated within cluster, then in general OLS is ineffi cient and feasible GLS may be more effi cient.

Suppose we specify a model for Ω g = E[u g ′ u g | X g ] in Equation 9, such as withincluster equicorrelation. Then the GLS estimator is ( ′ X Ω-1 X)-1 ′ X Ω-1 y, where Ω = Diag[𝛀 g ]. Given a consistent estimate ˆΩ of Ω, the feasible GLS estimator of 𝛃 is

<!-- formula-not-decoded -->

The FGLS estimator is second- moment effi cient, with variance matrix

<!-- formula-not-decoded -->

under the strong assumption that the error variance Ω is correctly specifi ed.

Remarkably, the cluster- robust method of the previous section can be extended to FGLS. Essentially, OLS is the special case where Ω g = 𝛔2 I Ng . The cluster- robust estimate of the asymptotic variance matrix of the FGLS estimator is

<!-- formula-not-decoded -->

where ˆu g = y g - X g ˆ𝛃FGLS . This estimator requires that u g and u h are uncorrelated when g ≠ h, and that G → ∞, but permits E[u g ′ u g | X g ] ≠ Ω g . The approach of specifying a model for the error variances and then doing inference that guards against misspecifi cation of this model is especially popular in the biostatistics literature that calls Ω g a "working" variance matrix (see, for example, Liang and Zeger 1986).

There are many possible candidate models for Ω g , depending on the type of data being analyzed.

For individual- level data clustered by region, the example in Section IIB1, a common starting point model is the random effects (RE) model. The error in Model 4 is specifi ed to have two components:

<!-- formula-not-decoded -->

where 𝛂 g is a cluster- specifi c error or common shock that is assumed to be independent and identically distributed (iid) (0, 𝛔𝛂2 ), and 𝛆ig is an idiosyncratic error that is assumed to be iid (0, 𝛔𝛆2 ). Then V[u ig ] = 𝛔𝛂2 + 𝛔𝛆2 and Cov[u ig , u jg ] = 𝛔𝛂2 for i ≠ j. It follows that the intraclass correlation of the error 𝛒u = Cor[u ig , u jg ] = 𝛔𝛂2 / (𝛔𝛂2 + 𝛔𝛆2 ) so this model implies equicorrelated errors within cluster. Richer models that introduce heteroskedasticity include random coeffi cients models and hierarchical linear models.

For panel data, the example in Section IIB2, a range of time series models for u it may be used, including autoregressive and moving average error models. Analysis of within- cluster residual correlation patterns after OLS estimation can be helpful in selecting a model for Ω g .

Note that in all cases if cluster- specifi c fi xed effects are included as regressors and N g is small then bias- corrected FGLS should be used; see Section IIIC.

The effi ciency gains of FGLS need not be great. As an extreme example, with equicorrelated errors, balanced clusters, and all regressors invariant within cluster (x ig = x g ) the FGLS estimator equals the OLS estimator-and so there is no effi ciency gain to FGLS. With equicorrelated errors and general X, Scott and Holt (1982) provides an upper bound to the maximum proportionate effi ciency loss of OLS, compared to the variance of the FGLS estimator, of 1 / [1 + (4(1 - 𝛒u )[1 + (N max - 1)𝛒u ) / (N max ⋅ 𝛒u ) 2 ], N max = max{N 1 , ..., N G }. This upper bound is increasing in the error correlation 𝛒u and the maximum cluster size N max . For low 𝛒u , the maximal effi ciency gain can be low. For example, Scott and Holt (1982) notes that for 𝛒u = 0.05 and N max = 20 there is at most a 12 percent effi ciency loss of OLS compared to FGLS. With 𝛒u = 0.2 and N max = 100, the effi ciency loss could be as much as 86 percent, though this depends on the nature of X.

There is no clear guide to when FGLS may lead to considerable improvement in effi ciency, and the effi ciency gains can be modest. However, especially in models without cluster- specifi c fi xed effects, implementation of FGLS and use of Equation 15 to guard against misspecifi cation of Ω g is straightforward. And even modest effi ciency gains can be benefi cial. It is remarkable that current econometric practice with clustered errors ignores the potential effi ciency gains of FGLS.

### E. Implementation for OLS and FGLS

For regression software that provides a cluster- robust option, implementation of the CRVE for OLS simply requires defi ning for each observation a cluster identifi er variable that takes one of G distinct values according to the observation's cluster, and then passing this cluster identifi er to the estimation command's cluster- robust option. For example, if the cluster identifi er is id\_clu, then Stata OLS command regress y x becomes regress y x, vce(cluster id\_clu).

Wald hypothesis tests and confi dence intervals are then implemented in the usual way. In some cases, however, joint tests of several hypotheses and of overall statistical signifi cance may not be possible. The CRVE ˆV clu [ˆ𝛃] is guaranteed to be positive semidefi nite, so the estimated variance of the individual components of ˆ𝛃 are necessarily nonnegative. But ˆV clu [ˆ𝛃] is not necessarily positive defi nite, so it is possible that the variance matrix of linear combinations of the components of ˆ𝛃 is singular. The rank of ˆV clu [ˆ𝛃] equals the rank of ˆB defi ned in Equation 11. Because ˆB = ′ C C, where ′ C = [ ′ X 1 ˆu 1 $ ′ X G ˆu G ] is a K ⋅ G matrix, it follows that the rank of ˆB, and hence that of ˆV clu [ˆ𝛃], is at most the rank of C. Because ′ X 1 ˆu 1 +$+ ′ X G ˆu G = 0, the rank of C is at most the minimum of K and G - 1. Effectively, the rank of ˆV clu [ˆ𝛃] equals min(K, G - 1), though it can be less than this in some examples such as perfect collinearity of regressors and cluster- specifi c dummy regressors (see Section IIIB for the latter).

A common setting is to have a richly specifi ed model with thousands of observations in far fewer clusters, leading to more regressors than clusters. Then ˆV clu [ˆ𝛃] is rank- defi cient, so it will not be possible to perform an overall F test of the joint statistical signifi cance of all regressors. And in a log- wage regression with occupation dummies and clustering on state, we cannot test the joint statistical signifi cance of the occupation dummies if there are more occupations than states. But it is still okay to perform statistical inference on individual regression coeffi cients and to do joint tests on a limited number of restrictions (potentially as many as min(K, G - 1)).

Regression software usually also includes a panel data component. Panel commands may enable not only OLS with cluster- robust standard errors but also FGLS for some models of within- cluster error correlation with default (and possibly cluster- robust) standard errors. It is important to note that those panel data commands that do not explicitly use time- series methods-an example is FGLS with equicorrelation of errors within- cluster-can be applied more generally to other forms of clustered data, such as individual- level data with clustering on geographic region.

For example, in Stata fi rst give the command xtset id\_clu to let Stata know that the cluster- identifi er is variable id\_clu. Then the Stata command xtreg y x, pa corr(ind) vce(robust) yields OLS estimates with cluster- robust standard errors. Note that for Stata xt commands, option vce(robust) is generally interpreted as meaning cluster- robust; this is always the case from Version 12.1 on. The xt commands use standard normal critical values whereas command regress uses Student's T(G - 1) critical values; see Sections VI and VIIA for further discussion.

For FGLS estimation, the commands vary with the model for Ω g . For equicorrelated errors, a starting point for the example in Section IIB1, the FGLS estimator can be obtained using command xtreg y x, pa corr(exch) or command xtreg y x, re; slightly different estimates are obtained due to slightly different estimates of the equicorrelation. For FGLS estimation of hierarchical models that are richer than a random effects model, use Stata command mixed (Version 13) or xtmixed (earlier versions). For FGLS with panel data and time variable time, fi rst give the command xtset id\_clu time to let Stata know both the cluster- identifi er and time variable. A starting point for the example in Section IIB2 is an autoregressive error of order 1, estimated using command xtreg y x, pa corr(ar 1). Stata permits a wide range of possible models for serially correlated errors.

In all of these FGLS examples, the reported standard errors are the default ones that assume correct specifi cation of Ω g . Better practice is to add option vce(robust) for xtreg commands, or option vce(cluster id\_clu) for mixed commands, as this yields standard errors that are based on the cluster- robust variance defi ned in Equation 15.

### F. Cluster- Bootstrap Variance Matrix Estimate

Not all econometrics packages compute cluster- robust variance estimates, and even those that do may not do so for all estimators. In that case, one can use a pairs cluster bootstrap that, like the CRVE, gives a consistent estimate of V[ ˆ𝛃] when errors are clustered.

To implement this bootstrap, do the following steps B times: (1) form G clusters {(y 1 * , X 1 * ), ..., (y G * , X G * )} by resampling with replacement G times from the original sample of clusters, and (2) compute the estimate of 𝛃, denoted ˆ𝛃b in the b th bootstrap sample. Then, given the B estimates ˆ𝛃1 , ..., ˆ𝛃B , compute the variance of these

<!-- formula-not-decoded -->

where ˆ𝛃 = B-1𝚺b=1 B ˆ𝛃b , and B = 400 should be more than adequate in most settings. It is important that the resampling be done over entire clusters rather than over individual observations. Each bootstrap resample will have exactly G clusters, with some of the original clusters not appearing at all while others of the original clusters may be repeated in the resample two or more times. The terms "pairs" is used as (y g , X g ) are resampled as a pair. The term "nonparametric" is also used for this bootstrap. Some alternative bootstraps hold X g fi xed while resampling. For fi nite clusters, if ˆV clu [ˆ𝛃] uses c ˆu g in Equation 11 then for comparability ˆV clu;boot [ˆ𝛃] should be multiplied by the constant c defi ned in Equation 12. The pairs cluster bootstrap leads to a cluster- robust variance matrix for OLS with rank K even if K &gt; G.

An alternative resampling method that can be used is the leave- one- cluster- out jackknife. Then, letting ˆ𝛃g denote the estimator of 𝛃 when the g th cluster is deleted,

<!-- formula-not-decoded -->

where ˆ𝛃 = G -1𝚺g=1 G ˆ𝛃g . This older method can be viewed as an approximation to the bootstrap that does not work as well for nonlinear estimators. It is used less often than the bootstrap and has the same rank as the CRVE.

Unlike a percentile- t cluster bootstrap, presented later, the pairs cluster bootstrap and cluster jackknife variance matrix estimates are no better asymptotically than the CRVE so it is best and quickest to use the CRVE if it is available. But the CRVE is not always available, especially for estimators more complicated than OLS. In that case, one can instead use the pairs cluster bootstrap, though the end of Section VIC indicates potential pitfalls if there are few clusters, or even the cluster jackknife.

In Stata, the pairs cluster bootstrap for OLS without fi xed effects can be implemented in several equivalent ways including: regress y x, vce(boot, cluster(id\_clu) reps(400) seed(10101)); xtreg y x, pa corr(ind) vce(boot, reps(400) seed(10101)); and bootstrap, cluster(id\_clu) reps(400) seed(10101) : regress y x. The last variant can be used for estimation commands and user- written programs that do not have a vce(boot) option. We recommend 400 bootstrap iterations for published results and for replicability one should always set the seed.

For the jackknife the commands are instead, respectively, regress y x, vce(jack, cluster(id\_clu)); xtreg y x, pa corr(ind) vce(jack); and jackknife, cluster(id\_clu): regress y x. For Stata xt commands, options vce(boot) and vce(jack) are generally interpreted as meaning cluster bootstrap and cluster jackknife; always so from Stata 12.1 on.

## III. Cluster- Specifi c Fixed Effects

The cluster- specifi c fi xed effects (FE) model includes a separate intercept for each cluster, so

<!-- formula-not-decoded -->

where dh ig , the h th of G dummy variables, equals one if the ig th observation is in cluster h and equals zero otherwise.

There are several different ways to obtain the same cluster- specifi c fi xed effects estimator. The two most commonly used are the following. The least squares dummy variable (LSDV) estimator directly estimates the second line of Equation 17, with OLS regression of y ig on x ig and the G dummy variables d1 ig , . . . , dG ig , in which case the dummy variable coeffi cients ˆ𝛂 g = y g - ′ x g ˆ𝛃 where y g = N g-1𝚺i=1 G y ig and x g = N g-1𝚺i=1 G x ig . The within estimator, also called the fi xed effects estimator, estimates 𝛃 just by OLS regression in the within or mean- differenced model

<!-- formula-not-decoded -->

The main reason that empirical economists use the cluster- specifi c FE estimator is that it controls for a limited form of endogeneity of regressors. Suppose in Equation 17 that we view 𝛂 g + u ig as the error, and the regressors x ig are correlated with this error but only with the cluster- invariant component, that is, Cov[x ig , 𝛂 g ] ≠ 0 while Cov[x ig , u ig ] = 0. Then OLS and FGLS regression of y ig on x ig , as in Section II, leads to inconsistent estimation of 𝛃. Mean- differencing Equation 17 leads to the within Model 18 that has eliminated the problematic cluster- invariant error component 𝛂 g . The resulting FE estimator is consistent for 𝛃 if either G → ∞ or N g → ∞.

The cluster- robust variance matrix formula given in Section II carries over immediately to OLS estimation in the FE model, again assuming G → ∞.

In the remainder of this section, we consider some practicalities. First, including fi xed effects generally does not control for all the within- cluster correlation of the error and one should still use the CRVE. Second, when cluster sizes are small and degrees- of- freedom corrections are used, the CRVE should be computed by within rather than LSDV estimation. Third, FGLS estimators need to be bias- corrected when cluster sizes are small. Fourth, tests of fi xed versus random effects models should use a modifi ed version of the Hausman test.

### A. Do Fixed Effects Fully Control for Within- Cluster Correlation?

While cluster- specifi c effects will control for part of the within- cluster correlation of the error, in general they will not completely control for within- cluster error correlation (not to mention heteroskedasticity). So the CRVE should still be used. There are several ways to make this important point.

Suppose we have data on students in classrooms in schools. A natural model, a special case of a hierarchical model, is to suppose that there is both an unobserved school effect and, on top of that, an unobserved classroom effect. Letting i denote individual, s school, and c classroom, we have y isc = ′ x isc𝛃 + 𝛂s + 𝛅c + 𝛆isc . A regression with school- level fi xed effects (or random effects) will control for within- school correlation but not the additional within- classroom correlation.

Suppose we have a short panel (T fi xed, N → ∞) of uncorrelated individuals and estimate y it = ′ x it𝛃 + 𝛂i + u it . Then the error u it may be correlated over time (that is, within- cluster) due to omitted factors that evolve progressively over time. Inoue and Solon (2006) provides a test for this serial correlation. Cameron and Trivedi (2005, p. 710) presents an FE individual- level panel data log- earnings regressed on log- hours example with cluster- robust standard errors four times the default. Serial correlation in the error may be due to omitting lagged y as a regressor. When y i,t-1 is included as an additional regressor in the FE model, the Arellano- Bond estimator is used and, even with y i,t-1 included, the Arellano- Bond methodology requires that we fi rst test whether the remaining error u it is serially correlated.

Finally, suppose we have a single cross- section (or a single time series). This can be viewed as regression on a single cluster. Then in the model y i = 𝛂 + ′ x i𝛃 + u i (or y t = 𝛂 + ′ x t 𝛃 + u t ), the intercept is the cluster- specifi c fi xed effect. There are many reasons for why the error u i (or u t ) may be correlated in this regression.

### B. Cluster- Robust Variance Matrix with Fixed Effects

Since inclusion of cluster- specifi c fi xed effects may not fully control for cluster correlation (and/or heteroskedasticity), default standard errors that assume u ig to be iid may be invalid. So one should use cluster- robust standard errors.

Arellano (1987) showed that ˆV clu [ˆ𝛃] defi ned in Equations 10 and 11 remains valid for the within estimator that controls for inclusion of G cluster- specifi c fi xed effects, provided G → ∞ and N g is small. If instead one obtains the LSDV estimator, the CRVE formula gives the same CRVE for ˆ𝛃 as that for the within estimator, with the important proviso that the same degrees- of- freedom adjustment must be used-see below. The fi xed effects estimates ˆ𝛂 g obtained for the LSDV estimator are essentially based only on N g observations, so ˆV[ ˆ𝛂 g ] is inconsistent for V[ ˆ𝛂 g ], just as ˆ𝛂 g is inconsistent for 𝛂 g .

Hansen (2007a, p. 600) shows that this CRVE can also be used if additionally N g → ∞, for both the case where within- cluster correlation is always present (for example, for many individuals in each village) and for the case where within- cluster correlation eventually disappears (for example, for panel data where time series correlation disappears for observations far apart in time). The rates of convergence are G in the fi rst case and GN g in the second case but the same asymptotic variance matrix is obtained in either case. Kézdi (2004) analyzed the CRVE in FE models for a range of values of G and N g .

It is important to note that, while LSDV and within estimation lead to identical estimates of 𝛃, they can yield different standard errors due to different fi nite sample degrees- of- freedom correction.

It is well known that if default standard errors are used, that is, it is assumed that u ig in Equation 17 is iid, then one can safely use standard errors after LSDV estimation as this correctly views the number of parameters as G + K rather than K. If instead the within estimator is used, however, manual OLS estimation of Equation 18 will mistakenly view the number of parameters to equal K rather than G + K. (Built- in panel estimation commands for the within estimator-that is, a fi xed effects commandshould remain okay to use because they should be programmed to use G + K in calculating the standard errors.)

It is not well known that if cluster- robust standard errors are used, and cluster sizes are small, then inference should be based on the within estimator standard errors. We thank Arindrajit Dube and Jason Lindo for bringing this issue to our attention. Within and LSDV estimation lead to the same cluster- robust standard errors if we apply Formula 11 to the respective regressions, or if we multiply this estimate by c = G / (G - 1). Differences arise, however, if we multiply by the small- sample correction c given in Equation12. Within estimation sets c = [G / (G - 1)] / [(N - 1) / (N - K + 1)] since there are only (K - 1) regressors-the within model is estimated without an intercept. LSDV estimation uses c = [G / (G - 1)] / [(N - 1) / (N - G - K + 1)] since the G cluster dummies are also included as regressors. For balanced clusters with N g = N * and G large relative to K, c � 1 for within- estimation and c � N * / (N * - 1) for LSDV estimation. Suppose there are only two observations per cluster, due to only two individuals per household or two time periods in a panel setting, so N g = N * = 2. Then c � 2 / (2 - 1) = 2 for LSDV estimation, leading to CRVE that is twice that from within estimation. Within estimation leads to the correct fi nite- sample correction.

In Stata, the within command xtreg y x, fe vce(robust) gives the desired CRVE. The alternative LSDV commands regress y x i.id\_clu, vce(cluster id\_clu) and, equivalently, regress y x, absorb(id\_clu) vce(cluster id\_clu) use the wrong degrees- of- freedom correction. If a CRVE is needed, then use xtreg. If there is reason to instead use regress i.id, then the cluster- robust standard errors should be multiplied by the square root of [N - (K - 1)] / [N - G - (K - 1)], especially if N g is small.

The inclusion of cluster- specifi c dummy variables increases the dimension of the CRVE but does not lead to a corresponding increase in its rank. To see this, stack the dummy variable dh ig for cluster g into the N g ⋅ 1 vector dh g . Then d ′ h g ˆu g = 0, by the OLS normal equations, leading to the rank of ˆV clu [ˆ𝛃] falling by one for each clusterspecifi c effect. If there are k regressors varying within cluster and G - 1 dummies then, even though there are K + G - 1 parameters 𝛃, the rank of ˆV clu [ˆ𝛃] is only the minimum of K and G - 1. And a test that 𝛂1 , ..., 𝛂G are jointly statistically signifi cant is a test of G - 1 restrictions (since the intercept or one of the fi xed effects needs to be dropped). So even if the cluster- specifi c fi xed effects are consistently estimated (that is, if N g → ∞), it is not possible to perform this test if K &lt; G - 1, which is often the case.

If cluster- specifi c effects are present, then the pairs cluster bootstrap must be adapted to account for the following complication. Suppose Cluster 3 appears twice in a bootstrap resample. Then if clusters in the bootstrap resample are identifi ed from the original cluster- identifi er, the two occurrences of Cluster 3 will be incorrectly treated as one large cluster rather than two distinct clusters.

In Stata, the bootstrap option idcluster ensures that distinct identifi ers are used in each bootstrap resample. Examples are regress y x i.id\_clu, vce(boot, cluster(id\_clu) idcluster(newid) reps(400) seed(10101)) and, more simply, xtreg y x, fe vce(boot, reps(400) seed(10101)), as in this latter case Stata automatically accounts for this complication.

### C. Feasible GLS with Fixed Effects

When cluster- specifi c fi xed effects are present, more effi cient FGLS estimation can become more complicated. In particular, if asymptotic theory relies on G → ∞ with N g fi xed, the 𝛂 g cannot be consistently estimated. The within estimator of 𝛃 is nonetheless consistent, as 𝛂 g disappears in the mean- differenced model. But the resulting residuals ˆu ig are contaminated because they depend on both ˆ𝛃 and ˆ𝛂 g , and these residuals will be used to form a FGLS estimator. This leads to bias in the FGLS estimator so one needs to use bias- corrected FGLS unless N g → ∞. The correction method varies with the model for Ω g = V[u g ], and currently there are no Stata user- written commands to implement these methods.

For panel data, a commonly used model specifi es an AR(p) model for the errors u ig in Equation 17. If fi xed effects are present, then there is a bias (of order N g-1 ) in estimation of the AR(p) coeffi cients. Hansen (2007b) obtains bias- corrected estimates of the AR(p) coeffi cients and uses these in FGLS estimation. Hansen (2007b) in simulations shows considerable effi ciency gains in bias- corrected FGLS compared to OLS.

Brewer, Crossley, and Joyce (2013) considers a DiD model with individual- level U.S. panel data with N = 750,127, T = 30, and a placebo state- level law, so clustering is on state with G = 50. It fi nds that bias- corrected FGLS for AR(2) errors, using the Hansen (2007b) correction, leads to higher power than FE estimation. In its example, ignoring the bias correction does not change results much, perhaps because T = 30 is reasonably large.

For balanced clusters with Ω g the same for all g, say Ω g = Ω * , and for N g small, then the FGLS estimator in Equation 13 can be used without need to specify a model for Ω * . Instead we can let ˆΩ * have ij th entry G -1𝚺g=1 G ˆu ig ˆu jg , where ˆu ig are the residuals from initial OLS estimation. These assumptions may be reasonable for a balanced panel. Two complications can arise. First, even without fi xed effects there may be many offdiagonal elements to estimate and this number can be large relative to the number of observations. Second, the fi xed effects lead to bias in estimating the off- diagonal covariances. Hausman and Kuersteiner (2008) presents fi xes for both complications.

### D. Testing the Need for Fixed Effects

FE estimation is often accompanied by a loss of precision in estimation, as only within- cluster variation is used (recall we regress (y ig - y g ) on (x ig - x g )). Furthermore, the coeffi cient of a cluster- invariant regressor is not identifi ed because then x ig - x g = 0. Thus, it is standard to test whether it is suffi cient to estimate by OLS or FGLS, without cluster- specifi c fi xed effects.

The usual test is a Hausman test based on the difference between the FE estimator, ˆ𝛃FE , and the RE estimator, ˆ𝛃RE . Let 𝛃1 denote a subcomponent of 𝛃, possibly just the coeffi cient of a single regressor of key interest; at most, 𝛃1 contains the coeffi cients of all regressors that are not invariant within cluster or, in the case of panel data, that are not aggregate time effects that take the same value for each individual. The chisquared distributed test statistic is

<!-- formula-not-decoded -->

where ˆV is a consistent estimate of V[ ˆ𝛃1;FE - ˆ𝛃1;RE ].

Many studies use the standard form of the Hausman test. This obtains ˆV under the strong assumption that ˆ𝛃RE is fully effi cient under the null hypothesis. This requires the unreasonably strong assumptions that 𝛂 g and 𝛆ig in Equation 16 are iid, requiring that neither 𝛂 g nor 𝛆ig is heteroskedastic and that 𝛆ig has no within- cluster correlation. As already noted, these assumptions are likely to fail and one should not use default standard errors. Instead, a CRVE should be used. For similar reasons, the standard form of the Hausman test should not be used.

Wooldridge (2010, p. 332) instead proposes implementing a cluster- robust version of the Hausman test by the following OLS regression

<!-- formula-not-decoded -->

where w g denotes the subcomponent of x ig that varies within cluster and w g = N g-1𝚺i=1 G w ig . If H 0 : 𝛄 = 0 is rejected using a Wald test based on a cluster- robust estimate of the variance matrix, then the fi xed effects model is necessary. The Stata user- written command xtoverid, due to Schaffer and Stillman (2010), implements this test.

An alternative is to use the pairs cluster bootstrap to obtain ˆV, in each resample obtaining ˆ𝛃1;FE and ˆ𝛃1;RE , leading to B resample estimates of ( ˆ𝛃1;FE - ˆ𝛃1;RE ). We are unaware of studies comparing these two cluster- robust versions of the Hausman test.

## IV. What to Cluster Over?

It is not always clear what to cluster over-that is, how to defi ne the clusters-and there may even be more than one way to cluster.

Before providing some guidance, we note that it is possible for cluster- robust errors to actually be smaller than default standard errors. First, in some rare cases errors may be negatively correlated, most likely when N g = 2, in which case Equation 6 predicts a reduction in the standard error. Second, cluster- robust is also heteroskedasticrobust and White heteroskedastic- robust standard errors in practice are sometimes larger and sometimes smaller than the default. Third, if clustering has a modest effect so cluster- robust and default standard errors are similar in expectation, then cluster- robust may be smaller due to noise. In cases where the cluster- robust standard errors are smaller, they are usually not much smaller than the default, whereas in other applications they can be much, much larger.

### A. Factors Determining What to Cluster Over

There are two guiding principles that determine what to cluster over.

Second, ˆV clu [ˆ𝛃] is an average of G terms that gets closer to V[ ˆ𝛃] only as G gets large. If we defi ne very large clusters, so that there are very few clusters to average over in Equation 11, then the resulting ˆV clu [ˆ𝛃] can be a very poor estimate of V[ˆ𝛃]. This complication, and discussion of how few is "few," is the subject of Section VI.

First, given V[ ˆ𝛃] defi ned in Equations 7 and 9, whenever there is reason to believe that both the regressors and the errors might be correlated within cluster, we should think about clustering defi ned in a broad enough way to account for that clustering. Going the other way, if we think that either the regressors or the errors are likely to be uncorrelated within a potential group, then there is no need to cluster within that group.

These two principles mirror the bias- variance tradeoff that is common in many estimation problems-larger and fewer clusters have less bias but more variability. There is no general solution to this tradeoff, and there is no formal test of the level at which to cluster. The consensus is to be conservative and avoid bias and to use bigger and more aggregate clusters when possible, up to and including the point at which there is concern about having too few clusters.

For example, suppose your data set included individuals within counties within states, and you were considering whether to cluster at the county level or the state level. We have been inclined to recommend clustering at the state level. If there was within- state cross- county correlation of the regressors and errors, then ignoring this correlation (for example, by clustering at the county level) would lead to incorrect inference. In practice, researchers often cluster at progressively higher (that is, broader) levels and stop clustering when there is relatively little change in the standard errors. This seems to be a reasonable approach.

There are settings where one may not need to use cluster- robust standard errors. We outline several though note that in all these cases it is always possible to still obtain cluster- robust standard errors and contrast them to default standard errors. If there is an appreciable difference, then use cluster- robust standard errors.

If a key regressor is randomly assigned within clusters, or is as good as randomly assigned, then the within- cluster correlation of the regressor is likely to be zero. Thus, there is no need to cluster standard errors even if the model's errors are clustered. In this setting, if there are additionally control variables of interest, and if these are not randomly assigned within cluster, then we may wish to cluster our standard errors for the sake of correct inference on the control variables.

If the model includes cluster- specifi c fi xed effects, and we believe that within- cluster correlation of errors is solely driven by a common shock process, then we may not be worried about clustering. The fi xed effects will absorb away the common shock, and the remaining errors will have zero within- cluster correlation. More generally, control variables may absorb systematic within- cluster correlation. For example, in a state- year panel setting, control variables may capture the state- specifi c business cycle.

However, as already noted in Section IIIA, the within- cluster correlation is usually not fully eliminated. And even if it is eliminated, the errors may still be heteroskedastic. Stock and Watson (2008) shows that, surprisingly, applying the usual White (1980) heteroskedastic- consistent variance matrix estimate to the FE estimator leads to inconsistent estimation of V[ˆ𝛃] if N g is small (though it is correct if N g = 2). It derives a bias- corrected formula for heteroskedastic- robust standard errors. Alternatively, and more simply, the CRVE is consistent for V[ˆ𝛃] even if the errors are only heteroskedastic, though this estimator of V[ˆ𝛃] is more variable.

Finally, as already noted in Section IID, we can always build a parametric model of the correlation structure of the errors and estimate by FGLS. If we believe that this parametric model captures the salient features of the error correlations, then default FGLS standard errors can be used.

### B. Clustering Due to Survey Design

Clustering routinely arises due to the sampling methods used in complex surveys. Rather than randomly draw individuals from the entire population, costs are reduced by sampling only a randomly selected subset of primary sampling units (such as a geographic area), followed by random selection, or stratifi ed selection, of people within the chosen primary sampling units.

The survey methods literature uses methods to control for clustering that predate the cluster- robust approach of this paper. The loss of estimator precision due to clustered sampling is called the design effect: "The design effect or Deff is the ratio of the actual variance of a sample to the variance of a simple random sample of the same number of elements" (Kish 1965, p. 258). Kish and Frankel (1974) gives the variance infl ation formula Equation 6 in the nonregression case of estimation of the mean. Pfeffermann and Nathan (1981) considers the more general regression case. The CRVE is called the linearization formula, and the common use of G - 1 as the degrees of freedom used in hypothesis testing comes from the survey methods literature; see Shah, Holt, and Folsom (1977), which predates the econometrics literature.

Applied economists routinely use data from complex surveys, controlling for clustering by using a cluster- robust variance matrix estimate. At the minimum, one should cluster at the level of the primary sampling unit though often there is reason to cluster at a broader level, such as clustering on state if regressors and errors are correlated within state.

The survey methods literature additionally controls for two other features of survey data-weighting and stratifi cation. These methods are well- established and are incorporated in specialized software as well as in some broad- based packages such as Stata. Bhattacharya (2005) provides a comprehensive treatment in a GMM framework.

If sample weights are provided, then it is common to perform weighted least squares. Then the CRVE for ˆ𝛃WLS = ( ′ X WX)-1 ′ X Wy is that given in Equation 15 with ˆΩ g-1 replaced by W g . The need to weight can be ignored if stratifi cation is on only the exogenous regressors and we assume correct specifi cation of the model so that in our sample E[y|X] = X𝛃. In that special case, both weighted and unweighted estimators are consistent, and weighted OLS actually may be less effi cient if, for example, model errors are iid; see, for example, Solon, Haider, and Wooldridge (2013). Another situation in which to use weighted least squares, unrelated to complex surveys, is when data for the ig th observation is obtained by in turn averaging N ig observations and N ig varies.

Stratifi cation of the sample can enable more precise statistical inference. These gains can be benefi cial in the nonregression case, such as estimating the monthly national unemployment rate. The gains can become much smaller once regressors are included because these can partially control for stratifi cation; see, for example, the application in Bhattacharya (2005). Econometrics applications therefore usually do not adjust standard errors for stratifi cation, leading to conservative inference due to some relatively small overestimation of the standard errors.

## V. Multiway Clustering

The discussion to date has presumed that if there is more than one potential way to cluster, these ways are nested in each other, such as households within states. But when clusters are nonnested, traditional cluster- robust inference can only deal with one of the dimensions.

In some applications it is possible to include suffi cient regressors to eliminate concern about error correlation in all but one dimension, and then do cluster- robust inference for that remaining dimension. A leading example is that in a state- year panel there may be clustering both within years and within states. If the within- year clustering is due to shocks that are the same across all observations in a given year, then including year fi xed effects as regressors will absorb within- year clustering, and inference then need only control for clustering on state.

When this approach is not applicable, the one- way cluster robust variance can be extended to multiway clustering. Before discussing this topic, we highlight one error that we fi nd some practitioners make, which is to cluster at the intersection of the two groupings. In the preceding example, some might be tempted to cluster at the state- year level. A Stata example is to use the command regress y x, vce(cluster id\_styr) where id\_styr is a state- year identifi er. This will be very inadequate because it imposes the restriction that observations are independent if they are in the same state but in different years. Indeed, if the data is aggregated at the state- year level, there is only one observation at the state- year level, so this is identical to using heteroskedastic- robust standard errors-that is, not clustering at all. This point was highlighted by Bertrand, Dufl o, and Mullainathan (2004), which advocated clustering on the state.

### A. Multiway Cluster- Robust Variance Matrix Estimate

The cluster- robust estimate of V[ˆ𝛃] defi ned in Equations 10 and 11 can be generalized to clustering in multiple dimensions. In a change of notation, suppress the subscript for cluster and more simply denote the model for an individual observation as

<!-- formula-not-decoded -->

Regular one- way clustering is based on the assumption that E[u i u j |x i , x j ] = 0, unless observations i and j are in the same cluster. Then Equation 11 sets ˆB = 𝚺i=1 N 𝚺 j=1 N x i ′ x j ˆu i ˆu j 1 [i, j in same cluster], where ˆu i = y i - ′ x i ˆ𝛃. In multiway clustering, the key assumption is that E[u i u j |x i , x j ] = 0, unless observations i and j share any cluster dimension. Then the multiway cluster robust estimate of V[ˆ𝛃] replaces Equation 11 with

<!-- formula-not-decoded -->

This method relies on asymptotics that are in the number of clusters of the dimension with the fewest number of clusters. This method is thus most appropriate when each dimension has many clusters.

Theory for two- way cluster robust estimates of the variance matrix is presented in Cameron, Gelbach, and Miller (2006, 2011), Miglioretti and Heagerty (2006), and Thompson (2006, 2011). See also empirical panel data applications by Acemoglu and Pischke (2003), which clustered at individual level and at region⋅time level, and by Petersen (2009), which clustered at fi rm level and at year level. Cameron, Gelbach, and Miller (2011) presents an extension to multiway clustering. Like one- way cluster- robust, the method can be applied to estimators other than OLS.

For two- way clustering, this robust variance estimator is easy to implement given software that computes the usual one- way cluster- robust estimate. First, obtain three different cluster- robust "variance" matrices for the estimator by one- way clustering in, respectively, the fi rst dimension, the second dimension, and by the intersection of the fi rst and second dimensions. Then add the fi rst two variance matrices and, to account for double- counting, subtract the third. Thus

<!-- formula-not-decoded -->

where the three component variance estimates are computed using Equations 10 and 11 for the three different ways of clustering.

We spell this out in a step- by- step fashion.

- (1) Identify your two ways of clustering. Make sure you have a variable that identifi es each way of clustering. Also create a variable that identifi es unique "group 1 by group 2" combinations. For example, suppose you have individual- level data spanning many U.S. states and many years, and you want to cluster on state and on year. You will need a variable for state (for example, California), a variable for year (for example, 1990), and a variable for state- by- year (California and 1990).
- (2) Estimate your model, clustering on "group 1." For example, regress y on x, clustering on state. Save the variance matrix as ˆV 1 .
- (3) Estimate your model, clustering on "group 2." For example, regress y on x, clustering on year. Save the variance matrix as ˆV 2 .
- (4) Estimate your model, clustering on "group 1 by group 2." For example, regress y on x, clustering on state- by- year. Save the variance matrix as ˆV 1∩2 .
- (5) Create a new variance matrix ˆV 2way = ˆV 1 + ˆV 2 - ˆV 1∩2 . This is your new twoway cluster robust variance matrix for ˆ𝛃.
- (6) Standard errors are the square root of the diagonal elements of this matrix.

If you are interested in only one coeffi cient, you can also just focus on saving the standard error for this coeffi cient in Steps 2-4 above, and then create se 2way = se 1 2 + se 2 2 - se 1∩2 2 .

In taking these steps, you should watch out for some potential pitfalls. With perfectly multicollinear regressors such as inclusion of dummy variables-some of which are redundant-a statistical package may automatically drop one or more variables to ensure a nonsingular set of regressors. If the package happens to drop different sets of variables in Steps 2, 3, and 4, then the resulting ˆVs will not be comparable, and adding them together in Step 5 will give a nonsense result. To prevent this issue, manually inspect the estimation results in Steps 2, 3, and 4 to ensure that each step has the same set of regressors, the same number of observations, etc. The only things that should be different are the reported standard errors and the reported number of clusters.

### B. Implementation

Unlike the standard one- way cluster case, ˆV 2way [ˆ𝛃] is not guaranteed to be positive semidefi nite, so it is possible that it may compute negative variances. In some applications with fi xed effects, ˆV[ ˆ𝛃] may be non positive- defi nite, but the subcomponent of ˆV[ ˆ𝛃] associated with the regressors of interest may be positive- defi nite. This may lead to an error message, even though inference is appropriate for the parameters of interest. Our informal observation is that this issue is most likely to arise when clustering is done over the same groups as the fi xed effects. Few clusters in one or more dimensions can also lead to ˆV 2way [ˆ𝛃] being a nonpositive- semidefi nite matrix. Cameron, Gelbach, and Miller (2011) presents an eigendecomposition technique used in the time series HAC literature that zeroes out negative eigenvalues in ˆV 2way [ˆ𝛃] to produce a positive semidefi nite variance matrix estimate.

The Stata user- written command cmgreg, available at the authors' websites, implements multiway clustering for the OLS estimator with, if needed, the negative eigenvalue adjustment. The Stata add- on command ivreg2, due to Baum, Schaffer, and Stillman (2007), implements two- way clustering for OLS, IV and linear GMM estimation. Other researchers have also posted code, available from searching the Web.

Cameron, Gelbach, and Miller (2011) applies the two- way method to data from Hersch (1998) that examines the relationship between individual wages and injury risk measured separately at the industry level and the occupation level. The log- wage for 5,960 individuals is regressed on these two injury risk measures, with standard errors obtained by two- way clustering on 211 industries and 387 occupations. In that case, two- way clustering leads to only a modest change in the standard error of the industry job risk coeffi cient compared to the standard error with one- way clustering on industry. Because industry job risk is perfectly correlated within industry, by Result 6 we need to cluster on industry if there is any within- industry error correlation. By similar logic, the additional need to cluster on occupation depends on the within- occupation correlation of job industry risk, and this correlation need not be high. For the occupation job risk coeffi cient, the two- way and one- way cluster (on occupation) standard errors are similar. Despite the modest difference in this example, two- way clustering avoids the need to report standard errors for one coeffi cient clustering in one way and for the second coeffi cient clustering in the second way.

Cameron, Gelbach, and Miller (2011) also applies the two- way cluster- robust method to data on volume of trade between 98 countries with 3,262 unique country pairs. In that case, two- way clustering on each of the countries in the country pair leads to standard errors that are 36 percent larger than one- way clustering and 230 percent more than heteroskedastic- robust standard errors. Cameron and Miller (2012) studies such dyadic data in further detail. It notes that two- way clustering does not pick up all the potential correlations in the data. Instead, more general cluster- robust methods, including one proposed by Fafchamps and Gubert (2007), should be used.

### C. Feasible GLS

Similar to one- way clustering, FGLS is more effi cient than OLS, provided an appropriate model for 𝛀 = E[u ′ u |X] is specifi ed and is consistently estimated.

The random effects model can be extended to multiway clustering. For individual i in clusters g and h, the two- way random effects model specifi es

<!-- formula-not-decoded -->

where the errors 𝛂 g , 𝛅h , and 𝛆igh are each assumed to be iid distributed with mean 0. For example, Moulton (1986) considered clustering due to grouping of regressors (schooling, age, and weeks worked) in a log earnings regression, and estimated a model with common random shock for each year of schooling, for each year of age, and for each number of weeks worked.

The two- way random effects model can be estimated using standard software for (nested) hierarchical linear models. See, for example, Cameron and Trivedi (2009, Chapter 9.5.7) for Stata command xtmixed (command mixed from Version 13 on). For estimation of a many- way random effects model, see Davis (2002), which modeled fi lm attendance data clustered by fi lm, theater, and time.

The default standard errors after FGLS estimation require that Ω is correctly specifi ed. For two- way and multiway random effects models, FGLS estimation entails transforming the data in such a way that there is no obvious method for computing a variance matrix estimate that is robust to misspecifi cation of Ω. Instead, if there is concern about misspecifi cation of Ω, then one needs to consider FGLS with richer models for Ω and assume that these are correctly specifi ed-see Rabe- Hesketh and Skrondal (2012) for richer hierarchical models in Stata-or do less effi cient OLS with two- way cluster- robust standard errors.

### D. Spatial Correlation

Cluster- robust variance matrix estimates are closely related to spatial- robust variance matrix estimates.

In general, for Model 19, ˆB in Equation 20 has the form

<!-- formula-not-decoded -->

where w(i, j) are weights. For cluster- robust inference, these weights are either one (cluster in common) or zero (no cluster in common). But the weights can also decay from one to zero, as in the case of the HAC variance matrix estimate for time series where w(i, j) decays to zero as i - j increases.

For spatial data, it is assumed that model errors become less correlated as the spatial distance between observations grows. For example, with state- level data the assumption that model errors are uncorrelated across states may be relaxed to allow correlation that decays to zero as the distance between states gets large. Conley (1999) provides conditions under which Equations 10 and 22 provide a robust variance matrix estimate for the OLS estimator, where the weights w(i, j) decay with the spatial distance. The estimate (which Conley also generalizes to GMM models) is often called a spatial- HAC estimate rather than spatial- robust, as proofs use mixing conditions (to ensure decay of dependence) as observations grow apart in distance. These conditions are not applicable to clustering due to common shocks, which leads to the clusterrobust estimator with independence of observations across clusters.

Driscoll and Kraay (1998) considers panel data with T time periods and N individuals, with errors potentially correlated across individuals (and no spatial dampening), though this correlation across individuals disappears for observations that are more than m time periods apart. Let it denote the typical observation. The Driscoll- Kraay spatial correlation consistent (SCC) variance matrix estimate can be shown to use weight w(it, js) = 1 - d(it, js) / (m + 1) in Equation 22, where the summation is now over i, j, s, and t, and d(it, js) = t - s if t - s ≤ m and d(it, js) = 0 otherwise. This method requires that the number of time periods T → ∞, so is not suitable for short panels while N may be fi xed or N → ∞. The Stata add- on command xtscc, due to Hoechle (2007), implements this variance estimator.

An estimator proposed by Thompson (2006) allows for across- cluster (in its example fi rm) correlation for observations close in time in addition to within- cluster correlation at any time separation. The Thompson estimator can be thought of as using w(it, js) = 1[i, j share a fi rm, or d(it, js) ≤ m]. Foote (2007) contrasts the two- way cluster- robust and these other variance matrix estimators in the context of a macroeconomics example. Petersen (2009) contrasts various methods for panel data on fi - nancial fi rms where there is concern about both within fi rm correlation (over time) and across fi rm correlation due to common shocks.

Barrios et al. (2012) considers state- year panel data on individuals in states over years with state- level treatment and outcome (earnings) that is correlated spatially across states. This spatial correlation can be ignored if the state- level treatment is randomly assigned. But if the treatment is correlated over states (for example, adjacent states may be more likely to have similar minimum wage laws) then one can no longer use standard errors clustered at the state level. Instead, one should additionally allow for spatial correlation of errors across states. The authors additionally contrast traditional model- based inference with randomization inference.

In practice, data can have cluster, spatial, and time series aspects, leading to hybrids of cluster- robust, spatial- HAC, and time- series HAC estimators. Furthermore, it may be possible to parameterize some of the error correlation. For example, for a time series AR(1) error it may be preferable to use ˆE[u t u s ] based on an AR(1) model rather than w(t, s) ˆu t ˆu s . To date, empirical practice has not commonly modeled these combined types of error correlations. This may become more common in the future.

## VI. Few Clusters

We return to one- way clustering and focus on the Wald "t- statistic"

<!-- formula-not-decoded -->

where 𝛃 is one element in the parameter vector 𝛃, and the standard error sˆ𝛃 is the square root of the appropriate diagonal entry in ˆV clu [ˆ𝛃]. If G → ∞ then w ∼ N[0,1] under H 0 : 𝛃 = 𝛃0 . For fi nite G, the distribution of w is unknown even with normal errors. It is common to use the T distribution with G - 1 degrees of freedom.

It is not unusual for the number of clusters G to be quite small. Despite few clusters, ˆ𝛃 may still be a reasonably precise estimate of 𝛃 if there are many observations per cluster. But with small G, the asymptotics have not kicked in. Then ˆV clu [ˆ𝛃] can be downward- biased.

One should at a minimum use T(G - 1) critical values and ˆV clu [ˆ𝛃] defi ned in Equations 10 and 11 with residuals scaled by c where c is defi ned in Equation 12 or c = G / (G - 1). Most packages rescale the residuals-Stata uses the fi rst choice of c and SAS the second. The use of T(G - 1) critical values is less common. Stata uses the T(G - 1) distribution after command regress y x, vce(cluster). But the alternative command xtreg y x, vce(robust) instead uses standard normal critical values.

Even with both of these adjustments, Wald tests generally overreject. The extent of overrejection depends on both how few clusters there are and the particular data and model used. In some cases the overrejection is mild, in others cases a test with nominal size 0.05 may have true test size of 0.10.

The next subsection outlines the basic problem and discusses how few is "few" clusters. The subsequent three subsections present three approaches to fi nite- cluster correctionbias- corrected variance, bootstrap with asymptotic refi nement, and use of the T distribution with adjusted degrees- of- freedom. The fi nal subsection considers special cases.

### A. The Basic Problems with Few Clusters

There are two main problems with few clusters. First, OLS leads to "overfi tting," with estimated residuals systematically too close to zero compared to the true error terms. This leads to a downward- biased cluster- robust variance matrix estimate. The second problem is that even with bias- correction the use of fi tted residuals to form the estimate ˆB of B leads to overrejection (and confi dence intervals that are too narrow) if the critical values are from the standard normal or even the T(G - 1) distribution.

For the linear regression model with independent homoskedastic normally distributed errors, similar problems are easily controlled. An unbiased variance matrix is obtained by estimating the error variance 𝛔2 by s 2 = ˆ′ u ˆu / (N - K) rather than ˆ′ u ˆu / N. This is the "fi x" in the OLS setting for the fi rst problem. The analogue to the second problem is that the N[0,1] distribution is a poor approximation to the true distribution of the Wald statistic. In the iid case, the Wald statistic w can be shown to be exactly T(N - K) distributed. For nonnormal homoskedastic errors, the T(N - K) is still felt to provide a good approximation provided N is not too small. Both of these problems arise in the clustered setting albeit with more complicated manifestations and fi xes.

For independent heteroskedastic normally distributed errors there are no exact results. MacKinnon and White (1985) considers several adjustments to the heteroskedasticconsistent variance estimate of White (1980) including one called HC2 that is unbiased in the special case that errors are homoskedastic. Unfortunately, if errors are actually heteroskedastic, as expected, the HC2 estimate is no longer unbiased for V[ˆ𝛃]-an unbiased estimator depends on the unknown pattern of heteroskedasticity and on the design matrix X. And there is no way to obtain an exact T distribution result for w even if errors are normally distributed. Other proposed solutions for testing and forming confi dence intervals include using a T distribution with data- determined degrees of freedom and using a bootstrap with asymptotic refi nement.

In the following subsections, we consider extensions of these various adjustments to the clustered case where the problems can become even more pronounced.

Before proceeding, we note that there is no specifi c point at which we need to worry about few clusters. Instead, "more is better." Current consensus appears to be that G = 50 is enough for state- year panel data. In particular, Bertrand, Dufl o, and Mullainathan (2004, Table 8) fi nds in its simulations that for a policy dummy variable with high within- cluster correlation, a Wald test based on the standard CRVE with critical value of 1.96 had rejection rates of 0.063, 0.058, 0.080, and 0.115 for number of states (G) equal to, respectively, 50, 20, 10, and 6. The simulations of Cameron, Gelbach, and Miller (2008, Table 3), based on a quite different data generating process but again with standard CRVE and critical value of 1.96, had rejection rates of 0.068, 0.081, 0.118, and 0.208 for G equal to, respectively, 30, 20, 10, and 5. In both cases, the rejection rates would also exceed 0.05 if the critical value was from the T(G - 1) distribution.

The preceding results are for balanced clusters. Cameron, Gelbach, and Miller (2008, Table 4, Column 8) considers unbalanced clusters when G = 10. The rejection rate with unbalanced clusters, half of size N g = 10 and half of size 50, is 0.183, appreciably worse than rejection rates of 0.126 and 0.115 for balanced clusters of sizes, respectively, 10 and 100. Recent papers by Carter, Schnepel, and Steigerwald (2013) and Imbens and Kolesar (2012) provide theory that also indicates that the effective number of clusters is reduced when N g varies across clusters; see also the simulations in MacKinnon and Webb (2013). Similar issues may also arise if the clusters are balanced, but estimation is by weighted LS that places different weights on different clusters. Cheng and Hoekstra (2013) documents that weighting can result in overrejection in the panel DiD setting of Bertrand, Dufl o, and Mullainathan (2004).

To repeat a key message, there is no clear- cut defi nition of "few." Depending on the situation, "few" may range from less than 20 clusters to less than 50 clusters in the balanced case and even more clusters in the unbalanced case.

### B. Solution 1: Bias- Corrected Cluster- Robust Variance Matrix

A weakness of the standard CRVE with residual ˆu g is that it is biased for V clu [ˆ𝛃], since E[ ˆu g ˆ′ u g ] ≠ E[u g ′ u g ]. The bias depends on the form of Ω g but will usually be downward. Several corrected residuals �u g to use in place of ˆu g in Equation 11 have been proposed. The simplest, already mentioned, is to use �u g = G / (G - 1) ˆu g or �u g = c ˆu g where c is defi ned in Equation 12. One should at least use either of these corrections.

Bell and McCaffrey (2002) uses

<!-- formula-not-decoded -->

where H gg = X g ( ′ X X)-1 ′ X g . This transformed residual leads to unbiased CRVE in the special case that E[u g ′ u g ] = 𝛔2 I. This is a cluster generalization of the HC2 variance estimate of MacKinnon and White (1985), so we refer to it as the CR2VE.

Bell and McCaffrey (2002) also uses

<!-- formula-not-decoded -->

This transformed residual leads to CRVE that can be shown to equal the delete- onecluster jackknife estimate of the variance of the OLS estimator. This jackknife correction leads to upward- biased CRVE if in fact E[u g ′ u g ] = 𝛔2 I. This is a cluster generalization of the HC3 variance estimate of MacKinnon and White (1985), so we refer to it as the CR3VE.

Angrist and Pischke (2009, Chapter 8) and Cameron, Gelbach, and Miller (2008) provide a more extensive discussion and cite more of the relevant literature. This literature includes papers that propose corrections for the more general case that E[u g ′ u g ] ≠ 𝛔2 I but has a known parameterization, such as an RE model, and extension to generalized linear models.

Angrist and Lavy (2002) applies the CR2VE Correction 24 in an application with G = 30 to 40 and fi nds that the correction increases cluster- robust standard errors by between 10 and 50 percent. Cameron, Gelbach, and Miller (2008, Table 3) fi nds that the CR3VE Correction 24 has rejection rates of 0.062, 0.070, 0.092, and 0.138 for G equal to, respectively, 30, 20, 10, and 5. These rejection rates are a considerable improvement on 0.068, 0.081, 0.118, and 0.208 for the standard CRVE, but there is still considerable overrejection for very small G.

The literature has gravitated to using the CR2VE adjustment rather than the CR3VE adjustment. This reduces but does not eliminate overrejection when there are few clusters.

### C. Solution 2: Cluster Bootstrap with Asymptotic Refi nement

In Section IIF, we introduced the bootstrap as it is usually used, to calculate standard errors that rely on regular asymptotic theory. Here, we consider a different use of the bootstrap, one with asymptotic refi nement that may lead to improved fi nite- sample inference.

We consider inference based on G → ∞ (formally, G( ˆ𝛃 - 𝛃) has a limit normal distribution). Then a two- sided Wald test of nominal size 0.05, for example, can be shown to have true size 0.05 + O(G -1 ) when the usual asymptotic normal approximation is used. For G → ∞ this equals the desired 0.05 but for fi nite G this differs from 0.05. If an appropriate bootstrap with asymptotic refi nement is instead used, the true size is 0.05 + O(G -3/2 ). This is closer to the desired 0.05 for large G, as G -3/2 &lt; G -1 . Hopefully, this is also the case for small G, something that is established using appropriate Monte Carlo experiments. For a one- sided test or a nonsymmetric two- sided test the rates are instead, respectively, 0.05 + O(G -1/2 ) and 0.05 + O(G -1 ).

Asymptotic refi nement can be achieved by bootstrapping a statistic that is asymptotically pivotal, meaning the asymptotic distribution does not depend on any unknown parameters. The estimator ˆ𝛃 is not asymptotically pivotal as its distribution depends on V[ˆ𝛃], which in turn depends on unknown variance parameters in V[u|X]. The Wald t- statistic defi ned in Equation 23 is asymptotically pivotal as its asymptotic distribution is N[0,1], which does not depend on unknown parameters.

## 1. Percentile- t bootstrap

A percentile- t bootstrap obtains B draws, w 1 * , ..., w B * , from the distribution of the Wald t- statistic as follows. B times do the following:

- (1) Obtain G clusters {(y 1 * , X 1 * ), ..., (y G * , X G * )} by one of the cluster bootstrap methods detailed below.
- (3) Calculate the Wald test statistic w b * = ( ˆ𝛃b * - ˆ𝛃) / sˆ𝛃b * where sˆ𝛃b * is the cluster- robust standard error of ˆ𝛃b * and ˆ𝛃 is the OLS estimate of 𝛃 from the original sample.
- (2) Compute the OLS estimate ˆ𝛃b * in this resample.

Note that we center on ˆ𝛃 and not 𝛃0 , as the bootstrap views the sample as the population, that is, 𝛃 = ˆ𝛃, and the B resamples are based on this "population." Note also that the standard error in Step 3 needs to be cluster- robust. A good choice of B is B = 999; this is more than B for standard error estimation as tests are in the tails of the distribution, and is such that (B + 1)𝛂 is an integer for common choices of test size 𝛂.

Let w (1) * , ..., w (B) * denote the ordered values of w 1 * , ..., w B * . These ordered values trace out the density of the Wald t- statistic, taking the place of a standard normal or T distribution. For example, the critical values for a 95 percent nonsymmetric confi dence interval or a 5 percent nonsymmetric Wald test are the lower 2.5 percentile and upper 97.5 percentile of w 1 * , ..., w B * rather than, for example, the standard normal values of -1.96 and 1.96. The p- value for a symmetric test based on the original sample Wald statistic w equals the proportion of times that w &gt; w b * , b = 1, . . . , B.

The simplest cluster resampling method is the pairs cluster resampling introduced in Section IIF. Then in Step 1 above we form G clusters {(y 1 * , X 1 * ), ..., (y G * , X G * )} by resampling with replacement G times from the original sample of clusters. This method has the advantage of being applicable to a wide range of estimators, not just OLS. However, for some types of data the pairs cluster bootstrap may not be applicable-see "Bootstrap with Caution" below.

Cameron, Gelbach, and Miller (2008) found that in Monte Carlos with few clusters the pairs cluster bootstrap did not eliminate test overrejection. The authors proposed using an alternative percentile- t bootstrap, the wild cluster bootstrap, that holds the regressors fi xed across bootstrap replications.

## 2. Wild cluster bootstrap

The wild cluster bootstrap resampling method is as follows. First, estimate the main model, imposing (forcing) the null hypothesis H 0 that you wish to test, to give estimate �𝛃H0 . For example, for test of statistical signifi cance of a single variable, regress y ig on all components of x ig except the variable that has regressor with coeffi cient zero under the null hypothesis. Form the residual �u ig = y i - ′ x ig �𝛃H0 . Then obtain the b th resample for Step 1 above as follows:

- (1a) Randomly assign cluster g the weight d g = -1 with probability 0.5 and the weight d g = 1 with probability 0.5. All observations in cluster g get the same value of the weight.
- (1b) Generate new pseudo- residuals u ig * = d g ⋅ �u ig , and hence new outcome variables y ig * = ′ x ig �𝛃H0 + u ig * .

Then proceed with Step 2 as before, regressing y ig * on x ig , and calculate w b * as in Step 3. The p- value for the test based on the original sample Wald statistic w equals the proportion of times that w &gt; w b * , b = 1, . . . , B.

For the wild bootstrap, the values w 1 * , ..., w B * cannot be used directly to form critical values for a confi dence interval. Instead, they can be used to provide a p- value for testing a hypothesis. To form a confi dence interval, one needs to invert a sequence of tests, profi ling over a range of candidate null hypotheses H 0 : 𝛃 = 𝛃0 . For each of these null hypotheses, obtain the p- value. The 95 percent confi dence interval is the set of values of 𝛃0 for which p ≥ 0.05. This method is computationally intensive but conceptually straightforward. As a practical matter, you may want to ensure that you have the same set of bootstrap draws across candidate hypotheses so as to not introduce additional bootstrapping noise into the determination of where the cutoff is.

In principle, it is possible to directly use a bootstrap for bias- reduction, such as to remove bias in standard errors. In practice this is not done, however, as in practice any bias reduction comes at the expense of considerably greater variability. A conservative estimate of the standard error equals the width of a 95 percent confi dence interval, obtained using asymptotic refi nement, divided by 2 ⋅ 1.96.

Note that for the wild cluster bootstrap the resamples {(y 1 * , X 1 ), ..., (y G * , X G )} have the same X in each resample, whereas for pairs cluster both y* and X* vary across the B resamples. The wild cluster bootstrap is an extension of the wild bootstrap proposed for heteroskedastic data. Essentially, it works because the two- point distribution for forming u g * ensures that E[u g * ] = 0 and V[u g * ] = �u g �′ u g . There are other twopoint distributions that also do so, but Davidson and Flachaire (2008) shows that in the heteroskedastic case it is best to use the weights d g = {-1,1}, called Rademacher weights.

The wild cluster bootstrap essentially replaces y g in each resample with one of two values, y g * = X �𝛃H0 + �u g or y g * = X �𝛃H0 - �u g . Because this is done across G clusters, there are at most 2 G possible combinations of the data, so there are at most 2 G unique values of w 1 * , ..., w B * . If there are very few clusters then there is no need to actually bootstrap as we can simply enumerate, with separate estimation for each of the 2 G possible data sets.

Webb (2013) expands on these limitations. It shows that there are actually only 2 G-1 possible t- statistics in absolute value. Thus with G = 5 there are at most 2 4 = 16 possible values of w 1 * , ..., w B * . So if the main test statistic is more extreme than any of these 16 values, for example, then all we know is that the p- value is smaller than 1 / 16 = 0.0625. Full enumeration makes this discreteness clear. Bootstrapping without consideration of this issue can lead to inadvertently picking just one point from the interval of equally plausible p- values. As G gets to be as large as 11, this concern is less of an issue since 2 10 = 1024.

Webb (2013) proposes greatly reducing the discreteness of p- values with very low G by instead using a six- point distribution for the weights d g in Step 1b. In this proposed distribution, the weights d g have a 1 / 6 chance of taking each value in {- 1.5, - 1, - .5, .5, 1, 1.5}. In Webb's simulations, this method outperforms the two- point wild bootstrap for G &lt; 10 and is the preferred method to use if G &lt; 10.

MacKinnon and Webb (2013) addresses the issue of unbalanced clusters and fi nds that, even with G = 50, tests based on the standard CRVE with T(G - 1) critical values can overreject considerably if the clusters are unbalanced. By contrast, the two- point wild bootstrap with Rademacher weights is generally reliable.

## 3. Bootstrap with caution

Regardless of the bootstrap method used, pairs cluster with or without asymptotic refi nement or wild cluster bootstrap, an important step when bootstrapping with few clusters is to examine the distribution of bootstrapped values. This is something that should be done whether you are bootstrapping 𝛃 to obtain a standard error, or bootstrapping t- statistics with refi nement to obtain a more accurate p- value. This examination can take the form of looking at four things: (1) basic summary statistics like mean and variance; (2) the sample size to confi rm that it is the same as the number of bootstrap replications (no missing values); (3) the largest and smallest handful of values of the distribution; and (4) a histogram of the bootstrapped values.

We detail a few potential problems that this examination can diagnose.

First, if you are using a pairs cluster bootstrap and one cluster is an outlier in some sense, then the resulting histogram may have a big "mass" that sits separately from the rest of the bootstrap distribution-that is, there may be two distinct distributions, one for cases where that cluster is sampled and one for cases where it is not. If this is the case, then you know that your results are sensitive to the inclusion of that cluster.

Second, if you are using a pairs cluster bootstrap with dummy righthand side variables, then in some samples you can get no or very limited variation in treatment. This can lead to zero or near- zero standard errors. For a percentile- t pairs cluster bootstrap, a zero or missing standard error will lead to missing values for w*, since the standard error is zero or missing. If you naively use the remaining distribution, then there is no reason to expect that you will have valid inference. And if the bootstrapped standard errors are zero plus machine precision noise, rather than exactly zero, very large tvalues may result. Then your bootstrap distribution of t- statistics will have really fat tails and you will not reject anything, even false null hypotheses. No variation or very limited variation in treatment can also result in many of your ˆ𝛃* s being "perfect fi t" ˆ𝛃* s with limited variability. Then the bootstrap standard deviation of the ˆ𝛃* s will be too small, and if you use it as your estimated standard error you will overreject. In this case, we suggest using the wild cluster bootstrap.

Third, if your pairs cluster bootstrap samples draw nearly multicollinear samples, you can get huge ˆ𝛃* s. This can make a bootstrapped standard error seem very large. You need to determine what in the bootstrap samples "causes" the huge ˆ𝛃* s. If this is some pathological but common draw, then you may need to think about a different type of bootstrap, such as the wild cluster bootstrap, or give up on bootstrapping methods. For an extreme example, consider a DiD model with fi rst- order "control" fi xed effects and an interaction term. Suppose that a bootstrap sample happens to have among its "treatment group" only observations where "post = 1." Then the variables "treated" and "treated*post" are collinear, and an OLS package will drop one of these variables. If it drops the "post" variable, it will report a coeffi cient on "treated*post"; this coeffi cient will not be a proper interaction term, but instead also will include the level effect for the treated group.

Fourth, with less than ten clusters the wild cluster bootstrap should use the six- point version of Webb (2013).

Fifth, in general, if you see missing values in your bootstrapped t- statistics, then you need to fi gure out why. Don't take your bootstrap results at face value until you know what's going on.

### D. Solution 3: Improved Critical Values Using a T- Distribution

The simplest small- sample correction for the Wald statistic is to base inference on a T distribution rather than the standard normal, with degrees of freedom at most the number of clusters G. Recent research has proposed methods that lead to using degrees of freedom much less than G, especially if clusters are unbalanced.

## 1. G- L degrees of freedom

Some packages, including Stata after command regress, use G - 1 degrees of freedom for t- tests and F-tests based on cluster- robust standard errors. This choice emanates from the complex survey literature; Bell and McCaffrey (2002) notes, however, that with normal errors this choice still tends to result in test overrejection so the degrees of freedom should be even less than this.

Even the T(G - 1) can make quite a difference. For example, with G = 10 for a twosided test at level 0.05, the critical value for T(9) is 2.262 rather than 1.960, and if w = 1.960, the p- value based on T(9) is 0.082 rather than 0.05. In Monte Carlo simulations by Cameron, Gelbach, and Miller (2008), this choice works reasonably well, and at a minimum one should use the T(G - 1) distribution rather than the standard normal.

For models that include L regressors that are invariant within cluster, Donald and Lang (2007) provides a rationale for using the T(G - L) distribution. If clusters are balanced and all regressors are invariant within cluster, then the OLS estimator in the model y ig = ′ x g 𝛃 + u ig is equivalent to OLS estimation in the grouped model y g = ′ x g 𝛃 + u g . If u g is iid normally distributed, then the Wald statistic is T(G - L) distributed, where ˆV[ ˆ𝛃] = s 2 ( ′ X X)-1 and s 2 = (G - L)-1𝚺g u g n 2 . Note that u g is iid normal in the random effects model if the error components are iid normal. Usually, if there is a time- invariant regressor there is only one in addition to the intercept, in which case L = 2.

Donald and Lang extends this approach to inference on 𝛃 in a model that additionally includes regressors z ig that vary within clusters and allow for unbalanced clusters, leading to G - L for the RE estimator. Wooldridge (2006) presents an expansive exposition of the Donald and Lang approach. It also proposes an alternative approach based on minimum distance estimation. See Wooldridge (2006) and, for a summary, Cameron and Miller (2011).

## 2. Data- determined degrees of freedom

For testing the difference between two means of normally and independently distributed populations with different variances, the t test is not exactly T distributed. This is known as the Behrens- Fisher problem. Satterthwaite (1946) proposed an approximation that was extended to regression with clustered errors in Bell and McCaffrey (2002) and developed further in Imbens and Kolesar (2012).

The T(N - k) distribution is the ratio of N[0,1] to independent [𝛘2 (N - K)] / (N - k) . For linear regression under iid normal errors, the derivation of the T(N - k) distribution for the Wald t- statistic uses the result that (N - K)(sˆ𝛃2 / 𝛔ˆ𝛃2 ) ∼ 𝛘2 (N - K), where sˆ𝛃2 is the usual unbiased estimate of 𝛔ˆ𝛃2 = V[ˆ𝛃]. This result no longer holds for non- iid errors, even if they are normally distributed. Instead, an approximation uses the T(v*) distribution where v* is such that the fi rst two moments of v*(sˆ𝛃2 / 𝛔ˆ𝛃2 ) equal the fi rst two moments (v* and 2v*) of the 𝛘2 (v*) distribution. Assuming sˆ𝛃2 is unbiased for 𝛔ˆ𝛃2 , E[v*(sˆ𝛃2 / 𝛔ˆ𝛃2 )] = v*. And V[v*(sˆ𝛃2 / 𝛔ˆ𝛃2 )] = 2v* if v * = 2[(𝛔ˆ𝛃2 ) 2 / V[sˆ𝛃2 ]].

Thus, the Wald t- statistic is treated as being T(v*) distributed where v* = 2(𝛔ˆ𝛃2 ) 2 / V[sˆ𝛃2 ]. Assumptions are needed to obtain an expression for V[sˆ𝛃2 ]. For clustered errors with u ∼ N[0,Ω] and using the CRVE defi ned in Section IIC, or using CR2VE or CR3VE defi ned in Section VIB, Bell and McCaffrey (2002) shows that the distribution of the Wald t- statistic defi ned in Equation 23 can be approximated by the T(v*) distribution where

<!-- formula-not-decoded -->

and 𝛌 j are the eigenvalues of the G ⋅ G matrix ′ G ˆΩG, where ˆΩ is consistent for Ω, the N ⋅ G matrix G has g th column (I N - H ′ ) g A g X g ( ′ X X)-1 e k , (I N - H) g is the N g ⋅ N submatrix for cluster g of the N ⋅ N matrix I N - X( ′ X X)-1 ′ X , A g = (I Ng - H gg )-1/2 for CR2VE, and e k is a K ⋅ 1 vector of zeroes aside from 1 in the k th position if ˆ𝛃 = ˆ𝛃k . Note that v* needs to be calculated separately, and differs, for each regression coeffi - cient. The method extends to Wald tests based on scalar linear combinations ′ c ˆ𝛃.

The justifi cation relies on normal errors and knowledge of 𝛀 = E[u ′ u |X]. Bell and McCaffrey (2002) performs simulations with balanced clusters (G = 20 and N g = 10) and equicorrelated errors within cluster. It calculates v* assuming Ω = 𝛔2 I, even though errors are in fact clustered, and fi nds that its method leads to Wald tests with true size closer to the nominal size than tests based on the conventional CRVE, CRV2E, and CRV3E.

Imbens and Kolesar (2012) additionally considers calculating v* where ˆΩ is based on equicorrelated errors within cluster. It follows the Monte Carlo designs of Cameron, Gelbach, and Miller (2008), with G = 5 and 10 and equicorrelated errors. It fi nds that all fi nite- sample adjustments perform better than using the standard CRVE with T(G - 1) critical values. The best methods use the CR2VE and T(v*), with slight overrejection with v* based on ˆ𝛀 = s 2 I (Bell and McCaffrey) and slight underrejection with v* based on ˆΩ assuming equicorrelated errors (Imbens and Kolesar). For G = 5, these methods outperform the two- point wild cluster bootstrap as expected given the very low G problem discussed in Section VIC. More surprisingly, these methods also outperform wild cluster bootstrap when G = 10, perhaps because Imbens and Kolesar (2012) may not have imposed the null hypothesis in forming the residuals for this bootstrap.

## 3. Effective number of clusters

Carter, Schnepel, and Steigerwald (2013) proposes a measure of the effective number of clusters. This measure is

<!-- formula-not-decoded -->

where 𝛅 = (1 / G)𝚺g=1 G {(𝛄g - 𝛄) 2 / 𝛄2 }, 𝛄g = ′ e k ( ′ X X)-1 ′ X g Ω g X g ( ′ X X)-1 e k , e k is a K ⋅ 1 vector of zeroes aside from 1 in the k th position if ˆ𝛃 = ˆ𝛃k , and 𝛄 = (1 / G)𝚺g=1 G 𝛄g . Note that G* varies with the regression coeffi cient considered, and the method extends to Wald tests based on scalar linear combinations ′ c ˆ𝛃.

The quantity 𝛅 measures cluster heterogeneity, which disappears if 𝛄g = 𝛄 for all g. Given the formula for 𝛄g , cluster heterogeneity (𝛅 ≠ 0) can arise for many reasons including variation in N g , variation in X g , and variation in Ω g across clusters. In simulations using standard normal critical values, Carter et al. (2013) fi nds that test size distortion occurs for G* &lt; 20. In application, it assumes errors are perfectly correlated within cluster, so Ω g = l ′ l where l is an N g ⋅ 1 vector of ones. For data from the Tennessee STAR experiment, it fi nds G* = 192 when G = 318. For the Hersch (1998) data of Section IIB, with very unbalanced clusters, it fi nds for the industry job risk coeffi - cient and with clustering on industry that G* = 19 when G = 211.

Carter et al. (2013) does not actually propose using critical values based on the T(G*) distribution. The key component in obtaining the formula for v* in the Bell and McCaffrey (2002) approach is determining V[sˆ𝛃2 / 𝛔ˆ𝛃2 ], which equals E[(sˆ𝛃2 - 𝛔ˆ𝛃2 ) / 𝛔ˆ𝛃2 ] given sˆ𝛃2 is unbiased for 𝛔ˆ𝛃2 . Carter et al. (2013) instead works with E[(� sˆ𝛃2 - 𝛔ˆ𝛃2 ) / 𝛔ˆ𝛃2 ] where � sˆ𝛃2 , defi ned in this paper, is an approximation to sˆ𝛃2 that is good for large G (formally � sˆ𝛃2 / 𝛔ˆ𝛃2 → sˆ𝛃2 / 𝛔ˆ𝛃2 as G → ∞). Now E [(� sˆ𝛃2 - 𝛔ˆ𝛃2 ) / 𝛔ˆ𝛃2 ] = 2(1 + 𝛅) / G, see Carter et al. (2013), where 𝛅 is defi ned in Equation 27. This suggests using the T(G*) distribution as an approximation and that this approximation will improve as G increases.

### E. Special Cases

With few clusters, additional results can be obtained if there are many observations in each group. In DiD studies, the few- clusters problem arises if few groups are treated, even if G is large. And the few- clusters problem is more likely to arise if there is multiway clustering.

## 1. Fixed number of clusters with cluster size growing

The preceding adjustments to the degrees of freedom of the T distribution are based on the assumption of normal errors. In some settings, asymptotic results can be obtained when G is small, provided N g → ∞.

Bester, Conley, and Hansen (2011), building on Hansen (2007a), gives conditions under which the t- test statistic based on Equation 11 is G / (G - 1) times T G-1 distributed. Then using �u g = G / (G - 1) ˆu g in Equation 11 yields a T(G - 1) distributed statistic. In addition to assuming G is fi xed while N g → ∞, it is assumed that the within group correlation satisfi es a mixing condition (this does not happen in all data settings, although it does for time series and spatial correlation), and that homogeneity assumptions are satisfi ed, including equality of plim (1/N g ) ′ X g X g for all g.

Let ˆ𝛃g denote the estimate of parameter 𝛃 in cluster g, ˆ𝛃 = G -1𝚺g=1 G ˆ𝛃g denote the average of the G estimates, and s ˆ𝛃2 = (G - 1)𝚺g=1 G ( ˆ𝛃g - ˆ𝛃) 2 denote their variance. Suppose that the ˆ𝛃g are asymptotically normal as N g → ∞ with common mean 𝛃, and consider test of H 0 : 𝛃 = 𝛃0 based on t = G( ˆ𝛃g - 𝛃0 ) / s ˆ𝛃. Then Ibragimov and Müller (2010) shows that tests based on the T(G - 1) distribution will be conservative tests (that is, underreject) for level 𝛂 ≤ 0.083. This approach permits correct inference even with extremely few clusters, assuming N g is large. However, the requirement that cluster estimates are asymptotically independent must be met. Thus, the method is not directly applicable to a state- year DiD application when there are year fi xed effects (or other regressor that varies over time but not states). In that case, Ibragimov and Müller proposes applying its method after aggregating subsets of states into groups in which some states are treated and some are not.

## 2. Few treated groups

Problems arise if most of the variation in the regressor is concentrated in just a few clusters, even when G is suffi ciently large. This occurs if the key regressor is a cluster- specifi c binary treatment dummy and there are few treated groups.

Conley and Taber (2011) examines a differences- in- differences (DiD) model in which there are few treated groups and an increasing number of control groups. If there are group- time random effects, then the DiD model is inconsistent because the treated groups random effects are not averaged away. If the random effects are normally distributed, then the model of Donald and Lang (2007) applies and inference can use a T distribution based on the number of treated groups. If the group- time shocks are not random, then the T distribution may be a poor approximation. Conley and Taber (2011) then proposes a novel method that uses the distribution of the untreated groups to perform inference on the treatment parameter.

Abadie, Diamond, and Hainmueller (2010) proposes synthetic control methods that provide a data- driven method to select the control group in a DiD study and that provide inference under random permutations of assignment to treated and untreated groups. The methods are suitable for treatment that affects few observational units.

## 3. What if you have multiway clustering and few clusters?

Sometimes we are worried about multiway clustering but one or both of the ways has few clusters. Currently, we are not aware of an ideal approach to deal with this problem. One potential solution is to try to add suffi cient control variables so as to minimize concerns about clustering in one of the ways, and then use a one- way fewclusters cluster robust approach on the other way. Another potential solution is to model one of the ways of clustering in a parametric way, such as with a common shock or an autoregressive error model. Then you can construct a variance estimator that is a hybrid of the parametric model and cluster robust in the remaining dimension.

## VII. Extensions

The preceding material has focused on the OLS (and FGLS) estimator and tests on a single coeffi cient. The basic results generalize to multiple hypothesis tests, instrumental variables (IV) estimation, nonlinear estimators, and generalized method of moments (GMM).

These extensions are incorporated in Stata though Stata generally computes test pvalues and confi dence intervals using standard normal and chi- squared distributions rather than T and F distributions. And for nonlinear models, stronger assumptions are needed to ensure that the estimator of 𝛃 retains its consistency in the presence of clustering. We provide a brief overview.

### A. Cluster- Robust F- tests

Consider Wald joint tests of several restrictions on the regression parameters. Except in the special case of linear restrictions and OLS with iid normal errors, asymptotic theory yields only a chi- squared distributed statistic, such as W, that is 𝛘2 (h) distributed where h is the number of (linearly independent) restrictions.

Alternatively, we can use the related F statistic, F = W / h. This yields the same p- value as the chi- squared test if we treat F as being F(h, ∞) distributed. In the cluster case, a fi nite- sample adjustment instead treats F as being F(h, G - 1) distributed. This is analogous to using the T(G - 1) distribution rather than N[0,1] for a test on a single coeffi cient.

In Stata, the fi nite- sample adjustment of using the T(G - 1) for a t- test on a single coeffi cient, and using the F(h,G - 1) for an F- test, is only done after OLS regression with command regress. Otherwise, Stata reports critical values and p- values based on the N[0,1] and 𝛘2 (h) distributions.

Thus, Stata does no fi nite- cluster correction for tests and confi dence intervals following instrumental variables estimation commands, nonlinear model estimation commands, or even after command regress in the case of tests and confi dence intervals using commands testnl and nlcom. The discussion in Section VI was limited to inference after OLS regression, but it seems reasonable to believe that for other estimators one should also base inference on the T(G - 1) and F(h,G - 1) distributions, and even then tests may overreject when there are few clusters.

Some of the few- cluster methods of Section VI can be extended to tests of more than one restriction following OLS regression. The Wald test can be based on the biasadjusted variance matrices CR2VE or CR3VE, rather than CRVE. For a bootstrap with asymptotic refi nement of a Wald test of H 0 : R𝛃 = r, in the b th resample we compute W b * = (R ˆ𝛃b * - R ˆ𝛃 ′ ) [R ˆV clu [ ˆ𝛃b * ] ′ R ]-1 (R ˆ𝛃b * - R ˆ𝛃). Extension of the data- determined degrees of freedom method of Section VID to tests of more than one restriction requires, at a minimum, extension of Theorem 4 of Bell and McCaffrey (2002) from the case that covers 𝛃, where 𝛃 is a single component of 𝛃, to R𝛃. An alternative ad hoc approach would be to use the F(h, v*) distribution where v* is an average (possibly weighted by estimator precision) of v* defi ned in Equation 26 computed separately for each exclusion restriction.

For the estimators discussed in the remainder of Section VII, the rank of ˆV clu [ˆ𝛃] is again the minimum of G - 1 and the number of parameters (K). This means that at most G - 1 restrictions can be tested using a Wald test, in addition to the usual requirement that h ≤ K .

### B. Instrumental Variables Estimators

The cluster- robust variance matrix estimate for the OLS estimator extends naturally to the IV estimator, the two- stage least squares (2SLS) estimator, and the linear GMM estimator.

The following additional adjustments must be made when errors are clustered. First, a modifi ed version of the Hausman test of endogeneity needs to be used. Second, the usual inference methods when instruments are weak need to be adjusted. Third, tests of overidentifying restrictions after GMM need to be based on an optimal weighting matrix that controls for cluster correlation of the errors.

## 1. IV and 2SLS

In matrix notation, the OLS estimator in the model y = X𝛃 + u is inconsistent if E[u|X] ≠ 0. We assume existence of a set of instruments Z that satisfy E[u|Z] = 0 and satisfy other conditions, notably Z is of full rank with dim[Z] ≥ dim[X] and Cor[Z, X] ≠ 0.

For the clustered case, the assumption that errors in different clusters are uncorrelated is now one of uncorrelated errors conditional on the instruments Z, rather than uncorrelated errors conditional on the regressors X. In the g th cluster the matrix of instruments Z g is an N g ⋅ M matrix, where M ≥ K , and we assume that E[u g |Z g ] = 0 and Cov[u g ′ u h |Z g , Z h ] = 0 for g ≠ h.

In the just- identifi ed case, with Z and X having the same dimension, the IV estimator is ˆ𝛃IV = ( ′ Z X)-1 ′ Z y, and the cluster- robust variance matrix estimate is

<!-- formula-not-decoded -->

where ˆu g = y g - X g ˆ𝛃IV are residuals calculated using the consistent IV estimator. We again assume G → ∞. As for OLS, the CRVE may be rank- defi cient with rank the minimum of K and G - 1.

In the overidentifi ed case with Z having dimension greater than X, the 2SLS estimator is the special case of the linear GMM estimator in Equation 29 below with W = ( ′ Z Z)-1 , and the CRVE is that in Equation 30 below with W = ( ′ Z Z)-1 and ˆu g the 2SLS residuals. In the just- identifi ed case, 2SLS is equivalent to IV.

A test for endogeneity of a regressor(s) can be conducted by comparing the OLS estimator to the 2SLS (or IV) estimator that controls for this endogeneity. The two estimators have the same probability limit given exogeneity and different probability limits given endogeneity. This is a classic setting for the Hausman test but, as in the Hausman test for fi xed effects discussed in Section IIID, the standard version of the Hausman test cannot be used when errors are clustered. Instead let X = [X 1 X 2 ], where X 1 is potentially endogenous and X 2 is exogenous, and let ˆ v ig denote the residuals from fi rst- stage OLS regression of the endogenous regressors on instruments and exogenous regressors. Then estimate by OLS the model

<!-- formula-not-decoded -->

The regressors x 1 are considered endogenous if we reject H 0 : 𝛄 = 0 using a Wald test based on a CRVE. In Stata, this is implemented using command estat endogenous. (Alternatively, a pairs cluster bootstrap can be used to estimate the variance of ˆ𝛃2SLS - ˆ𝛃OLS ).

## 2. Weak instruments

When endogenous regressor(s) are weakly correlated with instrument(s), after partialling out the exogenous regressors in the model, there is great loss of precision. Then the standard error for the coeffi cient of the endogenous regressor is much higher after IV or 2SLS estimation than after OLS estimation.

Additionally, asymptotic theory takes an unusually long time to kick in so that even with large samples the IV estimator can still have considerable bias and the Wald statistic is still not close to normally distributed. See, for example, Bound, Jaeger, and Baker (1995), Andrews and Stock (2007), and textbook discussions in Cameron and Trivedi (2005, 2009).

For this second consequence, called the "weak instrument" problem, the econometrics literature has focused on providing theory and guidance in the case of homoskedastic errors. Not all of the proposed methods extend to errors that are correlated within cluster. And the problem may even be greater in the clustered case, as the asymptotics are then in G → ∞ rather than N → ∞, though we are unaware of evidence on this.

We begin with a case of a single endogenous regressor. A standard diagnostic for detecting weak instruments is to estimate by OLS the fi rst- stage regression of the endogenous regressor on the exogenous regressors and the additional instrument(s). Then calculate the F- statistic for the joint signifi cance of the instruments; in the case of a just- identifi ed model there is only one instrument to test so the F- statistic is the square of the t- statistic. With clustered errors, this F- statistic needs to be based on a cluster- robust variance matrix estimate. It is common practice to interpret the cluster- robust F- statistic in the same way as when errors are iid, using the tables of Stock and Yogo (2005) or the popular rule- of- thumb, due to Staiger and Stock (1997), that there may be a weak instrument problem if F &lt; 10. But it should be noted that these diagnostics for weak instruments were developed for the simpler case of iid errors. Note also that the fi rst- stage cluster- robust F- statistic can only be computed if the number of instruments is less than the number of clusters.

With more than one endogenous variable and iid errors, the F- statistic generalizes to the Cragg- Donald minimum eigenvalue statistic, and one can again use the tables of Stock and Yogo (2005). For clustered errors generalizations of the Cragg- Donald minimum eigenvalue statistic have been proposed, see Kleibergen and Paap (2008), but it is again not clear whether these statistics can be compared to the Stock and Yogo tables when errors are clustered.

Now consider statistical inference that is valid even if instruments are weak, again beginning with the case of a single endogenous regressor. Among the several testing methods that have been proposed given iid errors, the Anderson- Rubin method can be generalized to the setting of clustered errors. Consider the model y ig = 𝛃x ig + u ig , where the regressor x is endogenous and the fi rst- stage equation is x ig = ′ z ig𝛑 + v ig . (If there are additional exogenous regressors x 2 , as is usually the case, the method still works if the variables y, x, and z are defi ned after partialling out x 2 .) The two equations imply that y ig - 𝛃*x ig = ′ z ig𝛑(𝛃 - 𝛃* ) + w ig , where w ig = u ig + v ig (𝛃 - 𝛃*). So a test of 𝛃 = 𝛃* is equivalent to a Wald test of 𝛄 = 0 in the model y ig - 𝛃*x ig = ′ z ig𝛄 + w ig . With clustered errors, the test is based on cluster- robust standard errors.

Additionally, a weak instrument 95 percent confi dence interval for 𝛃 can be constructed by regressing y ig - 𝛃*x ig on z ig for a range of values of 𝛃* and including in the confi dence interval for 𝛃 only those values of 𝛃* for which we did not reject H 0 : 𝛄 = 0 when testing at 5 percent. As in the iid case, this can yield confi dence intervals that are unbounded or empty, and the method loses power when the model is overidentifi ed.

When there is more than one endogenous regressor, this method can also be used, but it can only perform a joint F- test on the coeffi cients of all endogenous regressors rather than separate tests for each of the endogenous regressors.

Chernozhukov and Hansen (2008) provides a simple presentation of the method and an empirical example. Finlay and Magnusson (2009) provides this and other extensions, and provides a command ivtest for Stata. We speculate that if additionally there are few clusters, then some of the adjustments discussed in Section VI would help.

Baum, Schaffer, and Stillman (2007) provides a comprehensive discussion of various methods for IV, 2SLS, limited information maximum likelihood (LIML), k- class, continuous updating, and GMM estimation in linear models, and present methods using their ivreg2 Stata command. They include weak instruments methods for errors that are iid, heteroskedastic, or within- cluster correlated errors.

## 3. Linear GMM

For overidentifi ed models, the linear GMM estimator is more effi cient than the 2SLS estimator if E[u ′ u |Z] ≠ 𝛔2 I. Then

<!-- formula-not-decoded -->

where W is a full rank K ⋅ K weighting matrix. The CRVE for GMM is

<!-- formula-not-decoded -->

where ˆu g are residuals calculated using the GMM estimator.

For clustered errors, the effi cient two- step GMM estimator uses W = (𝚺g=1 G ′ Z g ˆu g ˆ′ u g Z g )-1 , where ˆu g are 2SLS residuals. Implementation of this estimator requires that the number of clusters exceeds the number of instruments as otherwise 𝚺g=1 G ′ Z g ˆu g ˆ′ u g Z g is not invertible. Here Z contains both the exogenous regressors in the structural equation and the additional instruments required to enable identifi cation of the endogenous regressors. When this condition is not met, Baum, Schaffer, and Stillman (2007) proposes doing two- step GMM after fi rst partialling out the instruments z from the dependent variable y, the endogenous variables in the initial model y ig = ′ x ig𝛃 + u ig , and any additional instruments that are not also exogenous regressors in this model.

The overidentifying restrictions (OIR) test, also called a Hansen test or a Sargan test, is a limited test of instrument validity that can be used when there are more instruments than necessary. When errors are clustered, the OIR tests must be computed following the cluster version of two- step GMM estimation; see Hoxby and Paserman (1998).

Just as GLS is more effi cient than OLS, specifying a model for 𝛀 = E[u ′ u |Z] can lead to more effi cient estimation than GMM. Given a model for Ω, and conditional moment condition E[u|Z] = 0, a more effi cient estimator is based on the unconditional moment condition E[ ′ Z Ω-1 u] = 0. Then we minimize ( ′ Z ˆΩ-1 u ′ ) ( ′ Z ˆΩ-1 Z)-1 ( ′ Z ˆΩ-1 u), where ˆΩ is consistent for Ω. Furthermore, the CRVE can be robustifi ed against misspecifi cation of Ω, similar to the case of FGLS. In practice, such FGLS- type improvements to GMM are seldom used, even in simpler settings than the clustered setting. An exception is Shore- Sheppard (1996), which considers the impact of equicorrelated instruments and group- specifi c shocks in a model similar to that of Moulton. One reason may be that this option is not provided in Stata command ivregress. In the special case of a random effects model for Ω, command xtivreg can be used along with a pairs cluster bootstrap used to guard against misspecifi cation of Ω.

### C. Nonlinear Models

For nonlinear models, there are several ways to handle clustering. We provide a brief summary; see Cameron and Miller (2011) for further details.

For concreteness, we focus on logit regression. Recall that in the cross- section case y i takes value 0 or 1 and the logit model specifi es that E[y i |x i ] = Pr[y i = 1|x i ] = 𝚲( ′ x i𝛃), where 𝚲(z) = e z / (1 + e z ).

## 1. Different models for clustering

The simplest approach is a pooled approach that assumes that clustering does not change the functional form for the conditional probability of a single observation. Thus, for the logit model, whatever the nature of clustering, it is assumed that

<!-- formula-not-decoded -->

This is called a population- averaged approach, as 𝚲( ′ x ig 𝛃) is obtained after averaging out any within- cluster correlation. Inference needs to control for within- cluster correlation, however, and more effi cient estimation may be possible.

The generalized estimating equations (GEE) approach, due to Liang and Zeger (1986) and widely used in biostatistics, introduces within- cluster correlation into the class of generalized linear models (GLM), a class that includes the logit model. One possible model for within- cluster correlation is equicorrelation, with Cor[y ig , y jg |x ig , x jg ] = 𝛒. The Stata command xtgee y x, family(binomial) link(logit) corr(exchangeable) estimates the population- averaged logit model and provides the CRVE assuming the equicorrelation model for within- cluster correlation is correctly specifi ed. The option vce(robust) provides a CRVE that is robust to misspecifi cation of the model for within- cluster correlation. Command xtgee includes a range of models for the within- error correlation. The method is a nonlinear analog of FGLS given in Section IID, and asymptotic theory requires G → ∞.

A further extension is nonlinear GMM. For example, with endogenous regressors and instruments z that satisfy E[y ig - exp( ′ x ig 𝛃)|z ig ] = 0, a nonlinear GMM estimator minimizes h(𝛃 ′ )Wh(𝛃) where h(𝛃) = 𝚺g𝚺i z ig (y ig - exp( ′ x ig 𝛃)). Other choices of h(𝛃) that allow for intracluster correlation may lead to more effi cient estimation, analogous to the linear GMM example discussed at the end of Section VIIB. Given a choice of h(𝛃), the two- step nonlinear GMM estimator at the second step uses weighting matrix W that is the inverse of a consistent estimator of V[h(𝛃)], and one can then use the minimized objection function for an overidentifying restrictions test.

Now suppose we consider a random effects logit model with normally distributed random effect, so

<!-- formula-not-decoded -->

where 𝛂 g ∼ N[0, 𝛔𝛂2 ]. If 𝛂 g is known, the N g observations in cluster g are independent with joint density

<!-- formula-not-decoded -->

Since 𝛂 g is unknown it is integrated out, leading to joint density

<!-- formula-not-decoded -->

where h(𝛂 g |𝛔𝛂2 ) is the N[0, 𝛔𝛂2 ] density. There is no closed form solution for this integral, but it is only one- dimensional so numerical approximation (such as Gaussian quadrature) can be used. The consequent MLE can be obtained in Stata using the command xtlogit y x, re. Note that in this RE logit model Equation 31 no longer holds, so 𝛃 in the Model 32 is scaled differently from 𝛃 in Equation 31. Furthermore, 𝛃 in Equation 32 is inconsistent if the distribution for 𝛂 g is misspecifi ed, so there is little point in using option vce(robust) after command xtlogit, re.

It is important to realize that in nonlinear models such as logit, the populationaveraged and random effects approaches lead to quite different estimates of 𝛃 that are not comparable since 𝛃 means different things in the different models. The resulting estimated average marginal effects may be similar, however, just as they are in standard cross- section logit and probit models.

With few clusters, Wald statistics are likely to overreject as in the linear case, even if we scale the CRVE's given in this section by G / (G - 1) as is typically done; see Equation 12 for the linear case. McCaffrey, Bell, and Botts (2001) considers biascorrection of the CRVE in generalized linear models. Asymptotic refi nement using a pairs cluster bootstrap as in Section VIC is possible. The wild bootstrap given in Section VID is no longer possible in a nonlinear model, aside from nonlinear least squares, as it requires additively separable errors. Instead, one can use the score wild bootstrap proposed by Klein and Santos (2012) for nonlinear models, including maximum likelihood and GMM models. The idea in this paper is to estimate the model once, generate scores for all observations, and then perform a bootstrap in the wild- cluster style, perturbing the scores by bootstrap weights at each step. For each bootstrap replication, the perturbed scores are used to build a test statistic, and the resulting distribution of this test statistic can be used for inference. It fi nds that this method performs well in small samples and can greatly ease computational burden because the nonlinear model need only be estimated once. The conservative test of Ibragimov and Müller (2010) can be used if N g → ∞.

## 2. Fixed effects

A cluster- specifi c fi xed effects version of the logit model treats the unobserved parameter 𝛂 g in Equation 32 as being correlated with the regressors x ig . In that case, both the population- averaged and random effects logit estimators are inconsistent for 𝛃.

Instead, we need a fi xed effects logit estimator. In general, there is an incidental parameters problem if asymptotics are that N g is fi xed while G → ∞, as there are only N g observations for each 𝛂 g , and inconsistent estimation of 𝛂 g spills over to inconsistent estimation of 𝛃. Remarkably for the logit model it is nonetheless possible to consistently estimate 𝛃. The logit fi xed effects estimator is obtained in Stata using the command xtlogit y x, fe. Note, however, that the marginal effect in Model 32 is ∂Pr[y ig = 1|𝛂 g , x ig ] / ∂x ijk = 𝚲(𝛂 g + ′ x ig 𝛃)(1 - 𝚲(𝛂 g + ′ x ig 𝛃))𝛃k . Unlike the linear FE model, this depends on the unknown 𝛂 g . So the marginal effects cannot be computed though the ratio of the marginal effects of the k th and l th regressor equals 𝛃k / 𝛃l , which can be consistently estimated.

The logit model is one of few nonlinear models for which fi xed effects estimation is possible when N g is small. The other models are Poisson with E[y ig |X g , 𝛂 g ] = exp(𝛂 g + ′ x ig 𝛃), and nonlinear models with E[y ig |X g , 𝛂 g ] = 𝛂 g + m( ′ x ig 𝛃), where m(⋅) is a specifi ed function.

The natural approach to introduce cluster- specifi c effects in a nonlinear model is to include a full set of cluster dummies as additional regressors. This leads to inconsistent estimation of 𝛃 in all models except the linear model (estimated by OLS) and the Poisson regression model, unless N g → ∞. There is a growing literature on bias- corrected estimation in such cases; see, for example, Fernández- Val (2009). This paper also cites several simulation studies that gauge the extent of bias of dummy variable estimators for moderate N g , such as N g = 20.

Yoon and Galvao (2013) considers fi xed effects in panel quantile regression models with correlation within cluster and provides methods under the assumption that both the number of individuals and the number of time periods go to infi nity.

### D. Cluster- Randomized Experiments

Increasingly, researchers are gathering their own data, often in the form of fi eld or laboratory experiments. When analyzing data from these experiments, they will want to account for the clustered nature of the data. And so when designing these experiments, they should also account for clustering. Fitzsimons et al. (2012) uses a wild cluster bootstrap in an experiment with 12 treated and 12 control clusters.

Traditional guidance for computing power analyses and minimum detectable effects (see Dufl o, Glennerster, and Kremer 2007, pp. 3918-22; Hemming and Marsh 2013) are based on assumptions of either independent errors or, in a clustered setting, a random effects common- shock model. Ideally, one would account for more general forms of clustering in these calculations (the types of clustering that motivate cluster- robust variance estimation), but this can be diffi cult to do ex ante. If you have a data set that is similar to the one you will be analyzing later, then you can assign a placebo treatment and compute the ratio of cluster- robust standard errors to default standard errors. This can provide a sense of how to adjust the traditional measures used in design of experiments.

## VIII. Empirical Example

In this section, we illustrate the most common applications of clusterrobust inference. There are two examples. The fi rst is a Moulton- type setting that uses individual- level cross section data with clustering on state. The second is the Bertrand et al. (2004) example of DiD in a state- year panel with clustering on state and potentially with state fi xed effects.

The microdata are from the March CPS, downloaded from IPUMS- CPS (King et al. 2010). We use data covering individuals who worked 40 or more weeks during the prior year and whose usual hours per week in that year was 30 or more. The hourly wage is constructed as annual earnings divided by annual hours (usual hours per week times number of weeks worked), defl ated to real 1999 dollars, and observations with real wage in the range ($2, $100) are kept.

The cross- section example uses individual- level data for 2012. The panel example uses data aggregated to the state- year level for 1977 to 2012. In both cases, we estimate log- wage regressions and perform inference on a generated regressor that has zero coeffi cient. Specifi cally, we test H 0 : 𝛃 = 0 using w = ˆ𝛃 / sˆ𝛃. For each example, we present results for a single data set before presenting a Monte Carlo experiment that focuses on inference when there are few clusters.

We contrast various ways to compute standard errors and perform Wald tests. Even when using a single statistical package, different ways to estimate the same model may lead to different empirical results due to calculation of different degrees of freedom, especially in models with fi xed effects, and due to uses of different distributions in computing p- values and critical values. To make this dependence clear, we provide the particular Stata command used to obtain the results given below; similar issues arise if alternative statistical packages are employed.

The data and accompanying Stata code (Version 13) are available at our websites.

### A. Individual- Level Cross- Section Data: One Sample

In our fi rst application, we use data on 65,685 individuals from the year 2012. The model is Notes: March 2012 CPS data, from IPUMS download. Default standard errors for OLS assume errors are iid; default standard errors for FGLS assume the random effects model is correctly specifi ed. The bootstrap uses 399 replications. A fi xed effect model is not possible because the regressor is invariant within states.

Table 1 Cross- section individual level data Impacts of Clustering and Estimator Choices on Estimated Coeffi cients and Standard Errors

|                                   | Estimation Method - OLS   | Estimation Method - FGLS (RE)   |
|-----------------------------------|---------------------------|---------------------------------|
| Slope coeffi cient                | 0.0108                    | 0.0314                          |
| Standard errors                   |                           |                                 |
| Default                           | 0.0042                    | 0.0199                          |
| Heteroscedastic robust            | 0.0042                    | -                               |
| Cluster robust (cluster on state) | 0.0229                    | 0.0214                          |
| Pairs cluster bootstrap           | 0.0224                    | 0.0216                          |
| Number observations               | 65,685                    | 65,685                          |
| Number clusters (states)          | 51                        | 51                              |
| Cluster size range                | 519 to 5,866              | 519 to 5,866                    |
| Intraclass correlation            | 0.018                     | -                               |

<!-- formula-not-decoded -->

where y ig is log- wage, d g is a randomly generated dummy "policy" variable equal to one for one- half of the states and zero for the other half, and z ig is a set of individuallevel controls (age, age squared, and education in years). Estimation is by OLS and by FGLS controlling for state- level random effects.

The policy variable d g is often referred to as a "placebo" treatment and should be statistically signifi cant in only 5 percent of tests performed at signifi cance level 0.05.

Table 1 reports the estimated coeffi cient of the policy variable, along with its standard error computed in several different ways, when there are 51 clusters (states).

OLS results given in the fi rst column of Table 1 are obtained using Stata command regress. The default standard error is misleadingly small (se = 0.0042), leading to the dummy variable being very highly statistically signifi cant (t = -0.0226 / 0.0042 = -5.42) even though it was randomly generated independently of log- wage. The White heteroskedastic- robust standard error, from regress option vce(robust), is similar in magnitude. From Section IVA, White standard errors should not be used if N g is small but here N g is large. The cluster- robust standard error (se = 0.0229) using option vce(cluster state) is 5.5 times larger and leads to the more sensible result that the regressor is statistically insignifi cant (t = -0.99). In results not presented in Table 1, the cluster- robust standard errors of the other regressors-age, age squared, and education-were, respectively, 1.2, 1.2, and 2.3 times the default. So ignoring clustering again understates the standard errors. As expected, a pairs cluster bootstrap (without asymptotic refi nement) using option vce(boot, cluster(state)), yields very similar cluster- robust standard error.

Note that Formula 6 suggests that the cluster- robust standard errors are 4.9 times the default ( 1 + (1 ⋅ 0.018 ⋅ (65685 / 51 - 1) = 4.9), close to the observed multiple of 5.5. Formula 6 may work especially well in this example as taking the natural logarithm of wage leads to model error that is close to homoskedastic and equicorrelation is a good error model for individuals clustered in regions.

FGLS estimates for a random effects model with error process defi ned in Equation 16 are given in the second column of Table 1. These were obtained using command xtreg, re after xtset state. The cluster- robust standard error defi ned in Equation 15 and computed using option vce(robust) is 0.0214/0.0199 = 1.08 times larger than the default. The pairs cluster bootstrap, implemented using option vce(boot), yields a similar cluster- robust standard error.

In principle, FGLS can be more effi cient than OLS. In this example, there is a modest gain in effi ciency with the cluster- robust standard error equal to 0.0214 for FGLS compared to 0.0229 for OLS.

Finally, to illustrate the potential pitfalls of pairs cluster bootstrapping for standard errors when there are few clusters, discussed in Section VIC, we examine a modifi cation with only six states broken into treated (AZ, LA, MD) and control (DE, PA, UT). For these six states, we estimate a model similar to that in Table 1. Then ˆ𝛃 = 0.0373 with default se = 0.0128. We then perform a pairs cluster bootstrap with 999 replications. The bootstrap se = 0.0622 is similar to the cluster- robust se = 0.0577. However, several problems arise. First, 28 replications cannot be estimated, presumably due to no variation in treatment in the bootstrap samples. Second, a kernel density estimate of the bootstrapped ˆ𝛃s reveals that their distribution is very multimodal and has limited density near the middle of the distribution. Considering these results, we would not feel comfortable using the pairs cluster bootstrap in this data set with these few clusters. Better to base inference on a wild cluster bootstrap.

This example highlights the need to use cluster- robust standard errors even when model errors are only weakly correlated within cluster (the intraclass correlation of the residuals in this application is 0.018), if the regressor is substantially correlated within cluster (here perfectly correlated within cluster), and/or cluster sizes are large (ranging here from 519 to 5,866).

### B. Individual- Level Cross- Section Data: Monte Carlo

We next perform a Monte Carlo exercise to investigate the performance of various cluster- robust methods as the number of clusters becomes small. The analysis is based on the same cross- section regression as in the previous subsection.

In each replication, we generate a data set by sampling (with replacement) states and all their associated observations. For quicker computation of the Monte Carlo simulation, within each state we use only a 20 percent subsample of individuals, so there are on average approximately 260 observations per cluster.

We explore the effect of the number of clusters G by performing varying simulations with G equal to 6, 10, 20, 30, or 50. Given a sample of states, we assign a dummy

"policy" variable to one- half of the states. We run OLS regressions of log- wage on the policy variable and the same controls as used for the Table 1 regressions.

In these simulations, we perform tests of the null hypothesis that the slope coeffi cient of the policy variable is zero. Table 2 presents rejection rates that with millions of replications should equal 0.05, since we are testing a true hypothesis at a nominal 5 percent level. For G = 6 and 10, we perform 4,000 simulations, so we expect that 95 percent of these simulations will yield estimated test size in the range (0.043, 0.057) if the true test size is 0.05. For larger G, there are 1,000 simulations and the 95 percent simulation interval is instead (0.036, 0.064).

We begin with lengthy discussion of the many clusters case. These results are given in the fi nal column (G = 50) of Table 2. Rows 1-9 report sizes for Wald tests based on t = ˆ𝛃 / se where se is computed in various ways while Rows 10-15 report sizes for tests using various bootstraps with an asymptotic refi nement. Basic Stata commands yield the standard errors in Rows 1-4 and 9, while the remaining rows require additional coding.

Row 1 presents the size of tests using heteroskedastic- robust standard errors, obtained using Stata command regress, vce(robust). Ignoring clustering leads to great overrejection due to considerable underestimation of the standard error. Using Formula 6 for this 20 percent subsample yields a standard error infl ation factor of 1 + (1 ⋅ 0.018 ⋅ (0.20 ⋅ 65685 / 51 - 1) = 2.38. So t = 1.96 using the heteroskedasticrobust standard error is really t = 1.96 / 2.38 = 0.82. And using standard normal critical values, an apparent p = 0.05 is really p = 0.41 since Pr[|z| &gt; 0.82] = 0.41. This crude approximation is fairly close to p = 0.498 obtained in this simulation.

Results using cluster- robust standard errors, presented in Rows 2-4 and obtained from regress, vce(cluster state), show that even with 50 clusters the choice of distribution to use in obtaining critical value makes a difference. The rejection rate is closer to 0.05 when T(G - 1) critical values are used than when N[0,1] critical values are used. Using T(G - 2) in Row 4, suggested by the study of Donald and Lang (2007), leads to slight further improvement, but there is still overrejection.

Results using the bias adjustments CR2 and CR3 discussed in Section VIB, along with T(G - 1) critical values, are presented in Rows 5-6. Bias adjustment leads to further decrease in the rejection rates, toward the desired 0.05.

Rows 7 and 8 use critical values from the T distribution with the data- determined degrees- of- freedom of Section VID, equal to 17 on average when G = 50 (see Rows 14 and 17). This leads to further improvement in the Monte Carlo rejection rate.

Bootstrap standard errors obtained from a standard pairs cluster bootstrap, implemented using command regress, vce(boot, cluster(state)) are used in Row 9. For G = 50, the rejection rate is essentially the same as that in Row 3, as expected since this bootstrap has no asymptotic refi nement.

Rows 10-15 implement the various percentile- t bootstraps with asymptotic refi nement presented in Section VIC. Only 399 bootstraps are used here as any consequent bootstrap simulation error averages out over the many Monte Carlo replications. But if these bootstraps were used just once, as in an empirical study, a percentile- t bootstrap should use at least 999 replications. Row 10 can be computed using the bootstrap: command, see our posted code, while Rows 11-15 require additional coding. For G = 50, the various bootstraps give similar results with rejection rates of a bit more than 0.06.

Rows 16-19 give the effective number of clusters. The Imbens and Kolesar (2013) measure v* in Equation 26, denoted IK, and the Carter, Schnepel, and Steigerwald (2013) measure G* in Equation 27, denoted CSS, are both equal to 17 on average when G = 50. For the IK measure, across the 1,000 simulations the 5 th percentile is 9.6 and the 95 th percentile is 29.5.

We next examine settings with fewer clusters than G = 50. Then most methods lead to rejection rates even further away from the nominal test size of 0.05.

Consider the case G = 6. Rows 2-4 and 8 compute the same Wald test statistic but use different degrees of freedom in computing p- values. This makes an enormous difference when G is small, as the critical value for a Wald test at level 0.05 rises from 2.571 to 2.776 and 3.182 for, respectively, the T(5), T(4), and T(3) distributions, and from Row 16 the IK degrees of freedom averages 3.3 across the simulations. The CSS degrees of freedom is larger than the IK as, from Section VID, it involves an approximation that only disappears as G becomes large.

Using a bias- corrected CRVE also makes a big difference. It appears from Rows 6 and 7 that it is best to use the CR3 bias- correction with T(G - 1) critical values, and the CR2 bias- correction with T(v*) critical values where v* is the Imbens and Kolesar (2013) calculated degrees of freedom.

A downside to using cluster- robust standard errors is that they provide an estimate of the standard deviation of ˆ𝛃 that is more variable than the default or heteroskedasticrobust standard errors. This introduces a potential bias-variance tradeoff. To see whether this increased variability is an issue, we performed 1,000 Monte Carlo replications using the full cross- section microdata set, resampling the 50 states with replacement. The standard deviation of the cluster- robust standard error across the 1,000 replications equaled 12.3 percent of the mean cluster- robust standard error, while the standard deviation of the heteroskedastic- robust standard error equaled 4.5 percent of its mean. So while the CRVE is less biased than heteroskedastic- robust (or default), it is also more variable. But the increased variability is relatively small, especially compared to the very large bias that can arise if clustering is not controlled for.

Rows 10-15 present various bootstraps with asymptotic refi nement. From Row 10, the pairs cluster bootstrap performs extremely poorly for G ≤ 10.

Results for the wild cluster bootstrap using a Rademacher 2 point distribution are presented in Rows 11-13. From Section VIB, this bootstrap yields only 2 6 = 64 possible data sets when G = 6, and hence at most 64 unique values for w*. This leads to indeterminacy for the test p- value. Suppose the p- value is in the range [a,b]. Then H 0 is rejected in Row 11 if a &lt; 0.05, in Row 12 if (a+b)/2 &lt; 0.05, and in Row 13 if b &lt; 0.05. The indeterminacy leads to substantially different results for G as low as six, though not for G ≥ 10.

The wild cluster bootstrap using the Webb 6 point distribution, see Row 14, does not have this complication when G = 6. And it yields essentially the same results as those using the Rademacher 2 point distribution when G ≥ 10.

Comparing Row 15 to Row 12, we see that imposing the null hypothesis in performing the wild bootstrap does not change the rejection rate very much in this set of simulations when G ≥ 10, although it appears to matter when G = 6. By comparison, we have found a more substantial difference when simulating from the d.g.p. of Cameron et al. (2008).

In summary, the various wild cluster bootstraps lead to test size that is closer to 0.05 than using a standard Wald test with cluster- robust standard errors and T(G - 1)

Table 2

Cross- section individual level data Monte Carlo Rejection Rates of True Null Hypothesis (Slope = 0) with Different Number of Clusters and Different Rejection Methods

## Nominal 5 percent rejection rates

| 50          | 0.498     | 0.078    | 0.075    | 0.075    | 0.065       | 0.061       | 0.054       | 0.061 0.074   |
|-------------|-----------|----------|----------|----------|-------------|-------------|-------------|---------------|
| Clusters 30 | 0.462     | 0.083    | 0.069    | 0.069    | 0.060       | 0.052       | 0.047       | 0.056 0.067   |
| of 20       | 0.471     | 0.104    | 0.082    | 0.076    | 0.062       | 0.050       | 0.047       | 0.057 0.069   |
| Numbers 10  | 0.457     | 0.147    | 0.103    | 0.099    | 0.070       | 0.050       | 0.050       | 0.079 0.072   |
| 6           | 0.439     | 0.215    | 0.125    | 0.105    | 0.082       | 0.048       | 0.052       | 0.114 0.082   |
|             |           |          |          |          | value       | value       | of freedom) | value         |
|             |           |          |          |          |             |             |             | critical      |
|             |           |          |          |          | critical    | critical    |             | clusters) for |
|             |           |          |          |          | for         | for         |             |               |
|             |           |          |          |          |             |             | degrees     |               |
|             |           |          |          |          |             |             |             | of            |
|             |           |          |          |          |             |             |             | error, T(G-1) |
|             |           |          |          |          |             |             | T(IK        |               |
|             |           |          |          |          |             | T(G-1)      |             |               |
|             | values    |          |          |          | T(G-1)      |             |             | number        |
|             | value     | value    | value    | value    |             |             |             |               |
|             | critical  | critical | critical |          | correction, |             | correction, | standard      |
|             |           |          |          | critical |             | correction, |             |               |
|             | critical  |          |          |          |             |             |             |               |
|             |           |          |          |          |             |             |             | effective     |
|             |           | for      | for      | for      |             |             |             |               |
|             | and       |          |          |          | bias        |             | bias        | for           |
|             | for       | k)       |          |          |             | bias        |             |               |
|             |           |          |          |          |             |             |             | T(CSS         |
|             | errors k) |          | T(G-1)   | T(G-2)   |             |             | CR2         |               |
|             |           | T(N-     |          |          | CR2         | CR3         |             |               |
|             | T(N-      |          |          |          |             |             |             |               |
|             | standard  |          |          |          |             | state,      | state,      | state,        |
|             |           | state,   | state,   | state,   | state,      |             |             |               |
| Method      | robust,   |          |          |          |             |             |             | bootstrap     |
|             |           | on       | on       | on       | on          | on          | on          | on            |
|             |           |          |          |          |             |             |             | cluster       |
| Test        |           |          |          |          |             | Cluster     | Cluster     |               |
|             | White     | Cluster  | Cluster  | Cluster  | Cluster     |             |             | Cluster       |
|             | Different |          |          |          |             |             |             | Pairs         |
| Wald        |           |          |          |          |             |             |             |               |

Bootstrap percentile- T methods Notes: March 2012 CPS data, 20 percent sample from IPUMS download. For six and ten clusters, 4,000 Monte Carlo replications. For 20-50 clusters, 1,000 Monte Carlo replications. The bootstraps use 399 replications. "IK effective DOF" from Imbens and Kolesar (2013), and "CSS effective number of clusters" from Carter, Schnepel, and Steigerwald (2013), see Section VID. Row 11 uses lowest p- value from interval, when Wild percentile- T bootstrapped p- values are not point identifi ed due to few clusters. Row 12 uses midrange of interval, and Row 13 uses largest p- value of interval.

| 0.061                               | 0.060 0.060                         | 0.060                               | 0.061      | 0.056                                            | 16.9      | 9.6         | 29.5                   | 17 13,055                    | 17 13,055                    | 17 13,055                    |
|-------------------------------------|-------------------------------------|-------------------------------------|------------|--------------------------------------------------|-----------|-------------|------------------------|------------------------------|------------------------------|------------------------------|
| 0.051 0.051                         | 0.051                               | 0.051                               | 0.051      | 0.053                                            | 12.3      | 6.3         | 20.8                   | 12.7 7,803                   | 12.7 7,803                   | 12.7 7,803                   |
| 0.046 0.062                         | 0.062                               | 0.062                               | 0.061      | 0.050                                            | 9.4       | 4.9         | 14.5                   | 9.9 5,210                    | 9.9 5,210                    | 9.9 5,210                    |
| 0.031 0.065                         | 0.065                               | 0.064                               | 0.067      | 0.063                                            | 5.6       | 3.7         | 7.2                    | 6.6 2,618                    | 6.6 2,618                    | 6.6 2,618                    |
| 0.009 0.097                         | 0.068                               | 0.041                               | 0.079      | 0.086                                            |           | 2.7         | 3.8                    | 1,554                        | 1,554                        | 1,554                        |
| low p- value                        | mid p- value                        | high p- value                       |            | impose null hypothesis                           | 3.3       |             |                        | 4.7                          | 4.7                          | 4.7                          |
| Rademacher two- point distribution, | Rademacher two- point distribution, | Rademacher two- point distribution, | Webb 6     | point distribution Rademacher two- point, do not | (mean)    | percentile) | (5th (95th percentile) | clusters (mean) observations | clusters (mean) observations | clusters (mean) observations |
| bootstrap bootstrap,                | cluster bootstrap,                  | bootstrap,                          | bootstrap, | cluster bootstrap,                               | DOF       | DOF         | DOF                    | number of number of          | number of number of          | number of number of          |
| cluster                             |                                     | cluster                             | cluster    |                                                  |           |             |                        |                              |                              |                              |
| cluster                             |                                     |                                     |            |                                                  |           |             |                        |                              |                              |                              |
|                                     |                                     |                                     |            |                                                  | effective |             |                        |                              |                              |                              |
|                                     |                                     |                                     |            |                                                  |           |             |                        | effective                    | effective                    |                              |
|                                     |                                     |                                     |            |                                                  |           | effective   |                        |                              |                              |                              |
|                                     | Wild                                |                                     |            |                                                  |           |             |                        |                              |                              |                              |
|                                     |                                     |                                     |            | Wild                                             |           |             |                        |                              |                              |                              |
| Pairs                               |                                     | Wild                                |            |                                                  |           |             |                        |                              |                              |                              |
|                                     |                                     |                                     | Wild       |                                                  |           |             |                        |                              |                              |                              |
|                                     | Wild                                |                                     |            |                                                  |           |             |                        |                              |                              |                              |
|                                     |                                     |                                     |            |                                                  |           |             |                        | Average                      | Average                      | Average                      |
|                                     |                                     |                                     |            |                                                  |           |             | IK                     |                              |                              |                              |
|                                     |                                     |                                     |            |                                                  |           | IK          |                        |                              |                              |                              |
|                                     |                                     |                                     |            |                                                  | IK        |             |                        |                              |                              |                              |
|                                     |                                     |                                     |            |                                                  |           |             |                        |                              |                              | CSS                          |

critical values. But the test size still exceeds 0.05 and the bias adjustments in Rows 6 and 7 appear to do better.

This example illustrates that at a minimum one should use a cluster- robust Wald test with T(G - 1) critical values. Especially when there are few clusters, it is better still to use bias- adjusted cluster- robust standard errors or to use a wild cluster bootstrap. In this Monte Carlo experiment, with few clusters the test size was closest to the nominal size using a Wald test with cluster- robust standard errors computed using the CR2 correction and T(v*) critical values, or using the larger CR2 correction with T(G - 1) critical values.

### C. State- Year Panel Data: One Sample

We next turn to a panel difference- in- difference application motivated by Bertrand et al. (2004). The underlying data are again individual- level data from the CPS but now obtained for each of the years 1977 to 2012.

In applications where the policy regressor of interest is only observed at the stateyear level, it is common to fi rst aggregate the individual- level data to the state- year level before OLS regression. Several methods are used. We use the following method:

The model estimated for 51 states from 1977-2012 is

<!-- formula-not-decoded -->

where �y ts is the average log- wage in year t and state s (after partialling out individual level covariates), 𝛂s and 𝛅t are state and year dummies, and d ts is a random "policy" variable that turns on and stays on for the last 18 years for one- half of the states. Here G = 51, T = 36, and N = 1836.

The individual level covariates (age, age squared, and years of education) are partialled out using a two- step estimation procedure presented in Hansen (2007b). Defi ne D ts to be state- by- year dummies. First, we OLS regress log wage (y its ) on state- by- year dummies D ts and on the individual level covariates. And second, �y ts in Equation 34 equals the estimated coeffi cients of the D ts dummies.

To speed up bootstraps, and to facilitate computation of the CR2 residual adjustment, we additionally partial out the state fi xed effects and year fi xed effects in Equation 34 by the standard Frisch- Waugh method. We separately regress �y ts and d ts on the state dummies and the year dummies. Then 𝛃 is estimated by regressing the residuals of �y ts on the residuals of d ts with no constant. As noted below, regression using residuals leads to slightly different standard errors due to different degrees of freedom used in calculating the CRVE.

Table 3 presents results for the policy dummy regressor, which should have coeffi cient zero since it is randomly assigned.

We begin with Model 1, OLS controlling for state and year fi xed effects. Using default or White- robust standard errors (Rows 1-2) leads to a standard error of 0.0037 that is much smaller than the cluster- robust standard error of 0.0119 (Row 3), where clustering is on state. Similar standard errors are obtained using the CR2 correction (Rows 4 and 5) and bootstrap without asymptotic refi nement (Row 6). Note that from Rows 10 and 11 the IK and CSS degrees of freedom are calculated to be, respectively, G - 1 and G, an artifact of having balanced cluster sizes and a single regressor that is symmetric across clusters.

## Table 3

State- year panel data with differences- in- differences estimation Impacts of Clustering and Estimation Choices on Estimated Coeffi cients, Standard Errors, and p- values

| values FE                              | 3 FGLS AR(1)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 0.494 na 0.617 na na 0.624 0.942                               |
|----------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------|
| p- 3 FGLS                              | AR(1) 1 OLS- FE 2 OLS- no -0.0042 0.0062 0.000 0.521 na 0.000 0.470 0.0084 0.195 0.861 na 0.195 0.861 na 0.195 0.861 0.0086 0.191 0.857 0.162 0.878 0.742 0.968                                                                                                                                                                                                                                                                                                                                                                                                                          | 0.722 1,836 51                                                 |
| Standard Errors 1 OLS- FE 2 OLS- no FE | 0.0156 0.0040 0.0037 0.0062 0.0037 0.0055 0.0119 0.0226 value 0.0118 0.0226 0.0118 0.0226 value 0.0118 0.0221 na na                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | na na na na 50 50 51 51 1,836 1,836 51 51                      |
|                                        | Slope coeffi cient Standard errors Default standard errors, T(N - k) for critical value White Robust, T(N - k) for critical value Cluster on state, T(G - 1) for critical value Cluster on state, CR2 bias correction, T(G - 1) for critical Cluster on state, CR2 bias correction, T(IK degrees of freedom) Pairs cluster bootstrap for standard error, T(G - 1) for critical Bootstrap percentile- T methods Pairs cluster bootstrap Wild cluster bootstrap, Rademacher two- point distribution Wild cluster bootstrap, Webb six- point distribution Imbens- Kolesar effective DOF CSS | effective number of clusters of observations clusters (states) |
| Model: Estimation Method:              |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | Number Number                                                  |

Notes: March 1997-2012 CPS data, from IPUMS download. Models 1 and 3 include state and year fi xed effects and a "fake policy" dummy variable that turns on in 1995 for a random subset of half of the states. Model 2 includes year fi xed effects but not state fi xed effects. The bootstraps use 999 replications. Model 3 uses FGLS, assuming an AR(1) error within each state. "IK effective DOF" from Imbens and Kolesar (2013), and "CSS effective number of clusters" from Carter, Schnepel, and Steigerwald (2013), see Section VID.

The inclusion of state and year fi xed effects complicates computation of the degrees of freedom (df) adjustment used in computing the CRVE. The Row 3, Column 1 results are obtained from regression of residual on residual without intercept, using command regress, noconstant vce(cluster(state)). Then, from Formula 12 df = [G / (G - 1)] ⋅ [GT / (GT - 1)]. If instead we directly regressed log- wage on the state and year fi xed effects and the K regressors, again using regress, vce(cluster(state)), then df = [G / (G - 1)] ⋅ [GT / (GT - T - G - 1)] and the cluster- robust standard error equals 0.0122 rather than 0.0119. And if instead we directly estimate the logwage equation using xtreg, vce(robust) after xtset state, then df = G / (G - 1) and the cluster- robust standard error equals 0.0120. In this example with large T and G, these adjustments make little difference, but for small G or T one should use df = G / (G - 1) as explained in Section IIIB.

The corresponding p- values for tests of the null hypothesis that 𝛃 = 0, following OLS regression, are given in Column 4 of Table 3. Default and heteroskedastic- robust standard errors lead to erroneously large t- statistics (of 0.0156 / 0.0037 = 4.22), so p = 0.000 and the null hypothesis is incorrectly rejected. Using various standard errors that control for clustering (Rows 3-6) leads to p � 0.20 so that the null is not rejected. Rows 7-9 report p- values from several percentile- t bootstraps that again lead to rejection of H 0 : 𝛃 = 0.

For illustrative purposes, we also compute standard errors allowing for two- way clustering, see Section V, with clustering on both state and year. These are computed using the user- generated Stata add- on program cgmreg.ado. Clustering on year is necessary if both the regressor and the model errors are correlated across states in a given year. For this application, the result (s.e. = 0.01167) is very similar to that from clustering on state alone (s.e. = 0.01185). In some other panel applications, the two- way cluster robust standard errors can be substantially larger than those from clustering on state alone.

The main lesson from the Model 1 OLS results is that even after inclusion of state fi xed effects one needs to use cluster- robust standard errors that cluster on state. The inclusion of state fi xed effects did not eliminate the within- state correlation of the error. In this example, the correct cluster- robust standard errors are 3.6 times larger than the default.

Model 2 again uses OLS estimation but drops the state fi xed effects from Equation 34. Dropping these fi xed effects leads to much less precise estimation as the cluster- robust standard error (Row 3) increases from 0.0119 to 0.0226 and this clusterrobust standard error is now 0.0226 / 0.0062 = 3.6 times the default, compared to a ratio of 3.6 when state fi xed effects were included. Note that inclusion of state fi xed effects (Model 1) did soak up some of the within- state error correlation as expected, but there still remained substantial within- cluster correlation of the error so that cluster- robust standard errors need to be used.

For Model 2, the comparisons of the various standard errors and p- values are qualitatively similar to those for Model 1 so are not discussed further.

Model 3 estimates the same model as Model 1, except that the state and year fi xed effects are directly estimated, and estimation is now by FGLS allowing for an AR(1) process for the errors. Because there are 36 years of data, the bias correction of Hansen (2007b)-see Section IIIC-will make little difference and is not used here. Estimation uses Stata command xtreg, pa corr(ar 1) after xtset state.

Comparing Rows 1 and 3, again, even with inclusion of state fi xed effects, one should obtain standard errors that cluster on state, using xtreg, pa option vce(robust)). The difference is not as pronounced as for OLS, with FGLS cluster- robust standard error that is 0.0084/0.0062 = 1.4 times the default.

FGLS estimation has led to substantial gain in effi ciency, with cluster- robust standard error (Row 3) for FGLS of 0.0084 compared to 0.0119 for OLS.

This example illustrates that, even with state fi xed effects included in a state year panel, inference should be based on cluster- robust standard errors. Furthermore, there can be substantial effi ciency gains to estimating by FGLS rather than OLS.

### D. State- Year Panel Data: Monte Carlo

We next perform a Monte Carlo exercise to investigate the performance of various cluster- robust methods as the number of clusters becomes small. The analysis is based on the same state- year panel regression as in the previous subsection, with each state- year observation based on log- wages after partialling out the individual level covariates.

In each simulation, we draw a random set of G states (with replacement), where G takes values 6, 10, 20, 30, and 50. When a state is drawn, we take all years of data for that state. We then assign our DiD "policy" variable to half the states with the policy turned on midway through the time period. In these simulations, we perform tests of the null hypothesis that the slope coeffi cient of the policy variable is zero. As in Table 2, for G = 6 and 10 we perform 4,000 simulations, so we expect that 95 percent of these simulations will yield estimated test size in the range (0.043, 0.057). For larger G, there are 1,000 simulations and the 95 percent simulation interval is instead (0.036, 0.064).

We begin with the last column of Table 4, with G = 50 states. All tests aside from that based on default standard errors (Row 1) have rejection rates that are not appreciably different from 0.05 once we allow for simulation error.

As the number of clusters decreases, it becomes clear that one should use the T(G - 1) or T(G - 2) distribution for critical values and even this leads to mild overrejection with low G. The pairs cluster percentile- t bootstrap fails with few clusters, with rejection rate of only 0.005 when G = 6. For low G, the wild cluster percentile- t bootstrap has similar results with either two- point or six- point weights with very slight overrejection.

## XI. Concluding Thoughts

It is important to aim for correct statistical inference, many empirical applications feature the potential for errors to be correlated within clusters, and we need to make sure our inference accounts for this. Often this is straightforward to do using traditional cluster- robust variance estimators-but sometimes things can be tricky. The leading diffi culties are (1) determining how to defi ne the clusters, and (2) dealing with few clusters; however, other complications can arise as well. When faced with these diffi culties, there is no simple hard and fast rule regarding how to proceed. You need to think carefully about the potential for correlations in your model errors and

## Table 4

State- year panel data with differences- in- differences estimation Monte Carlo Rejection Rates of True Null Hypothesis (Slope = 0) with Different Number of Clusters and Different Rejection Methods

## Nominal 5% rejection rates

| 50 0.556                                                                                                                                                                                                 | 0.061 0.058 0.058 0.057 0.069 0.055 0.058                    |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------|
| 30 0.526 0.044 0.039 0.038 0.036                                                                                                                                                                         | 0.044 0.036 0.037                                            |
| Numbers of Clusters 20 0.545 0.065 0.052 0.052 0.050                                                                                                                                                     | 0.051 0.050 0.048                                            |
| 10 0.570 0.098 0.066 0.063 0.060                                                                                                                                                                         | 0.019 0.059 0.059                                            |
| 6 0.589 0.149 0.075 0.059 0.056                                                                                                                                                                          | value 0.005 0.050 0.056                                      |
| standard errors, T(N - k) for critical value on state, T(N - k) for critical value on state, T(G - 1) for critical value on state, T(G - 2) for critical value for standard error, T(G - 1) for critical | Rademacher two- point distribution Webb 6 point distribution |
| bootstrap                                                                                                                                                                                                | T methods bootstrap bootstrap,                               |
| Method cluster                                                                                                                                                                                           | percentile- cluster cluster cluster bootstrap,               |
| tests Default Cluster                                                                                                                                                                                    | Wild                                                         |
| Wald                                                                                                                                                                                                     |                                                              |
| Estimation                                                                                                                                                                                               |                                                              |
|                                                                                                                                                                                                          | Bootstrap                                                    |
| Pairs                                                                                                                                                                                                    | Pairs                                                        |
| Cluster                                                                                                                                                                                                  | Cluster                                                      |
| Wild                                                                                                                                                                                                     | Wild                                                         |
| Cluster Pairs                                                                                                                                                                                            | Cluster Pairs                                                |

Notes: March 1997-2012 CPS data, from IPUMS download. Models include state and year fi xed effects and a "fake policy" dummy variable that turns on in 1995 for a random subset of half of the states. For six and ten clusters, 4,000 Monte Carlo replications. For 20-50 clusters, 1,000 Monte Carlo replications. The bootstraps use 399

replications.

how that interacts with correlations in your covariates. In this essay, we have aimed to present the current leading set of tools available to practitioners to deal with clustering issues.

## References

- Abadie, Alberto, Alexis Diamond, and Jens Hainmueller. 2010. "Synthetic Control Methods for Comparative Case Studies: Estimating the Effect of California's Tobacco Control Program." Journal of the American Statistical Association 105(490):493-505.
- Acemoglu, Daron, and Jörn- Steffen Pischke. 2003. "Minimum Wages and On- the- Job Training." Research in Labor Economics 22:159-202.
- Andrews, Donald W.K., and James H. Stock. 2007. "Inference with Weak Instruments." In Advances in Economics and Econometrics, Theory and Applications: Ninth World Congress of the Econometric Society, Volume III, ed. Richard Blundell, Whitney K. Newey, and T. Persson, 122-73. Cambridge: Cambridge University Press.
- Angrist, Joshua D., and Victor Lavy. 2002. "The Effect of High School Matriculation Awards: Evidence from Randomized Trials." American Economic Review 99:1384-414.
- Angrist, Joshua D., and Jörn- Steffen Pischke. 2009. Mostly Harmless Econometrics: An Empiricist's Companion. Princeton: Princeton University Press.
- Arellano, Manuel. 1987. "Computing Robust Standard Errors for Within- Group Estimators." Oxford Bulletin of Economics and Statistics 49(4):431-34.
- Barrios, Thomas, Rebecca Diamond, Guido W. Imbens, and Michal Kolesár. 2012. "Clustering, Spatial Correlations and Randomization Inference." Journal of the American Statistical Association 107(498):578-91.
- Baum, Christopher F., Mark E. Schaffer, and Steven Stillman. 2007. "Enhanced Routines for Instrumental Variables/GMM Estimation and Testing." The Stata Journal 7(4):465-506.
- Bell, Robert M., and Daniel F. McCaffrey. 2002. "Bias Reduction in Standard Errors for Linear Regression with Multi- Stage Samples." Survey Methodology 28(2):169-79.
- Bertrand, Marianne, Esther Dufl o, and Sendhil Mullainathan. 2004. "How Much Should We Trust Differences- in- Differences Estimates?" Quarterly Journal of Economics 119(1): 249-75.
- Bester, C. Alan, Timothy G. Conley, and Christian B. Hansen. 2011. "Inference with Dependent Data Using Cluster Covariance Estimators." Journal of Econometrics 165(2): 137-51.
- Bhattacharya, Debopam. 2005. "Asymptotic Inference from Multi- Stage Samples." Journal of Econometrics 126:145-71.
- Bound, John, David A. Jaeger, and Regina M. Baker. 1995. "Problems with Instrumental Variables Estimation When the Correlation Between the Instruments and the Endogenous Explanatory Variable is Weak." Journal of the American Statistical Association 90(430): 443-50.
- Brewer, Mike, Thomas F. Crossley, and Robert Joyce. 2013. "Inference with Differences- in- Differences Revisited." Unpublished. http://www.iza.org/conference\_fi les/ PolicyEval\_2013/joyce\_r8616.pdf
- Cameron, A. Colin, Jonah G. Gelbach, and Douglas L. Miller. 2006. "Robust Inference with Multi- Way Clustering." NBER Technical Working Paper 0327.
- ---. 2008. "Bootstrap- Based Improvements for Inference with Clustered Errors." Review of Economics and Statistics. 90(3):414-27.
- ---. 2011. "Robust Inference with Multi- Way Clustering." Journal Business and Economic Statistics 29(2):238-49.
- Cameron, A. Colin, and Douglas L. Miller. 2011. "Robust Inference with Clustered Data." In Handbook of Empirical Economics and Finance, ed. Aman Ullah and David E. Giles, 1-28. Boca Raton: CRC Press.

- ---. 2012. "Robust Inference with Dyadic Data: With Applications to Country- Pair International Trade." University of California- Davis. Unpublished. http://cameron.econ.ucdavis .edu/research/Cameron\_Miller\_JHR\_2012\_July\_09.pdf
- Cameron, A. Colin, and Pravin K. Trivedi. 2005. Microeconometrics: Methods and Applications. Cambridge: Cambridge University Press.
- ---. 2009. Microeconometrics Using Stata. College Station: Stata Press.
- Carter, Andrew V., Kevin T. Schnepel, and Douglas G. Steigerwald. 2013. "Asymptotic Behavior of a t Test Robust to Cluster Heterogeneity." University of California- Santa Barbara. Unpublished. http://www.econ.ucsb.edu/~doug/researchpapers/Asymptotic%20Behavior%20 of%20a%20t%20Test%20Robust%20to%20Cluster%20Heterogeneity.pdf
- Cheng, Cheng, and Mark Hoekstra. 2013. "Pitfalls in Weighted Least Squares Estimation: A Practitioner's Guide." Texas A&amp;M University. Unpublished.
- Chernozhukov, Victor, and Christian Hansen. 2008. "The Reduced Form: A Simple Approach to Inference with Weak Instruments." Economics Letters 100(1):68-71.
- Conley, Timothy G. 1999. "GMM Estimation with Cross Sectional Dependence." Journal of Econometrics 92(1):1-45.
- Conley, Timothy G., and Christopher R. Taber. 2011. "Inference with 'Difference in Differences' with a Small Number of Policy Changes." Review of Economics and Statistics 93(1):113-25.
- Davidson, Russell, and Emmanuel Flachaire. 2008. "The Wild Bootstrap, Tamed at Last." Journal of Econometrics 146(1):162-69.
- Davis, Peter. 2002. "Estimating Multi- Way Error Components Models with Unbalanced Data Structures." Journal of Econometrics 106(1):67-95.
- Donald, Stephen G., and Kevin Lang. 2007. "Inference with Difference- in- Differences and Other Panel Data." Review of Economics and Statistics 89(2):221-33.
- Driscoll, John C., and Aart C. Kraay. 1998. "Consistent Covariance Matrix Estimation with Spatially Dependent Panel Data." Review of Economics and Statistics 80(4):549-60.
- Dufl o, Esther, Rachel Glennerster, and Michael Kremer. 2007. "Using Randomization in Development Economics Research: A Toolkit." In Handbook of Development Economics, Volume 4, ed. Dani Rodrik and Mark Rosenzweig, 3895-962. Amsterdam: North- Holland.
- Fafchamps, Marcel, and Flore Gubert. 2007. "The Formation of Risk Sharing Networks." Journal of Development Economics 83(2):326-50.
- Fernández- Val, Iván. 2009. "Fixed Effects Estimation of Structural Parameters and Marginal Effects in Panel Probit Models." Journal of Econometrics 150(1):70-85.
- Finlay, Keith, and Leandro M. Magnusson. 2009. "Implementing Weak Instrument Robust Tests for a General Class of Instrumental- Variables Models." Stata Journal 9(3):398-421.
- Fitzsimons, Emla, Bansi Malde, Alice Mesnard, and Marcos Vera- Hernández. 2012. "Household Responses to Information on Child Nutrition: Experimental Evidence from Malawi." IFS Working Paper W12/07.
- Foote, Christopher L. 2007. "Space and Time in Macroeconomic Panel Data: Young Workers and State- Level Unemployment Revisited." Working Paper 07-10, Federal Reserve Bank of Boston.
- Greenwald, Bruce C. 1983. "A General Analysis of Bias in the Estimated Standard Errors of Least Squares Coeffi cients." Journal of Econometrics 22(3):323-38.
- Hansen, Christian. 2007a. "Asymptotic Properties of a Robust Variance Matrix Estimator for Panel Data when T is Large." Journal of Econometrics 141(2):597-620.
- ---. 2007b. "Generalized Least Squares Inference in Panel and Multi- Level Models with Serial Correlation and Fixed Effects." Journal of Econometrics 141(2):597-620.
- Hausman, Jerry, and Guido Kuersteiner. 2008. "Difference in Difference Meets Generalized Least Squares: Higher Order Properties of Hypotheses Tests." Journal of Econometrics 144(2):371-91.

- Hemming, Karla, and Jen Marsh. 2013. "A Menu- Driven Facility for Sample- Size Calculations in Cluster Randomized Controlled Trails." Stata Journal 13(1):114-35.
- Hersch, Joni. 1998. "Compensating Wage Differentials for Gender- Specifi c Job Injury Rates." American Economic Review 88(3):598-607.
- Hoechle, Daniel. 2007. "Robust Standard Errors for Panel Regressions with Cross-sectional Dependence." Stata Journal 7(3):281-312.
- Hoxby, Caroline, and M. Daniele Paserman. 1998. "Overidentifi cation Tests with Group Data." NBER Technical Working Paper 0223.
- Ibragimov, Rustam, and Ulrich K. Müller. 2010. "T- Statistic Based Correlation and Heterogeneity Robust Inference." Journal of Business and Economic Statistics 28(4):453-68.
- Imbens, Guido W., and Michal Kolesar. 2012. "Robust Standard Errors in Small Samples: Some Practical Advice." NBER Working Paper 18478.
- Inoue, Atsushi, and Gary Solon. 2006. "A Portmanteau Test for Serially Correlated Errors in Fixed Effects Models." Econometric Theory 22(5):835-51.
- Kézdi, Gábor. 2004. "Robust Standard Error Estimation in Fixed- Effects Panel Models." Hungarian Statistical Review Special Number 9:95-116.
- King, Miriam, Steven Ruggles, J. Trent Alexander, Sarah Flood, Katie Genadek, Matthew B. Schroeder, Brandon Trampe, and Rebecca Vick. 2010. Integrated Public Use Microdata Series, Current Population Survey: Version 3.0. [Machine- readable database]. Minneapolis: University of Minnesota.
- Kish, Leslie. 1965. Survey Sampling. New York: John Wiley.
- Kish, Leslie, and Martin R. Frankel. 1974. "Inference from Complex Surveys with Discussion." Journal Royal Statistical Society B 36(1):1-37.
- Kleibergen, F., and R. Paap. 2006. "Generalized Reduced Rank Tests Using the Singular Value Decomposition." Journal of Econometrics 133(1):97-128.
- Klein, Patrick, and Andres Santos. 2012. "A Score Based Approach to Wild Bootstrap Inference." Journal of Econometric Methods 1(1):23-41.
- Kloek, T. 1981. "OLS Estimation in a Model Where a Microvariable Is Explained by Aggregates and Contemporaneous Disturbances Are Equicorrelated." Econometrica 49(1):205-207.
- Liang, Kung- Yee, and Scott L. Zeger. 1986. "Longitudinal Data Analysis Using Generalized Linear Models." Biometrika 73(1):13-22.
- MacKinnon, James G., and Halbert White. 1985. "Some Heteroskedasticity- Consistent Covariance Matrix Estimators with Improved Finite Sample Properties." Journal of Econometrics 29(3):305-25.
- MacKinnon, James, and Matthew D. Webb. 2013. "Wild Bootstrap Inference for Wildly Different Cluster Sizes." Queens Economics Department Working Paper Number 1314.
- McCaffrey, Daniel F., Robert M. Bell, and Carsten H. Botts. 2001. "Generalizations of Bias Reduced Linearization." Proceedings of the Survey Research Methods Section, American Statistical Association.
- Miglioretti, D.L., and P.J. Heagerty. 2006. "Marginal Modeling of Nonnested Multilevel Data using Standard Software." American Journal of Epidemiology 165(4):453-63.
- Moulton, Brent R. 1986. "Random Group Effects and the Precision of Regression Estimates." Journal of Econometrics 32:385-97.
- ---. 1990. "An Illustration of a Pitfall in Estimating the Effects of Aggregate Variables on Micro Units." Review of Economics and Statistics 72(3):334-38.
- Newey, Whitney K., and Kenneth D. West. 1987. "A Simple, Positive Semi- Defi nite, Heteroscedasticity and Autocorrelation Consistent Covariance Matrix." Econometrica 55(3):703-708.
- Petersen, Mitchell A. 2009. "Estimating Standard Errors in Finance Panel Data Sets: Comparing Approaches." Review of Financial Studies 22(1):435-80.

- Pfeffermann, Daniel, and Gaf Nathan. 1981. "Regression Analysis of Data from a Cluster Sample." Journal American Statistical Association 76(375):681-89.
- Rabe- Hesketh, Sophia, and Anders Skrondal. 2012. Multilevel and Longitudinal Modeling Using Stata, Volumes I and II, Third Edition. College Station: Stata Press.
- Rogers, William H. 1993. "Regression Standard Errors in Clustered Samples." Stata Technical Bulletin 13:19-23.
- Satterthwaite, F. E. 1946. "An Approximate Distribution of Estimates of Variance Components." Biometrics Bulletin 2(6):110-14.
- Schaffer, Mark E., and Steven Stillman. 2010. "xtoverid: Stata Module to Calculate Tests of Overidentifying Restrictions after xtreg, xtivreg, xtivreg2 and xthtaylor." http://ideas.repec .org/c/boc/bocode/s456779.html
- Scott, A.J., and D. Holt. 1982. "The Effect of Two- Stage Sampling on Ordinary Least Squares Methods." Journal American Statistical Association 77(380):848-54.
- Shah, Bbabubhai V., M.M. Holt, and Ralph E. Folsom. 1977. "Inference About Regression Models from Sample Survey Data." Bulletin of the International Statistical Institute Proceedings of the 41st Session 47(3):43-57.
- Shore- Sheppard, L. 1996. "The Precision of Instrumental Variables Estimates with Grouped Data." Princeton University Industrial Relations Section Working Paper 374.
- Solon, Gary, Steven J. Haider, and Jeffrey Wooldridge. 2013. "What Are We Weighting For?" NBER Working Paper 18859.
- Staiger, Douglas, and James H. Stock. 1997. "Instrumental Variables Regression with Weak Instruments." Econometrica 65:557-86.
- Stock, James H., and Mark W. Watson. 2008. "Heteroskedasticity- robust Standard Errors for Fixed Effects Panel Data Regression." Econometrica 76(1):155-74.
- Stock, James H., and M. Yogo. 2005. "Testing for Weak Instruments in Linear IV Regressions." In Identifi cation and Inference for Econometric Models, ed. Donald W.K. Andrews and James H. Stock, 80-108. Cambridge: Cambridge University Press.
- Thompson, Samuel. 2006. "Simple Formulas for Standard Errors that Cluster by Both Firm and Time." SSRN paper. http://ssrn.com/abstract=914002.
- ---. 2011. "Simple Formulas for Standard Errors that Cluster by Both Firm and Time." Journal of Financial Economics 99(1):1-10.
- Webb, Matthew D. 2013. "Reworking Wild Bootstrap Based Inference for Clustered Errors." Queens Economics Department Working Paper 1315.
- White, Halbert. 1980. "A Heteroskedasticity- Consistent Covariance Matrix Estimator and a Direct Test for Heteroskedasticity." Econometrica 48(4):817-38.
- ---. 1984. Asymptotic Theory for Econometricians. San Diego: Academic Press.
- Wooldridge, Jeffrey M. 2003. "Cluster- Sample Methods in Applied Econometrics." American Economic Review 93(2):133-38.
- ---. 2006. "Cluster- Sample Methods in Applied Econometrics: An Extended Analysis." Michigan State University. Unpublished. http://econ.ucsb.edu/~doug/245a/Papers/Cluster %20Sample%20Methods%20in%20Applied%20Econometrics.pdf
- ---. 2010. Econometric Analysis of Cross Section and Panel Data. Cambridge: MIT Press.
- Yoon, Jungmo, and Antonio Galvao. 2013. "Robust Inference for Panel Quantile Regression Models with Individual Effects and Serial Correlation." Unpublished.
