"""
=========================================================
 SMART DATA INTEGRATION ASSISTANT
---------------------------------------------------------
 Developed By : Gowsalya G
 Description  : Terminal-Based ETL Automation Tool
=========================================================
"""

import os

# Import project modules
from file_handler import load_files
from preview import preview_dataset
from validator import validate_datasets
from recommender import recommend_merge_key, recommend_join_key
from merge_engine import merge_datasets
from join_engine import join_datasets
from report_generator import generate_report
from save_manager import save_output


# -------------------- Helper Function --------------------

def clear_screen():
    """Clear terminal screen"""
    os.system("cls" if os.name == "nt" else "clear")


# -------------------- Main Menu --------------------

def display_menu():
    print("=" * 60)
    print("      SMART DATA INTEGRATION ASSISTANT")
    print("=" * 60)
    print("1. Load CSV / Excel Files")
    print("2. Preview Datasets")
    print("3. Validate Datasets")
    print("4. Merge Datasets")
    print("5. Join Datasets")
    print("6. Generate Report")
    print("7. Save Output")
    print("8. Exit")
    print("=" * 60)


# -------------------- Main Function --------------------

def main():

    df1 = None
    df2 = None
    result_df = None

    while True:

        clear_screen()
        display_menu()

        try:
            choice = int(input("Enter your choice : "))

        except ValueError:
            print("\nInvalid Input! Enter numbers only.")
            input("\nPress Enter to continue...")
            continue

        # ---------------- Load Files ----------------

        if choice == 1:

            df1, df2 = load_files()

            input("\nPress Enter to continue...")

        # ---------------- Preview ----------------

        elif choice == 2:

            if df1 is None or df2 is None:
                print("\nLoad files first.")

            else:
                print("\nDataset 1")
                preview_dataset(df1)

                print("\nDataset 2")
                preview_dataset(df2)

            input("\nPress Enter to continue...")

        # ---------------- Validation ----------------

        elif choice == 3:

            if df1 is None or df2 is None:
                print("\nLoad files first.")

            else:
                validate_datasets(df1, df2)

            input("\nPress Enter to continue...")

        # ---------------- Merge ----------------

        elif choice == 4:

            if df1 is None or df2 is None:
                print("\nLoad files first.")

            else:

                key = recommend_merge_key(df1, df2)

                result_df = merge_datasets(df1, df2, key)

            input("\nPress Enter to continue...")

        # ---------------- Join ----------------

        elif choice == 5:

            if df1 is None or df2 is None:
                print("\nLoad files first.")

            else:

                key = recommend_join_key(df1, df2)

                result_df = join_datasets(df1, df2, key)

            input("\nPress Enter to continue...")

        # ---------------- Report ----------------

        elif choice == 6:

            if result_df is None:
                print("\nNo processed dataset available.")

            else:
                generate_report(result_df)

            input("\nPress Enter to continue...")

        # ---------------- Save ----------------

        elif choice == 7:

            if result_df is None:
                print("\nNothing to save.")

            else:
                save_output(result_df)

            input("\nPress Enter to continue...")

        # ---------------- Exit ----------------

        elif choice == 8:

            print("\nThank you for using Smart Data Integration Assistant.")
            break

        else:

            print("\nInvalid Choice.")

            input("\nPress Enter to continue...")


# -------------------- Driver --------------------

if __name__ == "__main__":
    main()
