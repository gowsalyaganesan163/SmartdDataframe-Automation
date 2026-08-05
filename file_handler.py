"""
=========================================================
File Handler Module
---------------------------------------------------------
Purpose:
    - Load CSV or Excel files
    - Validate file path
    - Return DataFrames
=========================================================
"""

import os
import pandas as pd


def read_file(file_path):
    """
    Reads CSV or Excel file and returns DataFrame.
    """

    try:

        if not os.path.exists(file_path):
            print("\n File not found.")
            return None

        extension = file_path.split(".")[-1].lower()

        if extension == "csv":

            df = pd.read_csv(file_path)

        elif extension in ["xlsx", "xls"]:

            df = pd.read_excel(file_path)

        else:

            print("\n Unsupported file format.")
            return None

        print("\n File Loaded Successfully")
        print(f"Rows    : {df.shape[0]}")
        print(f"Columns : {df.shape[1]}")

        return df

    except Exception as e:

        print("\nError :", e)

        return None


import os

def load_files():

    print("=" * 50)
    print("LOAD DATASETS")
    print("=" * 50)

    file1 = input("Enter File 1 Name : ").strip()

    file1 = os.path.join("datasets", file1)

    df1 = read_file(file1)

    if df1 is None:
        return None, None

    file2 = input("\nEnter File 2 Name : ").strip()

    file2 = os.path.join("datasets", file2)

    df2 = read_file(file2)

    if df2 is None:
        return None, None

    print("\nBoth files loaded successfully.")

    return df1, df2