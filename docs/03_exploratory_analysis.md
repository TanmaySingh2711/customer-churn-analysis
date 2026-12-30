# Exploratory Analysis

Notebook: [02_exploratory_analysis.ipynb](../notebooks/02_exploratory_analysis.ipynb)

**Main result:** 26.54% of customers left. Churn is highest among new customers with a month-to-month contract and fiber optic internet: 70.20% of these 916 customers left.

**How to read this document**

- Churn rate = churned customers / all customers in the group * 100
- "Difference from overall" is in percentage points, compared with 26.54%.
- "Share of all churned" shows how many of the 1,869 churned customers are in the group.
- Groups with fewer than 50 customers are not used for conclusions.
- In bar charts, orange bars are above the average line and blue bars are below it, unless the legend says something else.
- These are relationships in sample data. They do not prove why customers leave.

## Question 1: What is the overall churn rate, and how much monthly revenue is linked to customers who left?

| Group | Customers | Share of customers | Monthly charges | Share of charges |
|---|---:|---:|---:|---:|
| Stayed | 5,174 | 73.46% | 316,985.75 | 69.50% |
| Churned | 1,869 | 26.54% | 139,130.85 | 30.50% |
| All | 7,043 | 100.00% | 456,116.60 | 100.00% |

**Finding:** 1,869 of 7,043 customers left. They are linked to 139,130.85 charge units per month, which is 30.50% of all monthly charges.

**Limit:** the dataset does not clearly state a currency, so we write "charge units".

## Question 2: How does churn differ by contract type?

| Contract | Customers | Churned | Churn rate | Difference from overall | Share of all churned |
|---|---:|---:|---:|---:|---:|
| Month-to-month | 3,875 | 1,655 | 42.71% | +16.17 | 88.55% |
| One year | 1,473 | 166 | 11.27% | -15.27 | 8.88% |
| Two year | 1,695 | 48 | 2.83% | -23.71 | 2.57% |

![Churn rate by contract type](../images/churn_by_contract.png)

**Finding:** Churn is much higher for month-to-month contracts (42.71%) than for two-year contracts (2.83%). Month-to-month customers are 88.55% of all churned customers.

**Limit:** customers who choose a long contract may already plan to stay.

## Question 3: How does churn change with tenure?

| Tenure (months) | Customers | Churned | Churn rate | Difference from overall | Share of all churned |
|---|---:|---:|---:|---:|---:|
| 0-12 | 2,186 | 1,037 | 47.44% | +20.90 | 55.48% |
| 13-24 | 1,024 | 294 | 28.71% | +2.17 | 15.73% |
| 25-48 | 1,594 | 325 | 20.39% | -6.15 | 17.39% |
| 49-72 | 2,239 | 213 | 9.51% | -17.03 | 11.40% |

![Churn rate by tenure in months](../images/churn_by_tenure_month.png)

**Finding:** Churn falls from 47.44% in the first 12 months to 9.51% after 48 months. The first month is the weakest point: 61.99% of 613 customers left, which is 20.33% of all churned customers. The median tenure is 10 months for churned customers and 38 months for customers who stayed.

**Limit:** some single months have only 50 customers, so small ups and downs can be random. Month 0 (11 customers) is not in the chart.

## Question 4: Do customers who left pay higher monthly charges than customers who stayed?

| Group | Customers | Mean monthly charges | Median monthly charges |
|---|---:|---:|---:|
| Stayed | 5,174 | 61.27 | 64.43 |
| Churned | 1,869 | 74.44 | 79.65 |

| Charge group | Customers | Churned | Churn rate | Difference from overall | Share of all churned |
|---|---:|---:|---:|---:|---:|
| Low | 1,762 | 198 | 11.24% | -15.30 | 10.59% |
| Medium | 1,766 | 434 | 24.58% | -1.96 | 23.22% |
| High | 1,757 | 659 | 37.51% | +10.97 | 35.26% |
| Very high | 1,758 | 578 | 32.88% | +6.34 | 30.93% |

![Distribution of monthly charges by churn status](../images/monthly_charges_by_churn.png)

Charges depend on the services a customer has, so we also compare inside each internet type:

| Internet service | Customers who stayed | Customers who left | Median charges, stayed | Median charges, churned |
|---|---:|---:|---:|---:|
| DSL | 1,962 | 459 | 59.75 | 49.25 |
| Fiber optic | 1,799 | 1,297 | 94.80 | 87.55 |
| No internet | 1,413 | 113 | 20.15 | 20.00 |

