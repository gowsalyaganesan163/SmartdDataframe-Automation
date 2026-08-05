"""
=========================================================
Report Generator Module
---------------------------------------------------------
Purpose:
    Generate a summary report after Merge/Join
=========================================================
"""

import os
from datetime import datetime


def generate_report(result_df):
    """
    Generate a text report for the processed dataset.
    """

    # Create reports folder if it doesn't exist
    os.makedirs("reports", exist_ok=True)

    report_name = "reports/project_report.txt"

    with open(report_name, "w") as report:

        report.write("=" * 60 + "\n")
        report.write("SMART DATA INTEGRATION REPORT\n")
        report.write("=" * 60 + "\n\n")

        report.write(f"Generated On : {datetime.now()}\n\n")

        report.write("FINAL DATASET INFORMATION\n")
        report.write("-" * 60 + "\n")

        report.write(f"Rows               : {result_df.shape[0]}\n")
        report.write(f"Columns            : {result_df.shape[1]}\n")

        report.write("\nCOLUMN NAMES\n")
        report.write("-" * 60 + "\n")

        for column in result_df.columns:
            report.write(f"{column}\n")

        report.write("\nDATA TYPES\n")
        report.write("-" * 60 + "\n")
        report.write(str(result_df.dtypes))
        report.write("\n\n")

        report.write("MISSING VALUES\n")
        report.write("-" * 60 + "\n")
        report.write(str(result_df.isnull().sum()))
        report.write("\n\n")

        report.write("DUPLICATE ROWS\n")
        report.write("-" * 60 + "\n")
        report.write(str(result_df.duplicated().sum()))
        report.write("\n\n")

        report.write("FIRST 5 ROWS\n")
        report.write("-" * 60 + "\n")
        report.write(result_df.head().to_string())

        report.write("\n\n")

        report.write("LAST 5 ROWS\n")
        report.write("-" * 60 + "\n")
        report.write(result_df.tail().to_string())

        report.write("\n\n")

        report.write("=" * 60 + "\n")
        report.write("REPORT GENERATED SUCCESSFULLY\n")
        report.write("=" * 60 + "\n")

    print("\n" + "=" * 60)
    print("REPORT GENERATED SUCCESSFULLY")
    print("=" * 60)
    print(f"Location : {report_name}")