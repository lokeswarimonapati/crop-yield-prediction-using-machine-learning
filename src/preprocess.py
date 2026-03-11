import pandas as pd

def load_data():
    df = pd.read_csv("data/final_crop_dataset.csv")
    return df


if __name__ == "__main__":

    print("Loading dataset...")

    df = pd.read_csv("data/yield_df.csv")

    # clean column names
    df.columns = df.columns.str.strip().str.lower()

    # drop duplicates
    df.drop_duplicates(inplace=True)

    # fill missing values
    df.fillna(df.mean(numeric_only=True), inplace=True)

    print("Saving final dataset...")

    df.to_csv("data/final_crop_dataset.csv", index=False)

    print("Final dataset created successfully!")
    