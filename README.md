#  Credit Card Fraud Detection System

A Machine Learning-based web application that detects fraudulent credit card transactions in real time. The project uses a trained classification model and an interactive Streamlit dashboard for prediction and data visualization.

---

##  Features

-  Detects fraudulent and legitimate transactions
-  Interactive Streamlit dashboard
-  Dataset overview and visualization
-  Displays fraudulent transactions separately
-  Machine Learning-based prediction
-  Easy-to-use interface for testing transactions

---

##  Tech Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- Joblib

---

## 📂 Project Structure

```
Credit-Card-Fraud-Detection/
│
├── app.py                     # Streamlit application
├── model.pkl                  # Trained ML model
            
├── CreditCard.ipynb      # Model training notebook
├── creditcard.csv             # Dataset
├── requirements.txt
├── README.md
│
├── images/
│   ├── dashboard.png
│   └── prediction.png
│
└── assets/
```



##  Dataset

The project uses the **Credit Card Fraud Detection Dataset**.

Features:
- 284,807 transactions
- 30 input features
- Highly imbalanced dataset
- Binary Classification:
  - **0 → Legitimate**
  - **1 → Fraud**

---

##  Machine Learning Workflow

1. Data Cleaning
2. Exploratory Data Analysis (EDA)
3. Feature Scaling
4. Train-Test Split
5. Model Training
6. Model Evaluation
7. Model Saving
8. Streamlit Deployment

---

##  Model Performance

Evaluation Metrics:

- Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC Score
- Confusion Matrix



Example:

| Metric | Score |
|---------|--------|
| Accuracy | 99.94% |
| Precision | 93% |
| Recall | 88% |
| F1 Score | 90% |
| ROC-AUC | 98% |

---




Run the Streamlit app

```Run this Command in terminal
streamlit run app.py
```

---

##  Screenshots

### Dashboard

> Add your dashboard screenshot here.

```
images/dashboard.png
```

### Prediction Page

> Add your prediction screenshot here.

```
images/prediction.png
```

---

##  Future Improvements

- Deep Learning (ANN)
- XGBoost Model
- Random Forest Comparison
- Real-time API Integration
- User Authentication
- Cloud Deployment
- Explainable AI (SHAP/LIME)
- Live Transaction Monitoring

---

##  Learning Outcomes

- Machine Learning Pipeline
- Data Preprocessing
- Model Serialization
- Streamlit Development
- Fraud Detection Techniques
- Data Visualization
- Model Deployment

---

##  Requirements

```
Python 3.10+

streamlit
pandas
numpy
scikit-learn
matplotlib
seaborn
joblib
```

Or install using

```bash
pip install -r requirements.txt
```

---

##  Author

**Anjesh Verma**

B.Tech (Electronics & Instrumentation Engineering)

Machine Learning | Data Science | Python | Web Development

---

##  Support

If you found this project helpful, consider giving it a ⭐ on GitHub!

```

### Before pushing to GitHub:
- Replace `your-username` with your GitHub username.
- Add your dashboard screenshots to the `images/` folder (e.g., `dashboard.png`, `prediction.png`).
- Update the evaluation metrics with your model's actual results.
- Ensure `requirements.txt` lists all dependencies used by the project.

This README is polished and suitable for both GitHub and showcasing the project on your resume.