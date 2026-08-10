import streamlit as st
import pandas as pd
import os
from datetime import datetime


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Smart DataFrame Automation",
    page_icon="📊",
    layout="wide"
)


# =========================================================
# SESSION STATE
# =========================================================

if "df1" not in st.session_state:
    st.session_state.df1 = None

if "df2" not in st.session_state:
    st.session_state.df2 = None

if "result_df" not in st.session_state:
    st.session_state.result_df = None


# =========================================================
# HELPER FUNCTIONS
# =========================================================

def read_uploaded_file(uploaded_file):

    try:

        if uploaded_file.name.endswith(".csv"):
            return pd.read_csv(uploaded_file)

        elif uploaded_file.name.endswith((".xlsx", ".xls")):
            return pd.read_excel(uploaded_file)

        else:
            return None

    except Exception as e:

        st.error(f"Error reading file: {e}")
        return None


# =========================================================
# VALIDATION
# =========================================================

def validate_dataframes(df1, df2):

    common_columns = list(
        set(df1.columns).intersection(df2.columns)
    )

    duplicate_cols1 = list(
        df1.columns[df1.columns.duplicated()]
    )

    duplicate_cols2 = list(
        df2.columns[df2.columns.duplicated()]
    )

    return (
        common_columns,
        duplicate_cols1,
        duplicate_cols2
    )


# =========================================================
# KEY RECOMMENDATION
# =========================================================

def recommend_key(df1, df2):

    common_columns = list(
        set(df1.columns).intersection(df2.columns)
    )

    if not common_columns:
        return None, pd.DataFrame()

    recommendations = []

    for column in common_columns:

        unique1 = df1[column].nunique()
        unique2 = df2[column].nunique()

        missing1 = df1[column].isnull().sum()
        missing2 = df2[column].isnull().sum()

        score = (
            unique1
            + unique2
            - missing1
            - missing2
        )

        recommendations.append({

            "Column": column,

            "Dataset 1 Unique": unique1,

            "Dataset 2 Unique": unique2,

            "Dataset 1 Missing": missing1,

            "Dataset 2 Missing": missing2,

            "Score": score

        })

    recommendation_df = pd.DataFrame(
        recommendations
    ).sort_values(
        "Score",
        ascending=False
    )

    best_key = recommendation_df.iloc[0]["Column"]

    return best_key, recommendation_df


# =========================================================
# MERGE
# =========================================================

def perform_merge(df1, df2, key, merge_type):

    if merge_type == "Inner Merge":

        return pd.merge(
            df1,
            df2,
            on=key,
            how="inner"
        )

    elif merge_type == "Left Merge":

        return pd.merge(
            df1,
            df2,
            on=key,
            how="left"
        )

    elif merge_type == "Right Merge":

        return pd.merge(
            df1,
            df2,
            on=key,
            how="right"
        )

    elif merge_type == "Outer Merge":

        return pd.merge(
            df1,
            df2,
            on=key,
            how="outer"
        )

    elif merge_type == "Cross Merge":

        return pd.merge(
            df1,
            df2,
            how="cross"
        )


# =========================================================
# JOIN
# =========================================================

def perform_join(df1, df2, key, join_type):

    left_df = df1.set_index(key)

    right_df = df2.set_index(key)

    if join_type == "Left Join":

        result = left_df.join(
            right_df,
            how="left",
            lsuffix="_left",
            rsuffix="_right"
        )

    elif join_type == "Right Join":

        result = left_df.join(
            right_df,
            how="right",
            lsuffix="_left",
            rsuffix="_right"
        )

    elif join_type == "Inner Join":

        result = left_df.join(
            right_df,
            how="inner",
            lsuffix="_left",
            rsuffix="_right"
        )

    else:

        result = left_df.join(
            right_df,
            how="outer",
            lsuffix="_left",
            rsuffix="_right"
        )

    return result.reset_index()


# =========================================================
# REPORT GENERATOR
# =========================================================

