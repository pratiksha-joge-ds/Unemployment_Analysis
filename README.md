# 📊 Unemployment Analysis with Python

An advanced Data Analytics project focused on analyzing unemployment trends in India, identifying regional and state-wise patterns, studying the impact of the COVID-19 lockdown period, and generating meaningful insights using Python.

## 📌 Project Overview

This project explores unemployment trends in India using two unemployment datasets. It includes data cleaning, exploratory data analysis (EDA), statistical hypothesis testing, visualizations, automated business insights, and an interactive Streamlit dashboard.

The main goal is to understand unemployment patterns across states, regions, and urban-rural areas.

## 🎯 Project Objectives

- Analyze unemployment trends across India.
- Identify states with the highest and lowest unemployment rates.
- Compare urban and rural unemployment.
- Study unemployment patterns before and during the COVID-19 lockdown period.
- Perform statistical hypothesis testing.
- Identify regional differences and state-level volatility.
- Generate data-driven business insights.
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
| 🌐 Streamlit | Interactive dashboard |
| 📓 Jupyter Notebook | Data analysis |
| 🔗 Git & GitHub | Version control and project hosting |

## 📁 Project Structure

```text
Unemployment_Analysis/
│
├── dashboard/
│   └── app.py
│
├── dataset/
│   ├── raw/
│   └── processed/
│
├── images/
│
├── notebooks/
│   └── unemployment_analysis.ipynb
│
├── reports/
│   ├── Unemployment_Analysis_Report.md
│   └── Analysis Results CSV Files
│
├── src/
│   ├── __init__.py
│   ├── data_cleaning.py
│   ├── analysis.py
│   └── visualization.py
│
├── tests/
│   └── test_analysis.py
│
├── .gitignore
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
- 🌐 Interactive Streamlit dashboard.
- 🧪 Unit testing for analytical functions.


## 📸 Project Dashboard Preview

### 1. Overview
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


## 📈 Key Findings

- Average unemployment during the selected pre-COVID period (January–March 2020) was approximately **10.20%**.
- Average unemployment during the selected lockdown period (April–May 2020) was approximately **24.26%**.
- The observed difference was approximately **14.06 percentage points**.
- Urban unemployment was higher than rural unemployment in the analyzed dataset.
- Statistical tests identified significant differences in unemployment patterns across selected groups and regions.

> **Note:** These findings describe the analyzed datasets. The COVID-period comparison is observational and does not independently establish causation.

## ⚙️ Installation and Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/pratiksha-joge-ds/Unemployment_Analysis.git
```

### 2️⃣ Open the Project Folder

```bash
cd Unemployment_Analysis
```

### 3️⃣ Create a Virtual Environment

```bash
python -m venv .venv
```

### 4️⃣ Activate the Virtual Environment

For Windows:

```bash
.venv\Scripts\activate
```

### 5️⃣ Install Required Libraries

```bash
pip install -r requirements.txt
```

## 🚀 Run the Interactive Dashboard

From the project root directory, execute:

```bash
streamlit run dashboard/app.py
```

The interactive dashboard will open in your web browser.

### 🌟 Dashboard Features

- 📊 Overview and key performance indicators
- 📍 State-wise unemployment analysis
- 🌎 Regional analysis
- 🦠 COVID-19 impact analysis
- 📉 Statistical analysis results
- 📂 Dataset explorer with CSV download

## 🧪 Run Unit Tests

Execute the following command:

```bash
.venv\Scripts\python -m unittest discover -s tests -v
```

## 📄 Detailed Project Report

For complete methodology, statistical results, findings, business recommendations, and references, refer to:

`reports/Unemployment_Analysis_Report.md`

## 🔮 Future Scope

- Integrate real-time unemployment datasets.
- Add predictive machine learning models.
- Develop interactive time-series forecasting.
- Expand regional and demographic analysis.
- Improve dashboard functionality and visualizations.

## 👩‍💻 Author

**Pratiksha Joge**

🎓 B.Sc. Data Science | Aspiring Data Analyst

## 🙏 Acknowledgements

This project was developed as part of a Data Analytics portfolio project using Python and open-source data analysis tools.

---

⭐ If you find this project interesting, feel free to explore the repository!