# ☕ Coffee Price Predictor

A machine learning application that predicts the price of a coffee based on its characteristics.

Developed as part of an **Artificial Intelligence Bootcamp** project.

## 🎯 About the Project

The application allows users to select different coffee characteristics and receive a predicted coffee price in **Saudi Riyals (SAR)**.

The prediction is generated using a trained machine learning model.

## ✨ Features

- ☕ Coffee price prediction
- 🎛️ Interactive user interface
- 📊 Prediction based on coffee characteristics
- ⚡ Instant price estimation

## 🧠 Machine Learning Model

The project uses a **Random Forest Regressor** for price prediction.

The model uses:

- 📏 Coffee Size
- 🥛 Milk
- 🍬 Sugar Level
- ➕ Extra Ingredients

Categorical features are processed using **One-Hot Encoding** before being passed to the model.

## 🛠️ Technologies Used

- 🐍 Python
- 🤖 Scikit-learn
- 🐼 Pandas
- 🔢 NumPy
- 💾 Joblib
- 🎈 Streamlit
- 📓 Jupyter Notebook

## 🔄 How It Works

```text
User selects coffee characteristics
              ↓
      Data preprocessing
              ↓
    Machine learning model
              ↓
      Predicted price (SAR)

🚀 How to Run

Install the required dependencies:

pip install -r requirements.txt

Run the application:

streamlit run app.py
📁 Project Files
app.py — Streamlit application
coffee_price_model.joblib — Trained machine learning model
coffee_project.ipynb — Project notebook
coffee_project_1.ipynb — Model development and training notebook
requirements.txt — Required Python packages
