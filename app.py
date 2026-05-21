import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Sales Analytics Dashboard")
st.write(
    "An interactive dashboard for analyzing sales performance, profit, customers, products, categories, and regions."
)

df = pd.read_csv("data/sales_data.csv")

df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Year"] = df["Order_Date"].dt.year
df["Month"] = df["Order_Date"].dt.month
df["Month_Name"] = df["Order_Date"].dt.month_name()

st.sidebar.header("Filters")

selected_regions = st.sidebar.multiselect(
    "Select Region",
    options=sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique())
)

selected_categories = st.sidebar.multiselect(
    "Select Category",
    options=sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)

filtered_df = df[
    (df["Region"].isin(selected_regions)) &
    (df["Category"].isin(selected_categories))
]

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order_ID"].nunique()
total_customers = filtered_df["Customer"].nunique()

if total_sales > 0:
    profit_margin = (total_profit / total_sales) * 100
else:
    profit_margin = 0

st.subheader("Key Metrics")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Sales", f"₹{total_sales:,.0f}")
col2.metric("Total Profit", f"₹{total_profit:,.0f}")
col3.metric("Total Orders", total_orders)
col4.metric("Total Customers", total_customers)
col5.metric("Profit Margin", f"{profit_margin:.2f}%")

monthly_sales = (
    filtered_df.groupby(["Month", "Month_Name"])["Sales"]
    .sum()
    .reset_index()
    .sort_values("Month")
)

category_sales = (
    filtered_df.groupby("Category")["Sales"]
    .sum()
    .reset_index()
    .sort_values("Sales", ascending=False)
)

region_sales = (
    filtered_df.groupby("Region")["Sales"]
    .sum()
    .reset_index()
    .sort_values("Sales", ascending=False)
)

top_products = (
    filtered_df.groupby("Product")["Sales"]
    .sum()
    .reset_index()
    .sort_values("Sales", ascending=False)
)

st.divider()

chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.subheader("Monthly Sales Trend")

    monthly_sales_display = monthly_sales.copy()
    monthly_sales_display["Month_Label"] = (
    monthly_sales_display["Month"].astype(str) + " - " + monthly_sales_display["Month_Name"]
)

    st.line_chart(
    data=monthly_sales_display,
    x="Month_Label",
    y="Sales"
)

with chart_col2:
    st.subheader("Sales by Category")
    st.bar_chart(
        data=category_sales,
        x="Category",
        y="Sales"
    )

chart_col3, chart_col4 = st.columns(2)

with chart_col3:
    st.subheader("Sales by Region")
    st.bar_chart(
        data=region_sales,
        x="Region",
        y="Sales"
    )

with chart_col4:
    st.subheader("Top Products by Sales")
    st.bar_chart(
        data=top_products,
        x="Product",
        y="Sales"
    )

st.divider()

st.subheader("Business Insights")

if not filtered_df.empty:
    best_category = category_sales.iloc[0]["Category"]
    best_region = region_sales.iloc[0]["Region"]
    best_product = top_products.iloc[0]["Product"]

    st.write(f"- **Best-performing category:** {best_category}")
    st.write(f"- **Best-performing region:** {best_region}")
    st.write(f"- **Top-selling product:** {best_product}")
    st.write(f"- **Overall profit margin:** {profit_margin:.2f}%")
else:
    st.warning("No data available for the selected filters.")

st.divider()

st.subheader("Filtered Sales Data")

display_df = filtered_df.copy()
display_df["Order_Date"] = display_df["Order_Date"].dt.date

st.dataframe(display_df, use_container_width=True)