import json
import os


def get_category_subcategory_average(collection, logger):
    result = list(collection.aggregate([
        {
            "$group": {
                "_id": {
                    "category": "$Category",
                    "subcategory": "$Sub-Category"
                },
                "average_sales": {"$avg": "$Sales"}
            }
        },
        {
            "$sort": {
                "_id.category": 1,
                "_id.subcategory": 1
            }
        }
    ]))

    os.makedirs("output", exist_ok=True)

    with open("output/category_subcategory_avg.json", "w") as file:
        json.dump(result, file, indent=4)

    logger.info("Average sales by category and sub-category:")
    for item in result:
        logger.info(item)

    return result