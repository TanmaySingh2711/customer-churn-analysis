# Data Cleaning

Notebook: [01_data_cleaning.ipynb](../notebooks/01_data_cleaning.ipynb)

**Short version:** the dataset was already quite clean. Only three things had to change: one column type with 11 blanks, one column with 0 and 1, and the column names. No row was removed.

## 1. Checks

| Check | Result |
|---|---|
| Size | 7,043 rows and 21 columns |
| Missing values found by Pandas | 0 |
| Blanks hidden as text | 11, all in TotalCharges |
| Repeated customer IDs | 0 |
| Rows equal to an earlier row, except the ID | 22 |
| Phone service and multiple lines disagree | 0 rows |
| Internet service and the 6 add-on columns disagree | 0 rows |
| Tenure outside 0 to 72 months | 0 rows |
| Negative charges | 0 rows |
| Extra spaces or different spellings | None found |

**The 22 equal rows were kept.** Together with the rows they match, they are 42 rows, and all have a tenure of 1 month. Different new customers can have the same plan and charges, and each row has its own customer ID.

**TotalCharges is close to tenure x monthly charges, but not equal.** For the 7,032 customers who have been billed, the median difference is 28.65 (2.00%) and the largest is 373.25. 80.38% of customers are within 5%. Prices can change over time, so we did not change these values.

## 2. Problems and fixes

| Problem | Fix | Reason |
|---|---|---|
| TotalCharges is text with 11 blanks | Changed to a number, blanks became 0 | The 11 customers are exactly the 11 with tenure 0, so nothing was billed yet |
| SeniorCitizen is 0 and 1 | Changed to No and Yes | The other columns use No and Yes |
| Column names have mixed styles | Changed to snake_case, such as `monthly_charges` | One style is easier to read and type |

"No internet service" and "No phone service" were kept. They mean that the customer cannot have the service, which is different from "No".

## 3. New columns

| Column | Values | Why it is useful |
|---|---|---|
| churn_flag | 1 for Yes, 0 for No | The mean of this column gives the churn rate |
| tenure_group | 0-12, 13-24, 25-48, 49-72 months | Compares new and long-term customers |
| charge_group | Low, Medium, High, Very high | Compares customers with low and high monthly charges |
| addon_count | 0 to 6 | Shows how many add-on services a customer uses |
| payment_type | Automatic, Manual | Compares automatic and manual payments |

**Groups and customer counts**

| Tenure group | Customers |
|---|---:|
| 0-12 | 2,186 |
| 13-24 | 1,024 |
| 25-48 | 1,594 |
| 49-72 | 2,239 |

| Charge group | Monthly charges | Customers |
|---|---|---:|
| Low | 18.25 to 35.50 | 1,762 |
| Medium | 35.55 to 70.35 | 1,766 |
| High | 70.40 to 89.85 | 1,757 |
| Very high | 89.90 to 118.75 | 1,758 |

The four charge groups are almost equal in size. They cannot be exactly equal, because customers with the same charge stay in the same group.

| Add-ons | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Customers | 2,219 | 966 | 1,033 | 1,118 | 852 | 571 | 284 |

The 2,219 customers without add-ons include 1,526 customers without internet, who cannot buy one.

| Payment type | Payment methods | Customers |
|---|---|---:|
| Automatic | Bank transfer (1,544), credit card (1,522) | 3,066 |
| Manual | Electronic check (2,365), mailed check (1,612) | 3,977 |

## 4. Before and after

| Item | Raw file | Clean file |
|---|---:|---:|
| Rows | 7,043 | 7,043 |
| Columns | 21 | 26 |
| Blank values | 11 | 0 |
| Churned customers | 1,869 | 1,869 |
| Sum of monthly charges | 456,116.60 | 456,116.60 |

The clean file is `data/processed/churn_clean.csv`. To check it against the raw file without Pandas, run `python scripts/verify_results.py`.
