# Customer Churn Analysis

An analysis of 7,043 telecom customers in Python and Pandas that shows which groups leave most often and where a company could act first.

> **Note:** this project uses IBM sample data about a fictional telecom company. It is not data about real customers.

## Key results

| Customers | Churned customers | Churn rate | Monthly charges linked to churn |
|---:|---:|---:|---:|
| 7,043 | 1,869 | 26.54% | 139,130.85 charge units (30.50% of all) |

- **Highest-risk group:** 70.20% of new month-to-month customers with fiber optic internet left. They are 34.40% of all churned customers.
- **First year:** 55.48% of churned customers left within 12 months. In month 1, the churn rate is 61.99%.
- **Contract:** churn is 42.71% for month-to-month contracts and 2.83% for two-year contracts.
- **Price:** churned customers pay more overall, but less than customers with the same internet type who stayed.

![Heatmap of churn rate by contract, tenure and internet service. New month-to-month customers with fiber optic have the highest rate, 70.20%.](images/churn_by_combination.png)

All insights and recommendations: [docs/06_insights_and_recommendations.md](docs/06_insights_and_recommendations.md)

## Business problem

A telecom company is losing customers. It wants to know which customers leave and where to act first.
The analysis is made for a retention manager, a marketing manager and a customer support head.
Churn means that the customer left within the last month. The data is one snapshot, so it shows who left, but not why or when others will leave.

## Tools

Python, Pandas, NumPy, Matplotlib, Seaborn, SciPy, scikit-learn, Jupyter, Git and GitHub

## Skills shown

| Skill | Where it is used |
|---|---|
| Data cleaning and checks | [01_data_cleaning.ipynb](notebooks/01_data_cleaning.ipynb): hidden blanks, types, logic checks, new columns |
| Analysis with Pandas | [02_exploratory_analysis.ipynb](notebooks/02_exploratory_analysis.ipynb): groupby, agg, pivot_table, melt, cut |
| Charts | [02_exploratory_analysis.ipynb](notebooks/02_exploratory_analysis.ipynb): one clear style for all charts |
| Statistical tests | [03_statistical_tests.ipynb](notebooks/03_statistical_tests.ipynb): chi-square, Mann-Whitney U, Holm correction |
| Effect sizes and confidence intervals | [03_statistical_tests.ipynb](notebooks/03_statistical_tests.ipynb): Cramér's V, rank-biserial correlation, Wilson intervals |
| Simple model with fair evaluation | [04_churn_model.ipynb](notebooks/04_churn_model.ipynb): pipeline, baseline, cross-validation, separate test data |
| Business communication | [06_insights_and_recommendations.md](docs/06_insights_and_recommendations.md): insights, owners, KPIs and limits |

## Analysis highlights

