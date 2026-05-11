import streamlit as st
import pandas as pd
import joblib

# تحميل النموذج
model = joblib.load("coffee_price_model.joblib")

# إعداد الصفحة
st.set_page_config(page_title="Coffee Price Predictor", page_icon="☕")
st.title("☕ Coffee Price Predictor")
st.write("Select your coffee details and get the predicted price instantly!")

# إدخالات المستخدم
size = st.selectbox("Size", ["Small", "Medium", "Large"])
milk = st.selectbox("Milk", ["Yes", "No"])
sugar = st.selectbox("Sugar", ["None", "Low", "Medium", "High"])
extra = st.selectbox("Extra", ["No", "Yes"])

# عند الضغط على الزر
if st.button("Predict Price"):
    df = pd.DataFrame({
        "Size": [size],
        "Milk": [milk],
        "Sugar": [sugar],
        "Extra": [extra]
    })
    price = model.predict(df)[0]
    st.success(f"☕ Predicted Coffee Price: {price:.2f} SAR")
