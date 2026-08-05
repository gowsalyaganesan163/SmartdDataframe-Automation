"""
=========================================================
Save Manager Module
---------------------------------------------------------
Purpose:
    Save the processed dataset as CSV or Excel
=========================================================
"""

import os


def save_output(result_df):
    """
    Save merged/joined dataset.
    """

    if result_df is None:
        print("\nNo dataset available to save.")
        return

    # Create output folder
    os.makedirs("output", exist_ok=True)

    print("\n" + "=" * 60)
    print("             SAVE OUTPUT FILE")
    print("=" * 60)

    print("""
1. Save as CSV
2. Save as Excel
""")

    while True:

        try:

            choice = int(input("Enter your choice : "))

            if choice not in [1, 2]:
                print("Invalid Choice.")
                continue

            break

        except ValueError:
            print("Please enter numbers only.")

    file_name = input("\nEnter file name (without extension): ").strip()

    try:

        if choice == 1:

            path = f"output/{file_name}.csv"

            result_df.to_csv(path, index=False)

        else:

            path = f"output/{file_name}.xlsx"

            result_df.to_excel(path, index=False)

        print("\n" + "=" * 60)
        print("FILE SAVED SUCCESSFULLY")
        print("=" * 60)
        print(f"Location : {path}")

    except Exception as e:

        print("\nError while saving file.")
        print(e)