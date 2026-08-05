"""
=========================================================
Validation Module
---------------------------------------------------------
Purpose:
    - Validate datasets before Merge/Join
    - Check empty datasets
    - Check common columns
    - Validate merge/join key
=========================================================
"""

import pandas as pd


def validate_datasets(df1, df2):
    """
    Perform dataset validation.
    """

    print("\n" + "=" * 60)
    print("              DATASET VALIDATION")
    print("=" * 60)

    # Check Empty DataFrame
    if df1.empty:
        print("❌ Dataset 1 is empty.")
    else:
        print("✅ Dataset 1 loaded successfully.")

    if df2.empty:
        print("❌ Dataset 2 is empty.")
    else:
        print("✅ Dataset 2 loaded successfully.")

    # Duplicate Columns
    print("\nChecking Duplicate Column Names...")

    duplicate_cols1 = df1.columns[df1.columns.duplicated()]
    duplicate_cols2 = df2.columns[df2.columns.duplicated()]

    if len(duplicate_cols1) == 0:
        print("✅ No duplicate columns in Dataset 1")
    else:
        print("❌ Duplicate columns in Dataset 1:", list(duplicate_cols1))

    if len(duplicate_cols2) == 0:
        print("✅ No duplicate columns in Dataset 2")
    else:
        print("❌ Duplicate columns in Dataset 2:", list(duplicate_cols2))

    # Common Columns
    common_columns = list(set(df1.columns).intersection(df2.columns))

    print("\nCommon Columns")
    print("-" * 40)

    if common_columns:
        for col in common_columns:
            print(col)
    else:
        print("❌ No common columns found.")

    print("=" * 60)

    return common_columns


def validate_merge_key(df1, df2, key):
    """
    Validate merge key.
    """

    if key in df1.columns and key in df2.columns:
        return True

    return False


def validate_join_key(df1, df2, key):
    """
    Validate join key.
    """

    if key in df1.columns and key in df2.columns:
        return True

    return False