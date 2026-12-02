from pipeline.extract import extract_data
from pipeline.transform import transform_data
from pipeline.load import load_data


def run_pipeline():
    print("========== ETL PIPELINE START ==========")

    # Extract
    raw_data = extract_data()

    # Transform
    cleaned_data = transform_data(raw_data)
    if cleaned_data.empty:
        raise ValueError("No exchange rate data was returned")
    print(cleaned_data.head())

    # Load
    load_data(cleaned_data)
    print("========== ETL PIPELINE COMPLETED ==========")


if __name__ == "__main__":
    run_pipeline()