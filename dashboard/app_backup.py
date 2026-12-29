import streamlit as st
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "dataset" / "processed"

df1 = pd.read_csv(
    DATA_PATH / "unemployment_india_cleaned.csv"
)

df2 = pd.read_csv(
    DATA_PATH / "unemployment_rate_2020_cleaned.csv"
)
st.success("Both datasets loaded successfully!")

st.write("Dataset 1 Shape:", df1.shape)
st.write("Dataset 2 Shape:", df2.shape)

# =====================================
# UNEMPLOYMENT ANALYSIS DASHBOARD
# =====================================

st.set_page_config(
    page_title="Unemployment Analysis Dashboard",
    page_icon="📊",
    layout="wide"
)

# Dashboard Title
st.title("📊 Unemployment Analysis in India")
st.subheader("Advanced Data Analytics Dashboard")

st.markdown("""
This dashboard explores unemployment patterns across
Indian states and regions using historical labour market data.
""")

st.divider()

# Sidebar
st.sidebar.title("Dashboard Navigation")

page = st.sidebar.radio(
    "Select Analysis",
    [
        "Overview",
        "State Analysis",
        "Regional Analysis",
        "COVID-19 Impact",
        "Statistical Analysis"
    ]
)

# Overview Page
if page == "Overview":

    st.header("National Unemployment Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Dataset 1 Average", "11.79%")
    col2.metric("Dataset 2 Average", "12.24%")
    col3.metric("Urban Unemployment", "13.17%")

    st.info(
        "The dashboard presents unemployment patterns, "
        "regional differences and statistical findings."
    )

elif page == "State Analysis":
    st.header("State-wise Unemployment Analysis")
    st.write("Explore unemployment differences and volatility across states.")

elif page == "Regional Analysis":
    st.header("Regional Labour Market Analysis")
    st.write("Compare unemployment, employment and labour participation.")

elif page == "COVID-19 Impact":
    st.header("COVID-19 Period Analysis")
    st.write("Explore unemployment changes during the lockdown period.")

elif page == "Statistical Analysis":
    st.header("Advanced Statistical Analysis")
    st.write("Explore hypothesis testing, confidence intervals and regional comparisons.")

st.divider()

st.caption("Unemployment Analysis with Python | Data Analytics Portfolio Project")
# =====================================
# CALCULATE KEY PERFORMANCE INDICATORS
# =====================================

avg_unemployment_1 = df1[
    "Estimated Unemployment Rate (%)"
].mean()

avg_unemployment_2 = df2[
    "Estimated Unemployment Rate (%)"
].mean()

urban_unemployment = df1[
    df1["Area"] == "Urban"
]["Estimated Unemployment Rate (%)"].mean()

rural_unemployment = df1[
    df1["Area"] == "Rural"
]["Estimated Unemployment Rate (%)"].mean()
# =====================================
# DISPLAY KPI CARDS
# =====================================

st.divider()
st.header("📊 National Unemployment Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Dataset 1 Average",
    f"{avg_unemployment_1:.2f}%"
)

col2.metric(
    "Dataset 2 Average",
    f"{avg_unemployment_2:.2f}%"
)

col3.metric(
    "Urban Unemployment",
    f"{urban_unemployment:.2f}%"
)

col4.metric(
    "Rural Unemployment",
    f"{rural_unemployment:.2f}%"
)
# =====================================
# URBAN VS RURAL UNEMPLOYMENT CHART
# =====================================

st.divider()
st.header("📍 Urban vs Rural Unemployment")

area_comparison = df1.groupby("Area")[
    "Estimated Unemployment Rate (%)"
].mean().reset_index()

st.bar_chart(
    area_comparison.set_index("Area"),
    color="#9575CD"
)
# =====================================
# TOP 10 STATES BY UNEMPLOYMENT
# =====================================

st.divider()
st.header("🏆 Top 10 States by Average Unemployment")

state_analysis = df1.groupby("Region")[
    "Estimated Unemployment Rate (%)"
].mean().reset_index()

top_10_states = state_analysis.sort_values(
    by="Estimated Unemployment Rate (%)",
    ascending=False
).head(10)

st.bar_chart(
    top_10_states.set_index("Region"),
    color="#9575CD"
)
# =====================================
# REGIONAL UNEMPLOYMENT COMPARISON
# =====================================

st.divider()
st.header("🌍 Regional Unemployment Comparison")

regional_data = df2.groupby("Region.1")[
    "Estimated Unemployment Rate (%)"
].mean().reset_index()

regional_data = regional_data.sort_values(
    by="Estimated Unemployment Rate (%)",
    ascending=False
)

st.bar_chart(
    regional_data.set_index("Region.1"),
    color="#7E57C2"
)
# =====================================
# MONTHLY UNEMPLOYMENT TREND
# =====================================

st.divider()
st.header("📈 Monthly Unemployment Trend")

df1["Date"] = pd.to_datetime(df1["Date"])

monthly_data = df1.groupby(
    df1["Date"].dt.to_period("M")
)["Estimated Unemployment Rate (%)"].mean()

monthly_data.index = monthly_data.index.astype(str)

st.line_chart(
    monthly_data,
    color="#9575CD"
)
# =====================================
# COVID-19 IMPACT ANALYSIS
# =====================================

st.divider()
st.header("🦠 COVID-19 Impact on Unemployment")

