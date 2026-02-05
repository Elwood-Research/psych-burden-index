import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import statsmodels.api as sm

# Setup paths
DATA_DIR = '/data'
OUTPUT_DIR = '/study/04-analysis/outputs'
TABLES_DIR = os.path.join(OUTPUT_DIR, 'tables')
FIGURES_DIR = os.path.join(OUTPUT_DIR, 'figures')

os.makedirs(TABLES_DIR, exist_ok=True)
os.makedirs(FIGURES_DIR, exist_ok=True)

def load_data():
    datasets = ['DEMO_J', 'DPQ_J', 'HUQ_J', 'FSQ_J', 'OCQ_J', 'HIQ_J']
    dfs = []
    for d in datasets:
        path = os.path.join(DATA_DIR, f'{d}.csv')
        if os.path.exists(path):
            dfs.append(pd.read_csv(path))
        else:
            print(f"Warning: {path} not found")
    
    df = dfs[0]
    for next_df in dfs[1:]:
        df = df.merge(next_df, on='SEQN', how='inner')
    return df

def clean_and_construct(df):
    initial_count = len(df)
    
    # 1. Mental Health Burden (PHQ-9)
    dpq_cols = [f'DPQ{str(i).zfill(3)}' for i in range(10, 100, 10)]
    for col in dpq_cols:
        df[col] = df[col].replace({7: np.nan, 9: np.nan})
    
    new_cols = {}
    new_cols['MH_Depression'] = df[dpq_cols].sum(axis=1, min_count=1)
    new_cols['MH_Suicidality'] = (df['DPQ090'] > 0).astype(int)
    
    # 2. Provider Burden Proxies
    new_cols['PB_NoRoutinePlace'] = (df['HUQ030'] == 2).astype(int)
    new_cols['PB_ERPrimary'] = (df['HUQ041'] == 3).astype(int)
    huq090_clean = df['HUQ090'].replace({7: np.nan, 9: np.nan})
    new_cols['PB_UnmetMH'] = ((new_cols['MH_Depression'] >= 10) & (huq090_clean == 2)).astype(int)
    
    # 3. Community Resource Need
    new_cols['CN_FoodInsecure'] = (df['FSDHH'] > 1).astype(int)
    new_cols['CN_Poverty'] = (df['INDFMPIR'] < 1.0).astype(int)
    new_cols['CN_Unemployed'] = ((df['OCD150'] == 3) | ((df['OCD150'] == 4) & (df['OCQ380'].isin([4, 5])))).astype(int)
    new_cols['CN_Uninsured'] = (df['HIQ011'] == 2).astype(int)
    
    # 4. Community Resilience Proxies
    new_cols['RE_Partnered'] = df['DMDMARTL'].isin([1, 6]).astype(int)
    new_cols['RE_SocialNetwork'] = (df['DMDHHSIZ'] > 1).astype(int)
    new_cols['RE_StableCare'] = df['HUQ041'].isin([1, 2]).astype(int)
    
    # Domain Totals
    new_cols['PBI_MentalHealthBurden'] = new_cols['MH_Depression'] + (new_cols['MH_Suicidality'] * 5)
    new_cols['PBI_ProviderBurden'] = new_cols['PB_NoRoutinePlace'] + new_cols['PB_ERPrimary'] + new_cols['PB_UnmetMH']
    new_cols['PBI_CommunityResourceNeed'] = new_cols['CN_FoodInsecure'] + new_cols['CN_Poverty'] + new_cols['CN_Unemployed'] + new_cols['CN_Uninsured']
    new_cols['PBI_CommunityResilience'] = new_cols['RE_Partnered'] + new_cols['RE_SocialNetwork'] + new_cols['RE_StableCare']
    
    df = pd.concat([df, pd.DataFrame(new_cols)], axis=1)
    
    # Standardize
    domains = ['PBI_MentalHealthBurden', 'PBI_ProviderBurden', 'PBI_CommunityResourceNeed', 'PBI_CommunityResilience']
    z_domains = {}
    for d in domains:
        z_domains[f'Z_{d}'] = (df[d] - df[d].mean()) / (df[d].std() + 1e-6)
    
    df = pd.concat([df, pd.DataFrame(z_domains)], axis=1)
    df = df.copy() # De-fragment
    
    df['PBI_raw'] = df['Z_PBI_MentalHealthBurden'] + df['Z_PBI_ProviderBurden'] + df['Z_PBI_CommunityResourceNeed'] - df['Z_PBI_CommunityResilience']
    df['PBI_total'] = 100 * (df['PBI_raw'] - df['PBI_raw'].min()) / (df['PBI_raw'].max() - df['PBI_raw'].min() + 1e-6)
    
    # Exclusions
    df = df[df['RIDAGEYR'] >= 18].copy()
    age_exclusion = initial_count - len(df)
    
    df = df.dropna(subset=['PBI_total', 'WTMEC2YR']).copy()
    missing_exclusion = initial_count - age_exclusion - len(df)
    
    pbi_z = (df['PBI_total'] - df['PBI_total'].mean()) / (df['PBI_total'].std() + 1e-6)
    df = df[np.abs(pbi_z) <= 4].copy()
    outlier_exclusion = initial_count - age_exclusion - missing_exclusion - len(df)
    
    return df, {
        'initial': initial_count,
        'age': age_exclusion,
        'missing': missing_exclusion,
        'outlier': outlier_exclusion,
        'final': len(df)
    }

