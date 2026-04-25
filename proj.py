import pandas as pd
import scipy.stats as stats
import seaborn as sns
import matplotlib.pyplot as plt
from statsmodels.stats.multicomp import pairwise_tukeyhsd
import streamlit as st 

st.set_page_config(page_title="Heart Disease ANOVA Research",layout="wide")
st.title("ANOVA Research: Cholestrol vs Chest Pain Types")

df=pd.read_csv(r'C:\Users\LNMIIT\Downloads\heart.csv')
st.subheader("Dataset Overview")
st.dataframe(df.head())

df['ca'].unique()
df['thal'].unique()
df['slope'].unique()

num_cols=['trestbps','chol','thalch','oldpeak','ca']
df[num_cols]=df[num_cols].fillna(df[num_cols].median())
cat_cols=['fbs','exang','slope','thal','restecg']
for col in cat_cols:
  df[col]=df[col].fillna(df[col].mode()[0])

st.header("Research Objective")
st.write("""
This study investigates whether cholestrol levels differ significantly across different types of Chest Pain Types.
Chest Pain ('cp') represents different clinical categories, whereas cholestrol ('chol') is a continuous health indicator.                    
""")
st.header("Variables Used")
st.write("""
- Independent Variable (Factor): Chest Pain Type ('cp')
- Dependent Variable (Response): Cholestrol ('chol')         
""")
st.info("""
Why ANOVA?
- 'cp' is categorical (groups)
- 'chol' is numerical (mean comparison possible)    
Hence One Way ANOVA is appropiate        
""")
st.header("Hypothesis")
st.latex(r"H_0: \mu_1 = \mu_2 = \mu_3 = \cdots = \mu_k")
st.latex(r"H_1: \text{At least one } \mu_i \neq \mu_j")

st.write("μ represents mean cholestrol for each chest pain type ")
# Mathematical Equation for ANOVA
st.header("Mathematical model")
st.latex(r"X_{ij}=\mu+\tau_i+\epsilon_{ij}")
st.write("""
- Xij= Cholestrol Value
- μ=overall mean
- τi= Effect of chest pain type
- Eij= Random error
""")
# F-Statistic
st.header("F-statistic")
st.latex(r"F=\frac{SS_{between}/(k-1)}{SS_{within}/(N-k)}")
st.write("""
This compares:
- Variation between groups 
- Variation within groups
""")
# Matrix Form(Advanced)
st.header("Matrix Form (Advanced)")
st.latex(r"\mathbf{Y}=\mathbf{X}\boldsymbol{\beta} + \boldsymbol{\epsilon}")
st.write("""
- Y=cholestrol values
- X=group indicators (cp)
- Beta=group effects
- E=error 
""")
#RUN Analysis
if st.button("Run Complete Analysis"):
    groups=[df[df['cp']==val]['chol'] for val in df["cp"].unique()]
    f_stat,p_value=stats.f_oneway(*groups)
    levene_stat, levene_p = stats.levene(*groups)
    # print("F-statistic", f_stat)
    # print("P-value", p_value)
    st.header("ANOVA Results")
    col1,col2=st.columns(2)
    col1.metric("F-statistic", round(f_stat,4))
    col2.metric("p-value", round(p_value,10))

st.header("Assumption Check")
levene_stat,levene_p=stats.levene(*groups)
st.write("Levene p-value",round(levene_p,6))
if levene_p>0.05:
   print("Equal Variances assumed (good for ANOVA)")
else:
   print("Variance are not equal")
      