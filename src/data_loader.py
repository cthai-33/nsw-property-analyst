import pandas as pd
from analysis import median_price_by_suburb


def load_property_data(filepath):
    """
    Load the property dataset from CSV.
    """
    df = pd.read_csv(filepath)
    return df


if __name__ == "__main__":
    data = load_property_data("data/property_data.csv")

    print("Dataset preview:")
    print(data.head())

    print("\nMedian price by suburb:")
    print(median_price_by_suburb(data))
