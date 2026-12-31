import streamlit as st
import pandas as pd
from pathlib import Path

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Unemployment Analysis",
    page_icon="📊",
    layout="wide"
)

# DASHBOARD THEME (indigo and violet, with a saffron accent)
st.markdown("""
<style>
:root {
    --ink: #1E1B4B;
    --muted: #5B5785;
    --indigo: #3730A3;
    --violet: #7C3AED;
    --saffron: #F59E0B;
    --mist: #F6F5FD;
    --line: #E3E0F5;
}

.stApp { background: var(--mist); color: var(--ink); }
[data-testid="stHeader"] { background: transparent; }
.block-container { max-width: 1250px; padding-top: 3.5rem; }

h1, h2, h3 { color: var(--ink); letter-spacing: -0.02em; }
.stApp h3 {
    font-size: 1.25rem;
    border-left: 4px solid var(--saffron);
    padding: 2px 0 2px 12px;
    margin-top: 0.8rem;
}
[data-testid="stMain"] p, [data-testid="stWidgetLabel"] p { color: var(--ink); }

/* PAGE HEADER BANNER */
.hero {
    background:
        radial-gradient(circle at 92% 10%, rgba(245,158,11,0.45), transparent 32%),
        linear-gradient(120deg, #1E1B4B 0%, #3730A3 55%, #7C3AED 100%);
    border-radius: 20px;
    padding: 30px 34px;
    margin-bottom: 22px;
    box-shadow: 0 14px 30px rgba(55,48,163,0.22);
}
.stApp .hero h1 { color: #FFFFFF; font-size: 2.1rem; padding: 0; margin: 0; }
[data-testid="stMain"] .hero p { color: #E0E7FF; margin: 8px 0 0; font-size: 1rem; }

/* SIDEBAR */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1E1B4B 0%, #312E81 100%);
}
[data-testid="stSidebar"] h1 { color: #FFFFFF; font-size: 1.35rem; }
[data-testid="stSidebar"] p { color: #E0E7FF; }
[data-testid="stSidebar"] [role="radiogroup"] { gap: 6px; }
[data-testid="stSidebar"] [role="radiogroup"] label {
    width: 100%;
    padding: 10px 12px;
    border-radius: 12px;
    border: 1px solid rgba(255,255,255,0.08);
    transition: background 0.2s ease, transform 0.2s ease;
}
[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: rgba(255,255,255,0.10);
    transform: translateX(3px);
}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background: linear-gradient(90deg, #7C3AED, #6D28D9);
    border-color: #A78BFA;
    box-shadow: inset 4px 0 0 var(--saffron);
}

/* KPI CARDS */
[data-testid="stMetric"] {
    background: #FFFFFF;
    padding: 18px 20px;
    border-radius: 16px;
    border: 1px solid var(--line);
    border-top: 4px solid var(--violet);
    box-shadow: 0 6px 16px rgba(30,27,75,0.06);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}
[data-testid="stMetric"]:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 24px rgba(55,48,163,0.14);
}
[data-testid="stMetricLabel"] p { color: var(--muted); font-weight: 600; }
[data-testid="stMetricValue"] {
    color: var(--indigo);
    font-weight: 750;
    font-variant-numeric: tabular-nums;
}

/* CHART AND CONTENT PANELS */
[data-testid="stVegaLiteChart"], [data-testid="stArrowVegaLiteChart"] {
    background: #FFFFFF;
    padding: 16px;
    border-radius: 16px;
    border: 1px solid var(--line);
    box-shadow: 0 6px 16px rgba(30,27,75,0.05);
}

/* TABLES AND NOTICES */
[data-testid="stDataFrame"] {
    border: 1px solid var(--line);
    border-radius: 14px;
    overflow: hidden;
    box-shadow: 0 6px 16px rgba(30,27,75,0.05);
}
[data-testid="stAlert"] {
    border-radius: 14px;
    border: 1px solid #C7D2FE;
    background: #EEF2FF;
}

/* DROPDOWNS AND BUTTONS */
[data-baseweb="select"] > div {
    background: #FFFFFF;
    color: var(--ink);
    border-radius: 12px;
    border-color: #C4B5FD;
}
.stDownloadButton button {
    background: linear-gradient(135deg, #7C3AED, #4338CA);
    border: none;
    border-radius: 12px;
    padding: 10px 24px;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.stDownloadButton button p, [data-testid="stMain"] .stDownloadButton p {
    color: #FFFFFF;
    font-weight: 600;
}
.stDownloadButton button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 18px rgba(67,56,202,0.30);
}
.stDownloadButton button:focus-visible { outline: 3px solid var(--saffron); }

.footer {
    text-align: center;
    color: var(--muted);
    font-size: 0.85rem;
    padding: 4px 0 12px;
}

@media (max-width: 640px) {
    .hero { padding: 22px 20px; }
    .stApp .hero h1 { font-size: 1.5rem; }
}
@media (prefers-reduced-motion: reduce) {
    * { transition: none !important; }
}
</style>
""", unsafe_allow_html=True)

