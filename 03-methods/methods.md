# Statistical Methods: Psychological Burden Index (PBI)

## Overview
This study utilizes data from the National Health and Nutrition Examination Survey (NHANES) 2021-2022 (L) cycle to construct and validate the Psychological Burden Index (PBI). The PBI is a multidimensional construct designed to quantify the cumulative burden of mental health symptoms, healthcare access barriers, and socioeconomic instability.

## Data Source
Data were obtained from the NHANES 2021-2022 cycle, specifically leveraging the Demographic (DEMO_L), Mental Health - Depression Screener (DPQ_L), Hospital Utilization & Access to Care (HUQ_L), Occupation (OCQ_L), Health Insurance (HIQ_L), and Food Security (FSQ_L) modules.

## Index Construction
The PBI is composed of four primary domains, each constructed through the aggregation of specific proxies.

### 1. PBI_MentalHealthBurden
This domain captures the psychological distress of the participant.
- **Components**:
  - **PHQ-9 Total Score**: Sum of items `DPQ010` through `DPQ090` (Range: 0-27).
  - **Suicidality**: Frequency of thoughts of death or self-harm (`DPQ090`, Range: 0-3).
  - **Sleep Disturbance**: Frequency of trouble sleeping or sleeping too much (`DPQ030`, Range: 0-3).
- **Calculation**: Raw scores for the PHQ-9, suicidality, and sleep are summed and standardized as a Z-score.

### 2. PBI_ProviderBurden
This domain captures barriers to accessing high-quality, consistent healthcare.
- **Components**:
  - **No Routine Place for Care**: Binary indicator (1 if `HUQ030` = 2, 0 otherwise).
  - **Emergency Room (ER) Dependence**: Binary indicator (1 if `HUQ042` = 3, 0 otherwise).
  - **Unmet Medical Need**: Binary indicator (1 if `HUQ090` = 1 [could not afford care], 0 otherwise).
- **Calculation**: The sum of these indicators is standardized as a Z-score.

### 3. PBI_CommunityResourceNeed
This domain captures socioeconomic stressors and resource deficiencies.
- **Components**:
  - **Food Insecurity**: Binary indicator (1 if any of `FSD032A`, `FSD032B`, or `FSD032C` are "Often true" or "Sometimes true", 0 otherwise).
  - **Poverty**: Binary indicator (1 if Family Income to Poverty Ratio `INDFMPIR` < 1.30, 0 otherwise).
  - **Unemployment**: Binary indicator (1 if `OCD150` indicates looking for work or not working for health reasons, 0 otherwise).
  - **Insurance Gap**: Binary indicator (1 if `HIQ011` = 2 [No insurance], 0 otherwise).
- **Calculation**: The sum of these indicators is standardized as a Z-score.

### 4. PBI_CommunityResilience
This domain captures protective social and environmental factors (Resilience).
- **Components**:
  - **Marital/Partner Support**: Binary indicator (1 if `DMDMARTL` = 1 [Married] or 6 [Living with partner], 0 otherwise).
  - **Household Size**: Continuous count of people in the household (`DMDHHSIZ`).
  - **Stable Care Touchpoint**: Binary indicator (1 if `HUQ030` = 1 [Has a routine place], 0 otherwise).
- **Calculation**: The sum of these indicators is standardized as a Z-score.

### 5. Composite PBI (PBI_total)
The final Psychological Burden Index is calculated by summing the burden domains and subtracting the resilience domain:
**PBI_total = Z(Mental Health) + Z(Provider Burden) + Z(Resource Need) - Z(Community Resilience)**

## Statistical Analysis

### Survey Design and Weighting
Analysis will account for the complex, multistage, probability sampling design of NHANES.
- **Weights**: Full sample MEC examination weights (`WTMECPRP`) will be used to ensure national representativeness.
- **Variance Estimation**: Masked Variance Pseudo-PSU (`SDMVPSU`) and Masked Variance Pseudo-Stratum (`SDMVSTRA`) will be used for Taylor Series Linearization.

### Outlier Screening and Data Cleaning
- **Continuous Variables**: All continuous input variables and the final index will be screened for extreme outliers. Observations with a Z-score absolute value greater than 4 ($|z| > 4$) will be removed prior to modeling.
- **Categorical Variables**: For categorical levels used in adjustments or domain construction, levels with less than 5% membership in the analytic sample will be excluded or collapsed.
- **STROBE Flow Diagram**: A STROBE (Strengthening the Reporting of Observational Studies in Epidemiology) flow diagram will be constructed to document participant exclusions (missing data, age restrictions, and outlier removals) and the final analytic sample size.

### Validation Model
The PBI_total will be validated by assessing its association with self-reported general health (`HUQ010`).
- **Regression**: Survey-weighted logistic regression.
- **Outcome**: Binary General Health (1 = Fair/Poor Health [`HUQ010` is 4 or 5], 0 = Excellent/Very Good/Good Health [`HUQ010` is 1, 2, or 3]).
- **Adjustments**: The model will adjust for age (`RIDAGEYR`), gender (`RIAGENDR`), and race/ethnicity (`RIDRETH3`).

### Sensitivity Analysis
A sensitivity analysis will be performed by recalculating the index using only the Mental Health and Resource Need domains to assess the robustness of the healthcare access component.
