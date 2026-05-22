import json
import os


def get_monthly_revenue(collection, logger):
    result = list(collection.aggregate([
        {
            "$group": {
                "_id": {
                    "year": {"$year": "$Order Date"},
                    "month": {"$month": "$Order Date"}
                },
                "monthly_revenue": {"$sum": "$Sales"}
            }
        },
        {
            "$sort": {
                "_id.year": 1,
                "_id.month": 1
            }
        }
    ]))

    os.makedirs("output", exist_ok=True)

    with open("output/monthly_revenue.json", "w") as file:
        json.dump(result, file, indent=4)

    logger.info("Monthly revenue across all years:")
    for item in result:
        logger.info(item)

    return result