CHART_COLOR = "#7C3AED"


def page_header(title, subtitle):
    """Draw the gradient banner at the top of a page."""
    st.markdown(
        f'<div class="hero"><h1>{title}</h1><p>{subtitle}</p></div>',
        unsafe_allow_html=True
    )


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

NAV_ICONS = {
    "Overview": "🏠",
    "State Analysis": "📍",
    "Regional Analysis": "🌍",
    "COVID-19 Impact": "🦠",
    "Statistical Analysis": "🧮",
    "Forecasting": "📈",
    "Dataset Explorer": "📁"
}

page = st.sidebar.radio(
    "Navigate",
    list(NAV_ICONS),
    format_func=lambda name: f"{NAV_ICONS[name]}  {name}"
)

# OVERVIEW PAGE
if page == "Overview":

    page_header("🇮🇳 Unemployment Analysis in India", "National Labour Market Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "📘 Dataset 1 Average",
        f"{df1['Estimated Unemployment Rate (%)'].mean():.2f}%"
    )

    col2.metric(
        "📗 Dataset 2 Average",
        f"{df2['Estimated Unemployment Rate (%)'].mean():.2f}%"
    )

    col3.metric(
        "🏙️ Urban Unemployment",
        f"{df1[df1['Area'] == 'Urban']['Estimated Unemployment Rate (%)'].mean():.2f}%"
    )

    col4.metric(
        "🌾 Rural Unemployment",
        f"{df1[df1['Area'] == 'Rural']['Estimated Unemployment Rate (%)'].mean():.2f}%"
    )

    left, right = st.columns([1, 2], gap="large")

    with left:
        st.subheader("Urban vs Rural Comparison")

        area_data = df1.groupby("Area")[
            "Estimated Unemployment Rate (%)"
        ].mean()

        st.bar_chart(area_data, color=CHART_COLOR, height=360)

    with right:
        st.subheader("Monthly Unemployment Trend")

        monthly_data = df1.groupby(
            df1["Date"].dt.to_period("M")
        )["Estimated Unemployment Rate (%)"].mean()

        monthly_data.index = monthly_data.index.astype(str)

        st.line_chart(monthly_data, color=CHART_COLOR, height=360)


# STATE ANALYSIS PAGE
elif page == "State Analysis":

    page_header("📍 State-wise Unemployment Analysis", "Compare states and follow each one over time")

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
        color=CHART_COLOR,
        height=400
    )

    st.subheader("Explore Individual States")

    selector_col, metric_col = st.columns([2, 1], gap="large")

    with selector_col:
        selected_state = st.selectbox(
            "Select State",
            sorted(df1["Region"].unique())
        )

    selected_data = df1[
        df1["Region"] == selected_state
    ]

    metric_col.metric(
        "Average Unemployment",
        f"{selected_data['Estimated Unemployment Rate (%)'].mean():.2f}%"
    )

    st.line_chart(
        selected_data.set_index("Date")[
            "Estimated Unemployment Rate (%)"
        ],
        color=CHART_COLOR,
        height=360
    )

