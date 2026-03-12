import numpy as np

class Analytics:

    def __init__(self, df):
        self.df = df

    def perform_analysis(self):
        if self.df is not None and "id" in self.df.columns:

            values = self.df["id"].values

            print("\nAnalytics Report")
            print("Total Records:", len(values))
            print("Average ID:", np.mean(values))
            print("Max ID:", np.max(values))
            print("Min ID:", np.min(values))
