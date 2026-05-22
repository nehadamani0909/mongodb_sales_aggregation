import os
from pymongo import MongoClient


def get_orders_collection(logger):
    mongo_uri = os.getenv("MONGO_URI", "mongodb://localhost:27017/")

    client = MongoClient(mongo_uri)

    db = client["ecommerce_db"]

    collection = db["orders"]

    logger.info("Connected to MongoDB successfully")

    return collection