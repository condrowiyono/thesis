---
title: "Open Access"
source: "references/candidates/slr-2026/Berriche and Loulizi - 2025 - Prediction of failures in the project management knowledge areas using optimized ensemble models in software companies.pdf"
type: "paper"
pages: 24
converter: "docling, ocr=regions"
converted: "2026-11-02"
---

## RESEARCH

# Open Access

![Image](Berriche%20and%20Loulizi%20-%202025%20-%20Prediction%20of%20failures%20in%20the%20project%20management%20knowledge%20areas%20using%20optimized%20ensemble%20models%20in%20software%20companies_artifacts/image_000000_b08cf5a18f5f5698f2abd66c82c3458397a6ea0d198eae1091a8ff20fe36a367.png)

## Abstract

Project management involves coordinating various tasks and phases to achieve specific goals. Artificial Intelligence has the potential to enhance decision-making by providing data-driven insights. However, its application in project management, especially for predicting project failures, is still not widespread. This study investigates how hyperparameter tuning and ensemble learning techniques can improve the accuracy of predicting project failures. We applied grid search to optimize several classical machine learning models, including K-Nearest Neighbors, Support Vector Machine, Decision Tree, and Logistic Regression, with average accuracies of 92.46, 93.61, 93.60, and 84.74%, respectively. Our optimized classical machine learning models' accuracies outperformed state-of-the-art techniques. To further improve performance, ensemble techniques such as soft voting, hard voting, and stacking were explored. Combinatorial optimization was used to identify the most effective set of base learners for ensemble methods. The best soft voting combination-DT, KNN, LR, and CatBoost-achieved an accuracy of 93.21%. The stacking model with DT, KNN, and LR as base-learners and SVM as the meta-learner performed best, reaching 93.73%. CatBoost demonstrated the best accuracy, achieving 94.02%, and demonstrated the best generalization. These models showed strong performance in predicting failures related to scope and cost management but were less accurate when predicting failures in human resource management. Finally, the SHAP model showed that the 'Reason for Fail' feature demonstrated the largest impact on the prediction of all classes, while the project manager's education is an important predictor of cost overruns.

Keywords AI, Machine learning, Ensemble learning, Hyperparameter tuning, Project management, Combinatorial optimization

## 1 Introduction

Project management is a discipline that includes planning, executing, and controlling projects to achieve a specific goal. The ability to deliver projects with minimal resource waste, while achieving the desired project outcomes, is important for an organization's success [1]. However, traditional project management methods are unsuitable to deal

© The Author(s) 2025. Open Access This article is licensed under a Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License, which permits any non-commercial use, sharing, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons licence, and indicate if you modified the licensed material. You do not have permission under this licence to share adapted material derived from this article or parts of it. The images or other third party material in this article are included in the article's Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included in the article's Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy of this licence, visit http://creativecommons.org/licens es/by-nc-nd/4.0/.

## Prediction of failures in the project management knowledge areas using optimized ensemble models in software companies

Lamia Berriche 1* and Abderrazak Loulizi 2

*Correspondence: Lamia Berriche lberriche@psu.edu.sa 1 Computer Science Department, Prince Sultan University, Riyadh, Kingdom of Saudi Arabia 2 Graduate School of Management, Management and Science University, Shah Alam, Selangor Darul Ehsan, Malaysia with the increasing complexity of modern projects [2]. This limitation leads to problems such as project delays, budget overruns, and even the failure to meet project objectives [3].

![Image](Berriche%20and%20Loulizi%20-%202025%20-%20Prediction%20of%20failures%20in%20the%20project%20management%20knowledge%20areas%20using%20optimized%20ensemble%20models%20in%20software%20companies_artifacts/image_000001_75dbd30d08ce361f066258dbd51a7d21c364664c7f2a8996489de1475cfd3623.png)

Artificial Intelligence (AI) provides solutions by automating repetitive tasks, such as data entry, scheduling, and analyzing large datasets. This helps reduce operational costs and enhance decision-making [4]. The performance of AI systems depends on the accuracy, completeness, relevance, and consistency of the data they are trained on and the models used, such as poor-quality data and inappropriate model selection can lead to unreliable outcomes [5]. AI systems are nowadays used for enhancing decision-making [6] and problem-solving in critical sectors such as healthcare [7], finance [8], manufacturing [9], and logistics [9]. Machine learning, a branch of AI, enables systems to analyze data, recognize patterns, and make predictions, using techniques such as Decision Trees (DT), Random Forests (RF), Support Vector Machines (SVM), K-Nearest Neighbors (KNN), Naive Bayes (NB) classifiers, and Logistic Regression (LR) [10]. Ensemble learning is an AI technique based on combining multiple models, base learners, to produce a more accurate prediction than single models [11]. By aggregating the predictions of several models, ensemble methods can achieve high accuracy, reduce variance, and increase robustness compared to individual models. Ensemble approaches include bagging, boosting, voting, and stacking, each leveraging the strengths of different algorithms or diverse data subsets to improve performance [12].

In project management, being able to predict and address potential failures is critical, especially when considering the ten key Project Management Knowledge Areas (PMKA) outlined in the Project Management Body of Knowledge (PMBOK), which include scope, time, cost, quality, human resources, communication, risk, procurement, and stakeholder management [13]. Each of these areas has its challenges and risks that may affect the whole project's success. Traditional risk assessment methods often depend on expert knowledge, which might miss gaps that could lead to project failures. For example, the Earned Value Management model often struggles to accurately predict outcomes due to the complexities of modern projects [14]. Predictive project analytics aims to solve this problem by leveraging data science and providing a thorough assessment of risks beyond expert opinions [13]. By incorporating AI, project managers can leverage advanced algorithms to analyze datasets, anticipate potential failures, implement timely interventions, and optimize resources [15]. This approach eventually improves project delivery across all knowledge areas [16].

Predicting failures in the PMKAs is critical for mitigating risks that lead to project delays, budget overruns, and stakeholder dissatisfaction. Proactive identification of these failures enables organizations to implement early corrective measures. Previous studies focused on predicting failure in a specific PMKA, like schedule delays [17] or cost overruns [18]. This restricted focus makes it more difficult to determine which PMKA is most at risk in a particular software project. For software companies, classifying failures into a specific PMKA is important because it allows for the accurate identification of weak areas. With multi-class classification, organizations can address failures at a fine level, which directly increases the resilience of underperforming knowledge areas in software projects. Taye et al. [19] showed that multi-class PMKA failure prediction using machine learning is feasible, with SVM achieving 92% accuracy. However, their approach relied on basic machine learning models without hyperparameter tuning.

Hyperparameter tuning is crucial because it optimizes model performance by adjusting algorithmic settings which affects prediction accuracy and generalizability [20].

While previous research has shown the feasibility of predicting PMKA failures using basic machine learning models, there remain gaps in optimizing these models. Moreover, the potential of ensemble learning methods-known for combining the strengths of individual models to produce more robust predictions-has not been fully explored in this context. Our research seeks to address this gap by investigating hyperparameter tuning of basic machine learning models for PMKA failure prediction and exploring the application of advanced machine learning techniques, specifically ensemble models, to predict PMKAs' failures. By leveraging these models, the study aims to improve the accuracy of failure predictions, enabling proactive risk management and more effective decision-making in the context of software project management. In this work, we:

- Propose optimized classical machine learning algorithms such as Logistic Regression, Decision Trees, Support Vector Machine, and K-Nearest Neighbors for predicting PMKA failures in software projects.
- Propose optimized ensemble learning techniques such as bagging, boosting, stacking, and voting for predicting failures in project knowledge areas.
- Develop a framework for optimizing voting and stacking models.
- Provide a comprehensive evaluation of the proposed models using various performance measures, including recall, precision, accuracy, and F-score.
- Validate the model using a real dataset.

In Section 2, we present an overview of project management knowledge areas and project failure. Also, we introduce the ensemble learning technique and give some related research. In Section 3, we present our methodology. Section 4 is related to the experiments and results, Section 5 focuses on the practical application of our approach in project management. Finally, we conclude our work in Section 6.

## 2 Literature review

In this section, we will first present project management knowledge areas. Then, we will explain ensemble learning techniques. Finally, we will give an overview of related works.

### 2.1 Project management knowledge areas and project failure