pre_covid = df1[
    df1["Date"].dt.month.isin([1, 2, 3])
]["Estimated Unemployment Rate (%)"].mean()

lockdown = df1[
    df1["Date"].dt.month.isin([4, 5])
]["Estimated Unemployment Rate (%)"].mean()

covid_comparison = pd.DataFrame({
    "Period": ["Pre-Lockdown", "Lockdown"],
    "Average Unemployment Rate": [pre_covid, lockdown]
})

st.bar_chart(
    covid_comparison.set_index("Period"),
    color="#9575CD"
)

col1, col2 = st.columns(2)

col1.metric("Pre-Lockdown Average", f"{pre_covid:.2f}%")
col2.metric("Lockdown Average", f"{lockdown:.2f}%")
# =====================================
# STATISTICAL ANALYSIS SUMMARY
# =====================================

st.divider()
st.header("📊 Statistical Analysis Summary")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Welch T-Test P-Value",
    "0.000286"
)

col2.metric(
    "Regional ANOVA P-Value",
    "0.000624"
)

col3.metric(
    "Cohen's Effect Size",
    "0.267"
)

st.markdown("""
**Key Findings:**

- Urban and Rural unemployment averages showed a statistically significant difference.
- Regional unemployment differences were statistically significant.
- Cohen's d indicated a small effect size for the Urban-Rural comparison.
- Kruskal-Wallis testing also identified significant regional distribution differences.

These results describe statistical associations and do not establish causation.
""")
# =====================================
# AUTOMATED BUSINESS INSIGHTS
# =====================================

st.divider()
st.header("💡 Automated Business Insights")

highest_state = state_analysis.loc[
    state_analysis["Estimated Unemployment Rate (%)"].idxmax()
]

lowest_state = state_analysis.loc[
    state_analysis["Estimated Unemployment Rate (%)"].idxmin()
]

highest_region = regional_data.iloc[0]
lowest_region = regional_data.iloc[-1]

st.markdown(f"""
### Key Findings

- **Highest unemployment state:** {highest_state['Region']}
  ({highest_state['Estimated Unemployment Rate (%)']:.2f}%)

- **Lowest unemployment state:** {lowest_state['Region']}
  ({lowest_state['Estimated Unemployment Rate (%)']:.2f}%)

- **Highest unemployment region:** {highest_region['Region.1']}
  ({highest_region['Estimated Unemployment Rate (%)']:.2f}%)

- **Lowest unemployment region:** {lowest_region['Region.1']}
  ({lowest_region['Estimated Unemployment Rate (%)']:.2f}%)

- **Urban-Rural difference:** {urban_unemployment - rural_unemployment:.2f} percentage points.
""")
# =====================================
# INTERACTIVE STATE FILTER
# =====================================

st.divider()
st.header("🔎 Explore Individual States")

state_list = sorted(df1["Region"].unique())

selected_state = st.selectbox(
    "Select a State",
    state_list
)

selected_data = df1[
    df1["Region"] == selected_state
]

st.subheader(f"Unemployment Trend: {selected_state}")

st.line_chart(
    selected_data.set_index("Date")[
        "Estimated Unemployment Rate (%)"
    ],
    color="#9575CD"
)

st.metric(
    "Average Unemployment Rate",
    f"{selected_data['Estimated Unemployment Rate (%)'].mean():.2f}%"
)
# =====================================
# URBAN / RURAL INTERACTIVE FILTER
# =====================================

st.divider()
st.header("🏙️ Explore Urban and Rural Areas")

selected_area = st.selectbox(
    "Select Area",
    ["Urban", "Rural"]
)

area_data = df1[
    df1["Area"] == selected_area
]

area_monthly = area_data.groupby(
    area_data["Date"].dt.to_period("M")
)["Estimated Unemployment Rate (%)"].mean()

area_monthly.index = area_monthly.index.astype(str)

st.subheader(f"{selected_area} Unemployment Trend")

st.line_chart(
    area_monthly,
    color="#7E57C2"
)

st.metric(
    f"{selected_area} Average Unemployment",
    f"{area_data['Estimated Unemployment Rate (%)'].mean():.2f}%"
)
# =====================================
# DATASET PREVIEW
# =====================================

st.divider()
st.header("📁 Dataset Explorer")

dataset_choice = st.selectbox(
    "Choose Dataset",
    ["Unemployment India", "Unemployment Rate 2020"]
)

if dataset_choice == "Unemployment India":

    st.subheader("Unemployment India Dataset")
    st.dataframe(df1, use_container_width=True)

else:

    st.subheader("Unemployment Rate 2020 Dataset")
    st.dataframe(df2, use_container_width=True)

st.caption(
    "Data Source: Unemployment in India - Kaggle"
)
# =====================================
# DOWNLOAD CLEANED DATASETS
# =====================================

st.divider()
st.header("⬇️ Download Cleaned Datasets")

col1, col2 = st.columns(2)

with col1:
    st.download_button(
        label="Download Dataset 1",
        data=df1.to_csv(index=False),
        file_name="unemployment_india_cleaned.csv",
        mime="text/csv"
    )

with col2:
    st.download_button(
        label="Download Dataset 2",
        data=df2.to_csv(index=False),
        file_name="unemployment_rate_2020_cleaned.csv",
        mime="text/csv"
    )