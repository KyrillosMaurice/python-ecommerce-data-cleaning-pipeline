# E-Commerce Automated Data Cleaning Pipeline

An object-oriented Python data engineering pipeline built with **Pandas** and **NumPy** to ingest, clean, validate, and enrich messy e-commerce sales data, complete with an automated **Data Quality Report**.

---

## Key Features

- **Modular OOP Architecture:** Clean separation between synthetic data generation (`RawDataGenerator`), data cleaning (`EcommerceDataCleaner`), and pipeline orchestration (`main.py`).
- **Vectorized Transformations:** Uses `NumPy` (`np.where`, `np.abs`, `np.select`) for high-performance flagging, correction, and order tier segmentation.
- **Smart Imputation:** Imputes missing prices using **category-level medians** (`groupby().transform('median')`) rather than global averages.
- **Mixed-Format Date Parsing:** Safely parses inconsistent date formats and drops invalid records while tracking dropped counts.
- **Data Quality Audit Report:** Automatically tracks and prints rows ingested, duplicates removed, missing prices imputed, invalid dates dropped, negative quantities fixed, and total clean revenue.
- **Graceful Error Handling:** Explicit `try/except` handling for missing files and unexpected I/O errors.

---

## Project Structure

```text
ecommerce_cleaning_project/
├── data/
│   ├── raw_ecommerce_sales.csv      # Generated messy dataset
│   └── clean_ecommerce_sales.csv    # Cleaned & enriched dataset
├── src/
│   ├── __init__.py
│   ├── data_generator.py            # Synthetic messy data generator class
│   └── cleaner.py                   # OOP cleaning & feature engineering pipeline
├── notebooks/
│   └── 01_pipeline_demo.ipynb       # Interactive demo notebook
├── main.py                          # Single-command pipeline runner
├── requirements.txt                 # Project dependencies
└── README.md
```

---

## Tech Stack

- **Python 3.10+**
- **Pandas** (DataFrames, `groupby`, `transform`, `to_datetime`, string cleaning)
- **NumPy** (Vectorized operations, `np.where`, `np.abs`, `np.select`)
- **Pathlib** (OS-independent file path management)
- **Jupyter Notebook** (Interactive pipeline showcase)

---

## How to Run

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the full pipeline:**
   ```bash
   python main.py
   ```

3. **Explore the demo notebook:**
   Open `notebooks/01_pipeline_demo.ipynb` in VS Code or Jupyter to view the interactive output.

   ---

<img width="1058" height="450" alt="image" src="https://github.com/user-attachments/assets/29bf6ef7-b381-4aad-8f35-ebc000d822bf" />

## Sample Output

```text
================================================
            DATA QUALITY REPORT
================================================
Raw rows ingested          : 1025
Duplicate rows removed     : 25
Missing prices imputed     : 35
Invalid dates dropped      : 315
Negative quantities fixed  : 34
Final clean rows           : 685
Total clean revenue        : $305,120.45
================================================
```
