"""Generate a sample sales dataset for EDA practice.

The script creates 100,000 synthetic sales transactions and saves them to
sales_data.csv in the current working directory.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd


RANDOM_SEED = 42
ROW_COUNT = 100_000
OUTPUT_FILE = Path("sales_data.csv")


def create_sales_dataset(row_count: int = ROW_COUNT) -> pd.DataFrame:
    """Create a reproducible synthetic sales transaction dataset."""
    rng = np.random.default_rng(RANDOM_SEED)

    products = np.array(
        [
            "Laptop",
            "Smartphone",
            "Tablet",
            "Headphones",
            "Monitor",
            "Keyboard",
            "Mouse",
            "Printer",
        ]
    )
    category_map = {
        "Laptop": "Computers",
        "Smartphone": "Mobile",
        "Tablet": "Mobile",
        "Headphones": "Accessories",
        "Monitor": "Computers",
        "Keyboard": "Accessories",
        "Mouse": "Accessories",
        "Printer": "Office",
    }
    regions = np.array(["North", "South", "East", "West", "Central"])

    product = rng.choice(products, size=row_count)
    quantity = rng.integers(1, 11, size=row_count)
    price = np.round(rng.uniform(10.0, 2_000.0, size=row_count), 2)

    data = pd.DataFrame(
        {
            "transaction_id": np.arange(1, row_count + 1),
            "customer_id": rng.integers(1_000, 10_000, size=row_count),
            "product": product,
            "category": [category_map[item] for item in product],
            "quantity": quantity,
            "price": price,
            "date": pd.to_datetime(
                rng.choice(
                    pd.date_range("2023-01-01", "2024-12-31", freq="D"),
                    size=row_count,
                )
            ),
            "region": rng.choice(regions, size=row_count),
        }
    )

    data["revenue"] = np.round(data["quantity"] * data["price"], 2)

    # Add missing values after revenue is calculated so EDA can detect them.
    price_missing_count = int(row_count * 0.05)
    region_missing_count = int(row_count * 0.02)

    price_missing_indices = rng.choice(
        data.index, size=price_missing_count, replace=False
    )
    region_missing_indices = rng.choice(
        data.index, size=region_missing_count, replace=False
    )

    data.loc[price_missing_indices, "price"] = np.nan
    data.loc[region_missing_indices, "region"] = np.nan

    return data[
        [
            "transaction_id",
            "customer_id",
            "product",
            "category",
            "quantity",
            "price",
            "revenue",
            "date",
            "region",
        ]
    ]


def main() -> None:
    """Generate and save the dataset with basic execution feedback."""
    try:
        print("Generating sample sales dataset...")
        sales_data = create_sales_dataset()

        sales_data.to_csv(OUTPUT_FILE, index=False)

        print(f"Dataset created successfully: {OUTPUT_FILE}")
        print(f"Rows: {len(sales_data):,}")
        print(f"Columns: {', '.join(sales_data.columns)}")
        print(f"Missing price values: {sales_data['price'].isna().sum():,}")
        print(f"Missing region values: {sales_data['region'].isna().sum():,}")
    except (OSError, ValueError, KeyError) as error:
        print(f"Failed to create dataset: {error}")
        raise


if __name__ == "__main__":
    main()
