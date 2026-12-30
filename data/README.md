# Data

**This is IBM sample data about a fictional telecom company. It is not data about real customers.**

- **Dataset:** IBM Telco Customer Churn
- **File:** `Telco-Customer-Churn.csv` (7,043 rows, 21 columns)
- **Source:** https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv
- **Licence of the source repository:** Apache License 2.0, see [LICENSE](LICENSE). It applies to the data files in this folder.
- **Download date:** 30 December 2026
- **SHA-256:** `16320c9c1ec72448db59aa0a26a0b95401046bef5d02fd3aeb906448e3055e91`

To download the file again and check it, run `python scripts/download_data.py` from the project root.
The raw file is never edited. The cleaned file is `churn_clean.csv`. Its changes and new columns are explained in [docs/02_data_cleaning.md](../docs/02_data_cleaning.md).

## Columns

Each row is one customer. The types are the ones in the raw file, before cleaning.

| Column | Meaning | Type | Possible values |
|---|---|---|---|
| customerID | Unique ID of the customer | Text | 7,043 unique values, for example 7590-VHVEG |
| gender | Gender of the customer | Text | Male, Female |
| SeniorCitizen | Whether the customer is a senior citizen | Integer | 0 (no), 1 (yes) |
| Partner | Whether the customer has a partner | Text | Yes, No |
| Dependents | Whether the customer has dependents | Text | Yes, No |
| tenure | Number of months with the company | Integer | 0 to 72 |
| PhoneService | Whether the customer has phone service | Text | Yes, No |
| MultipleLines | Whether the customer has more than one phone line | Text | Yes, No, No phone service |
| InternetService | Type of internet service | Text | Fiber optic, DSL, No |
| OnlineSecurity | Whether the customer has the online security add-on | Text | Yes, No, No internet service |
| OnlineBackup | Whether the customer has the online backup add-on | Text | Yes, No, No internet service |
| DeviceProtection | Whether the customer has the device protection add-on | Text | Yes, No, No internet service |
| TechSupport | Whether the customer has the tech support add-on | Text | Yes, No, No internet service |
| StreamingTV | Whether the customer streams TV | Text | Yes, No, No internet service |
| StreamingMovies | Whether the customer streams movies | Text | Yes, No, No internet service |
| Contract | Contract type | Text | Month-to-month, One year, Two year |
| PaperlessBilling | Whether the customer uses paperless billing | Text | Yes, No |
| PaymentMethod | How the customer pays | Text | Electronic check, Mailed check, Bank transfer (automatic), Credit card (automatic) |
| MonthlyCharges | Amount charged per month | Decimal | 18.25 to 118.75 |
| TotalCharges | Total amount charged so far | Text (numbers stored as text) | 18.8 to 8684.8, and 11 blank values |
| Churn | Whether the customer left within the last month | Text | Yes, No |

The 11 customers with a blank TotalCharges are the same 11 customers with tenure 0.