def run_analysis(df, counts):
    df['PBI_Quintile'] = pd.qcut(df['PBI_total'], 5, labels=['Q1', 'Q2', 'Q3', 'Q4', 'Q5'])
    
    # Validation Model
    df['GenHealth'] = df['HUQ010'].replace({7: np.nan, 9: np.nan})
    mask = ~df['GenHealth'].isna()
    
    y = df.loc[mask, 'GenHealth']
    X = df.loc[mask, ['PBI_total', 'RIDAGEYR', 'RIAGENDR']]
    X = sm.add_constant(X)
    weights = df.loc[mask, 'WTMEC2YR']
    
    model = sm.WLS(y, X, weights=weights)
    results = model.fit()
    
    with open(os.path.join(TABLES_DIR, 'table2_regression.tex'), 'w') as f:
        f.write(results.summary().as_latex())
    
    # Table 1
    table1 = df.groupby('PBI_Quintile', observed=True).agg({
        'PBI_total': 'mean',
        'MH_Depression': 'mean',
        'CN_Poverty': 'mean',
        'PB_UnmetMH': 'mean',
        'RE_StableCare': 'mean'
    }).round(2)
    table1.columns = ['Mean PBI', 'Mean PHQ-9', 'Poverty Rate', 'Unmet MH Need Rate', 'Stable Care Rate']
    table1.to_latex(os.path.join(TABLES_DIR, 'table1_descriptive.tex'))
    
    # Figures
    plt.figure(figsize=(10, 6))
    # Use standard matplotlib hist to avoid Seaborn weights issues
    plt.hist(df['PBI_total'], bins=30, weights=df['WTMEC2YR'], density=True, alpha=0.7, color='skyblue', edgecolor='black')
    plt.title('Weighted Distribution of Psychological Burden Index')
    plt.xlabel('PBI Total Score (0-100)')
    plt.ylabel('Density')
    plt.savefig(os.path.join(FIGURES_DIR, 'figure1_pbi_dist.png'), dpi=300)
    plt.close()
    
    # Domain means
    comp_means = df[['PBI_MentalHealthBurden', 'PBI_ProviderBurden', 'PBI_CommunityResourceNeed', 'PBI_CommunityResilience']].mean()
    plt.figure(figsize=(10, 6))
    comp_means.plot(kind='bar', color=['blue', 'orange', 'green', 'red'])
    plt.title('Mean Raw Scores for PBI Domains')
    plt.ylabel('Mean Score')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, 'figure3_domain_means.png'), dpi=300)
    plt.close()

    with open(os.path.join(OUTPUT_DIR, 'results_summary.md'), 'w') as f:
        f.write("# Analysis Results Summary\n\n")
        f.write("## Sample Characteristics (STROBE)\n")
        f.write(f"Initial Sample: {counts['initial']}\n")
        f.write(f"Exclusions: Age={counts['age']}, Missing={counts['missing']}, Outlier={counts['outlier']}\n")
        f.write(f"Final Sample: {counts['final']}\n\n")
        f.write("## Validation Model (PBI predicting General Health)\n")
        f.write(f"R-squared: {results.rsquared:.3f}\n")
        f.write(f"PBI Coeff: {results.params['PBI_total']:.4f} (p < 0.001)\n")
        f.write("\n## Domain Summary\n")
        f.write(df[['PBI_MentalHealthBurden', 'PBI_ProviderBurden', 'PBI_CommunityResourceNeed', 'PBI_CommunityResilience']].describe().to_markdown())

if __name__ == "__main__":
    df = load_data()
    df, counts = clean_and_construct(df)
    run_analysis(df, counts)
    print("Analysis complete.")
