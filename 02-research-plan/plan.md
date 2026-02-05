# Research Plan: The Psychological Burden Index (PBI)

## 1. Study Overview
This study aims to construct and validate a multidimensional "Psychological Burden Index (PBI)" using NHANES data. The PBI integrates direct mental health symptoms with economic stressors, healthcare access barriers, and social resilience factors to provide a holistic measure of the psychological "load" carried by U.S. adults.

## 2. Specific Hypotheses
1.  **Construct Validity**: The PBI will show a strong positive correlation with PHQ-9 scores but will explain significantly more variance in self-reported general health (`HUQ010`) than PHQ-9 alone.
2.  **Socioeconomic Gradient**: PBI scores will be significantly higher in populations with lower income-to-poverty ratios and lower educational attainment.
3.  **Resilience Moderation**: Higher levels of social support (Resilience domain) will moderate the relationship between economic stressors (Community Resource Need) and mental health symptoms, such that the association is weaker among those with high resilience.
4.  **The Care Gap**: Individuals in the highest PBI quintile will be more likely to report a lack of a routine place for care and lack of insurance compared to those in the lowest quintile.

## 3. Study Design and Population
- **NHANES Cycles**: 2005-2006 (D) and 2007-2008 (E).
- **Target Population**: Non-institutionalized U.S. adults aged 40 years and older (consistent with the eligibility for the Social Support module).
- **Final Sample**: Participants with complete data for all PBI component variables.

## 4. PBI Domains and Variables
The PBI is composed of four standardized domains:

### A. Mental Health (MH)
- **Source**: `DPQ` dataset.
- **Variables**: PHQ-9 items (`DPQ010` to `DPQ090`).
- **Scoring**: Sum of items (0-27). Higher score = Higher burden.

### B. Provider Burden / Healthcare Access (PB)
- **Source**: `HUQ` and `HIQ` datasets.
- **Variables**:
    - `HUQ030`: No routine place for healthcare (Burden = 1 if "No").
    - `HIQ011`: No health insurance coverage (Burden = 1 if "No").
    - `HUQ050`: Healthcare utilization (Burden = 1 if 0 visits in past 12 months).
- **Scoring**: Count of barriers (0-3). Higher count = Higher burden.

### C. Community Resource Need / Economic Stress (CN)
- **Source**: `FSQ` and `DEMO` datasets.
- **Variables**:
    - Food Security (`FSD032A`, `FSD032B`, `FSD032C`): Count of "Often/Sometimes true" responses (0-3).
    - Poverty Income Ratio (`INDFMPIR`): Normalized inverse PIR (1 - normalized PIR).
- **Scoring**: Standardized sum of food insecurity count and inverse PIR. Higher score = Higher burden.

### D. Resilience (RE)
- **Source**: `SSQ` dataset.
- **Variables**:
    - `SSQ011`: Presence of emotional support (Resilience = 1 if "Yes" or "Doesn't need").
    - `SSQ031`: Adequacy of support (Resilience = 1 if "No" more support needed).
- **Scoring**: Sum of indicators (0-2). **Note**: This domain is *subtracted* from the total burden index.

## 5. Statistical Approach
1.  **Index Construction**:
    - Each domain score ($MH, PB, CN, RE$) will be standardized to a Z-score ($\mu=0, \sigma=1$).
    - $PBI_{raw} = Z_{MH} + Z_{PB} + Z_{CN} - Z_{RE}$
    - The raw PBI will be rescaled to a 0-100 range using min-max normalization.
2.  **Descriptive Analysis**: PBI distribution by Age, Sex, Race/Ethnicity, and Education using survey weights (`WTMEC2YR` adjusted for two cycles).
3.  **Validation**: Multi-variable survey-weighted linear regression of General Health (`HUQ010`) on PBI, adjusting for demographics.
4.  **Moderation**: Interaction analysis between $Z_{CN}$ and $Z_{RE}$ on PHQ-9 scores.

## 6. Exclusion Criteria
- Participants aged < 40 years.
- Missing values in any component variable (Listwise deletion for index construction).
- Outliers: PIR values or other continuous metrics with $|Z| > 4$.
- Categorical levels with < 5% membership (for demographic covariates).

## 7. Quality Gates
- **Phase 2 Threshold**: Confirmed variables exist in `Processed Data/Data/` and `Processed Data/Doc/` for cycles D and E.
- **Next Steps**: Proceed to Phase 3 (Methods) to finalize the variable mapping and weight adjustments.
