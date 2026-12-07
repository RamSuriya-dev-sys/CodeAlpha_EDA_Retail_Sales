"""
Data loading utilities for the Retail Sales EDA project.

This module provides beginner-friendly functions to locate and load the
supermarket sales CSV dataset safely with clear error handling.
"""

from pathlib import Path
import pandas as pd


# Project root directory (two levels up from src/data_loading.py)
PROJECT_ROOT = Path(__file__).resolve().parent.parent


def resolve_project_path(file_path: str | Path) -> Path:
    """
    Resolve a relative path against the current working directory or project root.

    Parameters
    ----------
    file_path : str or Path
        Relative or absolute path to a project file.

    Returns
    -------
    Path
        Resolved Path object pointing to the target location.
    """
    path = Path(file_path)
    if path.is_absolute():
        return path

    # Check relative to current working directory first (e.g., project root)
    if path.exists():
        return path.resolve()

    # Fallback to resolving relative to the project root (helpful from notebooks/)
    return (PROJECT_ROOT / path).resolve()


def load_sales_data(file_path: str | Path = "data/raw/supermarket_sales.csv") -> pd.DataFrame:
    """
    Load the supermarket sales dataset from a CSV file into a Pandas DataFrame.

    Parameters
    ----------
    file_path : str or Path, default "data/raw/supermarket_sales.csv"
        Path to the CSV file.

    Returns
    -------
    pd.DataFrame
        Loaded dataset as a Pandas DataFrame.

    Raises
    ------
    FileNotFoundError
        If the CSV file does not exist at the specified path.
    ValueError
        If the loaded file is empty or cannot be parsed as CSV.
    """
    resolved_path = resolve_project_path(file_path)

    if not resolved_path.exists():
        raise FileNotFoundError(
            f"Dataset file not found at: {resolved_path}\n"
            "Please ensure 'supermarket_sales.csv' is saved in 'data/raw/'."
        )

    try:
        df = pd.read_csv(resolved_path)
    except pd.errors.EmptyDataError as exc:
        raise ValueError(f"The CSV file at {resolved_path} is empty.") from exc
    except pd.errors.ParserError as exc:
        raise ValueError(f"Could not parse the CSV file at {resolved_path}: {exc}") from exc
    except OSError as exc:
        raise OSError(f"Error reading file {resolved_path}: {exc}") from exc

    if df.empty:
        raise ValueError(f"The dataset loaded from {resolved_path} contains 0 rows.")

    return df


def get_dataset_overview(df: pd.DataFrame) -> dict:
    """
    Summarize basic structural information about a DataFrame.

    Parameters
    ----------
    df : pd.DataFrame
        The DataFrame to inspect.

    Returns
    -------
    dict
        Dictionary containing row count, column count, column names,
        and data types.
    """
    return {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "column_names": df.columns.tolist(),
        "dtypes": df.dtypes.astype(str).to_dict(),
    }