def create_report(df):

    os.makedirs("reports", exist_ok=True)

    report_path = "reports/project_report.txt"

    with open(report_path, "w") as report:

        report.write("=" * 60 + "\n")
        report.write(
            "SMART DATA INTEGRATION REPORT\n"
        )
        report.write("=" * 60 + "\n\n")

        report.write(
            f"Generated On : {datetime.now()}\n\n"
        )

        report.write(
            "FINAL DATASET INFORMATION\n"
        )

        report.write("-" * 60 + "\n")

        report.write(
            f"Rows    : {df.shape[0]}\n"
        )

        report.write(
            f"Columns : {df.shape[1]}\n\n"
        )

        report.write(
            "COLUMN NAMES\n"
        )

        report.write("-" * 60 + "\n")

        for column in df.columns:

            report.write(
                f"{column}\n"
            )

        report.write(
            "\nDATA TYPES\n"
        )

        report.write("-" * 60 + "\n")

        report.write(
            str(df.dtypes)
        )

        report.write(
            "\n\nMISSING VALUES\n"
        )

        report.write("-" * 60 + "\n")

        report.write(
            str(df.isnull().sum())
        )

        report.write(
            "\n\nDUPLICATE ROWS\n"
        )

        report.write("-" * 60 + "\n")

        report.write(
            str(df.duplicated().sum())
        )

        report.write(
            "\n\nFIRST 5 ROWS\n"
        )

        report.write("-" * 60 + "\n")

        report.write(
            df.head().to_string()
        )

        report.write(
            "\n\nLAST 5 ROWS\n"
        )

        report.write("-" * 60 + "\n")

        report.write(
            df.tail().to_string()
        )

        report.write(
            "\n\n"
        )

        report.write("=" * 60 + "\n")
        report.write(
            "REPORT GENERATED SUCCESSFULLY\n"
        )
        report.write("=" * 60)

    return report_path


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("📊 Smart DataFrame")

st.sidebar.caption(
    "Data Integration Assistant"
)

st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "👀 Preview",
        "✅ Validation",
        "💡 Recommendations",
        "🔄 Merge",
        "🔗 Join",
        "📄 Report",
        "⬇️ Download"
    ]
)


# =========================================================
# HOME
# =========================================================

if page == "🏠 Home":

    st.title(
        "📊 Smart DataFrame Automation"
    )

    st.markdown(
        "### Intelligent Data Integration & Processing Tool"
    )

    st.write(
        "Upload your datasets and perform "
        "validation, key recommendation, "
        "merge, join and report generation."
    )

    st.divider()

    col1, col2 = st.columns(2)

    # Dataset 1

    with col1:

        st.subheader("📁 Dataset 1")

        file1 = st.file_uploader(
            "Upload CSV / Excel",
            type=["csv", "xlsx", "xls"],
            key="file1"
        )

        if file1:

            df1 = read_uploaded_file(file1)

            if df1 is not None:

                st.session_state.df1 = df1

                st.success(
                    "Dataset 1 loaded successfully!"
                )

    # Dataset 2

    with col2:

        st.subheader("📁 Dataset 2")

        file2 = st.file_uploader(
            "Upload CSV / Excel",
            type=["csv", "xlsx", "xls"],
            key="file2"
        )

        if file2:

            df2 = read_uploaded_file(file2)

            if df2 is not None:

                st.session_state.df2 = df2

                st.success(
                    "Dataset 2 loaded successfully!"
                )

    df1 = st.session_state.df1
    df2 = st.session_state.df2

    # Dataset 1 summary

    if df1 is not None:

        st.divider()

        st.subheader(
            "📊 Dataset 1 Overview"
        )

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Rows",
            df1.shape[0]
        )

        c2.metric(
            "Columns",
            df1.shape[1]
        )

        c3.metric(
            "Missing Values",
            int(df1.isnull().sum().sum())
        )

        c4.metric(
            "Duplicates",
            int(df1.duplicated().sum())
        )

    # Dataset 2 summary

    if df2 is not None:

        st.subheader(
            "📊 Dataset 2 Overview"
        )

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Rows",
            df2.shape[0]
        )

        c2.metric(
            "Columns",
            df2.shape[1]
        )

        c3.metric(
            "Missing Values",
            int(df2.isnull().sum().sum())
        )

        c4.metric(
            "Duplicates",
            int(df2.duplicated().sum())
        )


# =========================================================
# PREVIEW
# =========================================================