**Contract type** has the strongest link with churn among the 10 category columns tested (Cramér's V 0.410).

![Bar chart of churn rate by contract type: month-to-month 42.71%, one year 11.27%, two year 2.83%](images/churn_by_contract.png)

**Tenure:** churn is highest in the first months and falls as customers stay longer. The median tenure is 10 months for churned customers and 38 months for customers who stayed.

![Line chart of churn rate by tenure in months, falling from 61.99% in month 1 to below 2% in month 72](images/churn_by_tenure_month.png)

**Add-on services:** churn is lower among internet customers with online security (14.61% against 41.77%) or tech support (15.17% against 41.64%). Part of this overlaps with other factors: in the model, both services add little.

![Grouped bar chart of churn rate with and without each of the six add-on services, internet customers only](images/churn_by_addon.png)

**Strength of each relationship:** with many customers, even a tiny difference can be statistically significant. So the project ranks the columns by effect size. For gender, there is no evidence of a difference (p = 0.470).

![Bar chart of Cramér's V for 10 columns, from contract with 0.410 to gender with 0.009](images/cramers_v_ranking.png)

Example: this code finds the groups with the highest churn and ignores groups with fewer than 50 customers.

```python
import pandas as pd

customers = pd.read_csv("data/processed/churn_clean.csv")
groups = customers.groupby(["contract", "tenure_group", "internet_service"]).agg(
    customers=("churn_flag", "size"),
    churn_rate=("churn_flag", "mean"),
)
large_groups = groups[groups["customers"] >= 50]
print(large_groups.sort_values("churn_rate", ascending=False).head(5))
```

## A result that changed inside groups

1. Overall, churned customers pay more per month than customers who stayed.
2. Inside each internet type, they pay less. Without internet, the gap is very small.
3. Fiber optic has both the highest charges and the highest churn, so it pulls the overall result up. This is called Simpson's paradox.

| Median monthly charges (charge units) | Stayed | Churned |
|---|---:|---:|
| All customers | 64.43 | 79.65 |
| DSL | 59.75 | 49.25 |
| Fiber optic | 94.80 | 87.55 |
| No internet | 20.15 | 20.00 |

## The model in short

A logistic regression gives each customer a churn score. It is a small extra part of the project and is not ready for real use.

| Test data (1,409 customers) | ROC-AUC | Recall | Precision | Accuracy |
|---|---:|---:|---:|---:|
| Baseline: always predicts "stays" | 0.500 | 0.000 | 0.000 | 0.735 |
| Chosen model: balanced logistic regression | 0.839 | 0.775 | 0.508 | 0.741 |

- **Why accuracy is not the main measure:** the baseline has almost the same accuracy, but it finds no churned customer.
- **In real counts:** the model found 290 of 374 churned customers and missed 84. It also flagged 281 loyal customers by mistake.
- **Top 20%:** the 282 customers with the highest scores include 188 churned customers, which is 50.27% of all churned test customers. A random 20% would include about 75.

## The 10 business questions

| No. | Question | Short answer | Notebook |
|---:|---|---|---|
| 1 | What is the overall churn rate and the linked revenue? | 26.54%, linked to 30.50% of monthly charges | [02](notebooks/02_exploratory_analysis.ipynb) |
| 2 | How does churn differ by contract type? | Month-to-month 42.71%, one year 11.27%, two year 2.83% | [02](notebooks/02_exploratory_analysis.ipynb), [03](notebooks/03_statistical_tests.ipynb) |
| 3 | How does churn change with tenure? | From 47.44% in the first 12 months to 9.51% after 48 months | [02](notebooks/02_exploratory_analysis.ipynb), [03](notebooks/03_statistical_tests.ipynb) |
| 4 | Do customers who left pay higher monthly charges? | Yes overall, but not inside the same internet type | [02](notebooks/02_exploratory_analysis.ipynb), [03](notebooks/03_statistical_tests.ipynb) |
| 5 | How does churn differ by internet service? | Fiber optic 41.89%, DSL 18.96%, no internet 7.40% | [02](notebooks/02_exploratory_analysis.ipynb), [03](notebooks/03_statistical_tests.ipynb) |
| 6 | Which add-on services go with lower churn? | Online security and tech support most, streaming only a little | [02](notebooks/02_exploratory_analysis.ipynb), [03](notebooks/03_statistical_tests.ipynb) |
| 7 | How does churn differ by payment method and paperless billing? | Electronic check is highest (45.29%); paperless 33.57%, not paperless 16.33% | [02](notebooks/02_exploratory_analysis.ipynb), [03](notebooks/03_statistical_tests.ipynb) |
| 8 | How does churn differ by customer profile? | Higher among senior citizens (41.68%), lower with a partner or dependents, no evidence for gender | [02](notebooks/02_exploratory_analysis.ipynb), [03](notebooks/03_statistical_tests.ipynb) |
| 9 | Which combinations have the highest churn? | Month-to-month, 0-12 months, fiber optic: 70.20% of 916 customers | [02](notebooks/02_exploratory_analysis.ipynb), [03](notebooks/03_statistical_tests.ipynb) |
| 10 | Which factors help most to predict churn? | Internet service, tenure and contract; ROC-AUC 0.839 | [04](notebooks/04_churn_model.ipynb) |

## Folder structure

```text
customer-churn-analysis/
├── .claude/
│   └── settings.json
├── data/
│   ├── processed/
│   │   └── churn_clean.csv
│   ├── raw/
│   │   └── Telco-Customer-Churn.csv
│   └── README.md
├── docs/
│   ├── 01_project_definition.md
│   ├── 02_data_cleaning.md
│   ├── 03_exploratory_analysis.md
│   ├── 04_statistical_tests.md
│   ├── 05_churn_model.md
│   └── 06_insights_and_recommendations.md
├── images/                  (15 charts)
├── notebooks/
│   ├── 01_data_cleaning.ipynb
│   ├── 02_exploratory_analysis.ipynb
│   ├── 03_statistical_tests.ipynb
│   └── 04_churn_model.ipynb
├── scripts/
│   ├── download_data.py
│   └── verify_results.py
├── .gitattributes
├── .gitignore
├── CLAUDE.md
├── README.md
└── requirements.txt
```

## How to run it

You need Python 3.12 or later, because the exact package versions in `requirements.txt` need a recent version. The project was built with Python 3.15.3. Download the project, open a terminal in its folder and run these commands.

**Windows (PowerShell)**

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python scripts/download_data.py
.venv\Scripts\python -m nbconvert --to notebook --execute --inplace notebooks/01_data_cleaning.ipynb notebooks/02_exploratory_analysis.ipynb notebooks/03_statistical_tests.ipynb notebooks/04_churn_model.ipynb
.venv\Scripts\python scripts/verify_results.py
```

**macOS and Linux**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/download_data.py
.venv/bin/python -m nbconvert --to notebook --execute --inplace notebooks/01_data_cleaning.ipynb notebooks/02_exploratory_analysis.ipynb notebooks/03_statistical_tests.ipynb notebooks/04_churn_model.ipynb
.venv/bin/python scripts/verify_results.py
```

You can also open the notebooks in VS Code or Jupyter and run them in order, from 01 to 04.

## How the numbers were checked

[verify_results.py](scripts/verify_results.py) calculates the main results again from the raw file. It uses only the Python standard library and not Pandas. All 68 checks pass, including the churn rates, the group tables, the chi-square statistics and every value in the clean file. It does not check the model.

## Limits

- The data is a sample about a fictional company, so the results may not apply to a real one.
- It is one snapshot, so it shows no trends over time.
- The file does not contain the reason for leaving.
- The results show relationships. They do not prove causes.
- The model was tested only on this dataset and not on future customers.

More details: [docs/06_insights_and_recommendations.md](docs/06_insights_and_recommendations.md)

## Data source and licence

The dataset is IBM Telco Customer Churn from the [IBM repository](https://github.com/IBM/telco-customer-churn-on-icp4d), which uses the Apache License 2.0. All columns are explained in [data/README.md](data/README.md).

## About this project

Built with an AI coding assistant. Its working rules are in [CLAUDE.md](CLAUDE.md).

## Author

Tanmay Singh: [GitHub](https://github.com/TanmaySingh2711) | [LinkedIn](https://www.linkedin.com/in/tanmaysingh2711/)
