import streamlit as st
import pandas as pd
from pathlib import Path

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Unemployment Analysis",
    page_icon="📊",
    layout="wide"
)
# PROFESSIONAL DASHBOARD THEME

st.markdown("""
<style>

.stApp {
    background-color: #F8F6FF;
}

[data-testid="stSidebar"] {
    background-color: #EEE8FF;
}

[data-testid="stSidebar"] h1 {
    color: #5E35B1;
}

h1, h2, h3 {
    color: #4527A0;
}

.stMetric {
    background-color: white;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #E0D7F5;
}

.stButton button {
    background-color: #9575CD;
    color: white;
    border-radius: 8px;
}
/* SIDEBAR NAVIGATION */

[data-testid="stSidebar"] {
    background-color: #EEE8FF;
    border-right: 2px solid #D8CCF2;
}

[data-testid="stSidebar"] .stRadio label {
    color: #4527A0;
    font-weight: 600;
    padding: 8px;
}

[data-testid="stSidebar"] h1 {
    color: #5E35B1;
    font-weight: 700;
}
/* KPI CARD DESIGN */

[data-testid="stMetric"] {
    background: linear-gradient(135deg, #FFFFFF, #F0E9FF);
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #D8CCF2;
    box-shadow: 0 4px 10px rgba(94, 53, 177, 0.08);
}

[data-testid="stMetricLabel"] {
    color: #6A4C93;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #4527A0;
    font-weight: 700;
}
/* CHART CONTAINER DESIGN */

[data-testid="stVerticalBlock"] > [data-testid="stElementContainer"]:has([data-testid="stVegaLiteChart"]),
[data-testid="stVerticalBlock"] > [data-testid="stElementContainer"]:has([data-testid="stArrowVegaLiteChart"]) {
    background-color: #FFFFFF;
    padding: 15px;
    border-radius: 14px;
    border: 1px solid #E0D7F5;
    box-shadow: 0 3px 8px rgba(94, 53, 177, 0.06);
}
/* DATA TABLE DESIGN */

[data-testid="stDataFrame"] {
    border: 1px solid #D8CCF2;
    border-radius: 12px;
    overflow: hidden;
}

[data-testid="stDataFrame"] th {
    background-color: #EDE7F6;
    color: #4527A0;
    font-weight: 700;
}

[data-testid="stDataFrame"] td {
    color: #333333;
}
/* PROFESSIONAL BUTTON DESIGN */

.stButton button,
.stDownloadButton button {
    background: linear-gradient(135deg, #9575CD, #7E57C2);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 8px 18px;
    font-weight: 600;
    transition: 0.3s ease;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background: linear-gradient(135deg, #7E57C2, #673AB7);
    color: white;
    border: none;
    box-shadow: 0 4px 10px rgba(94, 53, 177, 0.2);
}
</style>
""", unsafe_allow_html=True)

# LOAD DATASETS
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "dataset" / "processed"

df1 = pd.read_csv(
    DATA_PATH / "unemployment_india_cleaned.csv"
)

df2 = pd.read_csv(
    DATA_PATH / "unemployment_rate_2020_cleaned.csv"
)

df1["Date"] = pd.to_datetime(df1["Date"])

# SIDEBAR NAVIGATION
st.sidebar.title("📊 Unemployment Analysis")
st.sidebar.caption("India Labour Market Dashboard")

page = st.sidebar.radio(
    "Navigate",
    [
        "Overview",
        "State Analysis",
        "Regional Analysis",
        "COVID-19 Impact",
        "Statistical Analysis",
        "Dataset Explorer"
    ]
)

# OVERVIEW PAGE
if page == "Overview":

    st.title("🇮🇳 Unemployment Analysis in India")
    st.caption("National Labour Market Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Dataset 1 Average",
        f"{df1['Estimated Unemployment Rate (%)'].mean():.2f}%"
    )

    col2.metric(
        "Dataset 2 Average",
        f"{df2['Estimated Unemployment Rate (%)'].mean():.2f}%"
    )

    col3.metric(
        "Urban Unemployment",
        f"{df1[df1['Area'] == 'Urban']['Estimated Unemployment Rate (%)'].mean():.2f}%"
    )

    col4.metric(
        "Rural Unemployment",
        f"{df1[df1['Area'] == 'Rural']['Estimated Unemployment Rate (%)'].mean():.2f}%"
    )

    st.subheader("Urban vs Rural Comparison")

    area_data = df1.groupby("Area")[
        "Estimated Unemployment Rate (%)"
    ].mean()

    st.bar_chart(area_data, color="#9575CD")

    st.subheader("Monthly Unemployment Trend")

    monthly_data = df1.groupby(
        df1["Date"].dt.to_period("M")
    )["Estimated Unemployment Rate (%)"].mean()

    monthly_data.index = monthly_data.index.astype(str)

    st.line_chart(monthly_data, color="#9575CD")


