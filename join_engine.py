"""
=========================================================
Join Engine Module
---------------------------------------------------------
Purpose:
    - Perform Join Operations using DataFrame.join()

Supports:
    1. Left Join
    2. Right Join
    3. Inner Join
    4. Outer Join
=========================================================
"""

import pandas as pd


def join_datasets(df1, df2, join_key):

    """
    Perform join operation using DataFrame.join()
    """

    if join_key is None:
        return None

    print("\n" + "=" * 60)
    print("               JOIN OPERATION")
    print("=" * 60)

    print("""
1. Left Join
2. Right Join
3. Inner Join
4. Outer Join
""")

    while True:

        try:

            choice = int(input("Select Join Type : "))

            if choice not in [1,2,3,4]:
                print("Invalid Choice.")
                continue

            break

        except ValueError:

            print("Enter numbers only.")

    try:

        # Set Join Key as Index
        left_df = df1.set_index(join_key)
        right_df = df2.set_index(join_key)

        if choice == 1:

            joined_df = left_df.join(
                right_df,
                how="left",
                lsuffix="_left",
                rsuffix="_right"
            )

            join_type = "Left Join"

        elif choice == 2:

            joined_df = left_df.join(
                right_df,
                how="right",
                lsuffix="_left",
                rsuffix="_right"
            )

            join_type = "Right Join"

        elif choice == 3:

            joined_df = left_df.join(
                right_df,
                how="inner",
                lsuffix="_left",
                rsuffix="_right"
            )

            join_type = "Inner Join"

        else:

            joined_df = left_df.join(
                right_df,
                how="outer",
                lsuffix="_left",
                rsuffix="_right"
            )

            join_type = "Outer Join"

        # Restore Index as Column
        joined_df = joined_df.reset_index()

        print("\n" + "=" * 60)
        print("JOIN SUCCESSFUL")
        print("=" * 60)

        print(f"Join Type      : {join_type}")
        print(f"Join Key       : {join_key}")
        print(f"Rows Before    : {len(df1)} + {len(df2)}")
        print(f"Rows After     : {len(joined_df)}")
        print(f"Columns After  : {joined_df.shape[1]}")

        print("\nFirst 5 Rows")
        print("-" * 60)
        print(joined_df.head())

        return joined_df

    except Exception as e:

        print("\nJoin Failed.")
        print(e)

        return None