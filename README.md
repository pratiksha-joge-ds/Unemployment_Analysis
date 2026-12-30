# 📊 Unemployment Analysis with Python

An advanced Data Analytics project focused on analyzing unemployment trends in India, identifying regional and state-wise patterns, studying the impact of the COVID-19 lockdown period, and generating meaningful insights using Python.

The project also includes an experimental unemployment forecasting model and an interactive Streamlit dashboard.

## 🌐 Live Dashboard

**Explore the deployed application:**

[🚀 Unemployment Analysis – Live Dashboard](https://unemployment-analysis-pratiksha.streamlit.app/)

## 📌 Project Overview

This project explores unemployment trends in India using unemployment datasets. It includes data cleaning, exploratory data analysis (EDA), statistical hypothesis testing, visualizations, automated business insights, and an interactive Streamlit dashboard.

An additional forecasting module uses Linear Regression to generate experimental future unemployment estimates and evaluate predictions against actual observations.

The main goal is to understand unemployment patterns across states, regions, and urban-rural areas.

## 🎯 Project Objectives

- Analyze unemployment trends across India.
- Identify states with the highest and lowest unemployment rates.
- Compare urban and rural unemployment.
- Study unemployment patterns before and during the COVID-19 lockdown period.
- Perform statistical hypothesis testing.
- Identify regional differences and state-level volatility.
- Generate data-driven business insights.
- Develop an experimental unemployment forecasting model.
- Build an interactive dashboard for exploring results.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| 🐍 Python | Core programming language |
| 🐼 Pandas | Data cleaning and manipulation |
| 🔢 NumPy | Numerical computations |
| 📊 Matplotlib | Data visualization |
| 🎨 Seaborn | Statistical visualizations |
| 📉 SciPy | Statistical hypothesis testing |
| 📈 Statsmodels | Statistical analysis |
| 🤖 Scikit-learn | Linear Regression forecasting and evaluation |
| 🌐 Streamlit | Interactive dashboard |
| 📓 Jupyter Notebook | Data analysis and experimentation |
| 🔗 Git & GitHub | Version control and project hosting |

## 📁 Project Structure

```text
Unemployment_Analysis/
│
├── dashboard/
│   ├── app.py
│   └── app_backup.py
│
├── dataset/
│   ├── raw/
│   └── processed/
│
├── images/
│   ├── dashboard_overview.png
│   ├── state_analysis.png
│   ├── regional_analysis.png
│   ├── covid19_impact.png
│   ├── statistical_analysis.png
│   └── dataset_explorer.png
│
├── screenshots/
│   ├── forecasting_dashboard.png
│   ├── actual_vs_predicted.png
│   └── forecast_results.png
│
├── notebooks/
│   ├── unemployment_analysis.ipynb
│   └── unemployment_forecasting.ipynb
│
├── outputs/
│
├── reports/
│
├── src/
│   ├── __init__.py
│   ├── analysis.py
│   ├── data_cleaning.py
│   └── visualization.py
│
├── tests/
│   └── test_analysis.py
│
├── .gitignore
├── .gitattributes
├── requirements.txt
└── README.md
```

## ✨ Key Features

- 🧹 Data cleaning and preprocessing.
- 🔍 Exploratory Data Analysis (EDA).
- 🏙️ State-wise and region-wise unemployment analysis.
- 🌆 Urban vs Rural unemployment comparison.
- 🦠 COVID-19 period analysis.
- 📊 Statistical hypothesis testing:
  - Welch's Independent T-Test
  - One-Way ANOVA
  - Kruskal-Wallis Test
  - Mann-Whitney U Test with Holm correction
  - Levene's Test
  - Shapiro-Wilk Normality Test
- 📉 State unemployment volatility analysis.
- 💡 Automated business insights.
- 🔮 Unemployment forecasting using Linear Regression.
- 📊 Actual vs Predicted comparison.
- 📏 Model evaluation using MAE and RMSE.
- 🌐 Interactive Streamlit dashboard.
- 📂 Dataset explorer with CSV download.
- 🧪 Unit testing for analytical functions.

## 📸 Project Dashboard Screenshots

### 1. Dashboard Overview

![Dashboard Overview](images/dashboard_overview.png)

### 2. State Analysis

![State Analysis](images/state_analysis.png)

### 3. Regional Analysis

![Regional Analysis](images/regional_analysis.png)

### 4. COVID-19 Impact

![COVID-19 Impact](images/covid19_impact.png)

### 5. Statistical Analysis

![Statistical Analysis](images/statistical_analysis.png)

### 6. Dataset Explorer

![Dataset Explorer](images/dataset_explorer.png)

### 7. Forecasting Dashboard

![Forecasting Dashboard](screenshots/forecasting_dashboard.png)

### 8. Actual vs Predicted Comparison

![Actual vs Predicted](screenshots/actual_vs_predicted.png)

### 9. Future Forecast Results

![Forecast Results](screenshots/forecast_results.png)

## 📈 Key Findings

- Average unemployment during the selected pre-COVID period (January–March 2020) was approximately **10.20%**.
- Average unemployment during the selected lockdown period (April–May 2020) was approximately **24.26%**.
- The observed difference was approximately **14.06 percentage points**.
- Urban unemployment was higher than rural unemployment in the analyzed dataset.
- Statistical tests identified significant differences in unemployment patterns across selected groups and regions.

### 🔮 Forecasting Results

A Linear Regression baseline model was developed using monthly unemployment observations.

The forecasting experiment used:

- 14 monthly observations.
- First 10 observations for training.
- Last 4 observations for testing.
- MAE (Mean Absolute Error): approximately **7.5**.
- RMSE (Root Mean Squared Error): approximately **9.92**.

The model was also used to generate experimental estimates for the next three months in the available dataset:

| Forecast Month | Forecasted Unemployment Rate |
|---|---:|
| July 2020 | 10.56% |
| August 2020 | 10.67% |
| September 2020 | 10.78% |

**Forecasting Limitation:** The forecasting experiment uses a very small dataset of only 14 monthly observations. The baseline Linear Regression model does not capture the sudden COVID-19 unemployment spike effectively. Therefore, these forecasts are experimental estimates and should not be treated as reliable long-term predictions.

**Note:** The COVID-period comparison is observational and does not independently establish causation.

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/pratiksha-joge-ds/Unemployment_Analysis.git
```

### 2. Open the Project Folder

```bash
cd Unemployment_Analysis
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
.venv\Scripts\activate
```

### 5. Install Required Libraries

```bash
pip install -r requirements.txt
```

## 🚀 Run the Interactive Dashboard

From the project root directory, execute:

```bash
streamlit run dashboard/app.py
```

The interactive dashboard will open in your web browser.

### 🌟 Dashboard Modules

- 📊 Overview and key performance indicators.
- 📍 State-wise unemployment analysis.
- 🌎 Regional analysis.
- 🦠 COVID-19 impact analysis.
- 📉 Statistical analysis results.
- 🔮 Unemployment forecasting.
- 📂 Dataset explorer with CSV download.

## 🧪 Run Unit Tests

Execute the following command:

```bash
.venv\Scripts\python -m unittest discover -s tests -v
```

## 📄 Detailed Project Report

For complete methodology, statistical results, findings, business recommendations, and references, refer to the project report in the `reports/` directory.

## 🚀 Future Scope

- Integrate real-time unemployment datasets.
- Experiment with more advanced time-series forecasting models.
- Expand regional and demographic analysis.
- Improve forecasting accuracy with larger datasets.
- Enhance dashboard functionality and visualizations.

## 👩‍💻 Author

**Pratiksha Joge**

🎓 B.Sc. Data Science | Aspiring Data Analysts

## Acknowledgements

This project was developed as part of a Data Science  portfolio project using Python and open-source data analysis tools.

---

⭐ If you find this project interesting, feel free to explore the repository!