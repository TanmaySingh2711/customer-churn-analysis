# Statistical Tests

Notebook: [03_statistical_tests.ipynb](../notebooks/03_statistical_tests.ipynb)

**Main result:** 11 of 12 columns have a statistically significant relationship with churn. Contract type and tenure show the strongest ones. For gender, there is no evidence of a difference.

**How to read this document**

- The **p-value** says if there is evidence of a relationship. A small value means that the result would be unusual if there was no relationship.
- The **effect size** says how strong the relationship is.
- With 7,043 customers, even a tiny difference can be significant. So we always look at both.
- A test does not show why customers leave.

## 1. Correlation and outliers

| | Tenure | Monthly charges | Total charges |
|---|---:|---:|---:|
| Tenure | 1.000 | 0.248 | 0.826 |
| Monthly charges | 0.248 | 1.000 | 0.651 |
| Total charges | 0.826 | 0.651 | 1.000 |

Total charges are strongly related to tenure, because they add up month by month. Their correlation with tenure x monthly charges is 0.9996, so they add almost no new information.

The IQR rule found 0 outliers in all three columns. No customer was removed.

## 2. Which tests, and why

| Test | Used for | Why | Null hypothesis | Effect size |
|---|---|---|---|---|
| Chi-square test of independence | 10 category columns | Churn and the column are both categories | Churn and the column are not related | Cramér's V, from 0 to 1 |
| Mann-Whitney U test | Tenure and monthly charges | The values do not follow a normal (bell) shape | A random churned customer and a random staying customer are equally likely to have the higher value | Rank-biserial correlation, from -1 to 1 |

![Tenure and monthly charges of customers who stayed and churned](../images/distribution_tenure_and_charges.png)

- The smallest expected count in all chi-square tests is 303.052. The test needs at least 5, so it is valid.
- We used the chi-square test without continuity correction.
- 12 tests were done. With many tests, one can look significant by luck, so the p-values are corrected with the Holm method.

## 3. Results

| Test | Method | Statistic | Corrected p-value | Effect size | Meaning |
|---|---|---:|---:|---:|---|
| Contract | Chi-square | 1184.60 | < 0.001 | 0.410 | Moderate to strong |
| Internet service | Chi-square | 732.31 | < 0.001 | 0.322 | Moderate to strong |
| Payment method | Chi-square | 648.14 | < 0.001 | 0.303 | Moderate to strong |
| Online security* | Chi-square | 435.06 | < 0.001 | 0.281 | Weak to moderate |
| Tech support* | Chi-square | 415.47 | < 0.001 | 0.274 | Weak to moderate |
| Paperless billing | Chi-square | 259.16 | < 0.001 | 0.192 | Weak to moderate |
| Dependents | Chi-square | 189.94 | < 0.001 | 0.164 | Weak to moderate |
| Senior citizen | Chi-square | 160.35 | < 0.001 | 0.151 | Weak to moderate |
| Partner | Chi-square | 159.41 | < 0.001 | 0.150 | Weak to moderate |
| Gender | Chi-square | 0.52 | 0.470 | 0.009 | No evidence of a difference |
| Tenure | Mann-Whitney U | 2,515,538.00 | < 0.001 | -0.480 | Churned customers have shorter tenure |
| Monthly charges | Mann-Whitney U | 6,003,125.50 | < 0.001 | 0.242 | Churned customers pay more overall |

\* Internet customers only (5,517), because others cannot buy add-ons.

Guide for Cramér's V: below 0.10 is very weak, 0.10 to 0.30 is weak to moderate, and 0.30 or more is moderate to strong. It is only a common rule of thumb. Cramér's V and the rank-biserial correlation are different measures, so they should not be ranked against each other.

![Cramér's V ranking](../images/cramers_v_ranking.png)

**Gender:** the p-value is 0.470. This means no evidence of a difference. It does not prove that both groups are exactly equal.

**Tenure in simple words:** if we pick one churned and one staying customer at random, the churned customer has the longer tenure in only 26.013% of cases.

## 4. Monthly charges inside each internet type

Overall, churned customers pay more. Inside each internet type, the direction changes. These 3 follow-up tests were corrected as a separate group.

| Internet service | Customers | Median charges, stayed | Median charges, churned | Corrected p-value | Effect size |
|---|---:|---:|---:|---:|---:|
| DSL | 2,421 | 59.75 | 49.25 | < 0.001 | -0.402 |
| Fiber optic | 3,096 | 94.80 | 87.55 | < 0.001 | -0.261 |
| No internet | 1,526 | 20.15 | 20.00 | 0.004 | -0.163 |

This is called **Simpson's paradox**:

1. Fiber optic has the highest charges and also the highest churn, so it pulls the overall result up.
2. When we compare customers with the same internet type, churned customers pay less.
3. So a result should always be checked inside important groups before it is used.

Without internet, the medians differ by only 0.15 charge units. This is significant, but it has little practical meaning.

## 5. Confidence intervals for churn rates

A 95% Wilson interval shows a range of plausible values for the churn rate.

| Group | Customers | Churn rate | 95% interval |
|---|---:|---:|---:|
| Month-to-month | 3,875 | 42.71% | 41.16% to 44.27% |
| One year | 1,473 | 11.27% | 9.75% to 12.99% |
| Two year | 1,695 | 2.83% | 2.14% to 3.73% |
| Month-to-month + 0-12 months + fiber optic | 916 | 70.20% | 67.16% to 73.07% |

The intervals of the three contract types do not overlap.

## 6. Limits

- The tests show relationships. They do not prove causes.
- Each test looks at one column at a time, but the columns overlap. For example, many new customers also have month-to-month contracts.
- We chose these columns after exploring the same data. A new dataset would be a stronger check.
- The highest-risk group was chosen because it had the highest rate, so its real rate may be a little lower.
- This is one snapshot of sample data about a fictional company.
