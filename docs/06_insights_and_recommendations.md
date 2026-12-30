# Insights and Recommendations

This project uses IBM sample data about a fictional telecom company. The results show relationships. They do not prove why customers leave, and the recommendations are ideas to test.

## A. Executive summary

About one in four customers left the company: 1,869 of 7,043. These customers are linked to 30.50% of all monthly charges. Churn is highest among new customers who have a month-to-month contract and fiber optic internet: 70.20% of them left. This one group is only 13.01% of all customers, but it holds 34.40% of all customers who left. We recommend starting with this group and testing each action on a small scale, with a comparison group, before using it widely.

| KPI | Value |
|---|---:|
| Customers | 7,043 |
| Churned customers | 1,869 |
| Churn rate | 26.54% |
| Monthly charges linked to churn | 139,130.85 charge units |
| Share of all monthly charges | 30.50% |
| Highest-risk group | Month-to-month, 0-12 months, fiber optic: 916 customers, 70.20% churn |

The dataset does not clearly state a currency, so amounts are written as charge units.

## B. Six insights

### 1. New month-to-month customers with fiber optic are the highest-risk group

- **Finding:** Churn is highest among month-to-month customers in their first 12 months with fiber optic internet.
- **Evidence:** 643 of 916 customers left, a churn rate of 70.20% (95% interval: 67.16% to 73.07%). They are 13.01% of all customers but 34.40% of all churned customers. Sources: [exploratory analysis](03_exploratory_analysis.md), [statistical tests](04_statistical_tests.md).
- **Chart:** [Churn rate by contract, tenure and internet service](../images/churn_by_combination.png)
- **Why it matters:** One clearly defined group holds about a third of all churned customers. This makes it a practical place to start.
- **Recommendation:** Test a personal welcome call and a service check in the first weeks. Give it to a random half of new customers in this group, and compare them with the other half.
- **Owner:** Retention manager
- **How to measure it:** Churn rate of the contacted half and the other half after 3 months
- **Limit:** The data has no information about service quality, competitors or reasons for leaving, so we do not know what these customers need.

### 2. The first year is the riskiest time, and month 1 most of all

- **Finding:** Churn is highest among new customers and falls as tenure grows.
- **Evidence:** The churn rate is 47.44% at 0-12 months and 9.51% at 49-72 months. In month 1, 380 of 613 customers left (61.99%), which is 20.33% of all churned customers. Mann-Whitney U test: p < 0.001, rank-biserial correlation -0.480. Sources: [exploratory analysis](03_exploratory_analysis.md), [statistical tests](04_statistical_tests.md).
- **Chart:** [Churn rate by tenure in months](../images/churn_by_tenure_month.png)
- **Why it matters:** 55.48% of all churned customers left within their first 12 months. Actions that come later cannot reach them.
- **Recommendation:** Test a first-90-days plan with a check-in during month 1. Start it for a random half of new customers, and compare them with new customers who get the usual service.
- **Owner:** Customer support head
- **How to measure it:** Share of new customers who are still active after 90 days
- **Limit:** The data is one snapshot. It shows how long customers had stayed, but it does not follow the same customers over time.

### 3. Contract type has the strongest link with churn among the category columns

- **Finding:** Churn is much higher among month-to-month customers than among customers with a one-year or two-year contract.
- **Evidence:** The churn rates are 42.71%, 11.27% and 2.83%. Chi-square 1184.60, p < 0.001, Cramér's V 0.410, the highest of the 10 category columns tested. Month-to-month customers are 88.55% of all churned customers. Sources: [exploratory analysis](03_exploratory_analysis.md), [statistical tests](04_statistical_tests.md).
- **Chart:** [Churn rate by contract type](../images/churn_by_contract.png)
- **Why it matters:** 3,875 customers have a month-to-month contract, so this is the largest contract group.
- **Recommendation:** Test an offer to move to a one-year contract. Send it to a random group of month-to-month customers, and keep a similar group without the offer.
- **Owner:** Marketing manager
- **How to measure it:** Churn rate of everyone who got the offer and everyone who did not, not only of those who accepted
- **Limit:** Customers who choose a long contract may already plan to stay. So the same low churn cannot be expected from customers who are moved to one.

### 4. Customers with online security or tech support leave less often

- **Finding:** Among internet customers, churn is lower with online security or tech support, but part of this overlaps with other factors.
- **Evidence:** Churn is 14.61% with online security and 41.77% without it (Cramér's V 0.281). It is 15.17% with tech support and 41.64% without it (Cramér's V 0.274). Both have p < 0.001. In the model they add little (0.0026 and 0.0018 fall in ROC-AUC), when contract, tenure and internet service are already known. Sources: [exploratory analysis](03_exploratory_analysis.md), [statistical tests](04_statistical_tests.md), [churn model](05_churn_model.md).
- **Chart:** [Churn rate with and without each add-on](../images/churn_by_addon.png)
- **Why it matters:** 3,498 internet customers have no online security and 3,473 have no tech support, so many customers could be offered these services.
- **Recommendation:** Test a free trial of both services for a random group of new internet customers who do not have them, and compare them with a group without the trial.
- **Owner:** Customer support head
- **How to measure it:** Churn rate of the trial group and the comparison group 3 months after the trial ends
- **Limit:** Customers who buy these services may already be more loyal. This data cannot separate the two explanations.

### 5. Electronic check customers have the highest churn

