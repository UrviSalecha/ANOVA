# Project Overview (Detailed):

## Title : One-Way ANOVA analysis 

#### Dataset Used: [UCI Heart Disease Dataset](https://archive.ics.uci.edu/dataset/45/heart+disease) or [Kaggle link for UCI Heart Disease Dataset](https://www.kaggle.com/datasets/redwankarimsony/heart-disease-data)

# About Dataset :
This dataset is a group of 4 different databases of Cleveland, Switzerland , Hungary and the VA Long Beach.
It contains about 76 different attributes but all published experiments refer to using a subset of 16 of them of Cleveland to be specific.

This dataset contains missing values.
It has a total of 920 rows and 16 columns.
## Terminologies :
I would like to list out a few terminologies present in this dataset:

- ca : It stands for Coronary Artery . In this data we see a number of major vessels labelled from 0-3 colored by flourosopy
- trestbps: Resting Blood Pressure (on admission to the hospital)
- fbs: Fasting Blood Sugar (>120mg/dl)
- thalach: max heart rate achieved
- exang: exercise induced angina (chest pain / discomfort caused due to kow oxygen-rich blood flow to the heart)
- oldpeak: ST depression indiced by exercise relative to rest

## Variables:
- Categorical Variables : cp (Chest Pain type), fbs, restecg, exang, slope, thal 
- Integers : trestbps, chol, thalach, oldpeak, ca ,num  

## ANOVA 

ANOVA (Analysis of Variance) is a statistical method used to compare the means of three or more independent groups to determine if at least one group mean is significantly different from the others.
To be more specific we are using One-Way ANOVA here to find out whether does 1 categorical factor and 1 numerical factor significantly affect the heart disease.

### Problem Statement
    The objective of this study is to determine whether the mean cholesterol levels differ significantly across different chest pain types.
    The dataset contains patient health records, including chest pain type (cp) as a categorical variable and serum cholesterol level (chol) as a continuous variable. Chest pain type is classified into multiple categories representing different clinical conditions.

- Variables chosen:
    - categorical : cp (Chest Pain) 
    - numerical : chol (cholesterol)

The main reason to choose these two variables because they both fit the ANOVA framework and has strong clinical relevance.

Cholesterol as the response factor as it is clincally important continuous biomaker.

Chest Pain because it has distinct diagnostic catergories:

- Typical Angina:  Substernal chest discomfort (pressure/tightness) provoked by exertion or emotional stress and relieved by rest or nitroglycerin within minutes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7270897/)
- Atypical Angina: Chest discomfort that meets only two of the three typical features (usually provoked by exertion, but less intense or non-classic). [Link](https://my.clevelandclinic.org/health/symptoms/24935-atypical-chest-pain)
- Non-anginal Pain: Chest pain that meets one or none of the typical angina criteria, often being sharp, positional, or fleeting, likely caused by non-cardiac issues (e.g., musculoskeletal or gastrointestinal). [Link](https://my.clevelandclinic.org/health/symptoms/24935-atypical-chest-pain)

- Asymptomatic: Objective evidence of reduced oxygen-rich blood flow to the heart (ischemia) detected via diagnostic tests in the absence of any chest pain or symptoms.

### Pipeline :

[Data Aciquisition & Procurement] -> [Exploratory Data Analysis] -> [Coolinearity] -> [Choosing hypothesis] -> [Performing ANOVA] -> [Conclusion]

### Data Aciquisition & Procurement : 
This has been done by downloading the dataset from the links given above in .csv format in EXCEL(2016).

### EDA
1. Data Cleaning : This dataset has a lot of missing values. I tried to attach the google colab notebook to help you understand the clearer picture/depiction of what I am trying to convey.

    - The dataset consists of 920 obsefvations and 16 variables, including both numerical and categorical features relevant to cardiovascular health.  
        - During initial exploration, I observed significant missing values in several variables.In particular ,the variable representing the number of vessels (ca) had a high proportion of missing data, while variables such as thal and slope also had quite a few missing values.This is an important factor as it might affect our statistical testings.    
        - To cater this issue , I applied Imputation techniques. For numerical values I used Median Imputation and for categorical values Mode Imputation.The sole reason for choosing median over mean imputation is because this data contains outliers especially in cholesterol values and median is more robust to outliers. For mode imputation the reason was that it does not distort the distribution and tries to preserve the most frequent category.  
        - After imputation all the missing values were taken care of but it still had a slight issue. Although we removed them but from statistics point of view the variables with high missing values like ca may have introduced high biasness and reduced variability.So the results should be interpreted cautiously.  

    - Data Trends and visualization : 
    1. Age vs Sex Distribution :   
        - Majority of patients: age 50–65  
        - Males show higher concentration of severe cases
    2. Pairplot Relationships :
        - Oldpeak strong correaltion 
        - Thalach reduces chance of disease increases    

### Hypothesis chosen 

Null Hypothesis H₀ : Mean cholesterol is equal across all chest pain types

### Performing ANOVA 

7.2	Mathematical Model  

           Xij =μ + τi + ϵij

Where:  

- Xij = observed cholesterol value
- μ = overall mean cholesterol
- τi = effect of the i-th chest pain group
- ϵij  = random error term  

When the test was run we found out that 
- Box Plot shows that there is high variablility in the data and a lot of outliers.
- The variances are not equal which wa tested by Levene's test
- There is a significant difference that exists between groups.
- So we reject the null hypothesis as the F-statistic is 7.5912
and the p-value is 5.1e-05

### Welch Test
    Welch ANOVA is used because variance assumption is violated

## Conclusion

This study applied One –Way ANOVA to examine differences in cholesterol levels across chest pain types. The results indicate significant differences. 

- Medical Interpretation : The result suggests that cholesterol levels vary across different chest pain types, indicating that patients presenting with different clinical symptoms may have different underlying lipid profiles.  
This implies that certain chest pain categories such as angina types may be associated with higher or more variable cholesterol levels.  
Clinically, this supports the idea that chest pain classification is not just symptomatic but may **reflect underlying cardiovascular risk**, where cholesterol plays a contributing role.

### Tech stack : 
PYTHON :  

- Numpy
- streamlit
- pandas
- matplotlib
- statsmodel
- seaborn
- scipy
To run streamlit files in VS Code go to terminal -> command prompt/powershell -> type : streamlit run <file_name.py>
### Note : This is just meant for statistical testing purposes this in no way can replace the real medical supervision.
