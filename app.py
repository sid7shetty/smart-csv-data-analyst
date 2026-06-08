import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(
    page_title="Smart CSV Data Analyst",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Smart CSV Data Analyst")
st.write(
    "Upload any CSV file and get instant data analysis, visualizations, missing value checks, "
    "summary statistics, and basic insights. Because manually staring at CSV files is how humanity punishes itself."
)


def load_csv(uploaded_file):
    try:
        df = pd.read_csv(uploaded_file)
        return df
    except Exception as e:
        st.error(f"Error loading CSV file: {e}")
        return None


def get_column_types(df):
    numeric_cols = df.select_dtypes(include=np.number).columns.tolist()
    categorical_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()
    datetime_cols = df.select_dtypes(include=["datetime64"]).columns.tolist()

    return numeric_cols, categorical_cols, datetime_cols


def generate_basic_insights(df, numeric_cols, categorical_cols):
    insights = []

    rows, cols = df.shape
    insights.append(f"The dataset contains {rows} rows and {cols} columns.")

    total_missing = df.isnull().sum().sum()
    if total_missing > 0:
        insights.append(f"There are {total_missing} missing values in the dataset.")
    else:
        insights.append("There are no missing values in the dataset.")

    if numeric_cols:
        highest_variance_col = df[numeric_cols].var().sort_values(ascending=False).index[0]
        insights.append(f"The numeric column with the highest variance is '{highest_variance_col}'.")

    if categorical_cols:
        most_unique_col = df[categorical_cols].nunique().sort_values(ascending=False).index[0]
        insights.append(f"The categorical column with the most unique values is '{most_unique_col}'.")

    duplicate_count = df.duplicated().sum()
    if duplicate_count > 0:
        insights.append(f"The dataset contains {duplicate_count} duplicate rows.")
    else:
        insights.append("The dataset has no duplicate rows.")

    return insights


def clean_data(df):
    cleaned_df = df.copy()

    cleaned_df = cleaned_df.drop_duplicates()

    for column in cleaned_df.columns:
        if cleaned_df[column].dtype in ["int64", "float64"]:
            cleaned_df[column] = cleaned_df[column].fillna(cleaned_df[column].median())
        else:
            cleaned_df[column] = cleaned_df[column].fillna("Unknown")

    return cleaned_df


uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file:
    df = load_csv(uploaded_file)

    if df is not None:
        st.subheader("📄 Dataset Preview")
        st.dataframe(df.head(20), use_container_width=True)

        rows, columns = df.shape
        missing_values = df.isnull().sum().sum()
        duplicate_rows = df.duplicated().sum()

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Rows", rows)
        col2.metric("Columns", columns)
        col3.metric("Missing Values", missing_values)
        col4.metric("Duplicate Rows", duplicate_rows)

        numeric_cols, categorical_cols, datetime_cols = get_column_types(df)

        st.markdown("---")

        st.subheader("🧠 Column Type Detection")

        type_col1, type_col2 = st.columns(2)

        with type_col1:
            st.write("### Numeric Columns")
            if numeric_cols:
                st.write(numeric_cols)
            else:
                st.info("No numeric columns found.")

        with type_col2:
            st.write("### Categorical Columns")
            if categorical_cols:
                st.write(categorical_cols)
            else:
                st.info("No categorical columns found.")

        st.markdown("---")

        st.subheader("📌 Basic Dataset Information")

        info_df = pd.DataFrame({
            "Column": df.columns,
            "Data Type": df.dtypes.astype(str),
            "Missing Values": df.isnull().sum().values,
            "Unique Values": df.nunique().values
        })

        st.dataframe(info_df, use_container_width=True)

        st.markdown("---")

        st.subheader("📈 Summary Statistics")

        if numeric_cols:
            st.dataframe(df[numeric_cols].describe(), use_container_width=True)
        else:
            st.info("No numeric columns available for summary statistics.")

        st.markdown("---")

        st.subheader("📊 Automatic Visualizations")

        chart_col1, chart_col2 = st.columns(2)

        with chart_col1:
            st.write("### Numeric Distribution")

            if numeric_cols:
                selected_numeric_col = st.selectbox(
                    "Select numeric column",
                    numeric_cols
                )

                fig1, ax1 = plt.subplots(figsize=(4, 2.5))
                ax1.hist(df[selected_numeric_col].dropna(), bins=20)
                ax1.set_title(f"Distribution of {selected_numeric_col}", fontsize=10)
                ax1.set_xlabel(selected_numeric_col, fontsize=8)
                ax1.set_ylabel("Frequency", fontsize=8)
                ax1.tick_params(axis="x", labelsize=7)
                ax1.tick_params(axis="y", labelsize=7)
                plt.tight_layout()

                st.pyplot(fig1, use_container_width=False)
            else:
                st.info("No numeric columns available for histogram.")

        with chart_col2:
            st.write("### Categorical Count")

            if categorical_cols:
                selected_categorical_col = st.selectbox(
                    "Select categorical column",
                    categorical_cols
                )

                category_counts = df[selected_categorical_col].value_counts().head(10)

                fig2, ax2 = plt.subplots(figsize=(4, 2.5))
                ax2.bar(category_counts.index.astype(str), category_counts.values)
                ax2.set_title(f"Top values in {selected_categorical_col}", fontsize=10)
                ax2.set_xlabel(selected_categorical_col, fontsize=8)
                ax2.set_ylabel("Count", fontsize=8)
                ax2.tick_params(axis="x", rotation=45, labelsize=7)
                ax2.tick_params(axis="y", labelsize=7)
                plt.tight_layout()

                st.pyplot(fig2, use_container_width=False)
            else:
                st.info("No categorical columns available for bar chart.")

        st.markdown("---")

        st.subheader("🔗 Correlation Analysis")

        if len(numeric_cols) >= 2:
            correlation_matrix = df[numeric_cols].corr()

            fig3, ax3 = plt.subplots(figsize=(5, 3))
            cax = ax3.matshow(correlation_matrix)
            fig3.colorbar(cax)

            ax3.set_xticks(range(len(correlation_matrix.columns)))
            ax3.set_yticks(range(len(correlation_matrix.columns)))
            ax3.set_xticklabels(correlation_matrix.columns, rotation=45, ha="left", fontsize=7)
            ax3.set_yticklabels(correlation_matrix.columns, fontsize=7)

            ax3.set_title("Correlation Heatmap", fontsize=10, pad=20)

            plt.tight_layout()
            st.pyplot(fig3, use_container_width=False)

            st.dataframe(correlation_matrix, use_container_width=True)
        else:
            st.info("Need at least two numeric columns for correlation analysis.")

        st.markdown("---")

        st.subheader("💡 Auto Insights")

        insights = generate_basic_insights(df, numeric_cols, categorical_cols)

        for insight in insights:
            st.write(f"- {insight}")

        st.markdown("---")

        st.subheader("🧹 Clean and Download Data")

        cleaned_df = clean_data(df)

        st.write("The cleaned dataset removes duplicates and fills missing values.")

        st.dataframe(cleaned_df.head(20), use_container_width=True)

        csv = cleaned_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Cleaned CSV",
            data=csv,
            file_name="cleaned_data.csv",
            mime="text/csv"
        )

else:
    st.info("Upload a CSV file or use the sample_data.csv file.")