---
title: "Prioritization-Based Taxonomy of Global Software Development Challenges: A FAHP Based Analysis"
source: "references/unclassified/Akbar et al. - 2021 - Prioritization-based taxonomy of global software development challenges A FAHP based analysis.pdf"
type: "paper"
pages: 14
converter: "docling, ocr=regions"
converted: "2026-10-25"
---

![Image](Akbar%20et%20al.%20-%202021%20-%20Prioritization-based%20taxonomy%20of%20global%20software%20development%20challenges%20A%20FAHP%20based%20analysis_artifacts/image_000000_b6d9a9b62341c0def001eea84ee1bd47197b2277e32a50a54334d58d00e519a8.png)

Received February 15, 2021, accepted February 21, 2021, date of publication March 2, 2021, date of current version March 12, 2021.

Digital Object Identifier 10.1109/ACCESS.2021.3063116

# Prioritization-Based Taxonomy of Global Software Development Challenges: A FAHP Based Analysis

MUHAMMAD AZEEM AKBAR 1 , AHMED ALSANAD 2 , SAJJAD MAHMOOD 3 , AND ABDULRAHMAN ALOTHAIM 2

1 Department of Information Technology, Lappeenranta University of Technology, 53851 Lappeenranta, Finland

2 STC's Arti�cial Intelligence Chair, Department of Information Systems, College of Computer and Information Sciences, King Saud University, Riyadh 11451, Saudi Arabia

3 Department of Information and Computer Science, King Fahd University of Petroleum and Minerals, Dhahran 31261, Saudi Arabia

Corresponding authors: Muhammad Azeem Akbar (azeem.akbar@ymail.com) and Ahmed Alsanad (aasanad@ksu.edu.sa)

This work was supported by the Deanship of Scienti�c Research, King Saud University, through the Vice Deanship of Scienti�c Research Chairs.

ABSTRACT Global Software Development (GSD) continues to receive interest from software industry due to potential economic bene�ts. Management of GSD projects is not straightforward due to involvement of different geographically distributed teams who collaborate to produce a software. The objective of this study is to prioritize the challenges faced by practitioners during management of a GSD project. A questionnaire survey was developed to collect feedback from GSD practitioners about relative importance of 20 challenges reported in literature. Next, the Fuzzy Analytical Hierarchy Process (FAHP) was used to rank the challenges associated with management of GSD projects. The study provides a prioritization-based taxonomy of challenges associated with management of GSD projects. We believe software organizations can use the taxonomy to better plan and manage GSD projects.

INDEX TERMS Global software development, challenges, fuzzy analytical hierarchy process.

## I. INTRODUCTION

Global Software Development (GSD) is a ''plan of action in which the knowledge workers preform the software development activities beyond the geographical, cultural and temporal boundaries'' [1]. Software industry adopts GSD as it offers access to skilled human resources at a relatively low cost [2], [3]. For example, Khan et al. [4] indicated that GSD costs less than one third in developing countries compared with developed countries. GSD also offers access to 24/7 development model across different time zone [5], [6]. Similarly, Khan et al. [4] highlighted that client �rms enjoy access to signi�cantly low cost compared with in-house development. Moreover, the GSD helps the �rms to keep update with international market, updated development tools and demand of the customer.

On the other hand, software organizations who have adopted GSD face several challenges due to geographically

The associate editor coordinating the review of this manuscript and approving it for publication was Yang Liu .

distributed teams [7]. One of the key challenges is lack of effective communication and collaboration between GSD teams. The physical separation of development teams results in poor communication [8]. For example, Sievi-Korte et al. [9] shown that GSD team frequently faces challenges of poor coordination and trust de�cient due to lack of face-to-face meetings.

One of main reasons for GSD project failures is lack of project management readiness in geographically distributed environment [10]. For example, Niazi et al. [10] and Akbar et al. [11] have shown that lack of effective project management activities hinders organizations to take advantage of potential bene�ts associated with GSD projects. Recent research has identi�ed a range of management challenges associated with GSD projects [10], [11]. However, limited research has been done to prioritize management challenges associated with GSD projects.

The objective of this study is to prioritize the management challenges faced by practitioners during a GSD project. A questionnaire survey was developed to collect feedback from GSD practitioners about relative importance of 20 challenges reported in literature. Next, the Fuzzy Analytical Hierarchy Process (FAHP) was used to rank the challenges associated with management of GSD projects. In this study, we address the following research questions:

![Image](Akbar%20et%20al.%20-%202021%20-%20Prioritization-based%20taxonomy%20of%20global%20software%20development%20challenges%20A%20FAHP%20based%20analysis_artifacts/image_000001_7b109849f4e132698bcc0761b2ac6d0ab23c36f529c2cd46bde70c416c62216a.png)

TABLE 1. List of investigated challenges.

| Sr. No   | Challenges                                            | References       |
|----------|-------------------------------------------------------|------------------|
| Ch1      | Time zone differences between overseas sites          | [5], [8]         |
| Ch2      | Change management activities                          | [3], [9], [16]   |
| Ch3      | Lack of proper IT infrastructure                      | [4], [5]         |
| Ch4      | Integration and interface issues                      | [9], [13]        |
| Ch5      | Different Knowledge levels or Knowledge Transfer      | [2], [11], [16]  |
| Ch6      | Lack of cultural understanding in teams               | [12], [23], [25] |
| Ch7      | Lack of frequent Communication                        | [4], [7]         |
| Ch8      | Lack of co-ordination                                 | [3], [28], [33]  |
| Ch9      | Lack of trust                                         | [2]              |
| Ch10     | Geographical distance                                 | [4], [6]         |
| Ch11     | Lack of team awareness                                | [5], [9]         |
| Ch12     | Protection of intellectual property                   | [2], [7], [10]   |
| Ch13     | Lack of knowledge management and transfer among teams | [1], [6]         |
| Ch14     | Lack of control at overseas sites                     | [2], [5]         |
| Ch15     | Asymmetry in processes, policies, and standards       | [3], [7], [11]   |
| Ch16     | Identification of Roles and Responsibilities          | [3], [5], [8]    |
| Ch17     | Conflict management between overseas sites            | [4], [6]         |
| Ch18     | Cost and effort estimation                            | [5], [7], [11]   |
| Ch19     | Lack of accurate effort estimation                    | [2], [5]         |
| Ch20     | Lack of overall visibility                            | [9], [14]        |

[RQ1]: What is the relative importance of GSD project management challenges based on industry practitioners' feedback?

[RQ2]: ''What is the prioritization-based taxonomy for the GSD project management challenges?''

## II. LITERATURE REVIEW

Globally distributed projects involve client software organizations (typically based in developed countries) outsourcing their development activities to vendor �rms (typically based in developing countries) to access skilled human resources at relatively low wages to reduce development costs [4], [8], [10], [12]�[16]. In addition to cost bene�ts, organizations also adopt GSD to keep up to date with global market and utilize round the clock development model [10], [17], [18].

Oza [19] has shown that major vendor countries of GSD projects are China and India; and major client countries include UK, Japan, and USA. Similarly, Minevich and Richter [20] indicated that India has the largest share in GSD as compared to any other vendor country. They further stated that China is emerging as a leading market for GSD projects.

Despite importance GSD in industry, software organizations face several challenges such as budget overrun, time mismanagement, and culture barriers during a GSD

project [13], [20]. In recent years, researchers have focused on understanding challenges associated with GSD projects. For example, Oza [19] conducted a study to examine the relationships ''of client and vendor GSD organizations at Hertfordshire University,'' UK. This study aims to manage the relationship between client and vendor in GSD organization. Oza [19] proposed a model to manage the relationships of practitioners in both types of GSD organizations. The model developed focus on the management of relationships between the ''vendor organizations in India and client organizations'' in Europe and North America. Another study carried by Nguyen et al. [21] analyzed the associations of a vendor country Vietnam with client countries America and European. They observed the level of trust between the offshore practitioners of client and vendor GSD organizations. They found that lack of trust between client and vendor practitioners is a leading cause for project failures. Sabherwal [22] also conducted a study to analyze the problems of GSD project carried out in Colombia and India with client �rms in Netherlands, UK and US. They highlighted that lack of sharing appropriate information contributes to project failure. Similarly, Sakthivel [23] conducted a study and analyze the challenges faced by the software �rms while adopting GSD paradigm. In another study performed by Iacovou and Nakatsu [24], they identi�ed the risk factors associated with GSD project. Moreover, Khan et al. [25] conducted a review study and explored the challenges faced by GSD �rms. They further analyzed the identi�ed challenges in different context including organization size and types. In this study, we adopt the list of identi�ed challenges shown in Table 1.

![Image](Akbar%20et%20al.%20-%202021%20-%20Prioritization-based%20taxonomy%20of%20global%20software%20development%20challenges%20A%20FAHP%20based%20analysis_artifacts/image_000002_1862c558185280b7a25763be99c092c0ffd3af32e7a1b1e5da9087ec1763427c.png)

FIGURE 2. The key principles of SPI manifesto [26].

![Image](Akbar%20et%20al.%20-%202021%20-%20Prioritization-based%20taxonomy%20of%20global%20software%20development%20challenges%20A%20FAHP%20based%20analysis_artifacts/image_000003_02586f5a7e6acc60b7a95e07f3610c6d2e5ec5e2f17251eada2d0c376a198f55.png)