There are ten project management knowledge areas [21]. Each knowledge area describes key processes and techniques that project managers should use to ensure their projects are completed on time, within budget, and to the satisfaction of stakeholder requirements. Each knowledge area has its inputs, tools, and techniques, and outputs used to manage various aspects of the project. Project Integration Management (PIM) is about coordinating various project elements and processes to ensure project success. Project Scope Management (PSM) focuses on defining and controlling what is included in the project. Project Time Management (PTM) is concerned with scheduling project activities and ensuring timely completion. Project Cost Management (PCoM) deals with estimating, budgeting, and controlling project costs. Project Quality Management (PQM) focuses on ensuring that project deliverables meet quality standards. Project Human Resources Management (PHRM) is about managing project resources such as human resources, materials, and equipment. Project Communication Management (PCmM)

focuses on effective communication within the project team and stakeholders. Project Procurement Management (PPM) involves acquiring goods and services for the project. Project Risk Management (PRM) focuses on identifying, analyzing, and responding to project risks. Project Stakeholders Management (PSTM) involves managing relationships with project stakeholders. The PMKAs with their abbreviation are shown in Table 1. However, it is also worth noting that effective project management involves integrating these knowledge areas and other broader practices, including leadership, ethics, and stakeholder engagement.

Project management failure is the inability of a project to meet its defined objectives, timelines, scope, budget, or quality standards. Failure in project management can be related to weaknesses in one or more knowledge areas.

### 2.2 Ensemble learning

Classification is a machine learning technique where the goal is to assign input data to predefined classes. In a classification task, a model learns from labeled training data to identify patterns and relationships to predict the class labels for unseen data. While classical machine learning techniques, such as KNN, SVM, DT, and LR, are effective, they can suffer from overfitting, underfitting, or a lack of generalization. Ensemble methods are based on the aggregation of the outputs of various single models, which can effectively improve performance. This leads to a more precise and reliable final estimate that is less susceptible to the fluctuations or uncertainties inherent in any single estimation approach [22]. Techniques of ensemble learning are voting, stacking, bagging, and boosting [23].

- (i) Voting: In the voting technique, several single classifier models called base learners are employed. There are two types of voting techniques: soft and hard. The first technique is majority voting, where the class that is predicted by most of the base learners is chosen as the final prediction. The second technique is soft voting, where each base learner provides a probability distribution over the classes. The final prediction is determined by averaging these probability distributions across all models and selecting the class with the highest average probability [24].

Table 1 Project management knowledge area

|    | Abbreviation   | Name of the PKMA                   | Description                                                                    |
|----|----------------|------------------------------------|--------------------------------------------------------------------------------|
|  1 | PCmM           | Project Communication Management   | Communication within the project team and stakeholders                         |
|  2 | PCoM           | Project Cost Management            | Estimating, budgeting, and controlling project costs                           |
|  3 | PHRM           | Project Human Resources Management | Managing project resources such as human re- sources, materials, and equipment |
|  4 | PIM            | Project Integration Management     | Coordinating various project elements and processes                            |
|  5 | PPM            | Project Procurement Management     | Acquiring goods and services for the project                                   |
|  6 | PQM            | Project Quality Management         | Ensuring that project deliverables meet quality standards                      |
|  7 | PRM            | Project Risk Management            | Identifying, analyzing, and responding to project risks                        |
|  8 | PSTM           | Project Stakeholders Management    | Managing relationships with project stakeholders                               |
|  9 | PSM            | Project Scope Management           | Defining and controlling the scope of the project                              |
| 10 | PTM            | Project Time Management            | Scheduling project activities and ensuring timely completion                   |

- (ii) Stacking: Stacking combines the predictions of base models, trained on the original dataset, hierarchically. The outputs of these base models are used as inputs to train a meta-model, which learns to optimally combine the base models' predictions.
- (iii) Bagging: Bagging is a bootstrap aggregation, an ensemble learning method where base models are trained on a random subset of the original training data selected with replacement. The final prediction is made by aggregating the outputs of the base models by majority voting. Bagging helps to reduce overfitting by using different data at each base model. Examples of bagging methods are bootstrap aggregating, RF, and Extremely Randomized Trees (Extra Trees). In bootstrap aggregation, the base learners can be any type of machine learning model [25]. Random Forest uses DT as base learners [26]. Extra trees add randomness to the feature selection process [27].
- (iv) Boosting: Boosting combines weak learners to create a stronger model. Examples of boosting methods are AdaBoost, Gradient Boosting, Extreme Gradient Boosting (XGBoost), and Categorical Boosting (CatBoost). AdaBoost iteratively trains DT on different distributions of the training data and optimizes an exponential loss function [28]. Gradient boosting is a generalization of AdaBoost that optimizes any type of loss function [29]. XGBoost uses different optimization of various types of loss functions, and it controls overfitting by using regularization [30]. CatBoost handles categorical features and provides automatic feature importance calculation and overfitting prevention [31]. Tanha et al. [32] and Bentéjac et al. [33] evaluated boosting algorithms such as AdaBoost, GradientBoost, XGBoost, CatBoost, and LightGBM. Their results showed that the CatBoost classifier outperformed other boosting classifiers for categorical features.

Ensemble learning techniques were used for different applications such as computer vision [34, 35], health data [36-41] sentiment analysis [42], and natural language processing [43].

### 2.3 Previous work

In this section, we begin by exploring state-of-the-art machine learning techniques applied to project management. We then examine ensemble learning methods and their integration with other advanced approaches.

#### 2.3.1 Machine learning

Machine learning has been implemented for predictive and corrective purposes in PM. In [44], the authors proposed an expert system that generates automatic plans. Reddy et al. [45] proposed the integration of machine learning to improve various task estimation, team velocity, and turnaround time prediction. They applied reinforcement learning to identify the appropriate person responsible for the issue fix/enhancement. They found that RF gives the best accuracy. Authors in [46] used an unsupervised machine learning approach for the estimation of risk contingency budget in projects. They integrated the expected monetary value, binomial distribution, and k-means clustering. Dam et al. [47] proposed an AI-based framework for Agile projects. They proposed to integrate an analytics engine, a planning engine, and an optimization engine. Their framework is not yet tested as a prototype nor evaluated. For failure prediction, Taye et al. [19] used a classical machine learning approach to predict failures in project management knowledge areas for software companies. They collected a dataset including PMKA. After preprocessing, they used SVM, RF, and LR to predict failures in each knowledge area. The best accuracy of 92.13% was reached by SVM. Al mnasser et al. [48] used artificial neural networks (ANN) to predict time and cost overruns in construction projects. They used a dataset of 48 projects. They tuned their ANN model using Tabu search. The accuracy of the tuned model reached 92.2%. Herrero et al. [49] used machine learning to predict the success of infrastructure projects at the global level. They employed a real-life dataset from the World Bank. They used extreme learning machine learning algorithms. Their results show that the predictability of the success of projects depends on the specific industry and region in which the project operates, with projects in the Telecommunication sector and Sub-Saharan Africa exhibiting the highest rates.

#### 2.3.2 Ensemble learning

The Multi-Layer Perceptron (MLP), RF, and SVM approaches were used to provide an estimation of the project effort in [50]. In [51], the authors applied an MLP in conjunction with feature selection and hyperparameter tuning for software development effort estimation. They found that their Mean Absolute Residual Error on effort estimation is lower than that found in [52] where a TreeBoost model is proposed. In [53], the authors propose an optimized weighted ensemble model that combines LR, DT, RF, and gradient boosting. The optimization is applied to the weights of the base classifiers using a grid search approach. Their dataset includes 335 software projects. Using this technique, they reached 91.6% accuracy.

In [54], Ensemble of Reduced Deep Regression (ERDeR) combined statistical shrinkage with ensemble approaches to reduce overfitting and improve generalization in deep regression tasks. The hybrid approach addresses limitations of standalone deep regression models, such as high variance and sensitivity to noisy data, by leveraging the biasreduction properties of shrinkage and the stability of ensembles. The proposed model was applied to Monte Carlo simulation data and three real datasets, including Boston House Price, Real Estate Valuation, and Gold Price per Ounce. The framework demonstrated improved accuracy and robustness across benchmark datasets. Random forest with penalized regression techniques was introduced in [55] and [56]. Experimental evaluation showed that the approach achieved improvement in the accuracy and the computation complexity. Also, in [55], the authors proposed combining random forest with penalized regression techniques. In [57], adaptive deep forest shrinkage combines deep forest regression with LASSO and Elastic Net. The approach outperformed traditional deep forest models and other baseline regression methods in terms of accuracy and robustness.