- **Finding:** Churn is highest among customers who pay by electronic check, also inside every contract type.
- **Evidence:** The churn rate is 45.29%, against 15.24% to 19.11% for the other methods. Among month-to-month customers it is 53.73%, against 31.58% to 34.13%. Chi-square 648.14, p < 0.001, Cramér's V 0.303. In the model, payment method adds little (0.0034 fall in ROC-AUC). Sources: [exploratory analysis](03_exploratory_analysis.md), [statistical tests](04_statistical_tests.md), [churn model](05_churn_model.md).
- **Chart:** [Churn rate by contract type and payment method](../images/churn_by_payment_and_contract.png)
- **Why it matters:** Electronic check is the most common payment method (2,365 customers) and holds 57.30% of all churned customers. It is easy to see in the billing system.
- **Recommendation:** Test an easy switch to automatic payment. Invite a random group of electronic check customers, and compare them with a group that is not invited.
- **Owner:** Marketing manager
- **How to measure it:** Churn rate of the invited and the not invited customers after 3 months
- **Limit:** The payment method may only be a sign of another difference between customers. The data does not show payment problems or failed payments.

### 6. A high price alone is not a good explanation

- **Finding:** Churned customers pay more overall, but less than customers with the same internet type who stayed.
- **Evidence:** The overall medians are 79.65 for churned and 64.43 for staying customers. Inside DSL they are 49.25 and 59.75, inside fiber optic 87.55 and 94.80. The effect size is 0.242 overall, but -0.402 for DSL and -0.261 for fiber optic, all with p < 0.001. Without internet the gap is only 0.15 charge units. Sources: [exploratory analysis](03_exploratory_analysis.md), [statistical tests](04_statistical_tests.md).
- **Chart:** [Distribution of monthly charges by churn status](../images/monthly_charges_by_churn.png)
- **Why it matters:** A general price cut would rest on the overall result only. That result changes its direction when similar customers are compared.
- **Recommendation:** Before any general discount, test it on a small scale. Give one random group of fiber optic customers a discount, a second group a plan review with an advisor, and leave a third group without a change.
- **Owner:** Marketing manager
- **How to measure it:** Churn rate of the three groups after 3 months
- **Limit:** Charges depend on the services a customer has. The data has no competitor prices and no information about how customers see the price.

### A factor without evidence: gender

Churn is 26.92% for female and 26.16% for male customers (p = 0.470, Cramér's V 0.009). There is no evidence of a difference, so this data gives no reason to plan actions by gender.

## C. Priorities

| Priority | Recommendation | Owner | KPI | Reason |
|---:|---|---|---|---|
| 1 | Test a welcome call and service check for new month-to-month fiber optic customers | Retention manager | Churn rate after 3 months, contacted and not contacted | Highest churn rate (70.20%) and 34.40% of all churned customers in one group |
| 2 | Test a first-90-days plan for new customers | Customer support head | Share still active after 90 days | 55.48% of churned customers left in the first 12 months |
| 3 | Test a one-year contract offer for month-to-month customers | Marketing manager | Churn rate with and without the offer | Strongest link among the category columns (Cramér's V 0.410) |
| 4 | Test a free trial of online security and tech support | Customer support head | Churn rate 3 months after the trial | Clear relationship, but it overlaps with other factors |
| 5 | Test an easy switch to automatic payment | Marketing manager | Churn rate of invited and not invited customers | Visible inside every contract type, but adds little to the model |
| 6 | Test a discount against a plan review before any general price cut | Marketing manager | Churn rate of the three groups | The overall price result changes its direction inside internet types |

The first two groups overlap. The tests should be planned together, so that one customer is not part of two tests at the same time.

## D. How the model could help

The model gives each customer a score, and a higher score means more similarity to customers who left. It could help a team with limited time to decide whom to contact first.

**Top 20% result.** The test data has 1,409 customers, and 374 of them churned. If the team contacts the 282 customers with the highest scores, 188 of them are churned customers. This is 50.27% of all churned test customers. A random 20% would contain about 75. The other 94 contacted customers did not leave.

**Mistakes at the normal limit.** If every customer with a score above 0.5 is flagged, the model flags 571 customers. It finds 290 churned customers, gives 281 wrong warnings and misses 84 churned customers. So about half of all warnings are wrong.

The model is a learning example. Before any real use, it would need:

- **Newer data** from the real company, with dates
- **A check on future customers** who were not in the training data
- **Contact costs** and the cost of a missed customer, to choose a good score limit
- **A fairness check** for groups such as senior citizens. Their churn rate is higher (41.68%), so the model may flag them more often. We did not check this.

A high score also does not mean that a contact would help. Only a test with a comparison group can show that.

## E. Limits, next steps and calculations

**Limits of the analysis**

- This is sample data about a fictional company, so the results may not apply to a real one.
- It is one snapshot without dates. We cannot study trends or say when a customer will leave.
- The file has no reason for leaving, no contact history and no costs.
- The results are relationships. The factors also overlap, for example contract and tenure.
- The questions, tests and model all use the same dataset. There was no check on new data.

**Next steps**

1. Collect the reason for leaving, with a short question when a customer cancels.
2. Run the first test (priority 1) with a random comparison group, and decide the group size and the KPI before it starts.
3. Collect monthly data with dates, so that the same customers can be followed over time.
4. Check the findings and the model on newer data, including the fairness check.

**Calculations for new numbers**

These numbers are not in the notebooks. They were calculated from the counts there and checked with the raw file.

| New number | Calculation | Result |
|---|---|---:|
| Share of all customers in the highest-risk group | 916 / 7,043 * 100 | 13.01% |
| Customers flagged by the model | 290 + 281 | 571 |
| Contacted customers in the top 20% who did not leave | 282 - 188 | 94 |