elif page == "👀 Preview":

    st.title("👀 Dataset Preview")

    df1 = st.session_state.df1
    df2 = st.session_state.df2

    if df1 is None and df2 is None:

        st.warning(
            "Please upload datasets from Home."
        )

    else:

        available = []

        if df1 is not None:
            available.append("Dataset 1")

        if df2 is not None:
            available.append("Dataset 2")

        selected = st.selectbox(
            "Select Dataset",
            available
        )

        df = (
            df1
            if selected == "Dataset 1"
            else df2
        )

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Rows",
            df.shape[0]
        )

        c2.metric(
            "Columns",
            df.shape[1]
        )

        c3.metric(
            "Duplicate Rows",
            int(df.duplicated().sum())
        )

        st.subheader("Column Names")

        st.write(
            list(df.columns)
        )

        st.subheader("Data Types")

        dtype_df = pd.DataFrame({

            "Column": df.columns,

            "Data Type":
                df.dtypes.astype(str).values

        })

        st.dataframe(
            dtype_df,
            use_container_width=True
        )

        st.subheader(
            "Missing Values"
        )

        missing_df = pd.DataFrame({

            "Column": df.columns,

            "Missing Values":
                df.isnull().sum().values

        })

        st.dataframe(
            missing_df,
            use_container_width=True
        )

        st.subheader(
            "First 5 Rows"
        )

        st.dataframe(
            df.head(),
            use_container_width=True
        )

        st.subheader(
            "Last 5 Rows"
        )

        st.dataframe(
            df.tail(),
            use_container_width=True
        )


# =========================================================
# VALIDATION
# =========================================================

elif page == "✅ Validation":

    st.title(
        "✅ Dataset Validation"
    )

    df1 = st.session_state.df1
    df2 = st.session_state.df2

    if df1 is None or df2 is None:

        st.warning(
            "Please upload both datasets from Home."
        )

    else:

        common, duplicate1, duplicate2 = (
            validate_dataframes(
                df1,
                df2
            )
        )

        st.subheader(
            "Dataset Status"
        )

        c1, c2 = st.columns(2)

        with c1:

            if df1.empty:
                st.error(
                    "Dataset 1 is empty."
                )
            else:
                st.success(
                    "Dataset 1 loaded successfully."
                )

        with c2:

            if df2.empty:
                st.error(
                    "Dataset 2 is empty."
                )
            else:
                st.success(
                    "Dataset 2 loaded successfully."
                )

        st.subheader(
            "Duplicate Column Names"
        )

        c1, c2 = st.columns(2)

        with c1:

            if duplicate1:

                st.warning(
                    f"Dataset 1: {duplicate1}"
                )

            else:

                st.success(
                    "Dataset 1: No duplicate columns."
                )

        with c2:

            if duplicate2:

                st.warning(
                    f"Dataset 2: {duplicate2}"
                )

            else:

                st.success(
                    "Dataset 2: No duplicate columns."
                )

        st.subheader(
            "Common Columns"
        )

        if common:

            st.dataframe(
                pd.DataFrame(
                    common,
                    columns=["Common Column"]
                ),
                use_container_width=True
            )

        else:

            st.error(
                "No common columns found."
            )


# =========================================================
# RECOMMENDATIONS
# =========================================================

elif page == "💡 Recommendations":

    st.title(
        "💡 Integration Key Recommendation"
    )

    df1 = st.session_state.df1
    df2 = st.session_state.df2

    if df1 is None or df2 is None:

        st.warning(
            "Please upload both datasets from Home."
        )

    else:

        best_key, recommendation_df = (
            recommend_key(
                df1,
                df2
            )
        )

        if best_key is None:

            st.error(
                "No common columns found."
            )

        else:

            st.success(
                f"⭐ Recommended Key: **{best_key}**"
            )

            st.dataframe(
                recommendation_df,
                use_container_width=True
            )


# =========================================================
# MERGE
# =========================================================