## 3 Methodology

To address our research question on predicting PMKA failure in software project management, we adopted a systematic approach starting with data collection and followed by the application of several machine learning models. This approach includes three main steps: (1) Data collection and preprocessing, (2) Model selection and hyperparameter tuning, and (3) Evaluation. Our methodology is depicted in Fig. 1.

Fig. 1 Methodology flowchart

![Image](Berriche%20and%20Loulizi%20-%202025%20-%20Prediction%20of%20failures%20in%20the%20project%20management%20knowledge%20areas%20using%20optimized%20ensemble%20models%20in%20software%20companies_artifacts/image_000002_c231d0c8e9ea5eee7cb7bd59faabead38cfc36d850763406341fa1581d1a8236.png)

Table 2 Dataset features

|   Feature number | Feature                      |   Feature number | Feature                                   |
|------------------|------------------------------|------------------|-------------------------------------------|
|                1 | Education degree             |                6 | Use of requirement elicitation techniques |
|                2 | Education background         |                7 | Market situation                          |
|                3 | Relevance of the job         |                8 | Company profitability                     |
|                4 | Knowledge about PMKA         |                9 | Reason for failure                        |
|                5 | Use of the development model |                  |                                           |

### 3.1 Data collection and preparation

We used the dataset curated by [19], originally collected via a questionnaire administered to project managers in software companies. We selected this dataset because it includes the 10 knowledge areas as output classes, which are central to our investigation of failure prediction in software project management. They collected it by using a questionnaire targeting project managers of software companies. The dataset includes nine attributes, which are classified into three groups:

1. The project manager: Attributes related to the project manager are education degree, education background, relevance of the job, and knowledge about PMKA.
2. The project context: Attributes related to the project context include the use of development models, use of requirement elicitation techniques, and the reason for failure.
3. The business situation includes the market situation and the company's profitability.

The features are shown in Table 2. The dataset includes 443 samples distributed across the 10 classes (48, 76, 45, 82, 40, 21, 27, 36, 42, and 26 samples, respectively). In [19], data preprocessing included data cleansing, duplicate value removal, null value detection, and label encoding.

### 3.2 Model selection and hyperparameter tuning

In this section, we explain the process of selecting the models and the steps taken to fine-tune their hyperparameters. First, we discuss the selection of classical models and their hyperparameters' optimization. Subsequently, we describe the optimization of the ensemble learning techniques.

#### 3.2.1 Classical models

First, we applied grid search with cross-validation for the hyperparameter' optimization of various classical models. The grid search explores the hyperparameter space to identify the best configuration of the model. Moreover, stratified K-Fold cross-validation mitigates overfitting and provides a robust evaluation of the model's generalization performance across multiple data partitions. Next, we will explain the rationale behind selecting the specific classical models and their corresponding hyperparameters for tuning.

KNN predicts the class of a sample by considering the k-nearest neighbors' labels based on a distance measure such as Manhattan, Euclidean, and Minkowski. Abu Alfeilat et al. [58] showed that the distance metric affects the accuracy of the model. We selected KNN for its effectiveness in classification tasks, particularly with small datasets. We tuned the model by adjusting the number of neighbors and selecting the appropriate distance measure.

SVM functions by identifying the best hyperplane that separates data points into different classes. It uses a kernel function to map the data into a higher-dimensional space, which allows it to handle complex, non-linear data [59]. To manage the tradeoff between model complexity and overfitting, SVM incorporates regularization through the regularization strength parameter, which controls the penalty for misclassifying training data. We chose SVM due to its strong performance in high-dimensional spaces. Hyperparameters like the kernel type [linear, polynomial, Radial Basis Function (RBF)] and regularization were optimized through grid search to improve accuracy.

LR is a method that estimates the likelihood that an input belongs to a class using an objective function that minimizes the cost associated with misclassification while ensuring model generalization. Common optimization functions, also called solvers, are the Liblinear which is based on coordinate descent and one-vs-rest strategy for multiclass classification, the Stochastic Average Gradient Augmented (SAGA), Newton-Conjugate Gradient (Newton-CG) which is based on Newton-Raphson update with Conjugate Gradient, the Limited-memory Broyden-Fletcher-Goldfarb-Shanno (LBFGS), and the Stochastic Average Gradient (SAG). LR was chosen for its simplicity and ability to handle binary and multi-class classification problems. When performing the grid search, we considered as hyperparameter the solver, the maximum number of iterations of the solver, the regularization type, and the regularization strength parameter.

The DT model makes decisions through a series of binary choices, creating a tree structure where each node represents a feature decision, and each leaf represents a class label. The tree grows until reaching a stopping condition, such as the maximum depth of the tree, the minimum number of samples required for splits, or the minimum number of samples required to split an internal node. In addition, the number of features considered for each split could be limited to enhance the model's generalization. We used DT because of its interpretability and flexibility. For the optimization of the model, we applied a grid search across the maximum depth of the tree, the minimum number of samples required to split an internal node, the minimum number of samples required to be at a leaf node, the number of features to consider when looking for the best split, and the criterion used to measure the quality of a split.

#### 3.2.2 Ensemble learning techniques

In this paper, we used four ensemble learning techniques: voting, stacking, bagging, and boosting. We chose to focus on ensemble methods rather than neural networks and deep learning because our dataset is not large or complex enough to justify the computational cost and complexity of these models. Traditional ensemble methods perform well with small datasets, making them more suitable for our task. Furthermore, they provide good performance without the extensive training times associated with deep learning models. Also, these methods are less prone to overfitting with this category of datasets.

3.2.2.1 Voting and stacking One main challenge of using voting and stacking techniques in ensemble learning is the selection of the base learners, which affects the model's accuracy. Unlike traditional approaches, our methodology leverages combinatorial optimization to explore different pairings of learners to optimize the voting and stacking models. To explore different learner pairings, our framework first applies combinatorial optimization to evaluate various combinations of base and meta learners from a predefined list. Then, we proceed to fine-tune the hyperparameters of the learners in each combination. This optimization process ensures the selection of the most promising configurations. In our experiments, we applied this methodology to a list of six classifiers: SVM, KNN, DT, LR, CatBoost, and Extra Trees, as depicted in Fig. 2. Our approach ensures that we explore a comprehensive set of base learners, maximizing model accuracy and providing a more robust solution than conventional ensemble learning strategies.

Fig. 2 Optimized voting and optimized stacking

![Image](Berriche%20and%20Loulizi%20-%202025%20-%20Prediction%20of%20failures%20in%20the%20project%20management%20knowledge%20areas%20using%20optimized%20ensemble%20models%20in%20software%20companies_artifacts/image_000003_c4b200bd4d440dac2fb8891cedb99334b7441da4212d09e9f386eb59a8d95efb.png)

3.2.2.2 Boosting CatBoost builds an ensemble of decision trees sequentially. It incorporates symmetric tree structures and regularization techniques to reduce overfitting and improve the model's accuracy. We selected CatBoost for its ability to handle categorical features more efficiently than other boosting techniques and reduce overfitting. Key hyperparameters of CatBoost that are used in the grid search are the number of iterations, the depth of each tree, the learning rate (controlling the contribution of each tree), the L2 regularization, and the number of splits used for numerical features.

3.2.2.3 Bagging We proposed an optimized Extra Trees model as a bagging method, where grid search is applied to tune key hyperparameters. Extra Trees is an ensemble learning method that builds multiple decision trees with increased randomness, which helps reduce overfitting and improve generalization. Its key hyperparameters include the number of trees in the forest, maximum tree depth, minimum samples required to split an internal node, minimum samples required at a leaf node, the number of features to consider at each split, and the use of bootstrap sampling. By introducing random splits at each node and averaging predictions across trees, Extra Trees features robustness to noise and overfitting. Therefore, we selected Extra Trees because of its ability to avoid overfitting in our selected small dataset.

### 3.3 Evaluation metrics

We will compare the different techniques using the following performance criteria: accuracy, recall, precision, and F1 score, Eq. 1 to Eq. 4.

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

