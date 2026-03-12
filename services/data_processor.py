import pandas as pd

class DataProcessor:

    def __init__(self, raw_data):
        self.raw_data = raw_data
        self.df = None

    def convert_to_dataframe(self):
        if self.raw_data:
            self.df = pd.DataFrame(self.raw_data)
            print("Converted to DataFrame.")
        return self.df

    def clean_and_validate(self):
        if self.df is not None:
            print("Rows and Columns: ", self.df.shape)
            print('Duplicate Order_ids:', self.df['id'].duplicated().sum())
            print('Rows with nulls:', self.df.isna().any(axis=1).sum())

            self.df = self.df.drop_duplicates(subset=["id"], keep="first")
            self.df = self.df.dropna()
            print("Data cleaned successfully.")
        return self.df
