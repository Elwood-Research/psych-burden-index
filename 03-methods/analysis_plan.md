# Analysis Plan: Psychological Burden Index (PBI)

## 1. Study Population
- **Inclusion Criteria**: Participants aged 18 years or older in the NHANES 2021-2022 cycle who completed the Depression Screener (PHQ-9).
- **Exclusion Criteria**:
  - Missing weights (`WTMECPRP`).
  - Missing primary outcome (`HUQ010`).
  - Outliers identified via the $|z| > 4$ rule on continuous domain inputs.

## 2. Variables
- **Primary Predictor**: `PBI_total` (Standardized composite index).
- **Primary Outcome**: `GeneralHealth_Binary` (derived from `HUQ010`).
- **Covariates**:
  - Age (`RIDAGEYR`).
  - Gender (`RIAGENDR`).
  - Race/Ethnicity (`RIDRETH3`).

## 3. Analytical Steps

### Step 1: Pre-processing
- Merge `DEMO_L`, `DPQ_L`, `HUQ_L`, `OCQ_L`, `HIQ_L`, and `FSQ_L` on `SEQN`.
- Apply inclusions/exclusions.
- Handle "Refused" and "Don't Know" codes by recoding them to NaN and assessing missingness.

### Step 2: Domain and Index Construction
- **MentalHealthBurden**: Standardize the sum of (PHQ-9 Sum + `DPQ090` + `DPQ030`).
- **ProviderBurden**: Standardize the sum of (Binary `HUQ030`==2 + Binary `HUQ042`==3 + Binary `HUQ090`==1).
- **CommunityResourceNeed**: Standardize the sum of (Food Insecurity indicator + Poverty indicator + Unemployment indicator + No Insurance indicator).
- **CommunityResilience**: Standardize the sum of (Marital/Partner indicator + `DMDHHSIZ` + Binary `HUQ030`==1).
- **PBI_total**: `Z(Mental) + Z(Provider) + Z(Resource) - Z(Resilience)`.

### Step 3: Descriptive Statistics
- Weighted means and standard deviations for continuous variables.
- Weighted frequencies and percentages for categorical variables.
- Correlation matrix of the four domains.

### Step 4: Regression Modeling
- Fit a survey-weighted logistic regression model:
  `GeneralHealth_Binary ~ PBI_total + RIDAGEYR + RIAGENDR + RIDRETH3`
- Report Odds Ratios (OR), 95% Confidence Intervals (CI), and p-values.

### Step 5: Visualization
- Distribution of `PBI_total`.
- Forest plot of regression coefficients.
- STROBE flow diagram of the study population.

## 4. Quality Control
- Phase threshold: Ensure the final sample size is sufficient (N > 1000).
- Iteration limit: Maximum 20 iterations for analysis scripts.
- Convergence: Verify model convergence for all survey-weighted regressions.