True positives (TP) refer to cases where the classifier correctly predicts a sample as an element of a given class. True negatives (TN) are cases where the model correctly predicts that a sample does not belong to a class. False positives (FP) occur when the model incorrectly classifies a sample as belonging to the class when it does not. False negatives (FN) happen when the classifier incorrectly predicts that a sample does not belong to the class, when it does. In addition, as we are dealing with multi-class classification, we used the macro averages and weighted averages of the precision, recall, and F1-score. The macro average calculates the averages of the precision, recall, and F1-score over the classes. On the other hand, weighted averages compute the metric for each class and then compute the weighted average, where weights are proportional to the number of instances in each class. Weighted average is more meaningful in unbalanced datasets, such as ours.

Fig. 3 KNN classifier grid search results. a KNN metric tuning. b Weights tuning. c Number of neighbors tuning

![Image](Berriche%20and%20Loulizi%20-%202025%20-%20Prediction%20of%20failures%20in%20the%20project%20management%20knowledge%20areas%20using%20optimized%20ensemble%20models%20in%20software%20companies_artifacts/image_000004_dfe91cdae1af65e723c794d8bf39023e1a144b25f674c709656d011dd2cde874.png)

Fig. 4 SVM grid search results. a Kernel selection results. b Parameter gamma selection results. c Parameter C selection results

![Image](Berriche%20and%20Loulizi%20-%202025%20-%20Prediction%20of%20failures%20in%20the%20project%20management%20knowledge%20areas%20using%20optimized%20ensemble%20models%20in%20software%20companies_artifacts/image_000005_48908101d9b65e1b33fc53e27e7e5c78f9cebfd0d347f42ecb68230f27be5bc8.png)

## 4 Experiments and results

We carried out our experiments on a Colab environment. We used Python libraries such as Scikit-learn, Pandas, NumPy, and Optuna. In this work, the dataset is divided into training (80%) and testing (20%) sets while stratifying to ensure that the distribution of the target variable is preserved. The training set is used to train the machine learning model, and the testing set is used to evaluate the model's performance. Stratified K-Fold is used for cross-validation, ensuring each fold has a balanced representation of classes. To capture a broad range of outcomes and assess the models' consistency across different data splits, we repeated the splits 100 times.

### 4.1 Classical classifiers

#### 4.1.1 Classical classifiers comparison

First, we applied hyperparameter optimization on each classical model. The optimization, using grid search, was elaborated on various parameters. Grid search performs an exhaustive search over the specified values of the parameters. We noticed that using 4 neighbors with Manhattan distance gives the best results for KNN, Fig. 3. For the SVM, RBF kernel with a regularization parameter C of 10 attains the best performance, Fig. 4. Gini criterion, with maximum tree depth of 7, a minimum number of samples required to split an internal node equal to 2, and a minimum number of samples required to be at a leaf node equal to 1, gives the best results for the DT, Fig. 5. For LR, 100 iterations, Newton-cg and LBFGS solver, and a regularization parameter C of 10 achieve optimal performance, Fig. 6. Table 3 gives a comparison between the different models. SVM has the highest average accuracy, 93.61%, and the lowest standard deviation, 2.31%, making it the most consistent model. DT performs similarly to SVM in terms of average accuracy, 93.60%, but has a slightly higher standard deviation of 2.59%. On the other hand, KNN's performance is more variable compared to SVM and DT, with a higher standard deviation of 2.80%. LR gives the lowest accuracy and the highest standard deviation, 3.81%.

Fig. 5 DT grid search results. a Criterion function tuning. b Maximum depth tuning. c Minimum samples per leaf tuning. d Minimum number of samples to split internal node tuning

![Image](Berriche%20and%20Loulizi%20-%202025%20-%20Prediction%20of%20failures%20in%20the%20project%20management%20knowledge%20areas%20using%20optimized%20ensemble%20models%20in%20software%20companies_artifacts/image_000006_40e82a3aade4c0193f6edd64901350b166b50b22e6e025a1d117a5b33188400f.png)

Fig. 6 LR grid search results. a Solver tuning. b Penalty tuning. c Regularization strength control tuning. d Maximum iteration tuning

![Image](Berriche%20and%20Loulizi%20-%202025%20-%20Prediction%20of%20failures%20in%20the%20project%20management%20knowledge%20areas%20using%20optimized%20ensemble%20models%20in%20software%20companies_artifacts/image_000007_e69c4b9c323a629341c35e39bbc07c36e5a7d038e28244a0df0ca8256301df54.png)

Average reports for KNN, SVM, LR, and DT are illustrated respectively in Tables 4, 5, 6, 7. We also notice that scores for the classes PIM, PCoM, and PSM are high for all SVM, KNN, and DT classifiers. This shows that predicting failure due to project integration, project cost, or project scope is well-represented in the feature space, and all models are capturing this information similarly. The PHRM class is the most challenging Training Set Size (fraction)

Table 3 Min, max, average, and standard deviation of the accuracy of classical classifiers (%)

|     |   Min test accuracy |   Average test accuracy |   Standard Deviation |   Max test Accuracy |
|-----|---------------------|-------------------------|----------------------|---------------------|
| KNN |               83.15 |                   92.46 |                 2.80 |               98.88 |
| SVM |               87.64 |                   93.61 |                 2.31 |                 100 |
| LR  |               75.28 |                   84.74 |                 3.81 |               93.26 |
| DT  |               85.39 |                   93.60 |                 2.59 |                 100 |

Table 4 DT classification report (%)

| Class        |   Precision |   Recall |   F1-score |
|--------------|-------------|----------|------------|
| PCmM         |       93.50 |    92.70 |      93.10 |
| PCoM         |       97.90 |    96.30 |      97.10 |
| PHRM         |       84.20 |       85 |      84.60 |
| PIM          |       94.40 |    96.50 |      95.40 |
| PPM          |       85.50 |    88.90 |      87.10 |
| PQM          |       95.30 |    96.40 |      95.80 |
| PRM          |       92.40 |    87.80 |      87.10 |
| PSTM         |       96.24 |       96 |      96.10 |
| PSM          |         100 |      100 |        100 |
| PTM          |       97.90 |       94 |      95.90 |
| Macro avg    |       93.70 |    93.40 |      93.50 |
| Weighted avg |       93.70 |    93.60 |      93.60 |

Table 5 SVM classification report (%)

| Class        |   Precision |   Recall |   F1-score |
|--------------|-------------|----------|------------|
| PCmM         |       97.00 |    92.00 |      95.00 |
| PCoM         |       97.00 |    98.00 |      97.00 |
| PHRM         |       88.00 |    88.00 |      88.00 |
| PIM          |       94.00 |    95.00 |      94.00 |
| PPM          |       85.00 |    90.00 |      87.00 |
| PQM          |       98.00 |    93.00 |      95.00 |
| PRM          |       94.00 |    91.00 |      92.00 |
| PSTM         |       93.00 |    94.00 |      93.00 |
| PSM          |         100 |      100 |        100 |
| PTM          |       93.00 |    94.00 |      93.00 |
| Macro avg    |       94.00 |    93.00 |      94.00 |
| Weighted avg |       94.00 |    94.00 |      94.00 |

Table 6 KNN classification report (%)

| Class        |   Precision |   Recall |   F1-score |
|--------------|-------------|----------|------------|
| PCmM         |       92.80 |    92.80 |      92.80 |
| PCoM         |       94.80 |    98.40 |      96.60 |
| PHRM         |       88.70 |    90.90 |      89.80 |
| PIM          |       94.30 |    93.50 |      93.90 |
| PPM          |       90.70 |    82.00 |      86.10 |
| PQM          |       95.30 |    89.80 |      92.50 |
| PRM          |       89.50 |    90.40 |      90.00 |
| PSTM         |       91.70 |    91.40 |      91.50 |
| PSM          |       93.60 |    97.00 |      95.30 |
| PTM          |       89.70 |    91.70 |      90.70 |
| Macro avg    |       92.10 |    91.80 |      91.90 |
| Weighted avg |       92.50 |    92.50 |      92.40 |

Table 7 LR classification report (%)

