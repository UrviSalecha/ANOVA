import streamlit as st 
import pandas as pd
import scipy.stats as stats
import seaborn as sns
import matplotlib.pyplot as plt
from statsmodels.stats.multicomp import pairwise_tukeyhsd

st.set_page_config(page_title="UCI Heart Dataset ANOVA", layout="wide")

st.title("❤️ ANOVA Analysis: Cholesterol vs Chest Pain Type")

df = pd.read_csv(r'C:\Users\LNMIIT\Downloads\heart.csv')

st.subheader("Dataset Preview")
st.dataframe(df.head())

categorical = 'cp'
numerical = 'chol'

st.subheader("Selected Variables")

st.write(f"Factor (Categorical): {categorical}")
st.write(f"Response (Numerical): {numerical}")

st.subheader("Hypothesis")

st.write("H₀: Mean cholesterol is equal across all chest pain types")
st.write("H₁: At least one group has a different mean cholesterol")

df['chol'] = df['chol'].fillna(df['chol'].median())
df['cp'] = df['cp'].fillna(df['cp'].mode()[0])


if st.button("Run ANOVA"):

    groups = [df[df['cp'] == val]['chol'].dropna() for val in df['cp'].unique()]

    if len(groups) < 2:
        st.error("Need at least 2 groups for ANOVA")
    else:
        f_stat, p_value = stats.f_oneway(*groups)

        st.subheader("ANOVA Results")

        col1, col2 = st.columns(2)
        col1.metric("F-statistic", round(f_stat, 4))
        col2.metric("P-value", round(p_value, 6))

        
        st.subheader("Assumption Check (Levene Test)")
        levene_stat, levene_p = stats.levene(*groups)

        st.write("Levene p-value:", round(levene_p, 6))

        if levene_p > 0.05:
            st.success("Equal variances assumed")
        else:
            st.warning("Variance assumption violated")
            
        if levene_p <0.05:
            st.subheader("Welch ANOVA")

            import statsmodels.api as sm   
            from statsmodels.formula.api import ols

            model=ols('chol ~ C(cp)', data=df).fit()
            welch_anova=sm.stats.anova_lm(model,typ=2,robust='hc3')

            st.dataframe(welch_anova)

            st.info("Welch ANOVA is used because variance assumption is violated")

        
        st.subheader("Boxplot")

        fig, ax = plt.subplots()
        sns.boxplot(x='cp', y='chol', data=df, ax=ax)
        ax.set_title("Cholesterol across Chest Pain Types")
        st.pyplot(fig)

        st.subheader("Interpretation")

        if p_value < 0.05:
            st.success("Significant difference exists between groups")

            if levene_p > 0.05:

            # Tukey Test
                st.subheader("Post-Hoc Test (Tukey HSD)")

                tukey = pairwise_tukeyhsd(
                    endog=df['chol'],
                    groups=df['cp'],
                    alpha=0.05
            )

                tukey_df = pd.DataFrame(
                    data=tukey.summary().data[1:], 
                    columns=tukey.summary().data[0]
            )

                st.dataframe(tukey_df)

                st.info("reject = True → groups differ significantly")
            else:
        # ✅ Games-Howell if unequal variance
                st.subheader("Post-Hoc Test (Games–Howell)")

                import pingouin as pg

                gh = pg.pairwise_gameshowell(
                    data=df,
                    dv='chol',
                    between='cp'
        )

                st.dataframe(gh)
                st.info("Used Games–Howell (unequal variances)")

            # Conclusion
            st.subheader("Conclusion")

            st.write("""
The ANOVA test shows that cholesterol levels differ significantly across chest pain types.
This indicates a relationship between chest pain category and cholesterol levels.
Tukey’s test identifies which specific groups are different.
""")

        else:
            st.warning("No significant difference found")

            st.subheader("Conclusion")

            st.write("""
The analysis shows no significant difference in cholesterol across chest pain types.
Thus, chest pain type may not strongly influence cholesterol in this dataset.
""")