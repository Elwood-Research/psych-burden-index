# Variable Mapping: Psychological Burden Index (PBI)

## 1. Domain: Mental Health (MH)
| Variable Name | Label | Dataset | Coding |
| :--- | :--- | :--- | :--- |
| `DPQ010` | Little interest in doing things | `DPQ` | 0-3 (Not at all to Nearly every day) |
| `DPQ020` | Feeling down, depressed, hopeless | `DPQ` | 0-3 |
| `DPQ030` | Trouble sleeping or sleeping too much | `DPQ` | 0-3 |
| `DPQ040` | Feeling tired or having little energy | `DPQ` | 0-3 |
| `DPQ050` | Poor appetite or overeating | `DPQ` | 0-3 |
| `DPQ060` | Feeling bad about yourself | `DPQ` | 0-3 |
| `DPQ070` | Trouble concentrating on things | `DPQ` | 0-3 |
| `DPQ080` | Moving or speaking slowly or too fast | `DPQ` | 0-3 |
| `DPQ090` | Thoughts you would be better off dead | `DPQ` | 0-3 |

## 2. Domain: Provider Burden / Access (PB)
| Variable Name | Label | Dataset | Coding |
| :--- | :--- | :--- | :--- |
| `HUQ030` | Routine place for healthcare | `HUQ` | 1=Yes, 2=No. (Burden=1 if 2) |
| `HIQ011` | Health insurance coverage | `HIQ` | 1=Yes, 2=No. (Burden=1 if 2) |
| `HUQ050` | # healthcare visits past year | `HUQ` | 0=None. (Burden=1 if 0) |

## 3. Domain: Community Resource Need (CN)
| Variable Name | Label | Dataset | Coding |
| :--- | :--- | :--- | :--- |
| `FSD032A` | Worried run out of food | `FSQ` | 1,2=True; 3=False |
| `FSD032B` | Food didn't last | `FSQ` | 1,2=True; 3=False |
| `FSD032C` | Couldn't afford balanced meals | `FSQ` | 1,2=True; 3=False |
| `INDFMPIR` | Poverty income ratio | `DEMO` | Continuous (0-5) |

## 4. Domain: Resilience (RE)
| Variable Name | Label | Dataset | Coding |
| :--- | :--- | :--- | :--- |
| `SSQ011` | Emotional support available | `SSQ` | 1,3=Resilient; 2=Not |
| `SSQ031` | Needed more support past year | `SSQ` | 2=Resilient; 1=Not |

## 5. Covariates and Outcomes
| Variable Name | Label | Dataset | Role |
| :--- | :--- | :--- | :--- |
| `HUQ010` | General health condition | `HUQ` | Primary Outcome |
| `RIDAGEYR` | Age in years | `DEMO` | Covariate |
| `RIAGENDR` | Gender | `DEMO` | Covariate |
| `RIDRETH1` | Race/Ethnicity | `DEMO` | Covariate |
| `DMDEDUC2` | Education level | `DEMO` | Covariate |
| `WTMEC2YR` | MEC Exam Weight | `DEMO` | Survey Weight |
| `SDMVPSU` | Masked Variance PSU | `DEMO` | Sample Design |
| `SDMVSTRA` | Masked Variance Stratum | `DEMO` | Sample Design |