| Class        |   Precision |   Recall |   F1-score |
|--------------|-------------|----------|------------|
| PCmM         |       84.20 |    83.50 |      83.80 |
| PCoM         |       91.80 |    92.20 |      92.00 |
| PHRM         |       84.50 |    83.60 |      84.10 |
| PIM          |       85.10 |    88.80 |      86.90 |
| PPM          |       81.00 |    78.80 |      79.90 |
| PQM          |       75.70 |    65.40 |      70.20 |
| PRM          |       86.20 |    85.00 |      85.60 |
| PSTM         |       92.30 |    85.40 |      88.70 |
| PSM          |       73.30 |    80.30 |      76.60 |
| PTM          |       81.10 |    86.70 |      83.80 |
| Macro avg    |       83.50 |    83.00 |      83.20 |
| Weighted avg |       84.80 |    84.70 |      84.70 |

![Image](Berriche%20and%20Loulizi%20-%202025%20-%20Prediction%20of%20failures%20in%20the%20project%20management%20knowledge%20areas%20using%20optimized%20ensemble%20models%20in%20software%20companies_artifacts/image_000008_e8eb7a8a6b0890f4cee98ebe38e61bbe9550bbf283b4853f54077da35b983ad1.png)

Fig. 7 Learning curves (KNN, DT, LR, SVM)

class for all classifiers. This shows that predicting failure due to the project's human resources management is the most difficult for classical classifiers. However, SVM shows the most robust classification for the prediction of failure in the PHRM knowledge area, with equal values for precision, recall, and F1-score.

Fine-tuning increases the risk of overfitting, where the model performs well on the training set but fails to generalize to unseen data. Consequently, we applied an overfitting analysis on the models tuned with the most frequent optimal hyperparameters, shown in Table 4, to assess their generalization capabilities. We used the learning curves, which represent the training error and the test error against the increasing training set size. Overfitting occurs when the training error decreases, but the test error increases or stays high. Underfitting is observed when both the training and test errors are high. Reaching a plateau indicates that the model has converged and has learned the most useful patterns from the data. As depicted in Fig. 7, we notice clear plateaus in the SVM

Training Set Size (fraction)

and DT models, with a better generalization in the DT model. The worst model regarding the generalization is the LR model.

#### 4.1.2 Comparison of classical classifiers with state-of-the-art

We compared our results with [19]. Our model outperformed their model for all classification models, as shown in Fig. 8. We obtained an average accuracy of 93.60% for our tuned DT, whereas [19] DT classifier reached 90% accuracy. Also, our average accuracy for KNN reached 92.46%, whereas Taye's KNN reached 87.64% accuracy. In addition, our SVM classifier is 93.61% accurate on average, whereas theirs is 92.13%. Finally, our LR classifier outperformed Taye with an accuracy of 84.74% compared to 76.4%. Fig. 8 shows a comparison between our work and Taye's.

### 4.2 Ensemble learning

In this part, we tested different ensemble learning techniques. We started by bagging and boosting techniques. Then we designed optimal voting and stacking models combining classical models as well as boosting and bagging.

#### 4.2.1 Bagging

As a bagging technique, we used Random Forest and Extra Trees classifiers. After applying a grid search optimizer for hyperparameter tuning of the Random Forest, we gained an accuracy of 70%. Second, we tuned the parameters of the Extra Trees classifier. The grid search was applied over the number of estimators, maximum depth, the minimum number of samples required to split an internal node, the minimum number of samples required to be at a leaf node, and the maximum number of features to consider at each split. We reached a maximum accuracy of 97.75%, a minimum accuracy of 85.39%, an average of 93.15%, and a standard deviation of 2.25%. The grid parameters of Extra Tree are shown in Fig. 9. The best results were obtained for 50 estimators with a number of splits equal to 5. The aggregated classification report over all the trials is given in Table 10.

Fig. 8 Comparison between our work and Taye

![Image](Berriche%20and%20Loulizi%20-%202025%20-%20Prediction%20of%20failures%20in%20the%20project%20management%20knowledge%20areas%20using%20optimized%20ensemble%20models%20in%20software%20companies_artifacts/image_000009_34ab90a32e4b0d7ea2b6a83fc09cb9d7babc6ac43f577b454e5baf05ce794477.png)

Fig. 10 Grid parameters for CatBoost. a Depth tuning. b L2 regularization coefficient for leaf weights tuning. c Number of iterations tuning. d Learning rate tuning

![Image](Berriche%20and%20Loulizi%20-%202025%20-%20Prediction%20of%20failures%20in%20the%20project%20management%20knowledge%20areas%20using%20optimized%20ensemble%20models%20in%20software%20companies_artifacts/image_000010_3a670ad67170297ad726b2c35b0878b01425a3fea0d6255d31f3ffb7a0c84d87.png)

#### 4.2.2 Boosting

As a boosting technique, we used CatBoost. The mean test accuracy reached 94.02%, the standard deviation of test accuracy is 2.05%, the maximum test accuracy is 98.88%, and the minimum value is 87.64%. The hyperparameters were tuned to 32 border counts, a maximum depth of the trees of 4, a 0.1 learning rate, and 200 iterations as shown in Fig. 10. The classification report of CatBoost is shown in Table 8. The CatBoost shows high performance for PSM, PCoM, and PQM, with high precision and recall. However, its results for the PHRM knowledge area are similar to a classical classifier with better precision. In addition, the model shows good generalization capability according to the weighted averages (Table 9).

Figure 11 shows the learning curves of Extra Trees and CatBoost. We notice a clear plateau reached by the training curve and the test curve in the CatBoost model, which indicates its better convergence and better generalization than the Extra Tree model.

Table 8 CatBoost classification report (%)

| Class        |   Precision |   Recall |   F1-score |
|--------------|-------------|----------|------------|
| PCmM         |       98.42 |    93.30 |      95.79 |
| PCoM         |       96.61 |    98.87 |      97.73 |
| PHRM         |       89.40 |    88.60 |      89.00 |
| PIM          |       95.38 |    92.94 |      94.14 |
| PPM          |       88.21 |    90.75 |      89.46 |
| PQM          |       99.12 |    90.60 |      94.67 |
| PRM          |       93.87 |    91.80 |      92.82 |
| PSTM         |       91.95 |    97.13 |      94.47 |
| PSM          |       97.86 |    99.00 |      98.43 |
| PTM          |       88.24 |    95.00 |      91.49 |
| Macro avg    |       93.91 |    93.80 |      93.80 |
| Weighted avg |      0.9412 |   0.9402 |     0.9403 |

Table 9 Extra tree classification report (%)

| Class        |   Precision |   Recall |   F1-score |
|--------------|-------------|----------|------------|
| PCmM         |       95.54 |    94.40 |      94.97 |
| PCoM         |       98.13 |    98.07 |      98.10 |
| PHRM         |       90.34 |    91.70 |      91.02 |
| PIM          |       92.71 |    93.81 |      93.26 |
| PPM          |       90.70 |    87.75 |      89.20 |
| PQM          |       95.62 |    87.40 |      91.33 |
| PRM          |       86.65 |    89.60 |      88.10 |
| PSTM         |       91.34 |    92.38 |      91.86 |
| PSM          |       95.42 |    93.83 |      94.62 |
| PTM          |       89.87 |    94.67 |      92.21 |
| Macro avg    |       92.64 |    92.36 |      92.47 |
| Weighted avg |      0.9319 |   0.9315 |     0.9315 |

Fig. 11 Learning curves (Extra tree, CatBoost)

![Image](Berriche%20and%20Loulizi%20-%202025%20-%20Prediction%20of%20failures%20in%20the%20project%20management%20knowledge%20areas%20using%20optimized%20ensemble%20models%20in%20software%20companies_artifacts/image_000011_7f2e3546a61fa4b8a6ebdc60ceeaf127520a1418640f2a578830981c241ac9fe.png)

#### 4.2.3 Ensemble learning with voting

