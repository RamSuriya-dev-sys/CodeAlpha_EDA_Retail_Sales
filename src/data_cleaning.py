"""
Data cleaning and quality inspection utilities for the Retail Sales EDA project.

This module checks for missing values, duplicates, inconsistent categories,
incorrect data types, and statistical outliers without blindly removing valid
business transactions.
"""

from pathlib import Path
import pandas as pd
from src.data_loading import resolve_project_path


def inspect_data_quality(df: pd.DataFrame) -> dict:
    """
    Run data quality checks on the raw supermarket sales DataFrame.

    Parameters
    ----------
    df : pd.DataFrame
        Raw supermarket sales DataFrame.

    Returns
    -------
    dict
        Dictionary summarizing missing values, duplicate rows, duplicate
        invoice IDs, unique categorical values, and negative/invalid checks.
    """
    missing_values = df.isnull().sum()
    duplicate_rows = int(df.duplicated().sum())
    duplicate_invoices = (
        int(df["Invoice ID"].duplicated().sum()) if "Invoice ID" in df.columns else 0
    )

    categorical_cols = df.select_dtypes(include=["object", "string"]).columns.tolist()
    # Exclude high-cardinality ID/date/time columns from unique category summary
    skip_cols = {"Invoice ID", "Date", "Time"}
    category_summary = {
        col: sorted(df[col].dropna().astype(str).unique().tolist())
        for col in categorical_cols
        if col not in skip_cols
    }

    # Check for leading or trailing whitespace in text columns
    whitespace_issues = {}
    for col in categorical_cols:
        series = df[col].dropna().astype(str)
        count = int((series != series.str.strip()).sum())
        if count > 0:
            whitespace_issues[col] = count

    return {
        "missing_values": missing_values.to_dict(),
        "total_missing": int(missing_values.sum()),
        "duplicate_rows": duplicate_rows,
        "duplicate_invoices": duplicate_invoices,
        "category_summary": category_summary,
        "whitespace_issues": whitespace_issues,
    }


def detect_outliers_iqr(
    df: pd.DataFrame, columns: list[str] | None = None
) -> pd.DataFrame:
    """
    Detect potential statistical outliers using the Interquartile Range (IQR) rule.

    A value is flagged as a potential outlier if it falls below (Q1 - 1.5 * IQR)
    or above (Q3 + 1.5 * IQR). This function only reports potential outliers so
    the analyst can decide whether they are data errors or valid transactions.

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame containing numeric columns.
    columns : list of str, optional
        Numeric columns to inspect. If None, inspects all numeric columns.

    Returns
    -------
    pd.DataFrame
        Summary table with Q1, Q3, IQR, bounds, and outlier counts per column.
    """
    if columns is None:
        columns = df.select_dtypes(include=["number"]).columns.tolist()

    records = []
    total_rows = len(df)

    for col in columns:
        series = df[col].dropna()
        if series.empty:
            continue

        q1 = series.quantile(0.25)
        q3 = series.quantile(0.75)
        iqr = q3 - q1
        lower_bound = q1 - 1.5 * iqr
        upper_bound = q3 + 1.5 * iqr

        outlier_mask = (series < lower_bound) | (series > upper_bound)
        outlier_count = int(outlier_mask.sum())
        outlier_pct = round((outlier_count / total_rows) * 100, 2) if total_rows else 0.0

        records.append(
            {
                "Column": col,
                "Q1": round(float(q1), 4),
                "Q3": round(float(q3), 4),
                "IQR": round(float(iqr), 4),
                "Lower_Bound": round(float(lower_bound), 4),
                "Upper_Bound": round(float(upper_bound), 4),
                "Outlier_Count": outlier_count,
                "Outlier_Pct": outlier_pct,
            }
        )

    return pd.DataFrame(records)


def _categorize_time_of_day(hour: int) -> str:
    """Group an integer hour (0-23) into Morning, Afternoon, or Evening."""
    if hour < 12:
        return "Morning"
    if hour < 17:
        return "Afternoon"
    return "Evening"


def clean_sales_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean the supermarket sales DataFrame and add helpful date/time features.

    Cleaning steps performed:
    1. Create a copy to avoid modifying the raw DataFrame in place.
    2. Strip any leading/trailing whitespace from text columns.
    3. Remove exact duplicate rows if present.
    4. Convert 'Date' from text to Pandas datetime format.
    5. Parse 'Time' to extract Hour, Day_of_Week, Month_Name, and Time_of_Day.
    6. Ensure numeric columns have appropriate numeric types.

    Note: Legitimate high-value transactions flagged by IQR are intentionally
    retained because they represent real customer purchases (e.g., buying 10
    high-priced items).

    Parameters
    ----------
    df : pd.DataFrame
        Raw supermarket sales DataFrame.

    Returns
    -------
    pd.DataFrame
        Cleaned DataFrame ready for exploratory analysis.
    """
    cleaned_df = df.copy()

    # 1. Strip extra whitespace in text columns
    text_cols = cleaned_df.select_dtypes(include=["object", "string"]).columns
    for col in text_cols:
        cleaned_df[col] = cleaned_df[col].astype(str).str.strip()

    # 2. Remove exact duplicate rows if any exist
    cleaned_df = cleaned_df.drop_duplicates().reset_index(drop=True)

    # 3. Convert 'Date' to datetime
    if "Date" in cleaned_df.columns:
        cleaned_df["Date"] = pd.to_datetime(cleaned_df["Date"], errors="coerce")

    # 4. Extract useful temporal columns from Date and Time
    if "Time" in cleaned_df.columns:
        parsed_time = pd.to_datetime(cleaned_df["Time"], format="%H:%M", errors="coerce")
        cleaned_df["Hour"] = parsed_time.dt.hour
        cleaned_df["Time_of_Day"] = cleaned_df["Hour"].apply(
            lambda h: _categorize_time_of_day(int(h)) if pd.notna(h) else "Unknown"
        )

    if "Date" in cleaned_df.columns and pd.api.types.is_datetime64_any_dtype(cleaned_df["Date"]):
        cleaned_df["Month_Name"] = cleaned_df["Date"].dt.month_name()
        cleaned_df["Day_of_Week"] = cleaned_df["Date"].dt.day_name()

    # 5. Ensure numeric columns are strictly numeric
    numeric_cols = [
        "Unit price",
        "Quantity",
        "Tax 5%",
        "Total",
        "cogs",
        "gross margin percentage",
        "gross income",
        "Rating",
    ]
    for col in numeric_cols:
        if col in cleaned_df.columns:
            cleaned_df[col] = pd.to_numeric(cleaned_df[col], errors="coerce")

    return cleaned_df


def save_cleaned_data(
    df: pd.DataFrame, output_path: str | Path = "data/processed/cleaned_sales.csv"
) -> Path:
    """
    Save the cleaned DataFrame to a CSV file.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned DataFrame to export.
    output_path : str or Path, default "data/processed/cleaned_sales.csv"
        Destination path for the cleaned CSV.

    Returns
    -------
    Path
        Resolved path to the saved CSV file.
    """
    resolved_output = resolve_project_path(output_path)
    resolved_output.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(resolved_output, index=False)
    return resolved_output
