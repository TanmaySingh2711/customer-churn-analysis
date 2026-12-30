# Customer Churn Analysis

[![CI status](https://github.com/TanmaySingh2711/customer-churn-analysis/actions/workflows/ci.yml/badge.svg)](https://github.com/TanmaySingh2711/customer-churn-analysis/actions/workflows/ci.yml)

A Python project that finds which telecom customers leave most often, and helps a company decide where to act first.

**The short answer:** 1,869 of 7,043 customers left (26.54%). The highest-risk group is new customers with a month-to-month contract and fiber optic internet. 70.20% of them left.

![Heatmap of churn rate by contract, tenure and internet service. New month-to-month customers with fiber optic have the highest rate, 70.20%.](images/churn_by_combination.png)

> The data is an IBM sample about a fictional telecom company. These are not real customers.

## Table of contents

- [About the project](#about-the-project)
- [Key features](#key-features)
- [Results](#results)
- [How it works](#how-it-works)
- [Tech stack](#tech-stack)
- [Project structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Example](#example)
- [Dataset](#dataset)
- [The model](#the-model)
- [Tests and checks](#tests-and-checks)
- [Limitations](#limitations)
- [Contributing](#contributing)
- [License](#license)
- [Author and credits](#author-and-credits)

## About the project

"Churn" means that a customer leaves the company. In this data, it means the customer left within the last month.

**The problem:** a telecom company is losing customers. It cannot contact everyone, so it needs to know which groups leave most often and how much of its monthly charges they stand for.

This project takes the customer data from the raw file to clear recommendations. You can read the findings here on GitHub, or run everything again on your own computer.

**Goals**

- Clean the raw data without changing the original file
- Answer [10 business questions](docs/01_project_definition.md#b-business-questions) about contracts, tenure, prices, services and payment
- Check with statistics if the differences could be random
- See how well a simple model can spot customers at risk
- Turn the results into actions that a team can test

## Key features

- **Data cleaning:** finds blanks hidden as text, fixes types and names, and adds 5 useful columns.
- **Churn analysis:** compares churn rates by group and always shows how many customers are in each group.
- **Statistical tests:** checks if a difference could be luck, and measures how strong it is.
- **Churn model:** gives each customer a score, so that customers can be ranked by risk.
- **Recommendations:** 6 insights, each with an action, an owner and a way to measure it.
- **Separate check of the numbers:** a script calculates the main results again without Pandas.
- **Automatic checks:** GitHub Actions runs the code checks, tests, notebooks and result checks on every push.

## Results

| Finding | Numbers |
|---|---|
| Overall churn | 26.54% of customers, linked to 30.50% of all monthly charges |
| Highest-risk group | Month-to-month, first 12 months, fiber optic: 916 customers, 70.20% left |
| Share of that group | 34.40% of all customers who left |
| Contract | Month-to-month 42.71%, one year 11.27%, two year 2.83% |
| Tenure | 47.44% in the first 12 months, 9.51% after 48 months |
| Internet service | Fiber optic 41.89%, DSL 18.96%, no internet 7.40% |
| Payment method | Electronic check 45.29%, other methods 15.24% to 19.11% |
| Gender | No evidence of a difference (p = 0.470) |

**Contract type has the strongest link with churn** among the 10 category columns tested.

![Bar chart of churn rate by contract type: month-to-month 42.71%, one year 11.27%, two year 2.83%](images/churn_by_contract.png)

**The first months are the riskiest.** In month 1, the churn rate is 61.99%.

![Line chart of churn rate by tenure in months, falling from 61.99% in month 1 to below 2% in month 72](images/churn_by_tenure_month.png)

**Price is not as simple as it looks.** Overall, customers who left were paying more. But when you compare customers with the same internet type, those who left were paying less. This is called Simpson's paradox.

| Median monthly charges (charge units) | Stayed | Left |
|---|---:|---:|
| All customers | 64.43 | 79.65 |
| DSL | 59.75 | 49.25 |
| Fiber optic | 94.80 | 87.55 |
| No internet | 20.15 | 20.00 |

The dataset does not name a currency, so amounts are written as "charge units".

What to do with these findings: [insights and recommendations](docs/06_insights_and_recommendations.md).

## How it works

```mermaid
flowchart TD
    raw["Raw data<br/>Telco-Customer-Churn.csv"] --> clean_nb["01 Data cleaning"]
    clean_nb --> clean["Clean data<br/>churn_clean.csv"]
    clean --> explore["02 Exploratory analysis"]
    clean --> tests["03 Statistical tests"]
    clean --> model["04 Churn model"]
    explore --> images["Charts in images/"]
    tests --> images
    model --> images
    raw --> verify["verify_results.py"]
    clean --> verify
```

1. **Clean:** notebook 01 checks the raw file, fixes 11 blank values, and saves a clean file.
2. **Explore:** notebook 02 calculates churn rates and draws charts for each question.
3. **Test:** notebook 03 checks which differences are more than luck, and how strong they are.
4. **Model:** notebook 04 trains a simple model and tests it on customers it has not seen.
5. **Verify:** a separate script compares the clean file with the raw file and calculates the main results again.

The written findings for each step are in [docs/](docs).

## Tech stack

| Area | Tools |
|---|---|
| Language | Python |
| Data | Pandas, NumPy |
| Charts | Matplotlib, Seaborn |
| Statistics | SciPy |
| Model | scikit-learn |
| Notebooks | Jupyter (ipykernel, nbconvert) |
| Code checks | Ruff, pytest, GitHub Actions |

## Project structure

```text
customer-churn-analysis/
├── .github/workflows/ci.yml           Automatic checks
├── data/
│   ├── Telco-Customer-Churn.csv       Raw data, never changed
│   ├── churn_clean.csv                Clean data, made by notebook 01
│   ├── LICENSE                        Apache License 2.0, for the data
│   └── README.md                      Meaning of every column
├── docs/
│   ├── 01_project_definition.md       Questions, definitions and method
│   ├── 02_data_cleaning.md
│   ├── 03_exploratory_analysis.md
│   ├── 04_statistical_tests.md
│   ├── 05_churn_model.md
│   └── 06_insights_and_recommendations.md
├── images/                            15 charts made by the notebooks
├── notebooks/
│   ├── 01_data_cleaning.ipynb
│   ├── 02_exploratory_analysis.ipynb
│   ├── 03_statistical_tests.ipynb
│   └── 04_churn_model.ipynb
├── scripts/
│   ├── download_data.py               Gets the raw data and checks it
│   ├── setup_project.py               Sets up the project
│   └── verify_results.py              Checks the main results
├── tests/                             Tests for the download and verify scripts
├── LICENSE
├── pyproject.toml                     Settings and tools for code checks
└── requirements.txt                   Packages with exact versions
```

## Installation

**You need:**

- Python 3.12 or later (the project was built with 3.15.3)
- Git, to download the project
- An internet connection, to install the packages

You do not need an API key, a database or a GPU. There are no environment variables to set.

**1. Download the project**

```bash
git clone https://github.com/TanmaySingh2711/customer-churn-analysis.git
cd customer-churn-analysis
```

**2. Run the setup script**

Windows:

```powershell
py scripts/setup_project.py
```

macOS and Linux:

```bash
python3 scripts/setup_project.py
```

The script creates a `.venv` folder, installs the packages, and checks the data and the results. It ends with `Setup is complete.`

## Usage

**Read the analysis:** open the notebooks on GitHub. The tables and charts are already saved in them.

**Work with the notebooks:** open the project in VS Code or another editor that supports Jupyter notebooks. Choose the Python from `.venv` as the kernel, and run the notebooks in order from 01 to 04.

**Run everything from the terminal:** the first command runs all notebooks and saves the new outputs and charts. The second one checks the results.

Windows (PowerShell):

```powershell
.venv\Scripts\python -m nbconvert --to notebook --execute --inplace notebooks/*.ipynb
.venv\Scripts\python scripts/verify_results.py
```

macOS and Linux:

```bash
.venv/bin/python -m nbconvert --to notebook --execute --inplace notebooks/*.ipynb
.venv/bin/python scripts/verify_results.py
```

## Example

This code finds the 3 groups with the highest churn. It skips groups with fewer than 50 customers. Run it from the project folder.

```python
import pandas as pd

customers = pd.read_csv("data/churn_clean.csv")
groups = customers.groupby(["contract", "tenure_group", "internet_service"]).agg(
    customers=("churn_flag", "size"),
    churn_rate=("churn_flag", "mean"),
)
large_groups = groups[groups["customers"] >= 50]
print(large_groups.sort_values("churn_rate", ascending=False).head(3).round(4))
```

Output:

```text
                                              customers  churn_rate
contract       tenure_group internet_service                       
Month-to-month 0-12         Fiber optic             916      0.7020
               13-24        Fiber optic             425      0.5059
               25-48        Fiber optic             521      0.4338
```

## Dataset

- **Name:** IBM Telco Customer Churn
- **Source:** [IBM repository on GitHub](https://github.com/IBM/telco-customer-churn-on-icp4d)
- **Size:** 7,043 customers and 21 columns
- **Content:** customer profile, services, contract, payment method, charges, and whether the customer left

Only a few things had to be cleaned. `TotalCharges` was stored as text with 11 blanks. These are the 11 customers with 0 months of tenure, so the blanks became 0. No customer was removed.

More details: [all columns](data/README.md) and [cleaning steps](docs/02_data_cleaning.md).

## The model

The model is a logistic regression, a simple method for yes or no questions. It is a small extra part of the project.

- **Input:** 18 columns, such as tenure, contract, internet service and monthly charges
- **Output:** a score for each customer. A higher score means more similarity to customers who left.
- **Training:** 80% of the customers are used for training and 20% are kept for the final test.

| Test on 1,409 customers | ROC-AUC | Recall | Precision | Accuracy |
|---|---:|---:|---:|---:|
| Always predict "stays" | 0.500 | 0.000 | 0.000 | 0.735 |
| Logistic regression | 0.839 | 0.775 | 0.508 | 0.741 |

In plain numbers, it found 290 of the 374 customers who left and missed 84. It also flagged 281 loyal customers by mistake, so about half of its warnings are wrong.

Accuracy does not say much here. Always predicting "stays" is almost as accurate, but it finds nobody who left.

Internet service, tenure and contract help the model most. More details: [churn model](docs/05_churn_model.md).

## Tests and checks

[verify_results.py](scripts/verify_results.py) uses only the Python standard library. It runs 68 checks on the data, churn rates, group tables and chi-square tests. It does not check the model.

To run the code checks, install the two extra tools first.

Windows (PowerShell):

```powershell
.venv\Scripts\python -m pip install --upgrade pip
.venv\Scripts\python -m pip install --group dev
.venv\Scripts\python -m ruff check .
.venv\Scripts\python -m pytest
```

On macOS and Linux, use `.venv/bin/python` instead of `.venv\Scripts\python`.

[GitHub Actions](.github/workflows/ci.yml) runs all of these checks on every push. It also runs the 4 notebooks from top to bottom and makes sure that the data files stay the same.

## Limitations

- The company is fictional, so the results may not apply to a real one.
- The data is one snapshot without dates. It cannot show trends or say when a customer will leave.
- The data does not say why customers left. The results show relationships, not causes.
- The model was not tested on newer customers and is not ready for real use.
- The scripts and notebooks work with this dataset only. Another file would need changes in the code.

## Contributing

Found a mistake or have an idea? Please [open an issue](https://github.com/TanmaySingh2711/customer-churn-analysis/issues) and describe it.

The project is not open source, so please ask in an issue before you change the code. If we agree on a change:

1. Fork the repository.
2. Create a branch.
3. Make your change and run the checks above.
4. Commit it and open a pull request.

## License

**Project:** Copyright (c) 2026 Tanmay Singh. All rights reserved. You may read the project and run it on your own computer to review it. Any other use needs written permission. See [LICENSE](LICENSE).

**Data:** the two CSV files use the Apache License 2.0. See [data/LICENSE](data/LICENSE).

## Author and credits

**Tanmay Singh:** [GitHub](https://github.com/TanmaySingh2711) | [LinkedIn](https://www.linkedin.com/in/tanmaysingh2711/)

- The dataset comes from [IBM](https://github.com/IBM/telco-customer-churn-on-icp4d).
- The project was built with an AI coding assistant. Its working rules are in [CLAUDE.md](CLAUDE.md).
