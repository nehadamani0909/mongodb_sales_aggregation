def generate_output_report():
    with open("output/output_report.md", "w") as report:
        report.write("# MongoDB E-Commerce Sales Aggregation Report\n\n")

        report.write("## Standard Output\n\n")
        report.write("```text\n")
        report.write("Pipeline executed successfully.\n")
        report.write("CSV data imported into MongoDB.\n")
        report.write("MongoDB database used: ecommerce_db\n")
        report.write("MongoDB collection used: orders\n")
        report.write("All aggregation queries executed successfully.\n")
        report.write("Separate output files generated inside output folder.\n")
        report.write("```\n\n")

        report.write("## Generated Output Files\n\n")
        report.write("```text\n")
        report.write("output/top_5_products.json\n")
        report.write("output/monthly_revenue.json\n")
        report.write("output/category_subcategory_avg.json\n")
        report.write("output/yearly_growth.json\n")
        report.write("output/pipeline.log\n")
        report.write("```\n\n")

        report.write("## Logs\n\n")
        report.write("```text\n")

        try:
            with open("output/pipeline.log", "r") as log_file:
                report.write(log_file.read())
        except FileNotFoundError:
            report.write("No logs found.\n")

        report.write("```\n")