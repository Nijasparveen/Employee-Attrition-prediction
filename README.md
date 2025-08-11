# 🧑‍💼 Employee Attrition Prediction

**Employee Attrition Prediction** is a data analytics dashboard built with **Streamlit**, powered by a **scikit-learn** classification models (Logistic Regression, Decision Tree, Random Forest, K-Nearest Neighbors, and Support Vector Machine) and interactive **Plotly visualizations**, designed to analyze and predict employee turnover patterns based on job satisfaction, income, and work conditions.

---

## 📊 Features

* Predict whether an employee is likely to leave based on 10 key features
* Interactive sidebar to input employee data
* Visual insights on:

  * Monthly income vs attrition
  * Job satisfaction and attrition
  * Overtime impact
  * Overall attrition distribution
* Real-time prediction results

---

## ⚙️ Tech Stack

* **Frontend**: Streamlit
* **Backend**: scikit-learn (Logistic Regression)
* **Visualization**: Plotly
* **Data Source**: CSV / Google Sheets (optional: MySQL integration)

---

## 🚀 How to Run

1. Clone this repo

```bash
git clone https://github.com/yourusername/employee-attrition-dashboard.git
cd employee-attrition-dashboard
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the app

```bash
streamlit run app.py
```

> ⚠️ Make sure `logistic_attrition_model.pkl` and dataset CSV are present in the same directory.

---

## 📁 Project Structure

```
├── app.py                     # Streamlit dashboard
├── logistic_attrition_model.pkl  # Trained ML model
├── employee_data.csv         # Dataset (from HR analytics)
├── README.md                 # Project description
└── requirements.txt          # Dependencies
```


## 📌 Key Insights

* Employees with **low income** are more likely to leave
* **Overtime** significantly impacts attrition
* **Job satisfaction** and **environment** play critical roles in retention

---

## 📬 Contact

**Author**: Nijas
