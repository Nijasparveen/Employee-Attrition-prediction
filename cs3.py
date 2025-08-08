import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px

# Load trained logistic regression model
model = joblib.load("logistic_attrition_model.pkl")

# Load dataset from Google Sheets CSV link
data = pd.read_csv("https://docs.google.com/spreadsheets/d/1wLXAt2bZEGKIeE_mvg1zYUSAfQCjkrDOREjLKxL55ZE/export?format=csv&gid=1416055552")

# Encode necessary column for visualization
data['Attrition'] = data['Attrition'].map({'Yes': 1, 'No': 0})

# Title
st.title("🧑‍💼 Employee Attrition Prediction Dashboard")

# Sidebar Inputs
st.sidebar.header("📋 Enter Employee Details")
age = st.sidebar.slider("Age", 18, 60, 30)
income = st.sidebar.number_input("Monthly Income", min_value=1000, max_value=20000, value=5000)
jobsat = st.sidebar.slider("Job Satisfaction (1-4)", 1, 4, 3)
years = st.sidebar.slider("Years at Company", 0, 40, 5)
overtime = st.sidebar.selectbox("OverTime", ['Yes', 'No'])
wlb = st.sidebar.slider("Work Life Balance (1-4)", 1, 4, 3)
involvement = st.sidebar.slider("Job Involvement (1-4)", 1, 4, 3)
marital = st.sidebar.selectbox("Marital Status", ['Single', 'Married', 'Divorced'])
distance = st.sidebar.slider("Distance From Home", 1, 30, 10)
envsat = st.sidebar.slider("Environment Satisfaction (1-4)", 1, 4, 3)

# Encode categorical values
overtime_encoded = 1 if overtime == 'Yes' else 0
marital_encoded = {'Single': 2, 'Married': 1, 'Divorced': 0}[marital]

# Input for prediction
input_data = pd.DataFrame([[age, income, jobsat, years, overtime_encoded, wlb,
                            involvement, marital_encoded, distance, envsat]],
                          columns=[
                              'Age', 'MonthlyIncome', 'JobSatisfaction', 'YearsAtCompany',
                              'OverTime', 'WorkLifeBalance', 'JobInvolvement',
                              'MaritalStatus', 'DistanceFromHome', 'EnvironmentSatisfaction'
                          ])

# Predict Attrition
if st.sidebar.button("🔍 Predict Attrition"):
    prediction = model.predict(input_data)[0]
    if prediction == 1:
        st.error("🚨 This employee is likely to leave.")
    else:
        st.success("✅ This employee is likely to stay.")

# Visualization Section
st.subheader("📊 Insights From Employee Data")

# Monthly Income vs Attrition
fig1 = px.box(
    data_frame=data,
    x='Attrition',
    y='MonthlyIncome',
    color='Attrition',
    title='💰 Monthly Income vs Attrition',
    labels={'Attrition': 'Attrition (1 = Left, 0 = Stayed)'}
)
fig1.update_layout(template='plotly_dark')
st.plotly_chart(fig1, use_container_width=True)

# Job Satisfaction by Attrition
fig2 = px.histogram(
    data_frame=data,
    x='JobSatisfaction',
    color='Attrition',
    barmode='group',
    title='😊 Job Satisfaction by Attrition',
    labels={'Attrition': 'Attrition (1 = Left, 0 = Stayed)'}
)
fig2.update_layout(template='plotly_dark')
st.plotly_chart(fig2, use_container_width=True)

# OverTime Impact
fig3 = px.histogram(
    data_frame=data,
    x='OverTime',
    color='Attrition',
    barmode='group',
    title='⏱️ Overtime Impact on Attrition',
    labels={'Attrition': 'Attrition (1 = Left, 0 = Stayed)'}
)
fig3.update_layout(template='plotly_dark')
st.plotly_chart(fig3, use_container_width=True)

# Key Observations
st.markdown("### 🔍 Key Insights")
st.markdown("- 💸 Employees with **lower income** tend to leave more.")
st.markdown("- 😐 **Low job satisfaction** is linked with high attrition.")
st.markdown("- ⏰ **Employees working overtime** are more likely to leave.")