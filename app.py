
import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="VoltMart Customer Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load customer data
@st.cache_data
def load_data():
    return pd.read_csv("data/segmented_customers.csv")

df = load_data()

# Segment names
segment_names = {
    0: "Champions",
    1: "At-Risk / Low-Value",
    2: "New or Promising",
    3: "Regular Customers"
}

df["Segment"] = df["Cluster"].map(segment_names)

# Dashboard title
st.title("📊 VoltMart Customer Segmentation Dashboard")
st.write("Explore customer purchasing behavior using RFM analysis and K-Means clustering.")

# Sidebar filter
st.sidebar.header("Filter Customers")

available_segments = sorted(df["Segment"].dropna().unique())

selected_segments = st.sidebar.multiselect(
    "Select customer segments:",
    options=available_segments,
    default=available_segments
)

# Filter data
filtered_df = df[df["Segment"].isin(selected_segments)]

# Summary metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Customers", len(filtered_df))
col2.metric("Selected Segments", len(selected_segments))
col3.metric("Average Monetary Value", f"{filtered_df['Monetary'].mean():,.2f}" if not filtered_df.empty else "N/A")

# Create tabs
tab1, tab2, tab3 = st.tabs([
    "RFM Heatmap",
    "Cluster Distribution",
    "Segment Filter"
])

# Tab 1: RFM Heatmap
with tab1:
    st.subheader("Average RFM Scores by Segment")

    if not filtered_df.empty:
        heatmap_data = filtered_df.groupby("Segment")[
            ["R_score", "F_score", "M_score"]
        ].mean().round(2)

        fig_heatmap = px.imshow(
            heatmap_data,
            text_auto=True,
            aspect="auto",
            color_continuous_scale="RdYlGn",
            labels=dict(
                x="RFM Score",
                y="Customer Segment",
                color="Average Score"
            )
        )

        st.plotly_chart(fig_heatmap, use_container_width=True)
    else:
        st.warning("Please select at least one segment.")

# Tab 2: Cluster Distribution
with tab2:
    st.subheader("Customer Distribution by Segment")

    if not filtered_df.empty:
        distribution = (
            filtered_df["Segment"]
            .value_counts()
            .reset_index()
        )
        distribution.columns = ["Segment", "Customers"]

        fig_pie = px.pie(
            distribution,
            names="Segment",
            values="Customers",
            title="Customer Segment Distribution",
            hole=0.35
        )

        st.plotly_chart(fig_pie, use_container_width=True)
    else:
        st.warning("Please select at least one segment.")

# Tab 3: Segment Filter
with tab3:
    st.subheader("Filtered Customer Records")

    st.write(f"Showing {len(filtered_df)} customers.")

    if not filtered_df.empty:
        st.dataframe(
            filtered_df[
                [
                    "CustomerID",
                    "Recency",
                    "Frequency",
                    "Monetary",
                    "R_score",
                    "F_score",
                    "M_score",
                    "Segment"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )
    else:
        st.warning("Please select at least one segment.")
