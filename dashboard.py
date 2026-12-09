import streamlit as st
import pandas as pd

from visualization import (
    plot_attack_distribution,
    plot_attack_pie
)

st.set_page_config(
    page_title="Cyber Threat Analytics",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ Visual Analysis in Threat Detection System")

st.caption(
    "Cyber Security | Machine Learning Dataset | Visual Analytics"
)

st.sidebar.title("Control Panel")

st.sidebar.info(
    "Upload a network traffic CSV dataset "
    "to analyze traffic categories."
)

st.sidebar.markdown(
    "**Project Maintainer:**\n\n"
    "Kankala Pranay Chandra"
)

file = st.file_uploader(
    "Upload Network Traffic Dataset",
    type=["csv"]
)

if file is not None:

    try:
        df = pd.read_csv(file)
        df.columns = df.columns.str.strip()
    except Exception as e:
        st.error(f"Unable to read dataset: {e}")
        st.stop()

    if df.empty:
        st.warning("The dataset is empty.")
        st.stop()

    label_options = [
        col for col in df.columns
        if 1 < df[col].nunique() <= 30
    ]

    if not label_options:
        st.warning("No suitable category column found.")
        st.stop()

    default_index = (
        label_options.index("Label")
        if "Label" in label_options else 0
    )

    label = st.sidebar.selectbox(
        "Select Threat Label Column",
        label_options,
        index=default_index
    )

    df["Category"] = (
        df[label].fillna("Unknown").astype(str)
    )

    categories = sorted(
        df["Category"].unique()
    )

    selected = st.sidebar.multiselect(
        "Filter Traffic Categories",
        categories,
        default=categories
    )

    filtered = df[
        df["Category"].isin(selected)
    ]

    if filtered.empty:
        st.warning("Select at least one category.")
        st.stop()

    stats = (
        filtered["Category"]
        .value_counts()
        .rename_axis("Category")
        .reset_index(name="Count")
    )

    stats["Percentage"] = (
        stats["Count"] / len(filtered) * 100
    ).round(2)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Records",
        f"{len(filtered):,}"
    )

    col2.metric(
        "Dataset Columns",
        len(df.columns) - 1
    )

    col3.metric(
        "Traffic Classes",
        len(stats)
    )

    col4.metric(
        "Largest Class Share",
        f"{stats['Percentage'].max():.1f}%"
    )

    st.divider()

    left, right = st.columns(2)

    with left:
        st.plotly_chart(
            plot_attack_distribution(stats),
            use_container_width=True
        )

    with right:
        st.plotly_chart(
            plot_attack_pie(stats),
            use_container_width=True
        )

    st.subheader("Threat Statistics")

    st.dataframe(
        stats,
        use_container_width=True,
        hide_index=True
    )

    with st.expander("View Dataset"):
        st.dataframe(filtered.head(100))

    st.download_button(
        label="Download Analysis Report",
        data=stats.to_csv(index=False),
        file_name="threat_analysis_report.csv",
        mime="text/csv"
    )

    st.success("Dataset analysis completed.")

else:
    st.info("Please upload a CSV dataset.")

st.divider()

st.caption(
    "Visual Threat Analytics | Based on IDS-ML research"
)