### A. MAPPING OF INVESTIGATED GSD CHALLENGE INTO SPI MANIFESTO

The SPI manifesto [26] is used to categorise the identi�ed GSD challenges. The SPI manifesto contains the core three categories ''People'', ''Business'' and ''Change''. The SPI manifesto deals with improvement of software development activities in a formal way. This manifesto helps software engineers to understand the core area and challenges associated with its core categories. This classi�cation of GSD challenges will help practitioners to improve GSD environment by revising the practices based on the signi�cance of category and critical challenges related to that category. The concept of SPI manifesto is shown in Figure 1 and 2.

In the mapping process, we used the coding scheme [27]. As a result, challenges were mapped in the core categories as shown in Figure 3.

To ''check the researcher's bias, we have performed the inter-rater reliability. To conduct the reliability test, three experts were invited from different empirical software engineering labs. Based on their own experiences, they categories all the investigated success factors into the core three categories of SPI manifesto. Using the mapping results of both study authors and independent researchers, we have determined the non-parametric Kendall's coef�cient of concordance (W) [28], whereas the value of WD1 indicates the perfect agreement, and WD0 indicates the complete disagreement. The calculated results (WD0.94, pD0.005) indicated that there is a perfect agreement between the mapping results of study authors and external experts. Hence, based on the results it is concluded that the categorization process is unbiased and consistent.''

## III. RESEARCH DESIGN

To identify the factors that could negatively affect the GSD project management process, we have used available literature. A total of 20 challenges (of GSD project management activities) were identi�ed from literature. Furthermore, questionnaire survey approach has been applied to empirically verify the identi�ed challenges with practitioners. Finally, we have applied the FAHP approach to rank the identi�ed factors with respect to their criticality for GSD paradigm. The proposed research design is presented in Figure 4.

![Image](Akbar%20et%20al.%20-%202021%20-%20Prioritization-based%20taxonomy%20of%20global%20software%20development%20challenges%20A%20FAHP%20based%20analysis_artifacts/image_000004_7b109849f4e132698bcc0761b2ac6d0ab23c36f529c2cd46bde70c416c62216a.png)

FIGURE 3. Mapping of investigated challenges into SPI manifesto categories.

![Image](Akbar%20et%20al.%20-%202021%20-%20Prioritization-based%20taxonomy%20of%20global%20software%20development%20challenges%20A%20FAHP%20based%20analysis_artifacts/image_000005_277b5f3bda1b027c478ecaeb77947488b4b5c8c7410cdb78a37d5bc16bf57b18.png)

FIGURE 4. Adopted research steps.

![Image](Akbar%20et%20al.%20-%202021%20-%20Prioritization-based%20taxonomy%20of%20global%20software%20development%20challenges%20A%20FAHP%20based%20analysis_artifacts/image_000006_01f1d0d99ae7f33f7a59d6f30ace3094f3c9583b69940a8d991fd436105b0497.png)

### A. EMPIRICAL DATA COLLECTIONS

### 1) DATA COLLECTION INSTRUMENT

With the aim to investigate the list of identi�ed challenges from industrial practitioners, we used the questionnaire survey approach. The main purpose of performing this task is to collect data from industrial practitioners about identi�ed list of challenges, based on their expertise with respect to GSD paradigm. Though, the questionnaire survey approach is considered as an effective method to collect data from industrial experts working across the globe. According to Akbar et al. [29] and Khan and Akbar [30] the questionnaire approach is the most effective way to target the desired population. The developed questionnaire was broadly categorized as ''open-ended'' and ''closed-ended'' questions. The section with closed-ended questions consists of detailed list of challenges identi�ed from literature review while the open-ended questions consist of statements that requests practitioners to enlist the additional challenges that are not mentioned in closed ended section. To collect the feedback from the practitioners, we have used �ve-point Likert scale i.e., ''strongly agree, agree, neutral, disagree, and strongly disagree''. To avoid biasness in responses we have used ''neutral'' option that enables the practitioners to response without being bias. The Finstad [31] used the same approach in his study, considering neutral option as an important point to avoid biasness. There are some other studies, which have adopted Likert scale with ''neutral point'' to make prejudiced decisions [4], [31], [32]

### 2) PILOT TEST

