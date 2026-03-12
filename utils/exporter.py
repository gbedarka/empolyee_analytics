import os

def export_to_csv(df, filename):
    # Create output directory if it doesn't exist
    os.makedirs(os.path.dirname(filename), exist_ok=True)

    df.to_csv(filename, index=False)
    print(f"File saved to {filename}")