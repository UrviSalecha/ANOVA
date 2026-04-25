import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import scipy.stats as stats

df=pd.read_csv(r'C:\Users\LNMIIT\Downloads\heart.csv')

# df.info()
df['ca'].unique()
df['thal'].unique()
df['slope'].unique()

num_cols=['trestbps','chol','thalch','oldpeak','ca']
df[num_cols]=df[num_cols].fillna(df[num_cols].median())
cat_cols=['fbs','exang','slope','thal','restecg']
for col in cat_cols:
  df[col]=df[col].fillna(df[col].mode()[0])

# print(df.isnull().sum())
groups=[df[df['cp']==val]['chol'] for val in df['cp'].unique()]

f_stat,p_value=stats.f_oneway(*groups)

print("F-statistic: ",f_stat)
print("p-value: ",p_value)

if p_value<0.05:
  print("Reject Null hypothesis: Significant difference is there")
else:
  print("Accept the Null Hypothesis")  