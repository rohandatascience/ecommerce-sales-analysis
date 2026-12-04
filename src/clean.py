"""Cleaning helpers for the e-commerce sales dataset.

Mirrors the steps in notebooks/01_pandas_sales_analysis.ipynb so the
same logic can be reused outside the notebook.
"""
import pandas as pd


def load_sales(path: str) -> pd.DataFrame:
    """Load the raw CSV into a DataFrame."""
    return pd.read_csv(path)


def clean_sales(df: pd.DataFrame) -> pd.DataFrame:
    """Remove duplicate rows and fill missing values."""
    df = df.drop_duplicates().copy()

    df["customer_age"] = df["customer_age"].fillna(df["customer_age"].median())
    df["customer_rating"] = df["customer_rating"].fillna(df["customer_rating"].median())
    df["shipping_type"] = df["shipping_type"].fillna(df["shipping_type"].mode()[0])

    calculated_pct = df["discount_amount"] / (df["quantity"] * df["price"]) * 100
    df["discount_pct"] = df["discount_pct"].fillna(calculated_pct.round(1))
    return df
