import pandas as pd


def import_csv_to_mongodb(collection, logger):
    df = pd.read_csv("orders.csv")

    logger.info(f"CSV loaded successfully with {len(df)} records")

    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
    df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")

    df = df.dropna(subset=["Order Date", "Sales"])

    records = df.to_dict(orient="records")

    collection.delete_many({})

    if records:
        collection.insert_many(records)

    logger.info(f"{len(records)} records inserted into MongoDB collection: orders")