import streamlit as st
import pandas as pd
import pickle
import matplotlib.pyplot as plt

# -------------------- Page Configuration --------------------
st.set_page_config(
    page_title="Credit Card Fraud Detection",
    page_icon="💳",
    layout="wide"
)

# -------------------- Load Model --------------------
try:
    with open("model.pkl", "rb") as file:
        model = pickle.load(file)
except FileNotFoundError:
    st.error("❌ model.pkl not found. Please keep model.pkl in the project folder.")
    st.stop()

# -------------------- Title --------------------
st.title("💳 Credit Card Fraud Detection System")
st.write("Upload a CSV file containing credit card transactions.")

# -------------------- Upload CSV --------------------
uploaded_file = st.file_uploader(
    "Choose a CSV file",
    type=["csv"]
)

if uploaded_file is not None:

    # Read CSV
    df = pd.read_csv(uploaded_file)

    st.subheader("Uploaded Dataset")
    st.dataframe(df)

    # Remove target column if it exists
    X = df.drop(columns="Class", errors="ignore")

    # Predict Button
    if st.button("Predict"):

        prediction = model.predict(X)

        # Add Prediction Column
        df["Prediction"] = prediction

        st.success("Prediction Completed Successfully")

        st.subheader("Prediction Result")
        st.dataframe(df)

        # Statistics
        fraud = (prediction == 1).sum()
        normal = (prediction == 0).sum()
        total = len(prediction)

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Transactions", total)
        col2.metric("Normal Transactions", normal)
        col3.metric("Fraud Transactions", fraud)

        fraud_percent = (fraud / total) * 100

        st.metric("Fraud Percentage", f"{fraud_percent:.2f}%")

        # Pie Chart
        st.subheader("Transaction Distribution")

        fig, ax = plt.subplots()

        ax.pie(
            [normal, fraud],
            labels=["Normal", "Fraud"],
            autopct="%1.1f%%",
            startangle=90
        )

        ax.axis("equal")

        st.pyplot(fig)

        # Show Fraud Transactions
        st.subheader("Fraud Transactions")

        fraud_df = df[df["Prediction"] == 1]

        if len(fraud_df) == 0:
            st.success("No Fraud Transactions Found.")
        else:
            st.dataframe(fraud_df)

        # Download CSV
        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Prediction CSV",
            data=csv,
            file_name="prediction.csv",
            mime="text/csv"
        )

else:
    st.info("Please upload a CSV file to begin.")