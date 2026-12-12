# 📈 Stock Market Prediction System

An end-to-end Machine Learning project that analyzes historical stock market data and predicts the closing price of Apple Inc. (AAPL) using multiple regression algorithms. The project includes data preprocessing, exploratory data analysis, feature engineering, model training, evaluation, and deployment using Streamlit.

---

## 🚀 Project Overview

This project uses historical stock market data of Apple Inc. (AAPL) to build machine learning models capable of predicting the stock's closing price. Multiple regression algorithms were trained and compared to identify the best-performing model.

---

## 🎯 Objectives

- Analyze historical stock market data
- Perform data cleaning and preprocessing
- Conduct Exploratory Data Analysis (EDA)
- Engineer meaningful features
- Train multiple Machine Learning models
- Compare model performance
- Save the best-performing model
- Deploy the model using Streamlit

---

## 📂 Project Structure

```text
Stock-Market-Prediction-System/
│
├── app/
│   └── app.py
├── charts/
├── data/
│   └── raw/
│       └── AAPL.csv
├── models/
│   └── random_forest_model.pkl
├── notebooks/
│   └── 01_Stock_Market_Prediction.ipynb
├── reports/
│   └── model_results.csv
├── screenshots/
├── README.md
├── requirements.txt
└── .gitignore
```

---

## 📊 Dataset

- Source: Yahoo Finance
- Company: Apple Inc. (AAPL)
- Historical Data: Last 5 Years
- Total Records: 1,255

### Features

- Date
- Open
- High
- Low
- Close
- Volume

---

## ⚙️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit
- Jupyter Notebook

---

## 🤖 Machine Learning Models

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor

---

## 📈 Model Evaluation

Evaluation Metrics:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score

🏆 **Best Model:** Random Forest Regressor

---

## 📷 Project Screenshots

### Closing Price Trend

![Closing Price](screenshots/01_closing_price_trend.png)

---

### Trading Volume Analysis

![Trading Volume](screenshots/02_trading_volume.png)

---

### Correlation Heatmap

![Correlation Heatmap](screenshots/03_correlation_heatmap.png)

---

### Moving Average Analysis

![Moving Average](screenshots/04_moving_average_analysis.png)

---

### Model Performance Comparison

![Model Comparison](screenshots/05_model_performance_comparison.png)

---

### Actual vs Predicted Prices

![Actual vs Predicted](screenshots/06_actual_vs_predicted.png)

---

### Feature Importance

![Feature Importance](screenshots/07_feature_importance.png)

---

### Model Evaluation Results

![Results](screenshots/08_model_results.png)

---

### Streamlit Application

![Streamlit App](screenshots/09_streamlit_app.png)

---

## 💻 Run Locally

Clone the repository:

```bash
git clone https://github.com/your-username/Stock-Market-Prediction-System.git
```

Navigate to the project:

```bash
cd Stock-Market-Prediction-System
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app/app.py
```

---

## 🌐 Live Demo

🚀 **Try the Live Application Here:**

https://princy-007-stock-market-prediction-system-appapp-ajrmqm.streamlit.app/
---

## 📌 Future Improvements

- LSTM-based stock prediction
- Real-time stock price integration
- Technical indicators (RSI, MACD, Bollinger Bands)
- Interactive dashboard with multiple companies

---

## 👩‍💻 Author

**Princy**

B.Sc. Computer Science with Data Science

---

⭐ If you found this project useful, consider giving it a star.