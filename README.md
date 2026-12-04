# E-commerce Sales Analysis

A beginner-friendly pandas project that answers real business questions about an online store's sales: what sells, who spends the most, and how payment methods affect cancellations.

It is built in two layers so you can learn from both:

- **`notebooks/`**: a step-by-step Jupyter notebook that explains each idea as it goes.
- **`src/`**: the same logic as reusable Python functions, runnable from the command line.

## Key findings

Based on 5,000 orders after cleaning:

- **Electronics** earns about **64%** of total revenue, far ahead of Home & Kitchen (13%) and Fashion (9%).
- **VIP** customers spend the most per order (about 5,575 on average). **Premium** has the *lowest* average, so a segment's name does not guarantee higher spending.
- **UPI** is the most popular payment method (30% of orders).
- **Wallet** has the highest cancellation rate (8.2%), followed by Cash on Delivery (7.5%).

## Dataset

`data/raw/ecommerce_sales_dataset.csv` contains one row per order, with 22 columns:

| Group | Columns |
|---|---|
| Order | `order_id`, `order_date`, `order_status`, `delivery_days` |
| Customer | `customer_id`, `customer_age`, `gender`, `customer_segment`, `customer_rating` |
| Location | `region`, `city` |
| Product | `category`, `sub_category`, `quantity`, `price` |
| Pricing | `discount_pct`, `discount_amount`, `shipping_cost`, `total_amount` |
| Channel | `payment_method`, `device_type`, `shipping_type` |

**Known data issues** (handled in the cleaning step):

- 10 exact duplicate rows
- Missing values in `customer_age` (150), `customer_rating` (251), `discount_pct` (101), and `shipping_type` (50)

## Project structure

```
ecommerce-sales-analysis/
├── data/
│   ├── raw/              # Original data, never edited
│   └── processed/        # Cleaned data written by the pipeline
├── notebooks/            # Step-by-step learning notebook
├── src/                  # Reusable cleaning and analysis functions
│   ├── clean.py
│   ├── analysis.py
│   └── __main__.py       # Command-line entry point
├── reports/
│   └── figures/          # Saved charts
├── requirements.txt
├── LICENSE
└── README.md
```

## Getting started

**1. Clone the repository and enter it**

```bash
git clone <your-repo-url>
cd ecommerce-sales-analysis
```

**2. Create a virtual environment and install dependencies**

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

**3. Run the analysis**

Either open the notebook:

```bash
jupyter notebook notebooks/01_pandas_sales_analysis.ipynb
```

Or run the pipeline from the terminal:

```bash
python -m src
```

## How the notebook is organised

| Section | Question it answers | Pandas ideas |
|---|---|---|
| 1. Look at the data | What does the table look like? | `read_csv`, `head`, `info` |
| 2. Clean the data | Are there duplicates or gaps? | `duplicated`, `isnull`, `fillna`, `median`, `mode` |
| 3. Revenue by category | Which category earns the most? | `groupby`, `sum`, `sort_values` |
| 4. Spend by segment | Which segment spends most per order? | `groupby`, `mean` |
| 5. Payments and cancellations | Which payment method is popular and risky? | `value_counts`, boolean means |
| Practice | Try it yourself | Combine everything above |

## Roadmap

- [ ] Save cleaned data to `data/processed/`
- [ ] Export charts to `reports/figures/`
- [ ] Add monthly revenue trend analysis using `order_date`
- [ ] Add tests for the functions in `src/` with `pytest`
- [ ] Add a short write-up of business recommendations

## Contributing

This is a learning project, so questions and suggestions are welcome. Open an issue, or fork the repo and submit a pull request.

## License

Released under the MIT License. See [LICENSE](LICENSE).
