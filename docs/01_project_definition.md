# Project Definition: Customer Churn Analysis

## Status

| Objective | Work | Status |
|---|---|---|
| 1 | Define the project and set up | Done |
| 2 | Understand and clean the data: [02_data_cleaning.md](02_data_cleaning.md) | Done |
| 3 | Explore the data, questions 1 to 9: [03_exploratory_analysis.md](03_exploratory_analysis.md) | Done |
| 4 | Test the findings with statistics: [04_statistical_tests.md](04_statistical_tests.md) | Done |
| 5 | Simple model for question 10: [05_churn_model.md](05_churn_model.md) | Done |
| 6 | Present the results: [06_insights_and_recommendations.md](06_insights_and_recommendations.md) and [README.md](../README.md) | Done |
| Extra | Add a licence, tests, a setup script and automatic checks: [ci.yml](../.github/workflows/ci.yml) | Done |

The project is complete.

## A. Business problem

A telecom company is losing customers. It wants to know which customers leave, and where to act first.

**Goal:** Find which customer groups leave most often and how much monthly revenue is linked to them, so the company can decide where to act first.

**Users of this analysis**

- Retention manager: decides which customers to contact first
- Marketing manager: plans offers and contract campaigns
- Customer support head: decides which support services to promote

**What churn means here:** The `Churn` column marks customers who left within the last month.

**One snapshot:** The data has no dates. We cannot study trends over time or say when a customer will leave.

**Data:** IBM Telco sample data about a fictional company, with 7,043 customers and 21 columns. 1,869 customers are marked as churned. See [data/README.md](../data/README.md) for all columns.

## B. Business questions

| No. | Question | Why it matters | Columns needed | Method or chart |
|---|---|---|---|---|
| 1 | What is the overall churn rate, and how much monthly revenue is linked to customers who left? | Shows the size of the problem | Churn, MonthlyCharges | Churn rate and sum, summary table |
| 2 | How does churn differ by contract type? | Shows whether longer contracts should be promoted | Contract, Churn | Churn rate by group, bar chart, chi-square test |
| 3 | How does churn change with tenure? | Shows at which stage customers need the most attention | tenure, Churn | Tenure groups, line chart by month, Mann-Whitney U test |
| 4 | Do customers who left pay higher monthly charges than customers who stayed? | Helps to review prices and offers | MonthlyCharges, Churn | Median comparison, histogram, Mann-Whitney U test |
| 5 | How does churn differ by internet service type? | Shows which service needs a closer look | InternetService, Churn | Churn rate by group, bar chart, chi-square test |
| 6 | Which add-on services, such as Online Security and Tech Support, go with lower churn? | Helps to choose which add-ons to promote | OnlineSecurity, OnlineBackup, DeviceProtection, TechSupport, StreamingTV, StreamingMovies, InternetService, Churn | Churn rate with and without each add-on, internet customers only, grouped bar chart, chi-square test for two add-ons |
| 7 | How does churn differ by payment method and paperless billing? | Shows whether the billing process needs attention | PaymentMethod, PaperlessBilling, Contract, Churn | Churn rate by group, heatmap, chi-square test |
| 8 | How does churn differ by customer profile: gender, senior citizen, partner and dependents? | Helps to choose the right audience for retention offers | gender, SeniorCitizen, Partner, Dependents, Churn | Churn rate by group, bar charts, chi-square test |
| 9 | Which combinations of contract, tenure and internet service have the highest churn, with enough customers to trust the result? | Gives a clear list of groups to act on first | Contract, tenure, InternetService, Churn | Grouped table with customer counts, heatmap, confidence interval |
| 10 | Which factors help most to predict churn, and how well does a simple model work? | Shows whether customers at risk can be found early | All columns except customerID, with Churn as the target | Logistic regression, compared with a simple baseline |

## C. Definitions

- **Churn rate** = churned customers / all customers in the group * 100
- **Monthly revenue linked to churn** = sum of MonthlyCharges of churned customers
- **Small group:** a group with fewer than 50 customers. It is marked as "small group" and is not used for conclusions.
- **Comparing groups:** when two groups are compared, we show both the churn rate and the number of customers.

## D. Method

1. **Clean:** fix data types and blank values, and save a clean file. The raw file is never changed.
2. **Explore:** calculate churn rates and draw charts for the questions above.
3. **Test:** use statistical tests to check whether the differences could be due to chance.
4. **Model:** build one simple model to predict churn.
5. **Present:** explain the results and recommendations in simple language.

The project is mainly analysis. The model is a small extra part.

## E. Limits

- This is sample data about a fictional company, so the results may not apply to a real one.
- It is one snapshot, so it shows no change over time.
- This file does not contain the reason why a customer left.
- A relationship is not proof of a cause. For example, customers with Tech Support may leave less for other reasons.

## F. Notebooks

| Notebook | Purpose | Questions |
|---|---|---|
| [01_data_cleaning.ipynb](../notebooks/01_data_cleaning.ipynb) | Check and clean the raw data | Prepares the data for all questions |
| [02_exploratory_analysis.ipynb](../notebooks/02_exploratory_analysis.ipynb) | Churn rates and charts | 1 to 9 |
| [03_statistical_tests.ipynb](../notebooks/03_statistical_tests.ipynb) | Statistical tests, effect sizes and confidence intervals | 2 to 9 |
| [04_churn_model.ipynb](../notebooks/04_churn_model.ipynb) | Simple prediction model | 10 |
