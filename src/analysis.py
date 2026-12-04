"""Business metrics for the e-commerce sales dataset."""
import pandas as pd


def revenue_by_category(df: pd.DataFrame) -> pd.Series:
    """Total revenue per product category, highest first."""
    return df.groupby("category")["total_amount"].sum().sort_values(ascending=False)


def avg_order_by_segment(df: pd.DataFrame) -> pd.Series:
    """Average order value per customer segment, highest first."""
    return (
        df.groupby("customer_segment")["total_amount"]
        .mean()
        .round(2)
        .sort_values(ascending=False)
    )


def cancellation_rate_by_payment(df: pd.DataFrame) -> pd.Series:
    """Percentage of orders cancelled, per payment method."""
    rate = (df["order_status"] == "Cancelled").groupby(df["payment_method"]).mean() * 100
    return rate.round(2).sort_values(ascending=False)