We combined different models: SVM, KNN, DT, LR, CatBoost, and Extra Trees. As we need to tune several models, each with multiple hyperparameters, a grid search would be complex for that large search space. Consequently, we used Optuna, which adjusts its search strategy dynamically, avoiding exhaustive searches over the entire hyperparameter space. We trained and optimized the classifiers using hyperparameter optimization via Optuna. We combined multiple classifiers into voting classifiers. Also, we evaluated their performance across multiple data splits and repetitions. After the search, we found that the best combination of base-learners for soft voting is DT, KNN, LR, and CatBoost, which reached an accuracy of 0.9888. The average accuracy was 93.21%, the minimum accuracy was 82.02%, and the standard deviation was 3.08%. The average classification report for soft voting is given in Table 10. On the other side, the best combination for hard voting is DT, LR, and Extra Tree with a maximum accuracy of 96.63%. The average accuracy was 88.21%, the minimum accuracy was 75.28%, and the standard deviation was 4.95%. The average classification report for hard voting is given in Table 11. We notice that soft voting achieves higher accuracy, better precision, recall, and F1-scores across the majority of the knowledge area classes, demonstrating its better generalization. Also, soft voting has the best precision, recall, and F1-score for the PHRM class.

Table 10 Soft voting average classification report (%)

| Class        |   Precision |   Recall |   F1-Score |
|--------------|-------------|----------|------------|
| PCmM         |       96.53 |    93.33 |      94.67 |
| PCoM         |       97.63 |    98.47 |      97.63 |
| PHRM         |       90.63 |    89.79 |      89.75 |
| PIM          |       94.09 |    92.84 |      93.27 |
| PPM          |       89.45 |    87.24 |      87.34 |
| PQM          |       97.15 |    91.25 |      93.49 |
| PRM          |       93.38 |    88.75 |      90.15 |
| PSTM         |       92.43 |    94.79 |      93.34 |
| PSM          |       96.25 |    97.22 |      96.53 |
| PTM          |       89.69 |    93.75 |      90.99 |
| Macro avg    |       93.66 |    92.74 |      92.72 |
| Weighted avg |       93.89 |    93.21 |      93.14 |

Table 11 Hard voting average classification report (%)

| Class        |   Precision |   Recall |   F1-score |
|--------------|-------------|----------|------------|
| PCmM         |       84.19 |    92.42 |      87.51 |
| PCoM         |       89.98 |    97.54 |      93.30 |
| PHRM         |       88.53 |    86.11 |      86.81 |
| PIM          |       88.95 |    99.67 |      88.97 |
| PPM          |       86.24 |    69.87 |      75.72 |
| PQM          |       91.51 |    84.00 |      86.42 |
| PRM          |       91.42 |    85.47 |      87.36 |
| PSTM         |       93.21 |    88.55 |      90.40 |
| PSM          |       92.17 |    85.96 |      87.77 |
| PTM          |       90.32 |    89.47 |      89.10 |
| Macro avg    |       89.65 |    86.91 |      87.34 |
| Weighted avg |       89.27 |    88.21 |      87.93 |

Figures 12 and 13 represent the optimal combinations of classifiers for soft and hard voting, respectively. We notice that tree-based models (DT, Extra Trees) are included in almost all the combinations, indicating that these models are foundational to the ensemble methods used.

#### 4.2.4 Ensemble learning with stacking

As in the previous experiment, we combined different models: SVM, KNN, DT, LR, CatBoost, and Extra Trees. Each combination contains 2 to 5 models. For each combination, we applied grid search hyperparameter tuning. We used the Python Optuna library to select a combination of classifiers and their respective hyperparameters. We reached a maximum accuracy of 97.75%, a minimum accuracy of 87.64%, a 93.73% average accuracy, and a 2.13% standard deviation. In our implementation, we found that the best combination of base-learners for stacking is DT, KNN, and LR with an SVM metalearner. Table 12 represents the stacking classifier average classification report.

Fig. 12 Optimal combinations of soft voting

![Image](Berriche%20and%20Loulizi%20-%202025%20-%20Prediction%20of%20failures%20in%20the%20project%20management%20knowledge%20areas%20using%20optimized%20ensemble%20models%20in%20software%20companies_artifacts/image_000012_442fbd71ebba9cfe4ef3b4b1a430829539161bf4cf8827c59fc78fc06b064637.png)

Fig. 13 Optimal combinations for hard voting

![Image](Berriche%20and%20Loulizi%20-%202025%20-%20Prediction%20of%20failures%20in%20the%20project%20management%20knowledge%20areas%20using%20optimized%20ensemble%20models%20in%20software%20companies_artifacts/image_000013_7fb17cced8b4c366e617637b65f52d223b6d0e3ffe9b2c2a5e1d9db6841186a0.png)

### 4.3 Discussion and SHAP analysis

Table 13 shows a comparison between the different ensemble classifiers. Boosting shows the best performance among ensemble learning classifiers, with a pairing of the highest

centage 1%

Table 12 Stacking classifier average classification report (%)

| Class        |   Precision |   Recall |   F1-score |
|--------------|-------------|----------|------------|
| PCmM         |       98.18 |    93.20 |      95.42 |
| PCoM         |       98.06 |    98.00 |      97.94 |
| PHRM         |       89.68 |    89.50 |      89.17 |
| PIM          |       94.75 |    95.00 |      94.70 |
| PPM          |       88.64 |    90.25 |      88.76 |
| PQM          |       96.09 |    93.00 |      93.98 |
| PRM          |       91.60 |    87.40 |      88.44 |
| PSTM         |       92.21 |    94.13 |      92.88 |
| PSM          |       99.43 |    99.50 |      99.42 |
| PTM          |       93.50 |    93.67 |      93.04 |
| Macro avg    |       94.21 |    93.36 |      93.38 |
| Weighted avg |       94.48 |    93.85 |      93.82 |

Table 13 Comparison of ensemble classifiers (%)

|             |   Min test accuracy |   Average test accuracy |   Standard deviation |   Max |
|-------------|---------------------|-------------------------|----------------------|-------|
| Bagging     |               85.39 |                   93.15 |                 2.25 | 97.75 |
| Boosting    |               87.64 |                   94.02 |                 2.05 | 98.88 |
| Hard Voting |               75.28 |                   88.21 |                 4.95 | 96.63 |
| Soft Voting |               82.02 |                   93.21 |                  3.0 | 98.88 |
| Stacking    |               87.64 |                   93.73 |                 2.13 | 97.75 |

average accuracy and lowest standard deviation. Even though our optimized DT classifier gives high accuracy and good generalization performance, ensemble classifiers such as CatBoost give higher average accuracy and lower standard deviation, showing their consistency and robustness. In Fig. 14, we represent the confusion matrix of the CatBoost classifier with hyperparameters tuned to 32 border counts, a maximum depth of the trees of 4, a 0.1 learning rate, and 200 iterations.

We used SHAP (SHapley Additive exPlanations) to understand the contributions of each feature to the predictions made by the CAtBoost model. SHAP gives a unified framework based on cooperative game theory to quantify the impact of each feature on the model's output. It assigns each feature an importance score according to its contribution to model predictions. The SHAP summary plot provides an overview of the importance of global features. In Fig. 15, we notice that feature 8, which is "Reason for fail," demonstrates the largest impact on the predictions of all classes. The education of the project manager is also an important feature in predicting cost overruns. The second important feature affecting the project human resource management prediction of failure is the knowledge of the PMKA feature.

## 5 Practical applications in project management

Risk management is important for the success of any project. In project management, there are various risks, such as cost overruns, delays, or shortages of resources. Our model, which utilizes multi-class classification for predicting PMKA failures, aims to identify and categorize project risks early in the project lifecycle. This early detection allows project managers to adopt the appropriate proactive measures and make wellinformed, timely decisions. For example, they can take necessary steps like reallocating resources, adjusting budgets, or changing project timelines to avoid potential risks. These proactive strategies are essential to prevent delays, cost overruns, and other issues.

## Confusion Matrix (300 DPI)

Fig. 14 Confusion matrix of CatBoost with optimized hyperparameters

![Image](Berriche%20and%20Loulizi%20-%202025%20-%20Prediction%20of%20failures%20in%20the%20project%20management%20knowledge%20areas%20using%20optimized%20ensemble%20models%20in%20software%20companies_artifacts/image_000014_ec93d01267c78fafbff0527990ced5944ac37f1919290bb2e303780df63146d8.png)

Fig. 15 SHAP representation for different classes

![Image](Berriche%20and%20Loulizi%20-%202025%20-%20Prediction%20of%20failures%20in%20the%20project%20management%20knowledge%20areas%20using%20optimized%20ensemble%20models%20in%20software%20companies_artifacts/image_000015_972a84f50575ad0919db81da30729b1c152db2bd783a5b73f1bc3894dfb5e1ce.png)