We invited experts from GSD domain (i.e., ''Virtual ForcesPakistan'', and ''AMAZON-India'', ''Itransition-United Kingdom and universities'' (i.e., ''City University, Hong Kong'', ''King Fahd University of Petroleum and Minerals, Saudi Arabia'') to help with the testing phase of developed questionnaire. This phase is conducted to �gure-out if participants can comprehend and grasp the concept of survey questionnaire and make necessary corrections afterwards (with respect to statistical variables) [33]. The recommendations involve gathering a bit more detail related to the survey participants. The survey instrument was modi�ed in consideration of the changes recommended by the experts. The updated version has all the necessary bibliographic information required to proceed with the research keeping in view its validity as per GSD context. Participants were ensured as their personal identify will be con�dential and not disclosed to anyone in any circumstances. Sample of the �nal version is given at: https://tinyurl.com/gdnxfto8.

![Image](Akbar%20et%20al.%20-%202021%20-%20Prioritization-based%20taxonomy%20of%20global%20software%20development%20challenges%20A%20FAHP%20based%20analysis_artifacts/image_000007_1862c558185280b7a25763be99c092c0ffd3af32e7a1b1e5da9087ec1763427c.png)

### 3) DATA COLLECTION PROCEDURE

The objective of this research work is to rank GSD project management challenges. Therefore, ''it is important to collect the data form the experts who are directly involved in GSD projects. We have adopted the snowball sampling technique [34], [35] to collect the data from the experts. The snowballing is cost effective and easy way to approach targeted population. Social media links Facebook, LinkedIn, and ResearchGate and Email contact were used to connect to the experts. To collect the data, the online survey was executed during October-2020 to December-2020. A total of 84 responses were collected during survey execution. All the responses were manually checked, and 5 responses were found incomplete. The �nal 79 survey responses were considered for analysis. The positions of survey respondents ranged from project manager to software developer and this renders that the participants belong to areas of software development life cycle.

### 4) DATA ANALYSIS

The frequency analysis method was used to analyses the responses collected from survey participants. The frequency analysis approach is useful to analyses the nominal and ordinal data across the variables or group of variables [4], [10], [34]�[38].

### B. PHASE 3: FUZZY SET THEORY AND AHP

This section consists of the basic concepts of fuzzy set theory and AHP.

### 1) FUZZY SET THEORY

Fuzzy ''set theory is an extension of classical set theory that was initially introduced by Zadeh et al. [39]. That was oriented to deal with uncertainties and vagueness in the real-world problems and manage these ambiguities in the multi-criteria decision-making problems. The primary contribution of fuzzy set theory is to represent the vague data in a meaningful form. In the fuzzy set, a membership function �F(x) is characterized which maps object between'' 0 and 1.

The basic de�nition of fuzzy set theory is as follows:

De�nition: ''A triangular fuzzy number (TFN) F is denoted by a set (�, fm, fu) as shown in Figure 5. The given equation

FIGURE 5. Triangular fuzzy number.

![Image](Akbar%20et%20al.%20-%202021%20-%20Prioritization-based%20taxonomy%20of%20global%20software%20development%20challenges%20A%20FAHP%20based%20analysis_artifacts/image_000008_eca1e2cd0efd452478d3850f18ac82844c44c17a71f0aca6fe760f5eace63e65.png)

(1) de�nes the membership function �F(x) of F.

$$\mu _ { F } ( x ) = \begin{cases} \frac { x - f ^ { l } } { f ^ { m } - f ^ { l } } , \, f ^ { l } \leq x \leq f ^ { m } \\ \frac { f ^ { u } - x } { f ^ { u } - f ^ { m } } , \, f ^ { m } \leq x \leq f ^ { u } \end{cases} \Big \{ \begin{array} { c } ( 1 ) \\ ( 1 ) \end{array}$$

where, f l , f m and f u ''are the crisp numbers denoting the lowest, most promising and highest possible values'' respectively.

The ''algebraic operational laws using two TFNs, namely'' (F1, F2) are presented in Table 2.

### 2) FUZZY ANALYTICAL HIERARCHY PROCESS

The FAHP is a powerful tool to analyses the data to �x the vagueness and uncertainties. The ''main advantages of FAHP are the relative ease with which it handles multiple criteria, easier to understand, and it can effectively handle both qualitative and quantitative data. There is the following main step of FAHP'' method:

Step1: Develop the hierarchy structure of a problem following the structure given in Figure 6.

Step2: Determine the priority weight of each level of developed hierarchy structure.

Step3: Perform consistency check.

Step4: Calculate the �nal ranking of each challenge and their respective categories.

Zadeh et al. [39] discussed some limitations of classical AHP approach as ''classical AHP has several bene�ts, it has some threats due to usability of AHP in Crisp environment, Judgmental scale is unbalanced, and absence of uncertainty, selection of judgment is subjective.'' Therefore, to avoid such limitations fuzzy AHP, an extension of fuzzy with AHP was introduced resolve problems of uncertainty [40]. The FAHP captures uncertain, imprecise judgment of decision-makers by handling the linguistic variables. This techniques has been used by various researches [41]�[44], we have also adopted the FAHP approach suggested by Chang [45], which provides more accurate and consistent results to �x the multicriteria decision making problems.''

![Image](Akbar%20et%20al.%20-%202021%20-%20Prioritization-based%20taxonomy%20of%20global%20software%20development%20challenges%20A%20FAHP%20based%20analysis_artifacts/image_000009_7b109849f4e132698bcc0761b2ac6d0ab23c36f529c2cd46bde70c416c62216a.png)

TABLE 2. Triangular Fuzzy Numbers.

| Operation Law               | Expression                                                 |
|-----------------------------|------------------------------------------------------------|
| Addition (FIØF2)            | (f1, 1, f.) e(f2, 1"2, f2) = (f,+ 12, p", + P2, fi, + f"2) |
| Subtraction (FIF 2)         |                                                            |
| Multiplication (F, F2)      | (f, P, f.)e (f2, P, f"2) = (F* 12, I, * p2, 1",* f2)       |
| Division (F OF2)            | (F, P, f1)o (f2,P2,12) 12) = P,/ f2, f"/f2)                |
| Inverse (FIØF2)             |                                                            |
| For any real number k (kF1) | k(f1, P, f1) = « f1, kf,, kf",                             |

FIGURE 6. FAHP decision hierarchy.

![Image](Akbar%20et%20al.%20-%202021%20-%20Prioritization-based%20taxonomy%20of%20global%20software%20development%20challenges%20A%20FAHP%20based%20analysis_artifacts/image_000010_81d5188511e80e99bf37cfb3432e9084afb9c3d3d9d3534a0436d142ac3a8456.png)

In a ''prioritization problem, let X D {x1, x2,...,xn} represent the elements of main categories as an object set and U D {u1, u2,..., un} represent the elements of each category as a goal set. According to the Chang [45] methodology, each object is considered, and extent analysis for each goal (gi) is executed, respectively. Thus, for each object, there are (m) extent analysis values that can be obtained with the following'' Eq (2) and Eq(3):

$$F _ { g i } ^ { 1 } , F _ { g i } ^ { 2 } , \dots , F _ { g i } ^ { m } , & & ( 2 ) & \quad \text {th} \\$$

$$i = 1 , 2 , \dots , n$$

where, ''all F j gi; (j D 1, 2,..., m) are fuzzy triangular numbers (TFNs).'' The ''following are the key steps of Chang's extent analysis method [45]:''

Step 1: The ''value of a fuzzy synthetic extent concerning the i th object can be de�ned using'' Eq. (4):

$$S _ { i } = \sum _ { j = 1 } ^ { m } F _ { g i } ^ { j } \otimes \left [ \sum _ { i = 1 } ^ { n } \sum _ { j = 1 } ^ { m } F _ { g i } ^ { j } \right ] ^ { - 1 }$$

To ''achieve the expression m P jD1 F j gi , execute the fuzzy addition operation of m extent analysis such'' as:

$$\sum _ { j = 1 } ^ { m } F _ { g i } ^ { j } = ( \sum _ { j = 1 } ^ { m } f _ { g i } ^ { l } , \sum _ { j = 1 } ^ { m } f _ { g i } ^ { m } , \sum _ { j = 1 } ^ { m } f _ { g i } ^ { u } ) \quad \ F _ { i } ( 5 ) \quad F _ { i } ( i )$$

And to achieve the expression " n P iD1 m P jD1 F j gi #�1 '', the fuzzy addition operation is executed on F j

$$\sum _ { i = 1 } ^ { n } \sum _ { j = 1 } ^ { m } F _ { g i } ^ { j } = ( \sum _ { i = 1 } ^ { n } f _ { i } ^ { l } , \sum _ { i = 1 } ^ { n } f _ { i } ^ { m } , \sum _ { i = 1 } ^ { n } f _ { i } ^ { u } )$$

and �nally, determine the inverse of the vector using Eq. (7):

$$& \text {and finally, determine the inverse of the vector using Eq. (7)} ; \\ & \quad \left [ \sum _ { i = 1 } ^ { n } \sum _ { j = 1 } ^ { m } F _ { g i } ^ { j } \right ] ^ { - 1 } = ( \frac { 1 } { n } , \frac { 1 } { n } , \frac { 1 } { n } , \frac { 1 } { n } ) \quad ( 7 ) \\ & \quad S t r _ { 2 } \cdot A _ { n } \cdots F _ { g i } \cdot \sum _ { i = 1 } ^ { n } F _ { g i } ^ { j } \right ] ^ { - 1 } = ( \frac { 1 } { n } , \frac { 1 } { n } , \frac { 1 } { n } , \frac { 1 } { n } )$$

Step 2: As''Fa and Fb are two triangular fuzzy number then the degree of possibility of Fa D (f l a; f m a; f u a ) � Fb D (f l b; f m b; f u b ) is de�ned as'' follows.

$$V ( F _ { a } \geq F _ { b } ) = s u p [ \min ( \mu _ { F _ { a } } ( x ) , ( \mu _ { F _ { b } } ( x ) ) ]$$

Equation 8 can also be similarly speci�ed as belowV

$$a \geq F _ { b } ) = & \ h g l ( F _ { a } \, | \, | F _ { b } ) \equiv \mu F _ { a } ( a ) \\ = & \left \{ \frac { 1 } { ( f _ { a } ^ { u } - f _ { a } ^ { u } ) + ( f _ { b } ^ { m } - f _ { b } ^ { l } ) } \right \} _ { b } \leq f _ { a } ^ { u } \\ & \quad \left \{ ( 9 ^ { u } _ { a } - f _ { a } ^ { m } ) + ( f _ { b } ^ { m } - f _ { b } ^ { l } ) \right \} \\ & \quad 0 \quad O t h e r w i s e \quad \right \}$$

Here, ''d represents the ordinate of the highest intersection point between D, �Fa and �Fb(Figure 7). The values of V1(Fa � Fb) and V2(Fa � Fb) are mandatory for calculating the value of P1 and''P2.

Step 3: Calculate the overall degree of possibility of a convex fuzzy number and the other convex fuzzy numbers Fi(i D 1, 2,. . . , k) can be de�ned'' as follow.

$$V ( F \geq F _ { 1 } , F _ { 2 } , F _ { 3 } \dots F _ { k } ) = \min V ( F \geq F _ { i } )$$

Assuming that,

$$d ^ { \prime } ( F _ { i } ) = \min V ( F _ { i } \geq F _ { k } )$$

![Image](Akbar%20et%20al.%20-%202021%20-%20Prioritization-based%20taxonomy%20of%20global%20software%20development%20challenges%20A%20FAHP%20based%20analysis_artifacts/image_000011_288a6fd525d549ba0c2401567dea6749698c250e60bbdea20324e6c227480066.png)

FIGURE 7. Triangular Fuzzy number.

![Image](Akbar%20et%20al.%20-%202021%20-%20Prioritization-based%20taxonomy%20of%20global%20software%20development%20challenges%20A%20FAHP%20based%20analysis_artifacts/image_000012_13481b7de5011d4e72231bb0f38d8e48efd42371dcef2e4fd1fbd7a6e06af91f.png)

TABLE 3. Random consistency index (RI) with respect to matrix size''.

| "Size of the matrix"            | 2   |    3 |     |    5 |    6 |    7 |      |    9 |   10 |
|---------------------------------|-----|------|-----|------|------|------|------|------|------|
| "Random consistency index" (RI) |     | 0.58 | 0.9 | 1.12 | 1.24 | 1.32 | 1.41 | 1.45 | 1.49 |

TABLE 4. Summarized results of empirical investigations.

