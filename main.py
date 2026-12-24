from src.data_generator import RawDataGenerator
from src.cleaner import EcommerceDataCleaner


def main():
    # Define input and output file paths
    raw_path = "data/raw_ecommerce_sales.csv"
    clean_path = "data/clean_ecommerce_sales.csv"

    # Step 1: Generate synthetic messy dataset
    generator = RawDataGenerator(n_rows=1000, seed=42)
    generator.generate_and_save(raw_path)

    # Step 2: Run the automated cleaning pipeline and export clean data
    cleaner = EcommerceDataCleaner(raw_path)
    cleaner.run_pipeline()
    cleaner.print_quality_report()
    cleaner.save_data(clean_path)


if __name__ == "__main__":
    main()