**Finding:** Overall, customers who left pay more. But inside the same internet type they pay less. The overall difference is linked to the type of service, so price alone does not describe it well.

## Question 5: How does churn differ by internet service type?

| Internet service | Customers | Churned | Churn rate | Difference from overall | Share of all churned |
|---|---:|---:|---:|---:|---:|
| DSL | 2,421 | 459 | 18.96% | -7.58 | 24.56% |
| Fiber optic | 3,096 | 1,297 | 41.89% | +15.35 | 69.40% |
| No internet | 1,526 | 113 | 7.40% | -19.14 | 6.05% |

![Churn rate by internet service type](../images/churn_by_internet_service.png)

**Finding:** Fiber optic customers have the highest churn rate (41.89%) and are 69.40% of all churned customers.

**Limit:** the data does not show why. It has no information about quality, speed or competitors.

## Question 6: Which add-on services go with lower churn?

This question uses the 5,517 internet customers only, because others cannot buy add-ons. Their churn rate is 31.83%.

| Add-on | Customers with it | Churn rate with it | Customers without it | Churn rate without it | Difference |
|---|---:|---:|---:|---:|---:|
| Online security | 2,019 | 14.61% | 3,498 | 41.77% | -27.16 |
| Tech support | 2,044 | 15.17% | 3,473 | 41.64% | -26.47 |
| Online backup | 2,429 | 21.53% | 3,088 | 39.93% | -18.40 |
| Device protection | 2,422 | 22.50% | 3,095 | 39.13% | -16.63 |
| Streaming movies | 2,732 | 29.94% | 2,785 | 33.68% | -3.74 |
| Streaming TV | 2,707 | 30.07% | 2,810 | 33.52% | -3.45 |

![Churn rate with and without each add-on](../images/churn_by_addon.png)

| Number of add-ons | Customers | Churned | Churn rate | Difference from overall | Share of all churned |
|---|---:|---:|---:|---:|---:|
| 0 | 693 | 362 | 52.24% | +25.70 | 19.37% |
| 1 | 966 | 442 | 45.76% | +19.22 | 23.65% |
| 2 | 1,033 | 370 | 35.82% | +9.28 | 19.80% |
| 3 | 1,118 | 306 | 27.37% | +0.83 | 16.37% |
| 4 | 852 | 190 | 22.30% | -4.24 | 10.17% |
| 5 | 571 | 71 | 12.43% | -14.11 | 3.80% |
| 6 | 284 | 15 | 5.28% | -21.26 | 0.80% |

![Churn rate by number of add-ons](../images/churn_by_addon_count.png)

**Finding:** Online security and tech support go with the lowest churn. Streaming services show only a small difference, below 4 points. Churn falls with every extra add-on, from 52.24% with none to 5.28% with all six.

**Limit:** customers with many add-ons may differ in other ways too, such as contract type or tenure.

## Question 7: How does churn differ by payment method and paperless billing?

| Payment method | Customers | Churned | Churn rate | Difference from overall | Share of all churned |
|---|---:|---:|---:|---:|---:|
| Electronic check | 2,365 | 1,071 | 45.29% | +18.75 | 57.30% |
| Mailed check | 1,612 | 308 | 19.11% | -7.43 | 16.48% |
| Bank transfer (automatic) | 1,544 | 258 | 16.71% | -9.83 | 13.80% |
| Credit card (automatic) | 1,522 | 232 | 15.24% | -11.30 | 12.41% |

| Payment type | Customers | Churned | Churn rate | Difference from overall | Share of all churned |
|---|---:|---:|---:|---:|---:|
| Automatic | 3,066 | 490 | 15.98% | -10.56 | 26.22% |
| Manual | 3,977 | 1,379 | 34.67% | +8.13 | 73.78% |

| Paperless billing | Customers | Churned | Churn rate | Difference from overall | Share of all churned |
|---|---:|---:|---:|---:|---:|
| No | 2,872 | 469 | 16.33% | -10.21 | 25.09% |
| Yes | 4,171 | 1,400 | 33.57% | +7.03 | 74.91% |

![Churn rate by contract type and payment method](../images/churn_by_payment_and_contract.png)

**Finding:** Electronic check has the highest churn (45.29%), and this is still visible inside every contract type. For month-to-month it is 53.73%, against 31.58% to 34.13% for the other methods. Churn is 33.57% with paperless billing and 16.33% without it.

**Limit:** the two-year electronic check rate (7.74%) is based on only 13 churned customers.

## Question 8: How does churn differ by customer profile?

