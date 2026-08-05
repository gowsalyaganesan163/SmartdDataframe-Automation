"""
=========================================================
Dataset Preview Module
---------------------------------------------------------
Purpose:
    - Display dataset information
    - Show shape
    - Show columns
    - Show data types
    - Show missing values
    - Show duplicate rows
    - Display first and last 5 rows
=========================================================
"""

import pandas as pd


def preview_dataset(df):
    """
    Display complete dataset preview.
    """

    print("\n" + "=" * 60)
    print("               DATASET PREVIEW")
    print("=" * 60)

    # Shape
    print(f"\nRows    : {df.shape[0]}")
    print(f"Columns : {df.shape[1]}")

    # Column Names
    print("\nColumn Names")
    print("-" * 60)
    for col in df.columns:
        print(col)

    # Data Types
    print("\nData Types")
    print("-" * 60)
    print(df.dtypes)

    # Missing Values
    print("\nMissing Values")
    print("-" * 60)
    print(df.isnull().sum())

    # Duplicate Rows
    print("\nDuplicate Rows")
    print("-" * 60)
    print(df.duplicated().sum())

    # Memory Usage
    print("\nMemory Usage")
    print("-" * 60)
    memory = df.memory_usage(deep=True).sum() / 1024
    print(f"{memory:.2f} KB")

    # First 5 Rows
    print("\nFirst 5 Rows")
    print("-" * 60)
    print(df.head())

    # Last 5 Rows
    print("\nLast 5 Rows")
    print("-" * 60)
    print(df.tail())

    print("=" * 60)