def median_price_by_suburb(df):
    """
    Calculate median price per suburb.
    """
    result = df.groupby("suburb")["median_price"].median()
    return result
