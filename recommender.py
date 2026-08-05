"""
=========================================================
Recommendation Module
---------------------------------------------------------
Purpose:
    - Recommend the best merge key
    - Recommend the best join key
=========================================================
"""

import pandas as pd


def recommend_merge_key(df1, df2):
    """
    Analyze common columns and recommend the best merge key.
    """

    common_columns = list(set(df1.columns).intersection(df2.columns))

    if not common_columns:
        print("\n❌ No common columns found.")
        return None

    print("\n" + "=" * 60)
    print("        MERGE KEY RECOMMENDATION")
    print("=" * 60)

    best_column = None
    best_score = -1

    for col in common_columns:

        # Unique values
        unique1 = df1[col].nunique()
        unique2 = df2[col].nunique()

        # Missing values
        missing1 = df1[col].isnull().sum()
        missing2 = df2[col].isnull().sum()

        # Simple scoring
        score = (unique1 + unique2) - (missing1 + missing2)

        print(f"\nColumn : {col}")
        print(f"Unique Values (Dataset1): {unique1}")
        print(f"Unique Values (Dataset2): {unique2}")
        print(f"Missing Values (Dataset1): {missing1}")
        print(f"Missing Values (Dataset2): {missing2}")
        print(f"Score : {score}")

        if score > best_score:
            best_score = score
            best_column = col

    print("\n" + "=" * 60)
    print(f"✅ Recommended Merge Key : {best_column}")
    print("=" * 60)

    # Let user choose
    print("\nDo you want to use the recommended merge key?")
    choice = input("Enter (Y/N): ").strip().upper()

    if choice == "Y":
        return best_column

    while True:
        user_key = input("\nEnter merge column name: ").strip()

        if user_key in common_columns:
            return user_key

        print("❌ Invalid column. Please choose from the common columns.")


def recommend_join_key(df1, df2):
    """
    Recommend join key.
    (Same logic as merge recommendation)
    """

    common_columns = list(set(df1.columns).intersection(df2.columns))

    if not common_columns:
        print("\n❌ No common columns found.")
        return None

    print("\n" + "=" * 60)
    print("         JOIN KEY RECOMMENDATION")
    print("=" * 60)

    best_column = None
    best_score = -1

    for col in common_columns:

        unique1 = df1[col].nunique()
        unique2 = df2[col].nunique()

        missing1 = df1[col].isnull().sum()
        missing2 = df2[col].isnull().sum()

        score = (unique1 + unique2) - (missing1 + missing2)

        if score > best_score:
            best_score = score
            best_column = col

    print(f"\n✅ Recommended Join Key : {best_column}")

    choice = input("\nUse recommended key? (Y/N): ").strip().upper()

    if choice == "Y":
        return best_column

    while True:

        user_key = input("Enter join column: ").strip()

        if user_key in common_columns:
            return user_key

        print("❌ Invalid column.")