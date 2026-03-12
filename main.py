from config.settings import API_URL, OUTPUT_FILE
from services.api_service import APIService
from services.data_processor import DataProcessor
from services.analytics import Analytics
from utils.exporter import export_to_csv

def main():

    api_service = APIService(API_URL)
    raw_data = api_service.fetch_data()

    processor = DataProcessor(raw_data)
    df = processor.convert_to_dataframe()
    cleaned_df = processor.clean_and_validate()

    analytics = Analytics(cleaned_df)
    analytics.perform_analysis()

    export_to_csv(cleaned_df, OUTPUT_FILE)

if __name__ == "__main__":
    main()
