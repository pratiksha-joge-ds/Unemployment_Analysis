# Unemployment Analysis with Python

## 1. Introduction

Unemployment is one of the major economic and social challenges affecting a country's development. It occurs when individuals who are willing and able to work cannot find suitable employment opportunities.

This project focuses on analysing unemployment trends in India using Python. It explores unemployment rates across different states, regions, and time periods, with special attention to the COVID-19 lockdown period.

The project uses data analysis, data visualization, and statistical techniques to identify patterns, compare labour market conditions, and generate meaningful insights.

## 2. Project Objectives

- Analyse unemployment trends in India.
- Compare unemployment rates across different states and regions.
- Study rural and urban unemployment differences.
- Examine unemployment patterns during the COVID-19 lockdown period.
- Apply statistical tests to identify significant differences.
- Identify state-wise unemployment volatility.
- Generate data-driven insights and recommendations.
- Develop an interactive Streamlit dashboard.
## 3. Dataset Description

This project uses two unemployment datasets containing information about India's labour market.

### Dataset 1: Unemployment in India

- Contains unemployment-related information across Indian states.
- Includes date, region, area, estimated unemployment rate, estimated employed population, and labour participation rate.
- Used for state-wise, urban-rural, monthly, and COVID-19 impact analysis.

### Dataset 2: Unemployment Rate up to November 2020

- Contains unemployment and employment information across Indian regions.
- Includes date, region, estimated unemployment rate, estimated employed population, and labour participation rate.
- Used for regional comparisons and employment analysis.

### Data Preparation

The datasets were cleaned and prepared before analysis:

- Removed blank rows and duplicate records.
- Standardized column names and text values.
- Converted date columns into datetime format.
- Checked missing values and invalid dates.
- Saved cleaned datasets in CSV format for further analysis.

## 4. Tools and Technologies Used

The following tools and technologies were used to complete this project:

| Tool / Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical computations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualizations |
| SciPy | Statistical hypothesis testing |
| Statsmodels | Statistical analysis |
| Streamlit | Interactive dashboard development |
| Jupyter Notebook | Data analysis and experimentation |
| Visual Studio Code | Project development |
| GitHub | Version control and project hosting |

## 5. Project Methodology

The project followed a systematic data analysis workflow:

### 5.1 Data Collection
Collected two unemployment datasets containing information about unemployment rates, employment estimates, regions, and dates.

### 5.2 Data Cleaning
Removed blank records and duplicates, standardized column names, converted date values, and checked data quality.

### 5.3 Exploratory Data Analysis (EDA)
Performed descriptive analysis to understand unemployment distributions, state-wise patterns, urban-rural differences, and monthly trends.

### 5.4 Data Visualization
Created charts to communicate unemployment trends, regional comparisons, state-level variations, and employment patterns.

### 5.5 Statistical Analysis
Applied statistical techniques including:

- Welch's Independent T-Test
- One-Way ANOVA
- Shapiro-Wilk Normality Test
- Levene's Test
- Kruskal-Wallis Test
- Mann-Whitney U Test with Holm correction

### 5.6 Interactive Dashboard
Developed a multi-page Streamlit dashboard to explore unemployment trends, compare regions, and view statistical results interactively.

## 6. Key Analysis and Findings

### 6.1 Overall Unemployment Analysis

- Dataset 1 recorded an average unemployment rate of approximately 11.79%.
- Dataset 2 recorded an average unemployment rate of approximately 12.24%.
- These averages describe their respective datasets and should not be treated as a direct comparison because their coverage differs.

### 6.2 State-wise Analysis

- Tripura recorded the highest average unemployment rate in Dataset 1 at approximately 28.35%.
- Meghalaya recorded the lowest average unemployment rate at approximately 4.80%.
- State-level analysis revealed considerable variation in unemployment conditions.

### 6.3 Urban and Rural Analysis

- Average urban unemployment rate: 13.17%.
- Average rural unemployment rate: 10.32%.
- Urban unemployment was approximately 2.85 percentage points higher than rural unemployment.

### 6.4 COVID-19 Impact Analysis

A comparison of January–March 2020 and April–May 2020 showed:

| Period | Average Unemployment |
|---|---:|
| Pre-COVID | 10.20% |
| Lockdown | 24.26% |

The unemployment rate increased by approximately 14.06 percentage points during the selected lockdown period.

This is an observational comparison and does not independently establish that COVID-19 was the sole cause of the increase.

### 6.5 Regional Analysis

- North recorded the highest average regional unemployment rate at approximately 15.89%.
- West recorded the lowest average regional unemployment rate at approximately 8.24%.
- Northeast recorded the highest average labour participation rate at approximately 52.06%.

