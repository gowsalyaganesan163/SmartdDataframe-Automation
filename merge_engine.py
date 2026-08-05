"""
=========================================================
Merge Engine Module
---------------------------------------------------------
Purpose:
    - Perform Merge Operations
    - Supports:
        1. Inner Merge
        2. Left Merge
        3. Right Merge
        4. Outer Merge
        5. Cross Merge
=========================================================
"""

import pandas as pd


def merge_datasets(df1, df2, merge_key):
    """
    Merge two datasets.
    """

    if merge_key is None:
        return None

    print("\n" + "=" * 60)
    print("               MERGE OPERATION")
    print("=" * 60)

    print("""
1. Inner Merge
2. Left Merge
3. Right Merge
4. Outer Merge
5. Cross Merge
""")

    while True:

        try:

            choice = int(input("Select Merge Type : "))

            if choice not in [1,2,3,4,5]:
                print("Invalid Choice.")
                continue

            break

        except ValueError:

            print("Enter numbers only.")

    try:

        if choice == 1:

            merged_df = pd.merge(
                df1,
                df2,
                on=merge_key,
                how="inner"
            )

            merge_type = "Inner Merge"

        elif choice == 2:

            merged_df = pd.merge(
                df1,
                df2,
                on=merge_key,
                how="left"
            )

            merge_type = "Left Merge"

        elif choice == 3:

            merged_df = pd.merge(
                df1,
                df2,
                on=merge_key,
                how="right"
            )

            merge_type = "Right Merge"

        elif choice == 4:

            merged_df = pd.merge(
                df1,
                df2,
                on=merge_key,
                how="outer"
            )

            merge_type = "Outer Merge"

        else:

            merged_df = pd.merge(
                df1,
                df2,
                how="cross"
            )

            merge_type = "Cross Merge"

        print("\n" + "=" * 60)
        print("Merge Successful")
        print("=" * 60)

        print(f"Merge Type     : {merge_type}")
        print(f"Merge Key      : {merge_key}")
        print(f"Rows Before    : {len(df1)} + {len(df2)}")
        print(f"Rows After     : {len(merged_df)}")
        print(f"Columns After  : {merged_df.shape[1]}")

        print("\nFirst 5 Rows")
        print("-" * 60)
        print(merged_df.head())

        return merged_df

    except Exception as e:

        print("\nMerge Failed.")
        print(e)

        return None