# STATE ANALYSIS PAGE
elif page == "State Analysis":

    st.title("📍 State-wise Unemployment Analysis")

    state_analysis = df1.groupby("Region")[
        "Estimated Unemployment Rate (%)"
    ].mean().reset_index()

    state_analysis = state_analysis.sort_values(
        by="Estimated Unemployment Rate (%)",
        ascending=False
    )

    st.subheader("Top 10 States by Unemployment")

    top_states = state_analysis.head(10)

    st.bar_chart(
        top_states.set_index("Region"),
        color="#9575CD"
    )

    st.subheader("Explore Individual States")

    selected_state = st.selectbox(
        "Select State",
        sorted(df1["Region"].unique())
    )

    selected_data = df1[
        df1["Region"] == selected_state
    ]

    st.line_chart(
        selected_data.set_index("Date")[
            "Estimated Unemployment Rate (%)"
        ],
        color="#9575CD"
    )

    st.metric(
        "Average Unemployment",
        f"{selected_data['Estimated Unemployment Rate (%)'].mean():.2f}%"
    )

# REGIONAL ANALYSIS PAGE
elif page == "Regional Analysis":

    st.title("🌍 Regional Unemployment Analysis")

    regional_data = df2.groupby("Region.1").agg({
        "Estimated Unemployment Rate (%)": "mean",
        "Estimated Employed": "mean",
        "Estimated Labour Participation Rate (%)": "mean"
    }).reset_index()

    regional_data = regional_data.sort_values(
        by="Estimated Unemployment Rate (%)",
        ascending=False
    )

    st.subheader("Unemployment Rate by Region")

    st.bar_chart(
        regional_data.set_index("Region.1")[
            "Estimated Unemployment Rate (%)"
        ],
        color="#9575CD"
    )

    st.subheader("Complete Regional Comparison")

    st.dataframe(
        regional_data,
        use_container_width=True
    )
    # COVID-19 IMPACT PAGE
elif page == "COVID-19 Impact":

    st.title("🦠 COVID-19 Impact on Unemployment")

    pre_covid = df1[
        df1["Date"].dt.month.isin([1, 2, 3])
    ]["Estimated Unemployment Rate (%)"].mean()

    lockdown = df1[
        (df1["Date"] >= "2020-04-01") &
        (df1["Date"] <= "2020-05-31")
    ]["Estimated Unemployment Rate (%)"].mean()

    col1, col2 = st.columns(2)

    col1.metric(
        "Pre-COVID Unemployment",
        f"{pre_covid:.2f}%"
    )

    col2.metric(
        "Lockdown Unemployment",
        f"{lockdown:.2f}%",
        f"{lockdown - pre_covid:.2f} percentage points"
    )

    st.subheader("Pre-COVID vs Lockdown Comparison")

    comparison = pd.Series(
        [pre_covid, lockdown],
        index=["Pre-COVID", "Lockdown"]
    )

    st.bar_chart(comparison, color="#9575CD")

    st.info(
        "The observed increase shows an association with the lockdown period. "
        "It does not independently establish that COVID-19 caused the entire increase."
    )
    # STATISTICAL ANALYSIS PAGE
elif page == "Statistical Analysis":

    st.title("📊 Advanced Statistical Analysis")

    st.subheader("Urban vs Rural: Welch's T-Test")

    col1, col2 = st.columns(2)

    col1.metric("P-Value", "0.000286")
    col2.metric("Cohen's d", "0.267")

    st.info(
        "The difference between Urban and Rural unemployment "
        "is statistically significant, with a small effect size."
    )

    st.divider()

    st.subheader("Regional Difference: ANOVA")

    col3, col4 = st.columns(2)

    col3.metric("ANOVA P-Value", "0.000624")
    col4.metric("Kruskal-Wallis P-Value", "0.0000000065")

    st.info(
        "Statistical tests indicate significant differences "
        "in unemployment distributions across regions."
    )

    st.divider()

    st.subheader("Statistical Test Summary")

    statistical_summary = pd.DataFrame({
        "Test": [
            "Welch's Independent T-Test",
            "One-Way ANOVA",
            "Kruskal-Wallis Test",
            "Levene's Test"
        ],
        "P-Value": [
            0.000286,
            0.000624,
            0.0000000065,
            0.248421
        ],
        "Conclusion": [
            "Significant",
            "Significant",
            "Significant",
            "Equal variance not rejected"
        ]
    })

    st.dataframe(
        statistical_summary,
        use_container_width=True
    )
    # DATASET EXPLORER PAGE
elif page == "Dataset Explorer":

    st.title("📁 Dataset Explorer")

    st.write("Explore and download the cleaned unemployment datasets.")

    dataset_choice = st.selectbox(
        "Select Dataset",
        [
            "Unemployment in India",
            "Unemployment Rate 2020"
        ]
    )

    if dataset_choice == "Unemployment in India":

        st.subheader("Unemployment in India Dataset")

        st.write("Dataset Shape:", df1.shape)

        st.dataframe(
            df1,
            use_container_width=True
        )

        st.download_button(
            "Download Dataset 1",
            data=df1.to_csv(index=False).encode("utf-8"),
            file_name="unemployment_india_cleaned.csv",
            mime="text/csv"
        )

    else:

        st.subheader("Unemployment Rate 2020 Dataset")

        st.write("Dataset Shape:", df2.shape)

        st.dataframe(
            df2,
            use_container_width=True
        )

        st.download_button(
            "Download Dataset 2",
            data=df2.to_csv(index=False).encode("utf-8"),
            file_name="unemployment_rate_2020_cleaned.csv",
            mime="text/csv"
        )
# FOOTER
st.divider()
st.caption("Unemployment Analysis with Python | Portfolio Project")