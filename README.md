# Bank Marketing Subscription Prediction

## Project Overview

This project predicts whether a customer will subscribe to a term deposit campaign using Machine Learning.

The objective is to help marketing teams prioritize customers with higher subscription potential and reduce unnecessary campaign costs.

The project follows a complete Data Science workflow:

Business Understanding → Data Cleaning → Feature Engineering → Modeling → Explainability → Business Impact → Deployment.

---

## Business Problem

Marketing campaigns are costly and contacting every customer is inefficient.

The bank needs a predictive solution that can:

- Identify customers with higher subscription probability.
- Improve marketing efficiency.
- Reduce campaign costs.
- Support data-driven targeting decisions.

### Stakeholders

- Marketing Team
- Campaign Managers
- Business Analysts
- Management

---

## Machine Learning Problem

### Problem Type

Binary Classification

### Target Variable

```text
y
```

Encoded as:

```text
yes -> 1
no  -> 0
```

### Prediction Goal

Predict whether a customer will subscribe to a term deposit campaign before the campaign is executed.

---

## Dataset

Bank Marketing Dataset

Features include:

- Customer demographics
- Previous campaign information
- Contact information
- Economic indicators

---

## Data Leakage Assessment

### Leakage Feature

```text
duration
```

The duration feature is only known after the phone call has ended.

Using this feature would introduce information leakage because the model's objective is to predict customer subscription before the call occurs.

### Production Decision

```text
duration removed
```

The final production model excludes duration to ensure realistic deployment performance.

---

## Data Science Workflow

### Data Cleaning

- Duplicate removal
- Target encoding
- Leakage assessment
- Production feature selection

### Feature Engineering

Categorical Features:

```text
job
marital
education
default
housing
loan
contact
month
day_of_week
poutcome
```

Numerical Features:

```text
age
campaign
pdays
previous
emp.var.rate
cons.price.idx
cons.conf.idx
euribor3m
nr.employed
```

---

## Model Development

### Baseline Model

- Logistic Regression

### Final Model

- XGBoost Classifier

### Best Parameters

```yaml
n_estimators: 100
max_depth: 6
learning_rate: 0.01
subsample: 0.8
colsample_bytree: 0.8
```

---

## Threshold Optimization

Default threshold:

```text
0.50
```

Production threshold:

```text
0.20
```

The threshold was optimized to improve subscriber detection and business coverage.

---

## Model Performance

| Metric | Value |
|----------|----------|
| ROC AUC | 0.8138 |
| Precision | 48.5% |
| Recall | 56.6% |
| F1 Score | 52.2% |

---

## Business Impact

### Campaign Reduction

```text
86.86%
```

### Subscriber Coverage

```text
56.57%
```

### Interpretation

The model allows the bank to focus marketing efforts on a significantly smaller customer segment while still identifying more than half of potential subscribers.

This creates a more efficient marketing process and reduces unnecessary campaign costs.

---

## Explainability

SHAP (SHapley Additive exPlanations) was used to explain model behavior.

Key drivers include:

- nr.employed
- emp.var.rate
- cons.conf.idx
- euribor3m
- contact
- pdays

---

## Deployment

### Streamlit Application

Run locally:

```bash
streamlit run app/app.py
```

---

### Docker

Build image:

```bash
docker compose build
```

Run application:

```bash
docker compose up
```

Access:

```text
http://localhost:8501
```

---

## Project Structure

```text
bank-marketing-prediction/

├── app/
├── config/
├── data/
├── models/
├── notebooks/
├── src/

├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
```

---

## Reproducibility

Configuration:

```text
config/config.yaml
```

Model Artifact:

```text
models/final_model.pkl
```

Random State:

```text
42
```

---

## Technologies

- Python
- Pandas
- Scikit-Learn
- XGBoost
- SHAP
- Streamlit
- Docker

---

## Author

Bank Marketing Subscription Prediction

Business First, Model Second.