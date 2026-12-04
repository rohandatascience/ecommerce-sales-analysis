"""Run the full pipeline from the command line: python -m src"""
from pathlib import Path

from src.analysis import (
    avg_order_by_segment,
    cancellation_rate_by_payment,
    revenue_by_category,
)
from src.clean import clean_sales, load_sales

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "ecommerce_sales_dataset.csv"


def main() -> None:
    df = clean_sales(load_sales(RAW))
    print(f"Clean dataset: {df.shape[0]:,} orders, {df.shape[1]} columns\n")

    print("Revenue by category:")
    print(revenue_by_category(df).map("{:,.2f}".format), "\n")

    print("Average order value by segment:")
    print(avg_order_by_segment(df), "\n")

    print("Cancellation rate (%) by payment method:")
    print(cancellation_rate_by_payment(df))


if __name__ == "__main__":
    main()
