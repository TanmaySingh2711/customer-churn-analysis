# Churn Model

Notebook: [04_churn_model.ipynb](../notebooks/04_churn_model.ipynb)

**Main result:** a simple model ranks customers clearly better than random (ROC-AUC 0.839 on test data). It finds 290 of 374 churned test customers, but it also flags 281 loyal customers by mistake.

The model is a small extra part of the project. It is a learning example and is not ready for real use.

## 1. Goal

This answers business question 10: which factors help most to predict churn, and how well does a simple model work?

## 2. Features

| Decision | Columns | Reason |
|---|---|---|
| Used | Tenure, monthly charges and 16 category columns | Original information about the customer |
| Left out | customer_id | It is only a name for the row |
| Left out | churn | It is the answer itself |
| Left out | total_charges | It is nearly tenure x monthly charges |
| Left out | tenure_group, charge_group, addon_count, payment_type | We made them from other columns |

For the model only, "No internet service" and "No phone service" were changed to "No". The internet service and phone service columns already hold this information.

## 3. Steps

1. **Split first:** 80% train (5,634 customers) and 20% test (1,409 customers, 374 churned), with the same churn rate in both.
2. **Pipeline:** scale the numbers, turn categories into 0 and 1 columns, then train a logistic regression. All steps learn from the training data only. This avoids **data leakage**, which means that the model sees information from the test data during training.
3. **Compare** two models with 5-fold cross-validation on the training data.
4. **Choose** one model, and then evaluate it on the test data.

## 4. Baseline and models

- **Baseline:** always predicts "stays"
- **Model A:** normal logistic regression
- **Model B:** logistic regression with balanced class weights, which gives more weight to churned customers

**Cross-validation on the training data**

| Model | ROC-AUC | Average precision | Recall | Precision | F1 | Accuracy |
|---|---:|---:|---:|---:|---:|---:|
| A: normal | 0.845 | 0.660 | 0.536 | 0.652 | 0.588 | 0.801 |
| B: balanced | 0.845 | 0.659 | 0.794 | 0.521 | 0.629 | 0.751 |

**We chose model B before looking at the test data.** We assume that missing a customer who leaves is worse than contacting a loyal customer by mistake. This is a business assumption, because the data has no real costs.

**Final evaluation on the test data**

| Model | ROC-AUC | Average precision | Recall | Precision | F1 | Accuracy |
|---|---:|---:|---:|---:|---:|---:|
| Baseline | 0.500 | 0.265 | 0.000 | 0.000 | 0.000 | 0.735 |
| A: normal | 0.839 | 0.630 | 0.545 | 0.636 | 0.587 | 0.796 |
| B: balanced | 0.839 | 0.628 | 0.775 | 0.508 | 0.614 | 0.741 |

**Accuracy alone is misleading.** The baseline has an accuracy of 0.735 and finds no churned customer. Model B has nearly the same accuracy (0.741), but finds most of them.

![ROC curve of model B on the test data, ROC-AUC 0.839](../images/model_roc_curve.png)

## 5. Model B in real counts

![Confusion matrix](../images/model_confusion_matrix.png)

- **Found:** 290 of 374 churned customers
- **Missed:** 84 churned customers
- **Flagged by mistake:** 281 loyal customers
- **Correctly left alone:** 754 loyal customers

About half of all warnings are wrong (precision 0.508).

## 6. Business view: the top 20%

A team cannot contact everyone. If it contacts the 20% of test customers with the highest scores:

| Item | Model B | Random 20% |
|---|---:|---:|
| Customers contacted | 282 | 282 |
| Churned customers among them | 188 | 74.85 (expected) |

These 188 are 50.27% of all churned test customers, 2.51 times more than expected in a random 20%. This shows who has a high score. It does not show that contacting them would keep them.

![Churned customers found](../images/model_top_customers.png)

**The scores are not true probabilities.** The average score is 41.64%, but the real churn rate is 26.54%. The balanced weights push the scores up. The scores are good for ranking customers only.

## 7. Which features help most?

Permutation importance mixes one column and measures how much the ROC-AUC falls (20 repeats on the test data).

| Rank | Feature | Fall in ROC-AUC |
|---:|---|---:|
| 1 | Internet service | 0.0809 |
| 2 | Tenure | 0.0798 |
| 3 | Contract | 0.0389 |
| 4 | Monthly charges | 0.0097 |
| 5 | Payment method | 0.0034 |
| 6 | Online security | 0.0026 |
| 7 | Paperless billing | 0.0022 |
| 8 | Streaming movies | 0.0021 |
| 9 | Streaming TV | 0.0019 |
| 10 | Tech support | 0.0018 |

![Top 10 features](../images/model_feature_importance.png)

The first three clearly lead. The order of the small values can change by chance.

## 8. Odds ratios

Above 1 goes with higher odds of churn and below 1 with lower odds, when all other columns stay the same.

| Feature | Compared with | Odds ratio |
|---|---|---:|
| Internet service: fiber optic | DSL | 3.061 |
| Payment method: electronic check | Bank transfer | 1.491 |
| Streaming movies: yes | No | 1.481 |
| Streaming TV: yes | No | 1.446 |
| Paperless billing: yes | No | 1.399 |
| Multiple lines: yes | No | 1.381 |
| Senior citizen: yes | No | 1.162 |
| Payment method: mailed check | Bank transfer | 1.085 |
| Device protection: yes | No | 1.040 |
| Gender: male | Female | 1.039 |
| Partner: yes | No | 1.016 |
| Payment method: credit card | Bank transfer | 0.995 |
| Online backup: yes | No | 0.934 |
| Phone service: yes | No | 0.792 |
| Dependents: yes | No | 0.785 |
| Monthly charges | 30.14 charge units more | 0.769 |
| Tech support: yes | No | 0.760 |
| Online security: yes | No | 0.710 |
| Contract: one year | Month-to-month | 0.486 |
| Tenure | 24.57 months more | 0.468 |
| Internet service: no internet | DSL | 0.351 |
| Contract: two year | Month-to-month | 0.245 |

**Warning:** the services decide the price. They explain 99.88% of the monthly charges. So the model cannot clearly separate the price from the services, and single odds ratios can be misleading. They must not be read as causes.

## 9. Comparison with the earlier findings

| Topic | Charts and tests | Model | Agree? |
|---|---|---|---|
| Contract, tenure, internet service | Strong | The three most helpful features | Yes |
| Gender | No evidence of a difference | No help | Yes |
| Monthly charges | Churned customers pay less inside the same internet type | Odds ratio below 1 | Yes |
| Payment method, online security, tech support | Clear relationship | Add little (0.0034, 0.0026 and 0.0018) | Not fully |
| Senior citizen, partner, dependents | Significant but weaker | Add almost nothing | Not fully |

A column can be related to churn and still add little to the model, when other columns already hold part of the same information.

## 10. Limits

- **One snapshot:** the data has no dates, so the model cannot say when a customer will leave.
- **Sample data:** the company is fictional, so the results may not apply to a real one.
- **No reason for leaving:** the model shows who is similar to churned customers, not why they left.
- **No contact or cost data:** we cannot say if contacting a customer would help, or what it would cost.
- **Tested only on the same dataset:** there was no check on future customers.
- **Earlier exploration:** we explored the full dataset before the split, so our choices were not fully blind to the test data.
- The model was not tuned and was not saved.
