---
title: "A field experiment on trialsourcing and the effect of contract types on outsourced software development"
source: "references/candidates/slr-2026/Jorgensen and Grov - 2021 - A field experiment on trialsourcing and the effect of contract types on outsourced software development.pdf"
type: "paper"
pages: 4
converter: "docling, ocr=regions"
converted: "2026-11-03"
---

![Image](Jorgensen%20and%20Grov%20-%202021%20-%20A%20field%20experiment%20on%20trialsourcing%20and%20the%20effect%20of%20contract%20types%20on%20outsourced%20software%20development_artifacts/image_000000_e104a88b43e20fbb165e3da1fc6c8384a3af7eece411bbb9fe01506d5c97310e.png)

Contents lists available at ScienceDirect

# Information and Software Technology

[journal homepage: www.elsevier.com/locate/infsof](https://www.elsevier.com/locate/infsof)

![Image](Jorgensen%20and%20Grov%20-%202021%20-%20A%20field%20experiment%20on%20trialsourcing%20and%20the%20effect%20of%20contract%20types%20on%20outsourced%20software%20development_artifacts/image_000001_10f4e3be5ad6821e56d6b823dbbea14aa25eecaa4dd3b4f7ef51aac81ff19a72.png)

## A field experiment on trialsourcing and the effect of contract types on outsourced software development

![Image](Jorgensen%20and%20Grov%20-%202021%20-%20A%20field%20experiment%20on%20trialsourcing%20and%20the%20effect%20of%20contract%20types%20on%20outsourced%20software%20development_artifacts/image_000002_72db45e0a04cb684ad399723677fb38cba9dc1b35049dae11e8b4c958cb3f714.png)

![Image](Jorgensen%20and%20Grov%20-%202021%20-%20A%20field%20experiment%20on%20trialsourcing%20and%20the%20effect%20of%20contract%20types%20on%20outsourced%20software%20development_artifacts/image_000003_6a776bfd3c812017636e7f71e06a38d12a5af0bead3e6a1d4f34b37cd4c96f3a.png)

Magne Jørgensen a,* , Jon Grov b

- a Simula Metropolitan Center for Digital Engineering &amp; Oslo Metropolitan University

b Langs Rådgiving

![Image](Jorgensen%20and%20Grov%20-%202021%20-%20A%20field%20experiment%20on%20trialsourcing%20and%20the%20effect%20of%20contract%20types%20on%20outsourced%20software%20development_artifacts/image_000004_e7d990f13679a65d673285a8586a2eee1e282f486ad2b9ba05a287a079f05cb3.png)

## A R T I C L E I N F O

Keywords: Outsourcing Software development skill Contract types Empirical study

## A B S T R A C T

Context: To ensure the success of software projects, it is essential to select skilled developers and to use suitable work contracts.

Objective: This study tests two hypotheses: (i) the use of work-sample testing (trialsourcing) improves the se­ lection of skilled software developers; and (ii) the use of contracts based on hourly payment leads to better software project outcomes than fixed-price contracts.

Method: Fifty-seven software freelancers with relevant experience and good evaluation scores from previous clients were invited to complete a two-hour long trialsourcing task to qualify for a software development project. Thirty-six developers completed the trialsourcing task with acceptable performance, and, based on a stratified random allocation process, were asked to give a proposal based on an hourly payment or a fixed-price contract. Eight hourly payment-based and eight fixed-priced proposals were accepted. The process and product charac­ teristics of the completion of these 16 projects were collected and analysed.

Results and Conclusion: While the use of trialsourcing may have prevented the selection of developers with insufficient skills, the performance on the trialsourcing task of the selected developers did, to a large extent, not predict their performance on the projects. The use of hourly payments seems to have led to lower costs than fixed-price contracts, but not to improved processes or products. We plan to follow up these results with research on how to design more skill-predictive trialsourcing tasks, and when and why different project contexts give different contract consequences.

## 1. Introduction

If you need someone to build a software system for you and take a look at one of the many freelancing web-sites, you will find that there are literally millions of software developers and companies out there. Many of them are willing to help you with your software development work for a fee, and have excellent scores from previous clients and CVs documenting extensive amounts of relevant experience. What should you do to ensure the success of your project for a reasonable cost? A common approach is to invite a selection of developers with very good client scores and relevant experience to quote a fixed price for the project, and then to select one from those quoting the lowest prices [1]. However, this selection process and choice of contract are not in alignment with some of the empirical research on skill assessment and the effects of different types of contract. The results reported in [2-5] suggest that skill should instead be evaluated based on performance on well-designed test tasks or work-sample tasks (trialsourcing), and that the information given in CVs and evaluations by previous clients are not reliable indicators of skill. The majority of the studies that have compared the outcomes of software projects with fixed price and hourly payment-based contracts find higher frequencies of problems with the projects, higher costs and worse project outcomes for fixed price con­ tracts (for a summary, see [6]).

Prior research on skill testing and types of contract in a software development context has been based on observational studies. While strong in terms of external validity, observational studies are weaker when it comes to claiming causality (internal validity). To improve on this situation, we designed a controlled field experiment in the context of a freelance software development, to test the following hypotheses:

H1a: Trialsourcing is useful to avoid selecting software developers who have received good evaluations from previous clients and who have good CVs, but nevertheless have insufficient development skills for project completion.

* Corresponding author. E-mail addresses: magnej@simula.no (M. Jørgensen), jon.grov@langs.no (J. Grov).

H1b: Performance on a trialsourcing task, by those assessed to have sufficient project completion skill, predicts performance on the full project.

H2a: The use of fixed-price contracts gives higher project costs than the use of hourly payments.

H2b: The use of fixed-price contracts gives lower quality of the products and processes than the use of hourly payments.

## 2. Design of the experiment

The experiment was designed and executed as outlined in Fig. 1.

The information about the developers, including their client scores, recruitment procedures and payment mechanisms, was provided by a large freelancer website. We acted as the client, and aimed to ensure similar treatment of all selected developers. All communication with the developers was documented. We accepted delivery of a system only after we had tested it and it had met all the specified requirements. The selected developers were unaware of that we had accepted sixteen, i.e., more than their own, proposal.

The system to be developed in Step V should read information about various types of relationships, such as the number of offshoring con­ tracts between different countries, from a file and visualise this infor­ mation on a world map. The system was expected to be written in JavaScript, HTML and CSS, and to be executable either from a HTTP server or through Node.js.

The trial task completed in Step II formed part of that system to be completed in Step V, and consisted of the following two requirements: (i) read data from a csv-file, and (ii) calculate a set of derived values and present them in a readable way. The time allotted for completion of the trial task, completed by the developers at their own locations, was two hours. The trial task and the full specification are included as supple­ mentary material.

The evaluation of the full project included code assessment measures using the code analysis tool SonarQube, including lines of code, number of code smells, cyclomatic complexity (difficulty to test) and cognitive complexity (difficulty to understand). 1 In addition, we assessed the developer-client relationship throughout the execution of the project based on the documented communication.

The estimate of the effort required for an extension to the system in Step VI was included in order to assess how costly the delivered system would be to maintain and develop further, i.e. the lifetime cost.

Informed consents by the developers, in the format of contracts of the work completion conditions, were collected.

## 3. Results

### 3.1. The developers

Of the 57 invited developers, 36 accepted the invitation to complete the two-hour paid trial task. These developers had, on average, a free­ lancer success score of 98.3% 2 ; completed 96 prior projects, and 6.9 years of experience. All but two had a relevant Bachelor's or Master's degree and all had prior experience in the requested technologies.

### 3.2. The trial task

All developers were given, by the second author of this paper, a score based on the ability of their trial task solutions to meet the two specified requirements. The scores per requirement was as follows: zero (no so­ lution provided, or work of little or no value), one (partly correct, but with major errors), two (correct, with minor errors), and three (correct), resulting in total scores of between zero and six. Two of the developers spent more than the maximum of two hours. To ensure their perfor­ mance was comparable with the others, we reduced their scores to reflect how much work we believed they had completed within two hours.

1 A description of these measures and their implementation can be found at: docs.sonarqube.org/latest/user-guide/metric-definitions/

2 This was provided by the freelancer company and based on client satis­ faction ratings with values from 1 (low) to 5 (high)

The two-hour completion limit turned out to be insufficient for most of the developers, resulting in many low scores. Only five developers achieved scores of five or six, while three received scores of three or four, nineteen had scores of one or two, and nine scored zero.

The observation that as many as nine (25%) got a score of zero suggests that there is a substantial risk of selecting a developer with a low ability to complete a project, even when selecting from developers with excellent references from previous clients, relevant experience and good CVs. We do not know how the developers with a score of zero would have performed on the full project, as we did not select them. It is likely, however, that selecting these developers would have led to problematic projects. One of the developers with a score of zero wrote: "Phew! I haven't done anything like this in years - I didn't do very well, or very much, to be honest. I would probably need more time to handle some­ thing like this, as my math skills are a bit rusty. I'm not sure it's worth sending what I have, as I basically have nothing." We assess this result as sup­ porting our Hypothesis H1a.

### 3.3. The full project

The solutions delivered by the 16 developers who were selected to complete the project varied greatly in terms of the estimated hours (between 7.5 and 152), the actual hours spent (between 9 and 96), the cost in USD (between 180 and 4000), lines of code (between 319 and 3277), cyclomatic complexity (between 48 and 211), cognitive complexity (between 54 and 346), and number of code smells (between 0 and 34), i.e., large differences in terms of productivity and charac­ teristics of solutions to the same problem within the same programming environment.

Based on an analysis of the written documentation, we made a judgement-based categorisation of the provider-client relationship as follows: � 1 (difficult communication and need for a great deal of client follow-up), 0 (only minor challenges in the relationship), and 1 (no challenges, good communication). Two of the developers received a score of � 1, while two had a score of 0 and the remaining 12 had a score of 1.

Our analysis of the use of the trial task score as an indicator of per­ formance on the full project showed no support for Hypothesis H1b. The correlations (Pearson's r) between the score on the trial task and our project performance indicators were as follows: actual work-hours spent � 0.05 (p=0.84); lines of code written 0.40 (p=0.12); cyclomatic complexity of code 0.17 (p=0.52); cognitive complexity of code 0.31 (p=0.25); number of code smells 0.63 (p=0.01); and provider-client relationship 0.24 (p=0.38). This suggests that the developers with the best performance on the trial task spent about the same number of hours, wrote more lines of code, produced more complex code, had more code smells, and had a slightly better relationship with the client than those with worse trial task performance. The results suggest that it is not necessarily sufficient for the trial task to be a representative part of the full project, to be predictive of the performance on the full project.

An analysis of the effect of contract type on project cost showed that the mean cost of developers with fixed-price contracts was 1464 USD, compared with 976 USD for those with hourly payment contracts (p=0.15 3 ). The relatively large difference (50% increase in cost) may to some extent have been caused by the tendency to over-estimate the complexity of the software development work, with a mean percentage over-estimation of effort of 34%. While this increase in cost supports Hypothesis H2a, it is not clear to what extent it can be generalised to a context involving under-estimation of effort.

3 This and the following tests of differences in mean values are all one-sided ttests.

Fig. 1. The process steps of the experiment

![Image](Jorgensen%20and%20Grov%20-%202021%20-%20A%20field%20experiment%20on%20trialsourcing%20and%20the%20effect%20of%20contract%20types%20on%20outsourced%20software%20development_artifacts/image_000005_4fbba3b280f3a0a58b506c2e7ef13abd35b0bafde9518353d62f8ce2edf60463.png)

Developers with hourly payment contracts had lower average values for estimated hours (42.8 vs. 62.5, p=0.10), approximately the same actual hours spent (41.7 vs, 41.1, p=0.48), much less biased 4 estimates (1% too low vs. 71% too high estimates, p=0.07), much more accurate estimates (14% vs. 84% error, p=0.07), about the same cyclomatic complexity of code (106.9 vs. 101.4, p=0.40), about the same cognitive complexity of code (125.1 vs. 129.8, p=0.46), about the same number of code smells (9.1 vs. 9.8, p=0.45), a slightly better relationship with the client (0.75 vs. 0.50, p=0.25), and higher estimates for the extension of the system (45.2 vs. 33.8, p=0.17). The above results do not provide much support for Hypothesis H2b.

One interesting observation is the much lower bias and better ac­ curacy of the hourly payment estimates. For example, six of the eight hourly paid developers had estimation errors of three hours or less. This may have been a consequence of that many of the developers who were hourly paid seemed to have interpreted their effort estimates (which formed part of their project proposal) as the work-hours they were allowed to use, not just as a best guess on how much effort they would need. In spite of this potentially cost-increasing behaviour, the average cost for the fixed-price projects was higher than that for the hourly paid projects.

One should be careful about generalizing our results to other con­ texts, for example to contexts with larger or different types of trial tasks and use of developer teams instead of individual programmers. The results do, however, exemplify that smaller task, in spite of high rele­ vance of the task, may not be sufficient to predict future performance of skilled developers and that the choice of contract type may have a substantial effect on the cost of software projects.

## 4. Conclusion

The work reported in this paper may be the first controlled field experiment assessing the usefulness of trialsourcing and with stratified random allocation of contract type to software projects. The results provide some, although not very strong, support for the use of work sample (trial) task performance to exclude developers with insufficient development skills, but little or no support of the use of a small trial task as a predictor of project performance among the qualified developers. We found lower costs with hourly payments than with fixed-price con­ tracts, but no systematic differences in the process or outcome of the project. We plan to follow up with more controlled field experiment on how to design more predictive trial tasks and on how different contract types may affect the process and outcome of a project in contexts with a tendency towards under-estimation.

4 Estimation bias is measured as (actual effort - estimated effort)/actual effort, while estimation accuracy is the absolute value of the bias.

## Credit author statement

Magne Jørgensen: Study design, experiment execution, analysis and paper writing. Jon Grov: Study design, experimental execution, analysis and paper writing.

## Declaration of Competing Interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

## Supplementary materials

Supplementary material associated with this article can be found, in the online version, at doi:10.1016/j.infsof.2021.106559.

## References

- [1] [C. Liang, Y. Hong, B. Gu, Effects of IT-enabled monitoring systems in online labor markets, in: Proceedings of International Conference on Information Systems, Dublin, 2016.](http://refhub.elsevier.com/S0950-5849%2821%2900043-4/sbref0001)
- [2] [M. Jørgensen, G.R. Bergersen, K. Liestøl, Relations between effort estimates, skill indicators, and measured programming skill, IEEE Transactions on Software Engineering (2020) (in press).](http://refhub.elsevier.com/S0950-5849%2821%2900043-4/sbref0002)
- [3] [M. Jørgensen, Better selection of software providers through trialsourcing, IEEE Software 33 (5) (2015) 48-53.](http://refhub.elsevier.com/S0950-5849%2821%2900043-4/sbref0003)

### M. Jørgensen and J. Grov

- [4] [G.R. Bergersen, D.I. Sjøberg, T. Dybå, Construction and validation of an instrument for measuring programming skill, IEEE Transactions on Software Engineering 40 (12) (2014) 1163-1184.](http://refhub.elsevier.com/S0950-5849%2821%2900043-4/sbref0004)
- [5] [P.L. Roth, P. Bobko, L.A. McFarland, A meta-analysis of work sample test validity: Updating and integrating some classic literature, Personnel Psychology 58 (4) (2005) 1009-1037.](http://refhub.elsevier.com/S0950-5849%2821%2900043-4/sbref0005)
- [6] [M. Jørgensen, P. Mohagheghi, S. Grimstad, Direct and indirect connections between type of contract and software project outcome, International Journal of Project Management 35 (8) (2017) 1573-1586.](http://refhub.elsevier.com/S0950-5849%2821%2900043-4/sbref0006)