## 7. Statistical Analysis Results

Statistical tests were performed to identify significant differences in unemployment patterns.

### 7.1 Urban vs Rural – Welch's T-Test

- T-statistic: 3.6448
- P-value: 0.000286
- 95% Confidence Interval: 1.31 to 4.37 percentage points
- Cohen's d: 0.267

**Interpretation:** The test indicates a statistically significant difference between urban and rural unemployment rates. However, the effect size is small.

### 7.2 Regional Comparison – One-Way ANOVA

- F-statistic: 5.0433
- P-value: 0.000624

**Interpretation:** The results indicate statistically significant differences among regional unemployment groups.

### 7.3 Normality and Variance Tests

- Shapiro-Wilk Test: Normality was not supported for the regional groups.
- Levene's Test: P-value = 0.248421.

**Interpretation:** Equal variance was not rejected, but the normality assumption was not supported.

### 7.4 Kruskal-Wallis Test

- H-statistic: 43.9710
- P-value: 6.505517 × 10⁻⁹

**Interpretation:** The test indicates statistically significant differences in unemployment distributions across regions.

### 7.5 Pairwise Mann-Whitney U Test

After applying Holm correction, 4 out of 10 regional comparisons showed statistically significant differences:

- East vs North
- North vs Northeast
- North vs South
- North vs West

**Overall Finding:** Statistical analysis revealed meaningful differences in unemployment patterns across urban-rural groups and geographical regions.

## 8. Business Insights and Recommendations

Based on the analysis, the following insights and recommendations were identified.

### Key Business Insights

1. **Urban Employment Challenges:** Urban unemployment was higher than rural unemployment in the analysed dataset.
2. **Regional Inequality:** Significant differences were observed across regional unemployment distributions.
3. **State-level Volatility:** Some states experienced considerable fluctuations in unemployment rates.
4. **COVID-19 Period:** Unemployment increased substantially during the selected lockdown period.
5. **Labour Participation:** Regional labour participation rates varied considerably.

### Recommendations

1. **Improve Skill Development:** Introduce targeted skill-development programmes based on regional employment needs.
2. **Support Urban Job Creation:** Encourage industries and businesses to create more employment opportunities in urban areas.
3. **Focus on High-Unemployment States:** Prioritize employment initiatives in states experiencing higher unemployment.
4. **Strengthen Employment Monitoring:** Use regular data analysis to identify sudden changes in labour market conditions.
5. **Promote Regional Opportunities:** Encourage investment and job creation in regions with weaker employment indicators.

These recommendations are based on observed data patterns and should be evaluated using additional economic and social information before policy implementation.

## 9. Interactive Dashboard

An interactive dashboard was developed using Streamlit to make the analysis easy to explore and understand.

The dashboard contains six main pages:

1. **Overview:** Displays key unemployment indicators, urban-rural comparison, and monthly trends.
2. **State Analysis:** Shows the top 10 states by unemployment and individual state trends.
3. **Regional Analysis:** Compares unemployment, estimated employment, and labour participation across regions.
4. **COVID-19 Impact:** Presents pre-COVID and lockdown unemployment comparisons.
5. **Statistical Analysis:** Displays statistical test results and their interpretations.
6. **Dataset Explorer:** Allows users to preview datasets and download CSV files.

The dashboard uses a purple-lavender visual theme and interactive navigation to improve usability.

## 10. Conclusion

This project demonstrates how Python-based data analysis can be used to understand unemployment patterns in India.

Through data cleaning, exploratory analysis, visualization, and statistical testing, the project identified differences across states, regions, and urban-rural areas.

The analysis also highlighted a substantial increase in unemployment during the selected COVID-19 lockdown period.

The interactive Streamlit dashboard provides an accessible way to explore the findings and supports data-driven understanding of labour market conditions.

## 11. Future Scope

- Integrate more recent unemployment datasets.
- Develop unemployment forecasting models.
- Add interactive filters for more detailed analysis.
- Compare unemployment patterns across multiple years.
- Incorporate additional economic indicators for deeper insights.

## 12. References

### Datasets

1. Unemployment in India Dataset – Kaggle.
2. Unemployment Rate up to November 2020 Dataset – Kaggle.

### Documentation

3. Pandas Documentation – https://pandas.pydata.org/docs/
4. NumPy Documentation – https://numpy.org/doc/
5. Matplotlib Documentation – https://matplotlib.org/stable/
6. Seaborn Documentation – https://seaborn.pydata.org/
7. SciPy Documentation – https://docs.scipy.org/doc/scipy/
8. Streamlit Documentation – https://docs.streamlit.io/

