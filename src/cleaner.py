import numpy as np
import pandas as pd
from pathlib import Path


class EcommerceDataCleaner:
    """Automated OOP pipeline for cleaning raw e-commerce sales data and generating quality metrics."""

    def __init__(self, file_path: str):
        # Initialize file path, DataFrame placeholder, and audit report dictionary
        self.file_path = Path(file_path)
        self.df = None
        self.report = {
            "raw_rows": 0,
            "duplicates_removed": 0,
            "missing_prices_imputed": 0,
            "invalid_dates_dropped": 0,
            "negative_qty_fixed": 0,
            "final_rows": 0
        }

    def load_data(self):
        # Load CSV safely with explicit error handling
        try:
            self.df = pd.read_csv(self.file_path)
            self.report["raw_rows"] = len(self.df)
        except FileNotFoundError:
            raise FileNotFoundError(f"Error: File not found at {self.file_path}")
        except Exception as e:
            raise RuntimeError(f"Unexpected error while loading file: {e}")
        return self

    def remove_duplicates(self):
        # Drop exact duplicate rows and record how many were removed
        before = len(self.df)
        self.df = self.df.drop_duplicates().reset_index(drop=True)
        self.report["duplicates_removed"] = before - len(self.df)
        return self

    def clean_text_columns(self):
        # Standardize category and payment_method casing and whitespace
        self.df["category"] = self.df["category"].str.strip().str.title().fillna("Unknown")
        self.df["payment_method"] = self.df["payment_method"].str.strip().str.title()
        most_common_payment = self.df["payment_method"].mode()[0]
        self.df["payment_method"] = self.df["payment_method"].fillna(most_common_payment)
        return self

    def clean_price(self):
        # Strip currency symbols/labels and convert price to numeric
        self.df["price"] = (
            self.df["price"]
            .astype(str)
            .str.replace(r"[\$,USD]", "", regex=True)
            .str.strip()
        )
        self.df["price"] = pd.to_numeric(self.df["price"], errors="coerce")

        # Track missing prices and impute using category-level median
        self.report["missing_prices_imputed"] = int(self.df["price"].isnull().sum())
        self.df["price"] = self.df["price"].fillna(
            self.df.groupby("category")["price"].transform("median")
        )
        return self

    def clean_dates(self):
        # Parse mixed date formats and drop rows with invalid/missing dates
        self.df["order_date"] = pd.to_datetime(self.df["order_date"], format="mixed", errors="coerce")
        self.report["invalid_dates_dropped"] = int(self.df["order_date"].isnull().sum())
        self.df = self.df.dropna(subset=["order_date"]).reset_index(drop=True)
        return self

    def clean_quantity(self):
        # Flag negative quantities before fixing them with NumPy absolute values
        self.df["was_negative_qty"] = np.where(self.df["quantity"] < 0, True, False)
        self.report["negative_qty_fixed"] = int(self.df["was_negative_qty"].sum())

        self.df["quantity"] = np.abs(self.df["quantity"])
        median_qty = self.df["quantity"].median()
        self.df["quantity"] = self.df["quantity"].fillna(median_qty).astype(int)
        return self

    def engineer_features(self):
        # Compute total revenue and extract calendar attributes
        self.df["total_amount"] = np.round(self.df["price"] * self.df["quantity"], 2)
        self.df["order_year"] = self.df["order_date"].dt.year
        self.df["order_month"] = self.df["order_date"].dt.month_name()
        self.df["day_of_week"] = self.df["order_date"].dt.day_name()

        # Segment orders into value tiers using vectorized NumPy conditions
        conditions = [
            self.df["total_amount"] < 150,
            (self.df["total_amount"] >= 150) & (self.df["total_amount"] < 500),
            self.df["total_amount"] >= 500
        ]
        labels = ["Low Value", "Medium Value", "High Value"]
        self.df["order_tier"] = np.select(conditions, labels, default="Unknown")
        return self

    def run_pipeline(self) -> pd.DataFrame:
        # Execute all cleaning and feature engineering steps in sequence
        (
            self.load_data()
            .remove_duplicates()
            .clean_text_columns()
            .clean_price()
            .clean_dates()
            .clean_quantity()
            .engineer_features()
        )
        self.report["final_rows"] = len(self.df)
        return self.df

    def print_quality_report(self):
        # Print formatted summary of data quality transformations
        print("\n" + "=" * 48)
        print("            DATA QUALITY REPORT")
        print("=" * 48)
        print(f"Raw rows ingested          : {self.report['raw_rows']}")
        print(f"Duplicate rows removed     : {self.report['duplicates_removed']}")
        print(f"Missing prices imputed     : {self.report['missing_prices_imputed']}")
        print(f"Invalid dates dropped      : {self.report['invalid_dates_dropped']}")
        print(f"Negative quantities fixed  : {self.report['negative_qty_fixed']}")
        print(f"Final clean rows           : {self.report['final_rows']}")
        print(f"Total clean revenue        : ${self.df['total_amount'].sum():,.2f}")
        print("=" * 48)

    def save_data(self, output_path: str):
        # Save cleaned DataFrame to CSV
        output = Path(output_path)
        output.parent.mkdir(parents=True, exist_ok=True)
        self.df.to_csv(output, index=False)
        print(f"Cleaned dataset saved to: {output}")