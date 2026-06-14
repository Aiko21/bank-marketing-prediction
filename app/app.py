import streamlit as st
import pandas as pd
import joblib
import yaml

from pathlib import Path
import plotly.graph_objects as go


# ====================================================
# PROJECT ROOT
# ====================================================

PROJECT_ROOT = (
    Path(__file__)
    .resolve()
    .parent
    .parent
)

# ====================================================
# LOAD CONFIG
# ====================================================

CONFIG_PATH = (
    PROJECT_ROOT
    / "config"
    / "config.yaml"
)

with open(
    CONFIG_PATH,
    "r"
) as f:

    config = yaml.safe_load(f)

# ====================================================
# LOAD MODEL
# ====================================================

MODEL_PATH = (
    PROJECT_ROOT
    / "models"
    / "final_model.pkl"
)

model = joblib.load(
    MODEL_PATH
)

THRESHOLD = (
    config["threshold"]
    ["production_threshold"]
)

# ====================================================
# PAGE CONFIG
# ====================================================

st.set_page_config(
    page_title="Bank Marketing Prediction",
    layout="wide"
)

st.title(
    "🏦 Bank Marketing Subscription Prediction"
)

st.caption(
    """
    Predict customer subscription probability
    using an optimized XGBoost model.
    """
)

st.markdown(
    """
Predict the probability of a customer subscribing
to a term deposit campaign.
    """
)

# ====================================================
# INPUT FORM
# ====================================================

col1, col2 = st.columns(2)

with col1:

    age = st.number_input(
        "Age",
        min_value=17,
        max_value=100,
        value=40
    )

    job = st.selectbox(
        "Job",
        [
            'admin.',
            'blue-collar',
            'entrepreneur',
            'housemaid',
            'management',
            'retired',
            'self-employed',
            'services',
            'student',
            'technician',
            'unemployed',
            'unknown'
        ]
    )

    marital = st.selectbox(
        "Marital",
        [
            'divorced',
            'married',
            'single',
            'unknown'
        ]
    )

    education = st.selectbox(
        "Education",
        [
            'basic.4y',
            'basic.6y',
            'basic.9y',
            'high.school',
            'illiterate',
            'professional.course',
            'university.degree',
            'unknown'
        ]
    )

    default = st.selectbox(
        "Default",
        [
            'no',
            'unknown',
            'yes'
        ]
    )

    housing = st.selectbox(
        "Housing Loan",
        [
            'no',
            'unknown',
            'yes'
        ]
    )

    loan = st.selectbox(
        "Personal Loan",
        [
            'no',
            'unknown',
            'yes'
        ]
    )

with col2:

    contact = st.selectbox(
        "Contact",
        [
            'cellular',
            'telephone'
        ]
    )

    month = st.selectbox(
        "Month",
        [
            'apr',
            'aug',
            'dec',
            'jul',
            'jun',
            'mar',
            'may',
            'nov',
            'oct',
            'sep'
        ]
    )

    day_of_week = st.selectbox(
        "Day Of Week",
        [
            'fri',
            'mon',
            'thu',
            'tue',
            'wed'
        ]
    )

    campaign = st.number_input(
        "Campaign",
        min_value=1,
        value=1
    )

    pdays = st.number_input(
        "Pdays",
        min_value=0,
        value=999
    )

    previous = st.number_input(
        "Previous",
        min_value=0,
        value=0
    )

    poutcome = st.selectbox(
        "Previous Outcome",
        [
            'failure',
            'nonexistent',
            'success'
        ]
    )

# ====================================================
# ECONOMIC INDICATORS
# ====================================================

st.subheader(
    "Economic Indicators"
)

econ1, econ2, econ3 = st.columns(3)

with econ1:

    emp_var_rate = st.number_input(
        "emp.var.rate",
        value=1.1
    )

    cons_price_idx = st.number_input(
        "cons.price.idx",
        value=93.994
    )

with econ2:

    cons_conf_idx = st.number_input(
        "cons.conf.idx",
        value=-36.4
    )

    euribor3m = st.number_input(
        "euribor3m",
        value=4.857
    )

with econ3:

    nr_employed = st.number_input(
        "nr.employed",
        value=5191.0
    )

# ====================================================
# PREDICT
# ====================================================

if st.button(
    "Predict"
):

    input_df = pd.DataFrame({

        "age": [age],
        "job": [job],
        "marital": [marital],
        "education": [education],
        "default": [default],
        "housing": [housing],
        "loan": [loan],
        "contact": [contact],
        "month": [month],
        "day_of_week": [day_of_week],
        "campaign": [campaign],
        "pdays": [pdays],
        "previous": [previous],
        "poutcome": [poutcome],
        "emp.var.rate": [emp_var_rate],
        "cons.price.idx": [cons_price_idx],
        "cons.conf.idx": [cons_conf_idx],
        "euribor3m": [euribor3m],
        "nr.employed": [nr_employed]

    })

    prob = (
        model
        .predict_proba(
            input_df
        )[0][1]
    )

    recommendation = (

        "🎯 TARGET CUSTOMER"

        if prob >= THRESHOLD

        else

        "⚠️ LOW PRIORITY CUSTOMER"

    )

    st.metric(
        "Subscription Probability",
        f"{prob:.2%}"
    )

    if prob >= THRESHOLD:

        st.success(
            "🎯 TARGET CUSTOMER"
        )

    else:

        st.warning(
            "⚠️ LOW PRIORITY CUSTOMER"
        )

    fig = go.Figure(

        go.Indicator(

            mode="gauge+number",

            value=prob * 100,

            gauge={
                "axis": {
                    "range": [0, 100]
                }
            }

        )

    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.success(
        recommendation
    )

    st.subheader(
        "Business Recommendation"
    )

    if prob >= THRESHOLD:

        st.write(
            """
            Prioritize this customer
            for marketing campaign.
            """
        )

    else:

        st.write(
            """
            Customer has relatively low
            probability of subscription.
            """
        )
        
    st.subheader(
        "Business Insight"
    )

    if prob >= THRESHOLD:

        st.info(
            f"""
            Customer memiliki peluang subscribe sebesar
            {prob:.2%}.

            Nilai ini berada di atas threshold produksi
            ({THRESHOLD:.0%}).

            Direkomendasikan menjadi prioritas campaign.
            """
        )

    else:

        st.info(
            f"""
            Customer memiliki peluang subscribe sebesar
            {prob:.2%}.

            Nilai ini berada di bawah threshold produksi
            ({THRESHOLD:.0%}).

            Tidak direkomendasikan sebagai prioritas utama.
            """
        )


# ====================================================
# MODEL INFO
# ====================================================

st.sidebar.header(
    "Model Information"
)

st.sidebar.write(
    "Model : XGBoost"
)

st.sidebar.write(
    f"Threshold : {THRESHOLD}"
)
st.sidebar.markdown("---")

st.sidebar.subheader(
    "Model Performance"
)

st.sidebar.write(
    "ROC AUC : 0.8138"
)

st.sidebar.write(
    "Precision : 48.5%"
)

st.sidebar.write(
    "Recall : 56.6%"
)

st.sidebar.write(
    "Threshold : 20%"
)

st.sidebar.markdown("---")

st.sidebar.subheader(
    "Business Impact"
)

st.sidebar.write(
    "Campaign Reduction : 86.86%"
)

st.sidebar.write(
    "Subscriber Coverage : 56.57%"
)

st.markdown("---")

st.caption(
    """
    Model: XGBoost

    Threshold: 0.20

    Built for Bank Marketing Campaign Optimization
    """
)