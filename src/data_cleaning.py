import pandas as pd


def clean_unemployment_data(df):

    # Create a copy of the original dataset
    df = df.copy()

    # Remove completely empty rows
    df = df.dropna(how="all")

    # Standardize column names
    df.columns = df.columns.str.strip()

    # Remove duplicate records
    df = df.drop_duplicates()

    # Clean text columns
    for column in df.select_dtypes(include="object").columns:
        df[column] = df[column].str.strip()

    # Convert Date column if available
    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(
            df["Date"],
            errors="coerce",
            dayfirst=True
        )

    return df