elif page == "🔄 Merge":

    st.title(
        "🔄 Merge Datasets"
    )

    df1 = st.session_state.df1
    df2 = st.session_state.df2

    if df1 is None or df2 is None:

        st.warning(
            "Please upload both datasets from Home."
        )

    else:

        common = list(
            set(df1.columns)
            .intersection(df2.columns)
        )

        if not common:

            st.error(
                "No common columns available."
            )

        else:

            best_key, recommendation_df = (
                recommend_key(
                    df1,
                    df2
                )
            )

            st.info(
                f"Recommended Key: **{best_key}**"
            )

            key = st.selectbox(
                "Select Merge Key",
                common
            )

            merge_type = st.selectbox(
                "Select Merge Type",
                [
                    "Inner Merge",
                    "Left Merge",
                    "Right Merge",
                    "Outer Merge",
                    "Cross Merge"
                ]
            )

            if st.button(
                "🔄 Perform Merge"
            ):

                try:

                    result = perform_merge(
                        df1,
                        df2,
                        key,
                        merge_type
                    )

                    st.session_state.result_df = (
                        result
                    )

                    st.success(
                        "Merge completed successfully!"
                    )

                    c1, c2, c3 = st.columns(3)

                    c1.metric(
                        "Rows",
                        result.shape[0]
                    )

                    c2.metric(
                        "Columns",
                        result.shape[1]
                    )

                    c3.metric(
                        "Missing Values",
                        int(
                            result.isnull()
                            .sum()
                            .sum()
                        )
                    )

                    st.subheader(
                        "Merged Dataset"
                    )

                    st.dataframe(
                        result.head(20),
                        use_container_width=True
                    )

                except Exception as e:

                    st.error(
                        f"Merge failed: {e}"
                    )


# =========================================================
# JOIN
# =========================================================

elif page == "🔗 Join":

    st.title(
        "🔗 Join Datasets"
    )

    df1 = st.session_state.df1
    df2 = st.session_state.df2

    if df1 is None or df2 is None:

        st.warning(
            "Please upload both datasets from Home."
        )

    else:

        common = list(
            set(df1.columns)
            .intersection(df2.columns)
        )

        if not common:

            st.error(
                "No common columns available."
            )

        else:

            best_key, recommendation_df = (
                recommend_key(
                    df1,
                    df2
                )
            )

            st.info(
                f"Recommended Key: **{best_key}**"
            )

            key = st.selectbox(
                "Select Join Key",
                common
            )

            join_type = st.selectbox(
                "Select Join Type",
                [
                    "Left Join",
                    "Right Join",
                    "Inner Join",
                    "Outer Join"
                ]
            )

            if st.button(
                "🔗 Perform Join"
            ):

                try:

                    result = perform_join(
                        df1,
                        df2,
                        key,
                        join_type
                    )

                    st.session_state.result_df = (
                        result
                    )

                    st.success(
                        "Join completed successfully!"
                    )

                    c1, c2, c3 = st.columns(3)

                    c1.metric(
                        "Rows",
                        result.shape[0]
                    )

                    c2.metric(
                        "Columns",
                        result.shape[1]
                    )

                    c3.metric(
                        "Missing Values",
                        int(
                            result.isnull()
                            .sum()
                            .sum()
                        )
                    )

                    st.dataframe(
                        result.head(20),
                        use_container_width=True
                    )

                except Exception as e:

                    st.error(
                        f"Join failed: {e}"
                    )


# =========================================================
# REPORT
# =========================================================

elif page == "📄 Report":

    st.title(
        "📄 Generate Report"
    )

    result_df = (
        st.session_state.result_df
    )

    if result_df is None:

        st.warning(
            "Perform a Merge or Join first."
        )

    else:

        st.write(
            f"Processed Dataset: "
            f"**{result_df.shape[0]} rows × "
            f"{result_df.shape[1]} columns**"
        )

        if st.button(
            "📄 Generate Report"
        ):

            try:

                path = create_report(
                    result_df
                )

                st.success(
                    "Report generated successfully!"
                )

                with open(
                    path,
                    "rb"
                ) as file:

                    st.download_button(
                        "⬇️ Download Report",
                        data=file,
                        file_name="project_report.txt",
                        mime="text/plain"
                    )

            except Exception as e:

                st.error(
                    f"Report generation failed: {e}"
                )


# =========================================================
# DOWNLOAD
# =========================================================

elif page == "⬇️ Download":

    st.title(
        "⬇️ Download Processed Dataset"
    )

    result_df = (
        st.session_state.result_df
    )

    if result_df is None:

        st.warning(
            "No processed dataset available."
        )

    else:

        st.subheader(
            "Processed Dataset"
        )

        st.dataframe(
            result_df.head(20),
            use_container_width=True
        )

        csv_data = (
            result_df
            .to_csv(index=False)
            .encode("utf-8")
        )

        st.download_button(
            label="⬇️ Download CSV",
            data=csv_data,
            file_name="processed_dataset.csv",
            mime="text/csv"
        )