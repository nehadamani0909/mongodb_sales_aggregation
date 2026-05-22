import json
import os


def get_yearly_sales_growth(collection, logger):
    yearly_sales = list(collection.aggregate([
        {
            "$group": {
                "_id": {"$year": "$Order Date"},
                "total_sales": {"$sum": "$Sales"}
            }
        },
        {
            "$sort": {"_id": 1}
        }
    ]))

    result = []

    previous_sales = None

    for item in yearly_sales:
        current_year = item["_id"]
        current_sales = item["total_sales"]

        if previous_sales is None:
            growth_percentage = None
        else:
            growth_percentage = (
                (current_sales - previous_sales) / previous_sales
            ) * 100

        result.append({
            "year": current_year,
            "total_sales": current_sales,
            "growth_percentage": growth_percentage
        })

        previous_sales = current_sales

    os.makedirs("output", exist_ok=True)

    with open("output/yearly_growth.json", "w") as file:
        json.dump(result, file, indent=4)

    logger.info("Yearly sales and percentage growth:")
    for item in result:
        logger.info(item)

    return result