| Profile | Customers | Churned | Churn rate | Difference from overall | Share of all churned |
|---|---:|---:|---:|---:|---:|
| Gender: Female | 3,488 | 939 | 26.92% | +0.38 | 50.24% |
| Gender: Male | 3,555 | 930 | 26.16% | -0.38 | 49.76% |
| Senior citizen: No | 5,901 | 1,393 | 23.61% | -2.93 | 74.53% |
| Senior citizen: Yes | 1,142 | 476 | 41.68% | +15.14 | 25.47% |
| Partner: No | 3,641 | 1,200 | 32.96% | +6.42 | 64.21% |
| Partner: Yes | 3,402 | 669 | 19.66% | -6.88 | 35.79% |
| Dependents: No | 4,933 | 1,543 | 31.28% | +4.74 | 82.56% |
| Dependents: Yes | 2,110 | 326 | 15.45% | -11.09 | 17.44% |

![Churn rate by customer profile](../images/churn_by_customer_profile.png)

**Finding:** Gender makes almost no difference (0.76 points). Churn is higher among senior citizens (41.68%), but they are only 25.47% of churned customers. Churn is lower among customers with a partner or dependents.

## Question 9: Which combinations of contract, tenure and internet service have the highest churn?

There are 35 combinations. 8 have fewer than 50 customers and are left out, so 27 are compared.

**Top 5: highest churn**

| Contract | Tenure (months) | Internet | Customers | Churned | Churn rate | Difference from overall | Share of all churned |
|---|---|---|---:|---:|---:|---:|---:|
| Month-to-month | 0-12 | Fiber optic | 916 | 643 | 70.20% | +43.66 | 34.40% |
| Month-to-month | 13-24 | Fiber optic | 425 | 215 | 50.59% | +24.05 | 11.50% |
| Month-to-month | 25-48 | Fiber optic | 521 | 226 | 43.38% | +16.84 | 12.09% |
| Month-to-month | 0-12 | DSL | 690 | 293 | 42.46% | +15.92 | 15.68% |
| Month-to-month | 49-72 | Fiber optic | 266 | 78 | 29.32% | +2.78 | 4.17% |

**Bottom 5: lowest churn**

| Contract | Tenure (months) | Internet | Customers | Churned | Churn rate | Difference from overall | Share of all churned |
|---|---|---|---:|---:|---:|---:|---:|
| Two year | 0-12 | No | 50 | 0 | 0.00% | -26.54 | 0.00% |
| Two year | 13-24 | No | 64 | 0 | 0.00% | -26.54 | 0.00% |
| Two year | 49-72 | No | 364 | 3 | 0.82% | -25.72 | 0.16% |
| One year | 13-24 | No | 95 | 1 | 1.05% | -25.49 | 0.05% |
| Two year | 25-48 | No | 160 | 2 | 1.25% | -25.29 | 0.11% |

![Churn rate by contract, tenure and internet service](../images/churn_by_combination.png)

**Finding:** The highest group is month-to-month, 0-12 months, fiber optic: 70.20% of 916 customers left, and they are 34.40% of all churned customers. The top 5 groups are all month-to-month. They hold 40.01% of customers but 77.85% of churned customers.

**Limit:** the lowest groups are not large. For example, one has exactly 50 customers, so its 0.00% does not mean that nobody will ever leave.

## Strongest patterns, ranked

The gap is the difference between the highest and the lowest churn rate, in percentage points.

| Rank | Factor | Highest churn | Lowest churn | Gap |
|---:|---|---|---|---:|
| 1 | Number of add-ons (internet customers) | None: 52.24% | Six: 5.28% | 46.96 |
| 2 | Contract | Month-to-month: 42.71% | Two year: 2.83% | 39.88 |
| 3 | Tenure group | 0-12 months: 47.44% | 49-72 months: 9.51% | 37.93 |
| 4 | Internet service | Fiber optic: 41.89% | No internet: 7.40% | 34.49 |
| 5 | Payment method | Electronic check: 45.29% | Credit card: 15.24% | 30.05 |
| 6 | Online security (internet customers) | Without: 41.77% | With: 14.61% | 27.16 |
| 7 | Tech support (internet customers) | Without: 41.64% | With: 15.17% | 26.47 |
| 8 | Charge group | High: 37.51% | Low: 11.24% | 26.27 |

- Gender has the smallest gap of all factors (0.76).
- Factors with many groups can show a larger gap more easily, so this is a guide and not a final ranking.
- The factors overlap. For example, many new customers also have month-to-month contracts. The [statistical tests](04_statistical_tests.md) and the [simple model](05_churn_model.md) look at this further.
