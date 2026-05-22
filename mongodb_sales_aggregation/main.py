import os
import logging

from database.mongodb_connection import get_orders_collection

from ingestion.csv_to_mongo import import_csv_to_mongodb

from analysis.top_products import get_top_5_products
from analysis.monthly_revenue import get_monthly_revenue
from analysis.category_subcategory_avg import get_category_subcategory_average
from analysis.yearly_growth import get_yearly_sales_growth

from reports.output_report import generate_output_report


os.makedirs("output", exist_ok=True)

logging.basicConfig(
    filename="output/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def main():
    try:
        logger.info("========== E-Commerce Sales Pipeline Started ==========")

        collection = get_orders_collection(logger)

        import_csv_to_mongodb(collection, logger)

        get_top_5_products(collection, logger)
        get_monthly_revenue(collection, logger)
        get_category_subcategory_average(collection, logger)
        get_yearly_sales_growth(collection, logger)

        generate_output_report()

        logger.info("========== E-Commerce Sales Pipeline Completed ==========")

        print("Pipeline executed successfully.")
        print("Check the output folder for reports and logs.")

    except Exception as error:
        logger.error(f"Pipeline failed: {error}")
        print(f"Pipeline failed: {error}")
        raise


if __name__ == "__main__":
    main()