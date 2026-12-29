import matplotlib.pyplot as plt
import seaborn as sns


def plot_unemployment_distribution(df):

    plt.figure(figsize=(10, 5))

    sns.histplot(
        df["Estimated Unemployment Rate (%)"],
        bins=30,
        kde=True
    )

    plt.title("Distribution of Unemployment Rate")
    plt.xlabel("Unemployment Rate (%)")
    plt.ylabel("Frequency")

    plt.tight_layout()
    plt.show()


def plot_state_unemployment(df):

    state_analysis = (
        df.groupby("Region")["Estimated Unemployment Rate (%)"]
        .mean()
        .sort_values(ascending=False)
        .head(10)
    )

    plt.figure(figsize=(12, 6))

    sns.barplot(
        x=state_analysis.values,
        y=state_analysis.index
    )

    plt.title("Top 10 States by Average Unemployment")
    plt.xlabel("Average Unemployment Rate (%)")
    plt.ylabel("State")

    plt.tight_layout()
    plt.show()