# REGIONAL ANALYSIS PAGE
elif page == "Regional Analysis":

    page_header("🌍 Regional Unemployment Analysis", "Unemployment, employment and labour participation by region")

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
        color=CHART_COLOR,
        height=400
    )

    st.subheader("Complete Regional Comparison")

    st.dataframe(
        regional_data,
        use_container_width=True,
        hide_index=False
    )

# COVID-19 IMPACT PAGE
elif page == "COVID-19 Impact":

    page_header("🦠 COVID-19 Impact on Unemployment", "Before and during the lockdown period")

    # CORRECTED PRE-COVID DATE FILTER: JANUARY TO MARCH 2020
    pre_covid = df1[
        (df1["Date"] >= "2020-01-01") &
        (df1["Date"] <= "2020-03-31")
    ]["Estimated Unemployment Rate (%)"].mean()

    lockdown = df1[
        (df1["Date"] >= "2020-04-01") &
        (df1["Date"] <= "2020-05-31")
    ]["Estimated Unemployment Rate (%)"].mean()

    col1, col2 = st.columns(2)

    col1.metric(
        "🗓️ Pre-COVID Unemployment",
        f"{pre_covid:.2f}%"
    )

    # "inverse" colours a rise in unemployment red instead of green
    col2.metric(
        "🔒 Lockdown Unemployment",
        f"{lockdown:.2f}%",
        f"{lockdown - pre_covid:.2f} percentage points",
        delta_color="inverse"
    )

    st.subheader("Pre-COVID vs Lockdown Comparison")

    comparison = pd.Series(
        [pre_covid, lockdown],
        index=["Pre-COVID", "Lockdown"]
    )

    st.bar_chart(comparison, color=CHART_COLOR, height=380)

    st.info(
        "The observed increase shows an association with the lockdown period. "
        "It does not independently establish that COVID-19 caused the entire increase.",
        icon="ℹ️"
    )

