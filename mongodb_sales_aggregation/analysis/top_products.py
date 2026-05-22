import json
import os


def get_top_5_products(collection, logger):
    result = list(collection.aggregate([
        {
            "$group": {
                "_id": "$Product ID",
                "total_sales": {"$sum": "$Sales"}
            }
        },
        {
            "$sort": {"total_sales": -1}
        },
        {
            "$limit": 5
        }
    ]))

    os.makedirs("output", exist_ok=True)

    with open("output/top_5_products.json", "w") as file:
        json.dump(result, file, indent=4)

    logger.info("Top 5 products with highest sales:")
    for item in result:
        logger.info(item)

    return result