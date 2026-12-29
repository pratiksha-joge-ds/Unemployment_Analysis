import pandas as pd


def calculate_unemployment_summary(df):

    unemployment_column = "Estimated Unemployment Rate (%)"

    summary = {
        "Average Unemployment": df[unemployment_column].mean(),
        "Median Unemployment": df[unemployment_column].median(),
        "Maximum Unemployment": df[unemployment_column].max(),
        "Minimum Unemployment": df[unemployment_column].min()
    }

    return pd.DataFrame(
        summary.items(),
        columns=["Metric", "Value"]
    )


def calculate_state_analysis(df):

    state_analysis = (
        df.groupby("Region")["Estimated Unemployment Rate (%)"]
        .mean()
        .reset_index()
    )

    state_analysis = state_analysis.sort_values(
        by="Estimated Unemployment Rate (%)",
        ascending=False
    )

    return state_analysis


def calculate_urban_rural_analysis(df):

    return (
        df.groupby("Area")["Estimated Unemployment Rate (%)"]
        .mean()
        .reset_index()
    )