# STATISTICAL ANALYSIS PAGE
elif page == "Statistical Analysis":

    page_header("📊 Advanced Statistical Analysis", "Hypothesis tests and effect size")

    st.subheader("Urban vs Rural: Welch's T-Test")

    col1, col2 = st.columns(2)

    col1.metric("P-Value", "0.000286")
    col2.metric("Cohen's d", "0.267")

    st.info(
        "The difference between Urban and Rural unemployment "
        "is statistically significant, with a small effect size.",
        icon="💡"
    )

    st.divider()

    st.subheader("Regional Difference: ANOVA")

    col3, col4 = st.columns(2)

    col3.metric("ANOVA P-Value", "0.000624")
    col4.metric("Kruskal-Wallis P-Value", "0.0000000065")

    st.info(
        "Statistical tests indicate significant differences "
        "in unemployment distributions across regions.",
        icon="💡"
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

    # Fixed format so very small p-values do not display as zero
    st.dataframe(
        statistical_summary,
        use_container_width=True,
        column_config={
            "P-Value": st.column_config.NumberColumn(format="%.10f")
        }
    )
# FORECASTING PAGE
elif page == "Forecasting":

    page_header(
        "📈 Unemployment Rate Forecasting",
        "Historical trends, model evaluation and future predictions"
    )

    # Load forecasting results
    OUTPUT_PATH = BASE_DIR / "outputs"

    forecast_df = pd.read_csv(
        OUTPUT_PATH / "unemployment_forecast.csv"
    )

    comparison_df = pd.read_csv(
        OUTPUT_PATH / "actual_vs_predicted.csv"
    )

    monthly_df = pd.read_csv(
        OUTPUT_PATH / "monthly_unemployment_trend.csv"
    )

    # Convert dates
    forecast_df["Date"] = pd.to_datetime(forecast_df["Date"])
    comparison_df["Date"] = pd.to_datetime(comparison_df["Date"])
    monthly_df["Date"] = pd.to_datetime(monthly_df["Date"])

    # Calculate model performance
    errors = (
        comparison_df["Actual Unemployment Rate"]
        - comparison_df["Predicted Unemployment Rate"]
    )

    mae = errors.abs().mean()
    rmse = (errors.pow(2).mean()) ** 0.5

    # Model performance metrics
    col1, col2 = st.columns(2)

    col1.metric("Mean Absolute Error (MAE)", f"{mae:.2f}")
    col2.metric("Root Mean Squared Error (RMSE)", f"{rmse:.2f}")

    st.divider()

    # Historical and future forecast chart
    st.subheader("Historical Trend and Future Forecast")

    historical = monthly_df.set_index("Date")[
        "Estimated Unemployment Rate (%)"
    ]

    future = forecast_df.set_index("Date")[
        "Forecasted Unemployment Rate (%)"
    ]

    chart_data = pd.concat(
        [historical, future],
        axis=1
    )

    chart_data.columns = [
        "Historical Unemployment Rate",
        "Forecasted Unemployment Rate"
    ]

    st.line_chart(
        chart_data,
        color=["#7C3AED", "#F59E0B"],
        height=400
    )

    st.divider()

    # Actual vs predicted comparison
    st.subheader("Actual vs Predicted Values")

    actual_predicted = comparison_df.set_index("Date")[
        [
            "Actual Unemployment Rate",
            "Predicted Unemployment Rate"
        ]
    ]

    st.line_chart(
        actual_predicted,
        color=["#7C3AED", "#F59E0B"],
        height=350
    )

    st.dataframe(
        comparison_df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # Future forecast table
    st.subheader("Future Unemployment Forecast")

    st.dataframe(
        forecast_df,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "⬇️ Download Forecast Results",
        data=forecast_df.to_csv(index=False).encode("utf-8"),
        file_name="unemployment_forecast.csv",
        mime="text/csv"
    )

    st.info(
        "This is an experimental baseline forecast using Linear "
        "Regression on only 14 monthly observations. "
        "It should not be interpreted as a reliable long-term prediction."
    )
# DATASET EXPLORER PAGE
elif page == "Dataset Explorer":

    page_header("📁 Dataset Explorer", "Explore and download the cleaned unemployment datasets.")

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
            use_container_width=True,
            height=450
        )

        st.download_button(
            "Download Dataset 1",
            data=df1.to_csv(index=False).encode("utf-8"),
            file_name="unemployment_india_cleaned.csv",
            mime="text/csv",
            icon="⬇️"
        )

    else:

        st.subheader("Unemployment Rate 2020 Dataset")

        st.write("Dataset Shape:", df2.shape)

        st.dataframe(
            df2,
            use_container_width=True,
            height=450
        )

        st.download_button(
            "Download Dataset 2",
            data=df2.to_csv(index=False).encode("utf-8"),
            file_name="unemployment_rate_2020_cleaned.csv",
            mime="text/csv",
            icon="⬇️"
        )



# FOOTER
st.divider()

st.markdown("""
<div style="
    text-align: center;
    padding: 20px;
    margin-top: 10px;
    color: #5B5785;
    font-size: 14px;
">
    <strong style="font-size: 18px; color: #3730A3;">
        Created with 💜 by Pratiksha Joge
    </strong>
    <br>
    Data Science & Analytics Enthusiast
    <br><br>
    <a href="https://github.com/pratiksha-joge-ds/Unemployment_Analysis"
       target="_blank"
       style="
           color: #7C3AED;
           font-weight: 600;
           text-decoration: none;
       ">
       💻 View GitHub Repository
    </a>
    <br><br>
    Unemployment Analysis with Python | Portfolio Project
</div>
""", unsafe_allow_html=True)

st.divider()
