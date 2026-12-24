import numpy as np
import pandas as pd
from pathlib import Path


class RawDataGenerator:
    """Generates a synthetic messy e-commerce sales dataset for testing the cleaning pipeline."""

    def __init__(self, n_rows: int = 1000, seed: int = 42):
        # Store row count and random seed for reproducibility
        self.n_rows = n_rows
        self.seed = seed

    def generate_and_save(self, output_path: str) -> Path:
        # Fix random seed so generated data is consistent across runs
        np.random.seed(self.seed)

        # Create order IDs and intentionally messy categorical/date values
        order_ids = [f"ORD-{1000 + i}" for i in range(self.n_rows)]
        messy_categories = [
            "Electronics", " electronics ", "ELECTRONICS",
            "Clothing", "clothing", "Home & Kitchen",
            "home & kitchen ", "Beauty", None
        ]
        date_formats = [
            "2025-01-15", "15/02/2025", "2025/03/20",
            "04-25-2025", "invalid_date", None
        ]

        # Generate prices as formatted strings with mixed currency symbols
        raw_prices = [
            f"${np.random.uniform(10, 500):.2f}" if i % 5 != 0 else f"{np.random.uniform(10, 500):.2f} USD"
            for i in range(self.n_rows)
        ]
        # Inject missing values into 35 random price entries
        for idx in np.random.choice(self.n_rows, size=35, replace=False):
            raw_prices[idx] = None

        # Generate quantities including negative entry errors and NaNs
        quantities = np.random.choice(
            [1, 2, 3, 4, 5, -1, -2, np.nan],
            size=self.n_rows,
            p=[0.4, 0.25, 0.15, 0.08, 0.04, 0.03, 0.02, 0.03]
        )

        # Assemble raw DataFrame
        df_raw = pd.DataFrame({
            "order_id": order_ids,
            "customer_id": np.random.randint(100, 350, size=self.n_rows),
            "order_date": np.random.choice(date_formats, size=self.n_rows),
            "category": np.random.choice(messy_categories, size=self.n_rows),
            "price": raw_prices,
            "quantity": quantities,
            "payment_method": np.random.choice(
                ["Credit Card", "credit card", "Cash", "PayPal", "paypal ", np.nan],
                size=self.n_rows
            )
        })

        # Append 25 duplicate rows to simulate logging/ingestion duplicates
        duplicates = df_raw.sample(n=25, random_state=self.seed)
        df_raw = pd.concat([df_raw, duplicates], ignore_index=True)

        # Ensure output directory exists and save to CSV
        output = Path(output_path)
        output.parent.mkdir(parents=True, exist_ok=True)
        df_raw.to_csv(output, index=False)

        print(f"Raw dataset generated and saved to: {output} ({len(df_raw)} rows)")
        return output