## 6 Conclusion

In this work, we showed the importance of artificial intelligence in the project management field. As the failure of a project is the worst scenario that may occur, we investigated the use of machine learning algorithms in the prediction of the knowledge area of failure. For all our work, we focused on optimizing the model tuning before training it using a grid search algorithm. While hyperparameter tuning is commonly used in machine learning optimization, we introduce a novel combinatorial optimization approach to explore and evaluate various combinations of base and meta-learners. Also, rather than focusing on a single project weakness, we focused on the classification of the failure into one of the 10 project management knowledge areas. This helps the project manager to adopt the appropriate actions proactively.

Our tuned classical machine learning algorithms outperformed others. As a classical classifier, a DT exhibited the best performance with high accuracy and good generalization properties. As an ensemble classifier, CatBoost achieved the highest average accuracy of 94.02% and the lowest standard deviation of 2.05%, demonstrating its consistency. Both stacking and soft voting performed well but showed slightly lower standard deviation compared to boosting. Soft voting was particularly strong for the prediction of failure in the project human resource knowledge area class, which was the most challenging class for all the classifiers. The majority of classifiers have acceptable performance regarding the prediction of failures related to project scope and cost, showing the effectiveness of the features used. However, the prediction of failure due to human resources management remains the most challenging task.

However, the models were challenged by the small, unbalanced dataset with limited features. This suggests future works on different datasets and different models with validation on real-world scenarios. Also, data balancing and data augmentation could be considered for the dataset used.

## Acknowledgements

The authors would like to acknowledge the support of Prince Sultan University for paying the Article Processing Charges (APC) of this publication.

## Author contributions

L.B. and A.L. wrote the main manuscript text. All authors reviewed the manuscript.

## Funding

The authors would like to acknowledge the support of Prince Sultan University for paying the Article Processing Charges (APC) of this publication.

## Data availability

The reference for the dataset used and/or analyzed in the current study is provided in the paper.

## Declarations

## Ethics approval and consent to participate

Not applicable.

## Competing interests

The authors declare no competing interests.

Received: 25 January 2025 / Accepted: 16 June 2025

Published online: 01 July 2025

## References

1. Munns AK, Bjeirmi BF. The role of project management in achieving project success. Int J Project Manag. 1996;14(2):81-7. https://doi.org/10.1016/0263-7863(95)00057-7.

2. Valadares FS, Moura NCS, Pereira TNF, de Oliveira Arantes M. Identification of the main traditional project management methods through a systematic literature review. Int J Adv Comput Sci Appl. 2024;15(6):952. https://doi.org/10.14569/IJACS A.2024.0150697.
3. Gumiński A, Dohn K, Oloyede E. Advantages and disadvantages of traditional and agile methods in software development projects-case study. Organization Manag Ser. 2023. https://doi.org/10.29119/1641-3466.2023.188.11.
4. Müller R, Locatelli G, Holzmann V, Nilsson M, Sagay T. Artificial intelligence and project management: empirical overview, state of the art, and guidelines for future research. Proj Manag J. 2024;55(1):9-15. https://doi.org/10.1177/8756972823122 5198.
5. Srivastava S, Shah RN, Teodoriu C, Sharma A. Impact of data quality on supervised machine learning: case study on drilling vibrations. J Pet Sci Eng. 2022;219: 111058. https://doi.org/10.1016/J.PETROL.2022.111058.
6. Duan Y, Edwards JS, Dwivedi YK. Artificial intelligence for decision making in the era of Big Data - evolution, challenges and research agenda. Int J Inf Manage. 2019;48:63-71. https://doi.org/10.1016/J.IJINFOMGT.2019.01.021.
7. Jiang F, et al. Artificial intelligence in healthcare: past, present and future. Stroke Vasc Neurol. 2017;2(4):230-43. https://doi. org/10.1136/SVN-2017-000101.
8. Ahmed S, Alshater MM, El Ammari A, Hammami H. Artificial intelligence and machine learning in finance: a bibliometric review. Res Int Bus Finance. 2022;61: 101646. https://doi.org/10.1016/J.RIBAF.2022.101646.
9. Richey RG, Chowdhury S, Davis-Sramek B, Giannakis M, Dwivedi YK. Artificial intelligence in logistics and supply chain management: a primer and roadmap for research. J Bus Logist. 2023;44(4):532-49. https://doi.org/10.1111/JBL.12364.
10. Mohammed M, Khan MB, Bashie EBM. Machine learning: Algorithms and applications," Machine Learning: Algorithms and Applications, Boca Raton: CRC Press; 2016. p. 1-204. https://doi.org/10.1201/9781315371658.
12. Mienye ID, Sun Y. A survey of ensemble learning: concepts, algorithms, applications, and prospects. IEEE Access. 2022;10:99129-49. https://doi.org/10.1109/ACCESS.2022.3207287.
13. Galla EP, Gollangi HK. Predictive analytics for project risk management using machine learning. SSRN Electron J. 2024. https://doi.org/10.2139/SSRN.5023999.
14. Stone C, Stone C. Challenges and opportunities of completing successful projects using earned value management. Open J Bus Manag. 2023;11(2):464-93. https://doi.org/10.4236/OJBM.2023.112025.
15. Soetjipto JW, Ratnaningsih A, Arifin S, Adinanda DA, Wicaksono KH. Improving the effectiveness of project scheduling by using earned value management and artificial neural network. Rev Ingeniería de Construcción. 2024;39(2):161-73. https:// doi.org/10.7764/RIC.00112.21.
16. Sajja GS. Deep learning components project managers need to implement to ensure the success of projects in information technology enterprises. A Dissertation Presented in Partial Fulfillment of the Requirements for the Degree of Doctor of Philosophy, Information Technology.
17. Choetkiertikul M, Dam HK, Tran T, Ghose A. Predicting the delay of issues with due dates in software projects. Empir Softw Eng. 2017;22(3):1223-63. https://doi.org/10.1007/S10664-016-9496-7/METRICS.
18. Adoko MT, Mazzuchi TA, Sarkani S. Developing a cost overrun predictive model for complex systems development projects. Proj Manag J. 2015;46(6):111-25. https://doi.org/10.1002/PMJ.21545.
19. Taye GD, Feleke YA. Prediction of failures in the project management knowledge areas using a machine learning approach for software companies. SN Appl Sci. 2022;4(6):1-13. https://doi.org/10.1007/S42452-022-05051-7/TABLES/8.
20. Yu T, Zhu H. Hyper-parameter optimization: a review of algorithms and applications. 2020. https://arxiv.org/abs/2003.0568 9v1. Accessed 09 Oct 2024.
21. Raza MS, Tayeh BA, Abu Aisheh YI, Maglad AM. Potential features of building information modeling (BIM) for application of project management knowledge areas in the construction industry. Heliyon. 2023;9(9):19697. https://doi.org/10.1016/j.hel iyon.2023.e19697.
22. Sousa AO, et al. Applying machine learning to estimate the effort and duration of individual tasks in software projects. IEEE Access. 2023;11:89933-46. https://doi.org/10.1109/ACCESS.2023.3307310.
23. Dietterich TG. Ensemble methods in machine learning. In: Lecture notes in computer science (including subseries lecture notes in artificial intelligence and lecture notes in bioinformatics), vol. 1857. Berlin: Springer; 2000. pp. 1-15. https://doi.or g/10.1007/3-540-45014-9\_1.
24. Zhou ZH. Ensemble methods: foundations and algorithms. New York: Chapman and Hall; 2012. p. 1-218. https://doi.org/1 0.1201/B12207/ENSEMBLE-METHODS-ZHI-HUA-ZHOU.
26. Breiman L. Random forests. Mach Learn. 2001;45:5-32.
27. Geurts P, Ernst D, Wehenkel L. Extremely randomized trees. Mach Learn. 2006;63:3-42. https://doi.org/10.1007/s10994-00 6-6226-1.
28. Freund Y, Schapire RE. A Short Introduction to Boosting. J Japanese Soc Artif Intell. 1999;14(5):771-80.
29. Friedman JH. "Greedy function approximation: a gradient boosting machine. Ann Statist. 2001;29(5):1189-232. https://doi. org/10.1214/AOS/1013203451.
30. Chen T, Guestrin C. XGBoost: a scalable tree boosting system. Proc ACM SIGKDD Int Conf Knowl Discovery Data Mining. 2016;13-17:785-94. https://doi.org/10.1145/2939672.2939785/SUPPL\_FILE/KDD2016\_CHEN\_BOOSTING\_SYSTEM\_01-AC M.MP4.
31. Prokhorenkova L, Gusev G, Vorobev A, Dorogush AV, Gulin A. CatBoost: unbiased boosting with categorical features. Adv Neural Inf Process Syst. vol. 2018, pp. 6638-6648, 2017. https://arxiv.org/abs/1706.09516v5. Accessed 03 Jul 2024.
32. Tanha J, Abdi Y, Samadi N, Razzaghi N, Asadpour M. Boosting methods for multi-class imbalanced data classification: an experimental review. J Big Data. 2020;7(1):1-47. https://doi.org/10.1186/S40537-020-00349-Y/FIGURES/5.
33. Bentéjac C, Csörgő A, Martínez-Muñoz G. A comparative analysis of gradient boosting algorithms. Artif Intell Rev. 2021;54(3):1937-67. https://doi.org/10.1007/S10462-020-09896-5/METRICS.
34. Ullah Z, et al. Emotion recognition from occluded facial images using deep ensemble model. Comput Mater Continua. 2022;73(3):4465-87. https://doi.org/10.32604/CMC.2022.029101.
35. Jadoon EK, Khan FG, Shah S, Khan A, Elaffendi M. Deep learning-based multi-modal ensemble classification approach for human breast cancer prognosis. IEEE Access. 2023;11:85760-9. https://doi.org/10.1109/ACCESS.2023.3304242.