| S.NO.   | Challenge                                             | No. of considered responses (n=79) - Positive - SA                                                              |   No. of considered responses (n=79) - Positive |   No. of considered responses (n=79) - Positive - % |   No. of considered responses (n=79) - Negative - SD |   No. of considered responses (n=79) - Negative |   No. of considered responses (n=79) - Negative - % |   No. of considered responses (n=79) - Neutral - N |   No. of considered responses (n=79) - Neutral - % |
|---------|-------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|-------------------------------------------------|-----------------------------------------------------|------------------------------------------------------|-------------------------------------------------|-----------------------------------------------------|----------------------------------------------------|----------------------------------------------------|
| CH1     | Lack of management of time zone differences           | 27                                                                                                              |                                              37 |                                                  81 |                                                      |                                               7 |                                                  15 |                                                  3 |                                                  4 |
| CH2     | Change management activities                          | 22                                                                                                              |                                              32 |                                                  68 |                                                    6 |                                               8 |                                                  18 |                                                 11 |                                                 14 |
| CH3     | Lack of proper IT infrastructure                      | 27                                                                                                              |                                              30 |                                                  72 |                                                    6 |                                               9 |                                                  19 |                                                  8 |                                                 10 |
| CH4     | Integration and interface issues                      | 20                                                                                                              |                                              40 |                                                  76 |                                                      |                                               6 |                                                  14 |                                                  8 |                                                 10 |
| CH5     | Different Knowledge levels or Knowledge Transfer      | 32                                                                                                              |                                              39 |                                                  90 |                                                    1 |                                               4 |                                                     |                                                    |                                                  4 |
| CH6     | Lack of cultural understanding in teams               | 22                                                                                                              |                                              29 |                                                  65 |                                                      |                                               9 |                                                  18 |                                                 16 |                                                 20 |
| CH7     | Lack of frequent Communication                        | 25                                                                                                              |                                              36 |                                                  77 |                                                    4 |                                               7 |                                                  14 |                                                  7 |                                                  9 |
| CH8     | Lack of co-ordination                                 | 30                                                                                                              |                                              44 |                                                  94 |                                                    1 |                                               2 |                                                   4 |                                                  2 |                                                  3 |
| CH9     | Lack of trust                                         | 23                                                                                                              |                                              40 |                                                  80 |                                                    3 |                                               7 |                                                  13 |                                                  6 |                                                    |
| CH10    | Geographical distance                                 | 21                                                                                                              |                                              35 |                                                  71 |                                                    5 |                                              12 |                                                  22 |                                                  8 |                                                 10 |
| CH11    | Lack of team awareness                                | 32                                                                                                              |                                              41 |                                                  92 |                                                      |                                               4 |                                                     |                                                  1 |                                                  1 |
| CH12    | Protection of intellectual property                   | 29                                                                                                              |                                              39 |                                                  86 |                                                    2 |                                               5 |                                                     |                                                  3 |                                                  4 |
| CH13    | Lack of knowledge management and transfer among teams | 33                                                                                                              |                                              39 |                                                  91 |                                                    2 |                                               4 |                                                     |                                                    |                                                    |
| CH14    | Lack of control at overseas sites                     | 26                                                                                                              |                                              37 |                                                  80 |                                                    4 |                                               6 |                                                  13 |                                                  6 |                                                    |
| CH15    | Asymmetry in processes, policies, and standards       | 22                                                                                                              |                                              42 |                                                  81 |                                                    3 |                                               7 |                                                  13 |                                                  5 |                                                  6 |
| CH16    | Identification of Roles and Responsibilities          | 20                                                                                                              |                                              34 |                                                  68 |                                                    5 |                                               8 |                                                  16 |                                                 12 |                                                 15 |
| CH17    | Conflict management between overseas sites            | 22                                                                                                              |                                              29 |                                                  65 |                                                    7 |                                               9 |                                                  20 |                                                 12 |                                                 15 |
| CH18    | Cost and effort estimation                            | 18                                                                                                              |                                              33 |                                                  65 |                                                      |                                               7 |                                                  15 |                                                 16 |                                                 20 |
| CH19    | Lack of accurate effort estimation                    | 22                                                                                                              |                                              40 |                                                  78 |                                                    3 |                                               9 |                                                  15 |                                                  5 |                                                  6 |
| CH20    | Lack of overall visibility                            | 22 S.NO= Serial Number, %=Percentage, SA= Strongly Agree, A= Agree, SD=Strongly Disagree, D=Disagree, N=Neutral |                                              30 |                                                  66 |                                                    3 |                                               6 |                                                  11 |                                                 16 |                                                 20 |

With ''the help of Eq. 12, calculate the weight vector using'' Eq. 11.

$$W ^ { \prime } = ( d ^ { \prime } ( F _ { 1 } ) , \, d ^ { \prime } ( F _ { 2 } ) , \, d ^ { \prime } ( F _ { 3 } ) , \dots . . d ^ { \prime } ( F _ { n } ) ) \quad ( 1 2 ) \quad \text {where}$$

where, Fi(i D 1,2,. . . ,n) are n distinct elements.

Step 4: Via ''normalization, the normalized weight vectors are in equation 13, and the result will be a non-fuzzy number which represents the priority weight of the'' criteriaV

$$W = ( d ( F _ { 1 } ) , d ( F _ { 2 } ) , d ( F _ { 3 } ) , \dots d ( F _ { n } ) )$$

where W is a non-fuzzy number.

Step 5: Checking consistency ratio: The ''pairwise matrices should always be consistent in FAHP [37]. Therefore, it is necessary to check the consistency ratio of each pair-wise comparison matrices. To do so, the graded mean integration approach is utilized for defuzzifying the matrix. A triangular fuzzy number, denoted as P D (l, m, u), can be defuzzi�ed to a crisp number as'' followsV

![Image](Akbar%20et%20al.%20-%202021%20-%20Prioritization-based%20taxonomy%20of%20global%20software%20development%20challenges%20A%20FAHP%20based%20analysis_artifacts/image_000013_7b109849f4e132698bcc0761b2ac6d0ab23c36f529c2cd46bde70c416c62216a.png)

$$P _ { c r i s p } = \frac { ( 4 m + l + u ) } { 6 }$$

After the ''defuzzi�cation of each value in the matrix, consistency ratio (CR) of the matrix can easily be calculated and checked whether CR is smaller than 0.10 or not. For this, two basic parameters, i.e. consistency index (CI) and consistency ratio (CR), are used, which are de�ned using Equations 14 and 15, respectively.''

$$C I = \frac { I _ { \max } - n } { n - 1 } & & ( 1 5 ) \\$$

$$C R = \frac { C I } { R I }$$

FIGURE 8. Hierarchy of main problem.

![Image](Akbar%20et%20al.%20-%202021%20-%20Prioritization-based%20taxonomy%20of%20global%20software%20development%20challenges%20A%20FAHP%20based%20analysis_artifacts/image_000014_13987fcd9fcdf3d7eaeba38ca878d71935def292fbb11bb2e6d5cfeb3f22f749.png)

importance for GSD projects. The proposed hierarchy structure consists of the three levels. The key study objective is presented at level 1, the core categories of challenging factors and their respective challenges are presented at level 2 and 3, respectively.

### B. PAIRWISE COMPARISON

To perform the steps of FAHP approach, we develop the pairwise comparison matrixes. The pairwise comparison matrix has been developed based on the industry expert's feedback. With the aim to collect the pairwise comparison responses regarding the identi�ed challenges from the experts, we have applied the FAHP analysis.

To perform the FAHP analysis, we have contacted the experts participated in �rst survey. We have emailed them the developed FAHP questionnaire (sample of FAHP questionnaire is given at: https://tinyurl.com/ksqsnwcz), and only 25 complete responses were collected. The collected data might not be strong enough to generalize the results of FAHP. The FAHP subjected oriented methodology and the analysis based on small sample size is also useful for the readers. We also noted various studies that performed FAHP approach considering the small sample size [37], [46], [47]. Thus, based on the existing studies, we are con�dent that the results and analysis of our study is generalizable.

The transformation of survey responses into TFN is necessary to perform the FAHP analysis. To address this concern, we have applied ''the following formula of geometric mean to convert the expert's judgments into TFN numbers.''

$$\text {Geometric mean} & = n \sqrt { z 1 x z 2 \times z 3 \dots \dots z n } \\ & \quad z = \ddot { \ } \text {each response value} ^ { \prime \prime }$$

n D ''Number of responses 00

### C. ''TEST THE CONSISTENCY OF THE PAIR-WISE MATRIX''

In this section, ''we presented a step-by-step calculation of the procedure followed to check whether a given pairwise matrix is consistent or not. For this, we have considered the Table of Categories (Table 5). A triangular fuzzy number of

where,

Imax: the present the eigen-value of pairwise comparison matrix.

n: present the numbers of element need to be compared in each matrix.

RI: Present the values given in Table 3.

Each pairwise matrix should be consistent in FAHP analysis, and the value of CR&lt;0.1, presents the consistency of the matrix.

## IV. RESULTS AND DISCUSSIONS

This section consists of the results and analysis of this study.

### A. SUMMARY OF EMPIRICAL INVESTIGATIONS

Literature review �ndings were veri�ed/validated using an online questionnaire sent-out to experts globally to get their pragmatic insight on the matter. The ''participants' responses were organized categorically into positive, negative and neutral (Table 4). Each category contains sub classi�cation as follow:'' positive includes ''strongly agree and agree'', negative includes ''strongly disagree, disagree'', and neutral category contains no sub classi�cation. Percentage of respondents agreed with the identi�ed challenges in global software development are depicted in positive category. Those who did not agree with the mentioned RCM challenges in GSD are, therefore, presented in the negative section. Neutral category is consisted of respondents who do not yet grasp the impacts of identi�ed factors.

### 1) APPLICATION OF FAHP

This section consists of the step-by-step procedure adopted to apply the FAHP.

### 2) DEVELOPMENT OF HIERARCHY STRUCTURE

To apply the FAHP steps, the development of hierarchy structure of the complicated problem is necessary.

Though, we have developed the hierarchy structure of the proposed work following the Figure 8, which is the prioritization of investigated challenges with respect to their the pair-wise comparison matrix of the main categories are defuzzi�ed to crisp number using Equation 14 and obtained the corresponding Fuzzy Crisp Matrix (FCM) as shown in Table 7:''

![Image](Akbar%20et%20al.%20-%202021%20-%20Prioritization-based%20taxonomy%20of%20global%20software%20development%20challenges%20A%20FAHP%20based%20analysis_artifacts/image_000015_cb596c1524aeb60ddf1cc8ae00b988f29f1ec2aaf0ee1f32b36d061f82aca6fb.png)

TABLE 5. ''Triangular fuzzy conversion scale'' [78].

| Linguistic scale                     | Triangular fuzzy scale   | Triangular fuzzy reciprocal scale   |
|--------------------------------------|--------------------------|-------------------------------------|
| (Just equal: JE)                     | (1, 1, 1)                | (1, 1, 1)                           |
| (Equally important: EI)              | (0.5, 1, 1.5)            | (0.6, 1, 2)                         |
| (Weakly important: WI)               | (1, 1.5, 2)              | (0.5, 0.6, 1)                       |
| (Strongly more important: SMI)       | (1.5, 2, 2.5)            | (0.4, 0.5, 0.6)                     |
| (Very strongly more important: VSMI) | (2, 0.5, 3)              | (0.3, 0.4, 0.5)                     |
| (Absolutely more important: AMI      | (2.5,3,3.5)              | (0.2, 0.3, 0.4)                     |

TABLE 6. Pairwise comparison of challenges core categories.

|          | Change          | Business      | People          |
|----------|-----------------|---------------|-----------------|
| Change   | (1,1,1)         | (1.5, 2.5, 3) | (1, 1.5, 2)     |
| Business | (0.3, 0.4, 0.6) | (1,1,1)       | (0.4, 0.5, 0.6) |
| People   | (0.5, 0.6, 1)   | (1.5, 2, 2.5) | (1,1,1)         |

### D. DETERMINATION OF LOCAL PRIORITY WEIGHTS

### 1) NUMERICAL EXAMPLE

The ''priority vector of each main category of success factors is listed in Table 6. Local priority weight (LPW) of all the main categories of the factors were calculated using Eq 3. First of all, the synthetic extent values of four categories, i.e. Organizational Management, process, technology, and coordination in were determined, and the priority weight of each category was calculated using Eq 4. In the following, we have provided the calculation of priority weight for all the categories of the success factors.''

$$\text { of priority weight for all the categories of the success
 factors.}$$

TABLE 7. Results of V values for criteria.

|                  |   Change | Business   | People    |   d (Priority Weight) |
|------------------|----------|------------|-----------|-----------------------|
| V (Change≥....)  |          |            | 1         |                       |
| V                | 0.030019 |            | 0.2650źźł |              0.030019 |
| (Business≥....)  |          |            |           |                       |
| V (People 2....) |  0.69836 |            |           |               0.69836 |

$$\sum _ { j = 1 } ^ { m } F _ { g 2 } ^ { j } & = ( 0 . 3 , 0 . 4 , 0 . 6 ) + ( 1 , 1 , 1 ) + ( 0 . 4 , 0 . 5 , 0 . 6 ) \\ & = ( 2 . 2 , 2 . 5 , 3 . 2 ) \\ \sum _ { j = 1 } ^ { m } F _ { g 3 } ^ { j } & = ( 0 . 5 , 0 . 6 , 1 ) + ( 1 . 5 , 2 , 2 . 5 ) + ( 1 , 1 , 1 ) \\ & = ( 4 , 5 . 1 , 6 . 5 ) \\ \intertext { h o . c h o n g o $ ^ { \prime \prime } $ }$$

The ''Change'', ''Business'', and ''People'' present ''the synthesis values of main categories, which were calculated using'' Eq 4 as followV

$$\text {using} ^ { \prime } \, E q \, 4 \, \text {as follow} \colon \\ & \quad \text {Change} \, e = \sum _ { i } ^ { m } F _ { g 1 } ^ { j } \otimes \left [ \sum _ { i } ^ { n } \sum _ { j } ^ { m } F _ { g i } ^ { j } \right ] ^ { - 1 } \\ & = ( 5 , 7 , 8 . 5 ) \otimes ( 0 . 0 4 3 8 6 , 0 . 0 5 4 9 4 5 ) \\ & = ( 0 . 2 1 9 2 9 8 , 0 . 3 8 4 6 1 5 ) \\ \text {Bu sin esss} & = ( 2 . 2 , 2 . 5 , 3 . 2 ) \otimes ( 0 . 0 4 3 8 6 , 0 . 0 5 4 9 4 5 ) \\ & = ( 0 . 0 9 6 4 9 1 , 0 . 1 3 7 3 6 3 ) \\ & \, P e o l e = ( 4 , 5 . 1 , 6 . 5 ) \otimes ( 0 . 0 4 3 8 6 , 0 . 0 5 4 9 4 5 ) \\ & = ( 0 . 1 7 5 4 3 9 , 0 . 2 8 0 2 2 0 ) \\ \text {Using the Eq.6} \, \text {,} \, \text {the degree of possibility was determined,}$$

Using the Eq.6, ''the degree of possibility was determined, and Eq.8 was used to determine the'' priority weight.

Therefore, ''the weight vector was determined as W 0 D (1, 0.030019, 0.69836) (Table 7). When these values were normalized, the importance of attributes was calculated as WD (0.4789, 0.01435, 0.3337). The given results reveal that organizational management is the most signi�cant category as it has highest priority weight as compared to the other categories of the success factors.''

### 2) ''TEST THE CONSISTENCY OF THE PAIR-WISE MATRIX''

In this section, ''we presented a step-by-step calculation of the procedure followed to check whether a given pairwise matrix is consistent or not. For this, we have considered the Table of categories (Table 8). A triangular fuzzy number of the pair-wise comparison matrix of the main categories are defuzzi�ed to crisp number using Equation 14 and obtained the corresponding Fuzzy Crisp Matrix (FCM) as given in Table 8:''

The ''largest Eigenvector (�max) value of the FCMmatrix is determined by calculating the sum of each column of FCM matrix (Table 8) and then divide each element of FCM matrix by column sum. Moreover, the priority weight is calculated by taking the average of each row, as shown in Table 9.''

![Image](Akbar%20et%20al.%20-%202021%20-%20Prioritization-based%20taxonomy%20of%20global%20software%20development%20challenges%20A%20FAHP%20based%20analysis_artifacts/image_000016_7b109849f4e132698bcc0761b2ac6d0ab23c36f529c2cd46bde70c416c62216a.png)

TABLE 8. ''Fuzzy Crisp Matrix (FCM) for success factors categories''.

|            |   Change |   Business |   Process |
|------------|----------|------------|-----------|
| Change     |      1.8 |        2.5 |       1.5 |
| Business   |      0.8 |        1.0 |       0.7 |
| Process    |      0.9 |        2.0 |       1.0 |
| Column Sum |     3.61 |        5.5 |       3.2 |

$$\lambda _ { \max } = \Sigma ( [ \Sigma C j ] \times \{ W \} )$$

where, 6CjD ''sum of the columns of Matrix [C]'' (Table 6),

$$W & = \L ^ { \text {weight vector} } ( \text {Table} \, 1 0 ) , \text {therefor} ^ { \prime \prime } \\ \lambda _ { \max } & = 3 . 6 * 0 . 3 7 9 3 8 + 5 . 5 * 0 . 1 4 9 4 5 + 3 . 2 * 0 . 2 7 5 9 3 \\ & + = 3 . 0 7 0 7$$

Based ''on the calculation, the largest Eigen value (�max) of the matrix FCM is 3.0707. The dimension of FCM is 4. Therefore nD4 and the Random Consistency Index (RI) is 0.9 for nD4 (Table 4). Therefore, equation 15 and 16 are used to calculate the consistency index and consistency ration as follows:''

$$C I & = \frac { \lambda _ { \max } - n } { n - 1 } = \frac { 3 . 0 7 0 7 - 3 } { 3 - 1 } = 0 . 0 3 5 5 3 3 \quad ( 1 7 ) \quad \begin{array} { c c c } \text {length} & \text {leng} \\ \text {c} R & \text {C} I \\ \text {c} R & \text {i} \end{array} = \frac { 0 . 0 3 5 5 3 3 } { R I } = 0 . 0 6 1 \quad \begin{array} { c c c } \text {category} & \text {leng} \\ \text {category} & \text {local} \end{array}$$

The ''calculated value of CR is 0.061&lt;0.10; therefore, the pairwise comparison matrix developed for the categories of success factors is consistent and acceptable. Similarly, the consistency ratio for all the categories are checked, and the results are given in Table 11, 12, 13, 14 and 15, respectively.''

### 3) CALCULATION OF LOCAL AND GLOBAL RANKS

The ranking of the identi�ed challenges was determined after calculating the local and global weights using FAHP approach. The local weights refer to the priority order of challenge in their speci�c category of SPI manifesto. To calculate the local rankings, we have considered the local weights given in Table 13. The local weight was determined by applying the FAHP analysis on pairwise comparison matrixes. The results presented in Table 13 shows that Ch1 (Time zone differences management issues, WD0.420) is standout as the highest rank challenge in People category. This indicated that the industrial practitioners in GSD based organizations, should consider the time zone difference on priority basis. Akbar et al. [48] highlighted that the time zone difference between the overseas development cites has advantages and disadvantages at the same time. They further explained that the difference in time zone causes the difference in working hours; besides, the time zone differences also provide the opportunity to enjoy the 24/7 working hour by arranging the development activities round the clock. We further noted that Ch3 (Lack of proper IT infrastructure, WD0.241) and Ch5 (Different Knowledge levels or Knowledge Transfer, WD0.201) are standout as 2 nd and 3 rd most signi�cant challenges of GSD paradigm.

FIGURE 9. Prioritization based taxonomy.

![Image](Akbar%20et%20al.%20-%202021%20-%20Prioritization-based%20taxonomy%20of%20global%20software%20development%20challenges%20A%20FAHP%20based%20analysis_artifacts/image_000017_11c456d60d5c294ea5a42c16cf6bc4623bf6adf0487af06efc52e3df0b179d08.png)

In addition to the local weight, we also determined the global weight for list of identi�ed challenges. The global rank was used to determine the �nal ranking of each challenges (ranking compared with all the identi�ed list of challenges). The global weights were determined by multiplying the local weight of each challenge with their corresponding category weight. For example, the global weight of Ch1D local weight of Ch1�Category weight (People). Thus, the calculated global weight is WD0.420 � 0.37938D0.379. The global weight for all the challenges of GSD paradigm was calculated and based on the determined global weight, the �nal ranking was determined (Table 13). According to the calculated global weights, Ch1 stand out at 16 th . Results shows that Ch19 (GWD 2.207), is the highest ranked challenging factor for GSD paradigm. Similarly, the rankings for all the identi�ed challenges were determined that shows how each challenge is critical for the success and progression of GSD process.

### 4) TAXONOMY OF CHALLENGES

Finally, a conceptual taxonomy of the investigated challenges was developed based on the identi�ed set of challenges, their categorization and using their calculated weights. In taxonomy development, we used both local and global weights. The developed taxonomy of the investigated challenges provides a comparative knowledge of local and global rankings of identi�ed challenges. The taxonomy assists the industry experts to consider the highest ranked challenges concerning to their speci�c designation and for overall industry practitioner. For example, Ch1 (Time zone differences management issues) ranked as 1 st in people category and standout 16 th with respect to global rankings (Figure 9). This indicated that within the category Ch1 is declared as the most signi�cant challenge for GSD; besides, while comparing with all the investigated challenges Ch1 rank as 16 th . The practitioners should consider the challenges based on their rankings, as the rankings presented that the identi�ed challenges are critical for GSD to what extent. Furthermore, the main categories are also prioritized with the aim to determine the most critical process improvement area of GSD

![Image](Akbar%20et%20al.%20-%202021%20-%20Prioritization-based%20taxonomy%20of%20global%20software%20development%20challenges%20A%20FAHP%20based%20analysis_artifacts/image_000018_288a6fd525d549ba0c2401567dea6749698c250e60bbdea20324e6c227480066.png)

TABLE 9. ''Normalized matrix of success factors categories''.

|          |   Change |   Business | People    |   Priority vector weight |
|----------|----------|------------|-----------|--------------------------|
| Change   |  0.37017 |    0.35724 | 0.4053łął |                  0.37948 |
| Business |  0.18529 |    0.14276 | 0.1352ąłł |                  0.14935 |
| People   |  0.25936 |    0.28561 | 0.27037   |                  0.27583 |

TABLE 10. Pairwise comparison of ''People'' category challenges.

|     | Ch1             | Ch2             | Ch3             | Ch4             | Ch5             |
|-----|-----------------|-----------------|-----------------|-----------------|-----------------|
| Ch1 | (1,1,1)         | (0.3, 0.4, 0.5) | (1.5, 2, 2.5)   | (0.4, 0.5, 0.6) | (0.4, 0.5, 0.6) |
| Ch2 | (2, 0.5, 3)     | (1,1,1)         | (2, 0.5, 3)     | (0.5, 1, 1.5)   | (1, 1.5, 2)     |
| Ch3 | (0.4, 0.5, 0.6) | (0.3, 0.4, 0.5) | (1,1,1)         | (2, 0.5, 3)     | (2.5, 3, 3.5)   |
| Ch4 | (1.5, 2, 2.5)   | (0.6, 1, 2)     | (0.3, 0.4, 0.5) | (1,1,1)         | (0.5, 0.6, 1)   |
| Ch5 | (1.5, 2, 2.5)   | (0.5, 0.6, 1)   | (0.2, 0.3, 0.4) | (1, 1.5, 2)     | (1,1,1)         |

TABLE 11. Pairwise comparison of 'Business' category challenges.

|      | Ch1           | Ch2           | Ch3             | Ch4         | Ch5           | Ch6           | Ch7             |
|------|---------------|---------------|-----------------|-------------|---------------|---------------|-----------------|
| Ch6  | 1,1, 1        | 1.5,2,2.5     | 1.5,2,2.słż     | 0.66,1,1.5  | 1.5,2,2.5     | 1.5,2,2.5     | (1, 1.5, 2)     |
| Ch7  | 0.4,0.5,0.67  | 1,1, 1        | 1.5,2,2.śłć     | 0.66,1,1.5  | 0.66,1,1.5    | (2.5, 3, 3.5) | (0.3, 0.4, 0.5) |
| Ch8  | 0.4,0.5,0.67  | 0.4,0.5,0.67  | 1,1, 1          | 0.66,1,1.5  | 0.66,1,1.5    | (0.5, 0.6, 1) | (1.5, 2, 2.5)   |
| Ch9  | 0.66,1,1.5    | 0.66,1,1.5    | 0.66,1,1.5      | 1,1, 1      | 0.66,1,1.5    | (1.5, 2, 2.5) | (0.4, 0.5, 0.6) |
| Ch10 | 0.4,0.5,0.67  | 0.66,1,1.5    | 0.66,1,1.5      | 0.66,1,1.5  | 1,1, 1        | (0.6, 1, 2)   | (2.5, 3, 3.5)   |
| Ch11 | 0.4,0.5,0.67  | (0.5, 0.6, 1) | (0.2, 0.3, 0.4) | (1, 1.5, 2) | (1.5, 2, 2.5) | 1,1,1         | (1, 1.5, 2)     |
| Ch12 | (0.5, 0.6, 1) | (2, 2.5, 3)   | (0.2, 0.3, 0.4ł | (0.6, 1, 2) | (0.5, 1, 1.5) | (0.5, 0.6, 1) | 1,1,1           |

TABLE 12. Pairwise comparison of 'Change' category challenges.

|      | Ch13            | Ch14            | Ch15          | Ch16            | Ch17            | Ch18             | Ch19            | Ch20             |
|------|-----------------|-----------------|---------------|-----------------|-----------------|------------------|-----------------|------------------|
| Ch13 | (1,1,1)         | (1, 1.5, 2)     | (2.5, 3, 3.5) | (0.6, 1, 2)     | (1.5, 2, 2.5)   | (1, 1.5, 2)      | (0.5, 0.6, 1)   | (0.3, 0.4, 0.5)  |
| Ch14 | (0.5, 0.6, 1)   | (1,1,1)         | (0.5, 0.6,    | (1, 1.5, 2)     | (0.4, 0.5, 0.6) | (1, 1.5, 2)      | (2, 2.5, 3)     | (1, 1.5, 2)      |
| Ch15 | (0.2, 0.3, 0.4) | (1, 1.5, 2)     | (1,1,1)       | (0.5, 1, 1.5)   | (0.5, 0.6, 1)   | (0.5, 0.6, 1)    | (1, 1.5, 2)     | (0.5, 0.6, 1)    |
| Ch16 | (0.5, 1, 1.5)   | (0.5, 0.6, 1)   | (0.6, 1, 2)   | (1,1,1)         | (0.2, 0.3, 0.4) | (2, 2.5, 3)      | (0.5, 1, 1.5    | (2, 2.5, 3)      |
| Ch17 | (0.4, 0.5, 0.6) | (1.5, 2, 2.5)   | (1, 1.5, 2)   | (2.5, 3, 3.5)   | (1,1,1)         | (0.4, 0.5, 0.6)  | (0.2, 0.3, 0.4) | (1, 1.5, 2)      |
| Ch18 | (0.5, 0.6, 1)   | (0.5, 0.6, 1)   | (1, 1.5,      | (0.3, 0.4, 0.5) | (1.5, 2, 2.5)   | (,,b             | (0.4, 0.5, 0.6) | (2, 2.5, 3)      |
| Ch19 | (1, 1.5, 2)     | (0.3, 0.4, 0.5) | (0.5, 0.6ą    | (0.6, 1, 2)     | (2.5, 3, 3.5)   | (1.5, 2, 2.5)    | (1,1,1)         | (0.4, 0.5ął 0.6) |
| Ch20 | (2, 2.5, 3)     | (0.5, 0.6, 1)   | (1, 1.5, 2)   | (0.3, 0.4, 0.5) | (0.5, 0.6, 1    | (0.3, 0.4, 10.5) | (1.5, 2, 2.5)   | (1,1,1)          |

paradigm. To the success and progression of GSD, it is important to consider the highest priority category of challenges and then the most priority challenges mapped within the category.

![Image](Akbar%20et%20al.%20-%202021%20-%20Prioritization-based%20taxonomy%20of%20global%20software%20development%20challenges%20A%20FAHP%20based%20analysis_artifacts/image_000019_7b109849f4e132698bcc0761b2ac6d0ab23c36f529c2cd46bde70c416c62216a.png)

TABLE 13. Final ranking of investigated challenges.

| Categories   |   Categories Weight (CW) | Challenges   |   Local Weights (LW) |   Local Ranking (LR) |   Global Weights (GW) |   Global Ranking (GR) |
|--------------|--------------------------|--------------|----------------------|----------------------|-----------------------|-----------------------|
| People       |                  0.37938 | Ch1          |                0.420 |                    1 |                 0.379 |                    16 |
| People       |                  0.37938 | Ch2          |                0.160 |                    5 |                 1.897 |                     3 |
| People       |                  0.37938 | Ch3          |                0.241 |                    2 |                 0.759 |                    11 |
| People       |                  0.37938 | Ch4          |                0.180 |                    4 |                 1.518 |                     5 |
| People       |                  0.37938 | Ch5          |                0.201 |                    3 |                 1.138 |                       |
| Business     |                  0.14945 | Ch6          |                0.342 |                    2 |                 0.299 |                    17 |
| Business     |                  0.14945 | Ch7          |                0.176 |                    4 |                 0.598 |                    13 |
| Business     |                  0.14945 | Ch8          |                0.378 |                    1 |                 0.149 |                    19 |
| Business     |                  0.14945 | Ch9          |                0.104 |                    6 |                 0.897 |                     9 |
| Business     |                  0.14945 | Ch10         |                0.170 |                      |                 0.747 |                    12 |
| Business     |                  0.14945 | Ch11         |                0.320 |                      |                 0.448 |                    15 |
| Business     |                  0.14945 | Ch12         |                0.340 |                    3 |                 0.828 |                    10 |
| Change       |                  0.27593 | Ch13         |                0.191 |                    5 |                 1.380 |                       |
| Change       |                  0.27593 | Ch14         |                0.161 |                    6 |                 1.656 |                     4 |
| Change       |                  0.27593 | Ch15         |                0.210 |                    4 |                 1.104 |                       |
| Change       |                  0.27593 | Ch16         |                0.120 |                    7 |                 1.932 |                       |
| Change       |                  0.27593 | Ch17         |                0.487 |                    1 |                 0.276 |                    18 |
| Change       |                  0.27593 | Ch18         |                0.450 |                    2 |                 0.552 |                    14 |
| Change       |                  0.27593 | Ch19         |                0.063 |                      |                 2.207 |                     1 |
| Change       |                  0.27593 | Ch20         |                0.378 |                      |                 0.149 |                    19 |

TABLE 14. Summary of research findings.

| Research Questions                                                                                                  | Findings                                                                                                                                                                                                                                                                                               |
|---------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [RQ1]: What is the relative importance of GSD project management challenges based on industry practitionerẾeedback? | Ch19 (Lack of accurate effort estimation), Ch16 (Identification of Roles and Responsibilities), Ch2 (Change management activities), Ch14 (Lack of control at overseas sites) and Ch4 (Integration and interface issues) are top 5 challenges for GSD environment.                                      |
| [RQ2]: What is the prioritization-based taxonomy for the GSD project management challenges?                         | By considering the local and global weights, we have developed the prioritization-based taxonomy of the GSD challenges (Figure 9). The developed taxonomy assists the industry practitioner to consider the most critical challenges of specific category and with respect to overall study objective. |

## V. THREATS TO VALIDITY

One possible limitation of the study is that we have used the informal literature review approach to explore the challenging factors of GSD and this might lead towards uncompleted and inconsistent data exploration. In our study, we mitigated this threat by identifying challenges from existing systematic literature review studies [4], [10], [49].

Furthermore, ''the identi�ed challenges were categorized into three core categories of software process improvement'' manifesto. The mapping process is prone to researcher's biasness. To address this threat, we have conducted an inter-rater agreement test, and the results shows that the mapping process is consistent and unbiased.''

The list of investigated challenges was further veri�ed with experts working in real-world industry. During the execution of survey data collection process, only 79 complete response have been collected. The collection of 79 responses might not be large to generalize the study results.

## VI. SUMMARY OF STUDY FINDINGS

The study highlighted the challenges faced by the industry experts while executing GSD process. ''To address the objective of this study, �rstly, we have performed the literature review and a set of GSD challenge was identi�ed. Furthermore, the identi�ed challenges were classi�ed into core three categories of SPI manifesto. The basic objective of classi�cation of identi�ed challenges into SPI categories is the development of hierarchy structure for FAHP analysis. Secondly, the ''questionnaire survey study was conducted'' with industry experts aiming to verify the list of identi�ed GSD challenges. The ''results of questionnaire survey study'' presented that the identi�ed challenge are related with industry practices and are important to address for the success and progression of GSD process. Finally, the FAHP analysis was performed to prioritize the investigated challenges with respect to their criticality of GSD paradigm. The prioritization of investigated challenges assists the industry experts and researchers, to focus on the highest priority challenges and their respective categories.'' Table 14 presents the summary of research questions.

![Image](Akbar%20et%20al.%20-%202021%20-%20Prioritization-based%20taxonomy%20of%20global%20software%20development%20challenges%20A%20FAHP%20based%20analysis_artifacts/image_000020_cb596c1524aeb60ddf1cc8ae00b988f29f1ec2aaf0ee1f32b36d061f82aca6fb.png)

## VII. CONCLUSION AND FUTURE DIRECTIONS

The objective of this study is to prioritize the challenges faced by practitioners during management of a GSD project. A questionnaire survey was developed to collect feedback from GSD practitioners about relative importance of 20 challenges reported in literature. Next, the Fuzzy Analytical Hierarchy Process (FAHP) was used to rank the challenges associated with management of GSD projects.

The results of FAHP analysis shows that Ch19 (Lack of accurate effort estimation), Ch16 (Identi�cation of Roles and Responsibilities), Ch2 (Change management activities), Ch14 (Lack of control at overseas sites) and Ch4 (Integration and interface issues) are declared as the top �ve most critical challenges for GSD environment. Based on the identi�ed set of 20 challenges, their categorization in SPI manifesto and considering the priority ranks, study provide a conceptual taxonomy of the investigated challenges. The developed taxonomy presents the local and global ranks of each GSD challenge which shows degree of criticality of a challenge within their respective category and in-between all the identi�ed challenges.

In future, we plan to use multivocal literature study to collect evidence from grey literature. We also plan to explore the best practices of GSD paradigm adopted by the industry experts and map them against their identi�ed challenges. We also plan to develop a guidelines for implementation of GSD projects using our study's �ndings which can assist practitioners to realize the bene�ts associated with GSD methodology.

## ACKNOWLEDGMENT

The authors are grateful to the Deanship of Scienti�c Research, King Saud University for funding through Vice Deanship of Scienti�c Research Chairs.

## REFERENCES

- [1] P. J. ¯gerfalk, B. Fitzgerald, H. H. Olsson, and E. �. Conchœir, ''Bene�ts of global software development: The known and unknown,'' in Proc. Int. Conf. Softw. Process, 2008, pp. 1�9.
- [2] M. A. Akbar, ''SRCMIMM: Managing requirements change activities in global software development: Student research abstract,'' in Proc. 34th ACM/SIGAPP Symp. Appl. Comput., 2019, pp. 1633�1636.
- [3] T. Kamal, Q. Zhang, and M. A. Akbar, ''Toward successful agile requirements change management process in global software development: A client�vendor analysis,'' IET Softw., vol. 14, no. 3, pp. 265�274, 2020.
- [4] A. A. Khan, J. Keung, M. Niazi, S. Hussain, and A. Ahmad, ''Systematic literature review and empirical investigation of barriers to process improvement in global software development: Client-vendor perspective,'' Inf. Softw. Technol., vol. 87, pp. 180�205, Jul. 2017.
- [5] I. Richardson, G. Avram, S. Deshpande, and V. Casey, ''Having a foot on each shore�Bridging global software development in the case of SMEs,'' in Proc. IEEE Int. Conf. Global Softw. Eng., Aug. 2008, pp. 13�22.
- [6] M. A. Akbar, J. Sang, A. A. Khan, F. Fazal-E-Amin, Nasrullah, M. Sha�q, S. Hussain, H. Hu, M. Elahi, and H. Xiang, ''Improving the quality of software development process by introducing a new methodology�AZmodel,'' IEEE Access, vol. 6, pp. 4811�4823, 2018.
- [7] S. Mahmood, S. Anwer, M. Niazi, M. Alshayeb, and I. Richardson, ''Key factors that in�uence task allocation in global software development,'' Inf. Softw. Technol., vol. 91, pp. 102�122, Nov. 2017.
- [8] M. K. Niazi, ''A framework for assisting the design of effective implementation strategies for software process improvement,'' 2004. [Online]. Available: https://opus.lib.uts.edu.au/handle/10453/41613
- [9] O. Sievi-Korte, S. Beecham, and I. Richardson, ''Challenges and recommended practices for software architecting in global software development,'' Inf. Softw. Technol., vol. 106, pp. 234�253, Feb. 2019.
- [10] M. Niazi, S. Mahmood, M. Alshayeb, A. M. Qureshi, K. Faisal, and N. Cerpa, ''Toward successful project management in global software development,'' Int. J. Project Manage., vol. 34, no. 8, pp. 1553�1567, Nov. 2016.
- [11] M. A. Akbar, J. Sang, A. A. Khan, and S. Hussain, ''Investigation of the requirements change management challenges in the domain of global software development,'' J. Softw. Evol. Process, vol. 31, no. 10, p. e2207, Oct. 2019.
- [12] T. D. Clark, R. W. Zmud, and G. E. McCray, ''The outsourcing of information services: Transforming the nature of business in the information industry,'' J. Inf. Technol., vol. 10, no. 4, pp. 221�237, Dec. 1995.
- [13] S. U. Khan, Software Outsourcing Vendors' Readiness Model (SOVRM). Keele, U.K.: Keele Univ., 2011.
- [14] A. A. Khan, J. W. Keung, F. Fazal-E-Amin, and M. Abdullah-Al-Wadud, ''SPIIMM: Toward a model for software process improvement implementation and management in global software development,'' IEEE Access, vol. 5, pp. 13720�13741, 2017.
- [15] M. Ali Babar, J. M. Verner, and P. T. Nguyen, ''Establishing and maintaining trust in software outsourcing relationships: An empirical investigation,'' J. Syst. Softw., vol. 80, no. 9, pp. 1438�1449, Sep. 2007.
- [16] A. A. Bush, A. Tiwana, and H. Tsuji, ''An empirical investigation of the drivers of software outsourcing decisions in Japanese organizations,'' Inf. Softw. Technol., vol. 50, pp. 499�510, May 2008.
- [17] E. Carmel and P. Abbott, ''Con�gurations of global software development: Offshore versus nearshore,'' in Proc. Int. Workshop Global Softw. Develop. Practitioner (GSD), 2006, pp. 3�7.
- [18] C.-Y. Chen, P.-C. Chen, and Y.-E. Lu, ''The coordination processes and dynamics within the inter-organizational context of contract-based outsourced engineering projects,'' J. Eng. Technol. Manage., vol. 30, no. 2, pp. 113�135, Apr. 2013.
- [19] N. Oza, ''An empirical evaluation of client-vendor relationships in high maturity Indian software outsourcing companies,'' PQDT, U.K., 2006. [Online]. Available: https://opac.elte.hu/PrimoRecord/proquest301673496
- [20] M. Minevich and F. Richter. (2005). Global Outsourcing Report. New York, NY, USA. Accessed: May 8, 2006. [Online]. Available: https:// www.markminevich.com/pdf/GlobalOutsourcingReport.pdf
- [21] P. Nguyen, M. Ali-Baber, and J. Verner, ''Trust in software outsourcing relationships: An analysis of Vietnamese practitioners' views,'' in Proc. Eval. Assessment Softw. Eng., 2006, pp. 10�19.
- [22] R. Sabherwal, ''The role of trust in outsourced IS development projects,'' Commun. ACM, vol. 42, pp. 80�81, Feb. 1999.
- [23] S. Sakthivel, ''Managing risk in offshore systems development,'' Commun. ACM, vol. 50, no. 4, pp. 69�75, Apr. 2007.
- [24] C. L. Iacovou and R. Nakatsu, ''A risk pro�le of offshore-outsourced development projects,'' Commun. ACM, vol. 51, no. 6, pp. 89�94, Jun. 2008.
- [25] S. U. Khan, M. Niazi, and R. Ahmad, ''Barriers in the selection of offshore software development outsourcing vendors: An exploratory study using a systematic literature review,'' Inf. Softw. Technol., vol. 53, no. 7, pp. 693�706, Jul. 2011.
- [26] J. Pries-Heje and J. Johansen. (2010). SPI Manifesto. Version A.1.2.2010. [Online]. Available: https://pdf4pro.com/view/manifesto-softwareprocess-improvement-c89c4.html
- [27] J. M. Corbin and A. Strauss, ''Grounded theory research: Procedures, canons, and evaluative criteria,'' Qualitative Sociol., vol. 13, no. 1, pp. 3�21, 1990.
- [28] W. Afzal, R. Torkar, and R. Feldt, ''A systematic review of search-based testing for non-functional system properties,'' Inf. Softw. Technol., vol. 51, no. 6, pp. 957�976, 2009.
- [29] M. A. Akbar, S. Mahmood, A. Alsanad, M. Sha�q, A. Gumaei, and A. A.-A. Alsanad, ''Organization type and size based identi�cation of requirements change management challenges in global software development,'' IEEE Access, vol. 8, pp. 94089�94111, 2020.

![Image](Akbar%20et%20al.%20-%202021%20-%20Prioritization-based%20taxonomy%20of%20global%20software%20development%20challenges%20A%20FAHP%20based%20analysis_artifacts/image_000021_7b109849f4e132698bcc0761b2ac6d0ab23c36f529c2cd46bde70c416c62216a.png)

- [30] A. A. Khan and M. A. Akbar, ''Systematic literature review and empirical investigation of motivators for requirements change management process in global software development,'' J. Softw. Evol. Process, vol. 32, p. e2242, Jul. 2020.
- [31] K. Finstad, ''Response interpolation and scale sensitivity: Evidence against 5-point scales,'' J. Usability Stud., vol. 5, no. 3, pp. 104�110, 2010.
- [32] L. M. Rea and R. A. Parker, Designing and Conducting Survey Research: A Comprehensive Guide. Hoboken, NJ, USA: Wiley, 2014.
- [33] M. Lewis-Beck, A. E. Bryman, and T. F. Liao, The Sage Encyclopedia of Social Science Research Methods. Newbury Park, CA, USA: Sage, 2003.
- [34] F. Baltar and I. Brunet, ''Social research 2.0: Virtual snowball sampling method using facebook,'' Internet Res., vol. 22, no. 1, pp. 57�74, Jan. 2012.
- [35] J. K. Watters and P. Biernacki, ''Targeted sampling: Options for the study of hidden populations,'' Social Problems, vol. 36, no. 4, pp. 416�430, Oct. 1989.
- [36] B. Kitchenham and S. L. P�eeger, ''Principles of survey research: Part 5: Populations and samples,'' ACM SIGSOFT Softw. Eng. Notes, vol. 27, no. 5, pp. 17�20, Sep. 2002.
- [37] M. Shameem, R. R. Kumar, C. Kumar, B. Chandra, and A. A. Khan, ''Prioritizing challenges of agile process in distributed software development environment using analytic hierarchy process,'' J. Softw. Evol. Process, vol. 30, no. 11, p. e1979, Nov. 2018.
- [38] A. A. Khan, J. Keung, S. Hussain, M. Niazi, and M. M. I. Tamimy, ''Understanding software process improvement in global software development: A theoretical framework of human factors,'' ACM SIGAPP Appl. Comput. Rev., vol. 17, no. 2, pp. 5�15, Aug. 2017.
- [39] L. A. Zadeh, G. J. Klir, and B. Yuan, Fuzzy Sets, Fuzzy Logic, and Fuzzy Systems: Selected Papers, vol. 6. Singapore: World Scienti�c, 1996.
- [40] T. L. Saaty, ''How to make a decision: The analytic hierarchy process,'' Interfaces, vol. 24, no. 6, pp. 19�43, 1994.
- [41] T. Yaghoobi, ''Prioritizing key success factors of software projects using fuzzy AHP,'' J. Softw. Evol. Process, vol. 30, no. 1, p. e1891, Jan. 2018.
- [42] E. Sloane, M. Liberatore, R. Nydick, W. Luo, and Q. Chung, ''Clinical engineering technology assessment decision support: A case study using the analytic hierarchy process (AHP),'' in Proc. 2nd Joint 24th Annu. Conf. Annu. Fall Meeting Biomed. Eng. Soc.][Eng. Med. Biol., 2002, pp. 1950�1951.
- [43] L. Wen-Ying, ''Application of AHP analysis in risk management of engineering projects,'' J. Beijing Univ. Chem. Technol., Social Sci. Ed., vol. 1, pp. 46�48, May 2009.
- [44] G. Kabra, A. Ramesh, and K. Arshinder, ''Identi�cation and prioritization of coordination barriers in humanitarian supply chain management,'' Int. J. Disaster Risk Reduction, vol. 13, pp. 128�138, Sep. 2015.
- [45] D.-Y. Chang, ''Applications of the extent analysis method on fuzzy AHP,'' Eur. J. Oper. Res., vol. 95, no. 3, pp. 649�655, Dec. 1996.
- [46] E. W. L. Cheng and H. Li, ''Construction partnering process and associated critical success factors: Quantitative investigation,'' J. Manage. Eng., vol. 18, no. 4, pp. 194�202, Oct. 2002.
- [47] J. K. W. Wong and H. Li, ''Application of the analytic hierarchy process (AHP) in multi-criteria analysis of the selection of intelligent building systems,'' Building Environ., vol. 43, no. 1, pp. 108�125, Jan. 2008.
- [48] M. A. Akbar, J. Sang, Nasrullah, A. A. Khan, M. Sha�q, and F. Fazal-E-Amin, ''Towards the guidelines for requirements change management in global software development: Client-vendor perspective,'' IEEE Access, vol. 7, pp. 76985�77007, 2019.
- [49] A. A. Khan, J. Keung, S. Hussain, M. Niazi, and S. Kieffer, ''Systematic literature study for dimensional classi�cation of success factors affecting process improvement in global software development: Client�vendor perspective,'' IET Softw., vol. 12, no. 4, pp. 333�344, Aug. 2018.