36. Kaleem S, Sohail A, Tariq MU, Babar M, Qureshi B. Ensemble learning for multi-class COVID-19 detection from big data. PLoS ONE. 2023;18(10): e0292587. https://doi.org/10.1371/JOURNAL.PONE.0292587.
37. Elangovan P, Nath MK. En-ConvNet: a novel approach for glaucoma detection from color fundus images using ensemble of deep convolutional neural networks. Int J Imaging Syst Technol. 2022;32(6):2034-48. https://doi.org/10.1002/IMA.22761

.

38. Elangovan P, Vijayalakshmi D, Nath MK. COVID-19Net: an effective and robust approach for Covid-19 detection using ensemble of ConvNet-24 and customized pre-trained models. Circuits Syst Signal Process. 2024;43(4):2385-408. https://do i.org/10.1007/S00034-023-02564-3/METRICS.
39. Elangovan P, Dhurairajan V, Nath MK, Yogarajah P, Condell J. A novel approach for meat quality assessment using an ensemble of compact convolutional neural networks. Appl Sci. 2024;14(14):5979. https://doi.org/10.3390/APP14145979.
40. Tounsi M, Ali H, Azar AT, Al-Khayyat A, Ibraheem IK. Comprehensive learning Salp swarm algorithm with ensemble deep learning-based ECG signal classification on internet of things environment. Eng Technol Appl Sci Res. 2025;15(1):19492500. https://doi.org/10.48084/ETASR.8702.
41. Al Reshan MS, et al. Enhancing breast cancer detection and classification using advanced multi-model features and ensemble machine learning techniques. Life. 2023;13(10):2093. https://doi.org/10.3390/LIFE13102093.
42. Eyvazi-Abdoljabbar S, Kim S, Feizi-Derakhshi M-R, Farhadi Z, Abdulameer Mohammed D. An ensemble-based model for sentiment analysis of persian comments on Instagram using deep learning algorithms. IEEE Access. 2024;12:151223-35. https://doi.org/10.1109/ACCESS.2024.3473617.
43. Berriche L, Larabi-Marie-Sainte S. Unveiling ChatGPT text using writing style. Heliyon. 2024;10(12): e32976. https://doi.org/ 10.1016/J.HELIYON.2024.E32976.
44. Aljebory KM, QaisIssam M. Developing AI based scheme for project planning by expert merging Revit and Primavera software. In: 16th International Multi-Conference on Systems, Signals and Devices, SSD 2019, pp. 404-412, 2019. https://d oi.org/10.1109/SSD.2019.8893274.
45. Reddy PM, Iyer J. Effective collaboration across the globe through digital dash boards and machine learning. In: Proceedings - International Conference on Software Engineering, p. 35-39, 2018. https://doi.org/10.1145/3196369.3196391.
46. Capone C, Narbaev T. Estimation of risk contingency budget in projects using machine learning. IFAC-PapersOnLine. 2022;55(10):3238-43. https://doi.org/10.1016/J.IFACOL.2022.10.140.
47. Dam HK, Tran T, Grundy J, Ghose A, Kamei Y. Towards effective AI-powered agile project management. In: Proceedings - 2019 IEEE/ACM 41st International Conference on Software Engineering: New Ideas and Emerging Results, ICSE-NIER 2019, pp. 41-44, May 2019. https://doi.org/10.1109/ICSE-NIER.2019.00019.
48. Al mnaseer R, Al-Smadi S, Al-Bdour H. Machine learning-aided time and cost overrun prediction in construction projects: application of artificial neural network. Asian J Civil Eng. 2023;24(7):2583-93. https://doi.org/10.1007/S42107-023-00665-7 /METRICS.
49. Herrero Á, Bayraktar S, Jiménez A. Machine learning to forecast the success of infrastructure projects worldwide. Cybern Syst. 2020;51(7):714-31. https://doi.org/10.1080/01969722.2020.1798645.
50. Sharma P, Singh J. Machine learning based effort estimation using standardization. In: 2018 International Conference on Computing, Power and Communication Technologies, GUCON 2018, pp. 716-720, Mar. 2019, https://doi.org/10.1109/GUC ON.2018.8674908.
51. Ertuğrul E, Baytar Z, Çatal Ç, Muratli C. Performance tuning for machine learning-based software development effort prediction models. Turk J Electr Eng Comput Sci. 2019;27(2):1308-24. https://doi.org/10.3906/elk-1809-129.
52. Nassif AB, Capretz LF, Ho D, Azzeh M. A treeboost model for software effort estimation based on use case points. In: 2012 11th International Conference on Machine Learning and Applications, 2012. https://www.academia.edu/2494184/A\_Tree boost\_Model\_for\_Software\_Effort\_Estimation\_Based\_on\_Use\_Case\_Points. Accessed 10 Dec 2022.
53. Ibraigheeth MA, Abu Eid AI, Alsariera YA, Awwad WF, Nawaz M. A new weighted ensemble model to improve the performance of software project failure prediction. Int J Adv Comput Sci Appl. 2024;15(2):359-65. https://doi.org/10.14569/IJAC SA.2024.0150238.
54. Farhadi Z, Feizi-Derakhshi MR, Bevrani H, Kim W, Ijaz MF. ERDeR: the combination of statistical shrinkage methods and ensemble approaches to improve the performance of deep regression. IEEE Access. 2024;12:33361-83. https://doi.org/10. 1109/ACCESS.2024.3368067.
55. Farhadi Z, Bevrani H, Feizi-Derakhshi MR. Improving random forest algorithm by selecting appropriate penalized method. Commun Stat Simul Comput. 2022. https://doi.org/10.1080/03610918.2022.2150779;WGROUP:STRING:PUBLICATION.
56. Farhadi Z, Bevrani H, Feizi-Derakhshi MR, Kim W, Ijaz MF. An ensemble framework to improve the accuracy of prediction using clustered random-forest and shrinkage methods. Appl Sci. 2022;12(20):10608. https://doi.org/10.3390/APP12201060 8.
57. Du L, et al. ADeFS: a deep forest regression-based model to enhance the performance based on LASSO and elastic net. Mathematics. 2025;13(1):118. https://doi.org/10.3390/MATH13010118.
58. Abu Alfeilat HA, et al. Effects of distance measure choice on K-nearest neighbor classifier performance: a review. Big Data. 2019;7(4):221-48. https://doi.org/10.1089/BIG.2018.0175.
59. Berriche L. Comparative study of fingerprint-based gender identification. Secur Commun Netw. 2022;2022(1):1626953. https://doi.org/10.1155/2022/1626953.

## Publisher's Note

Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations.
