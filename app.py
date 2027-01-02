import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

# Configure the dashboard layout
st.set_page_config(
    page_title="Retail Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("Retail Sales Analytics Dashboard")
st.caption("Sales performance analysis | 2026")


# Cache the dataset to avoid reloading it on every interaction
@st.cache_data
def load_data():
    df = pd.read_csv(
        "data/sales_large.csv",
        parse_dates=["Date"]
    )

    df["Revenue"] = df["Unit_Price"] * df["Quantity"]
    df["Total_Cost"] = df["Unit_Cost"] * df["Quantity"]
    df["Profit"] = df["Revenue"] - df["Total_Cost"]
    df["Year_Month"] = df["Date"].dt.to_period("M")

    return df


df = load_data()



# Sidebar filters
st.sidebar.header("Filter Sales Data")

selected_regions = st.sidebar.multiselect(
    "Select regions",
    options=sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique())
)

selected_categories = st.sidebar.multiselect(
    "Select categories",
    options=sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)

min_date = df["Date"].min().date()
max_date = df["Date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Wait until both dates have been selected
if len(selected_dates) != 2:
    st.info("Please select a start and end date.")
    st.stop()

start_date, end_date = selected_dates

# Apply the selected filters
filtered_df = df[
    (df["Region"].isin(selected_regions)) &
    (df["Category"].isin(selected_categories)) &
    (df["Date"].dt.date >= start_date) &
    (df["Date"].dt.date <= end_date)
].copy()

# Handle filters that return no transactions
if filtered_df.empty:
    st.warning("No transactions match the selected filters.")
    st.stop()
    
    
    
    
# Calculate KPIs using the filtered transactions
total_revenue = filtered_df["Revenue"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order_ID"].nunique()

profit_margin = (
    total_profit / total_revenue * 100
    if total_revenue > 0 else 0
)

# Display the main KPIs in four columns
st.subheader("Sales Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Revenue", f"£{total_revenue:,.2f}")
col2.metric("Gross Profit", f"£{total_profit:,.2f}")
col3.metric("Total Orders", f"{total_orders:,}")
col4.metric("Profit Margin", f"{profit_margin:.2f}%")

st.divider()



# Monthly revenue trend
st.subheader("Monthly Revenue Trends")

monthly_revenue = (
    filtered_df.groupby("Year_Month")["Revenue"]
    .sum()
    .reset_index()
    .sort_values("Year_Month")
)

fig, ax = plt.subplots(figsize=(12, 4))

ax.plot(
    monthly_revenue["Year_Month"].astype(str),
    monthly_revenue["Revenue"],
    marker="o",
    color="royalblue"
)

ax.set_xlabel("Month")
ax.set_ylabel("Revenue (£)")
ax.tick_params(axis="x", rotation=45)
ax.grid(alpha=0.3)

fig.tight_layout()
st.pyplot(fig)
plt.close(fig)





# Display product and regional performance side by side
left_col, right_col = st.columns(2)

with left_col:
    st.subheader("Revenue by Product")

    product_revenue = (
        filtered_df.groupby("Product")["Revenue"]
        .sum()
        .reset_index()
        .sort_values("Revenue", ascending=False)
    )

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.bar(
        product_revenue["Product"],
        product_revenue["Revenue"],
        color="steelblue"
    )

    ax.set_ylabel("Revenue (£)")
    ax.tick_params(axis="x", rotation=45)

    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)


with right_col:
    st.subheader("Profit by Region")

    region_profit = (
        filtered_df.groupby("Region")["Profit"]
        .sum()
        .reset_index()
        .sort_values("Profit")
    )

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.barh(
        region_profit["Region"],
        region_profit["Profit"],
        color="seagreen"
    )

    ax.set_xlabel("Profit (£)")

    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)
    
# Revenue contribution by category
st.subheader("Revenue Contribution by Category")

category_revenue = (
    filtered_df.groupby("Category")["Revenue"]
    .sum()
    .reset_index()
)

fig, ax = plt.subplots(figsize=(6, 4))

ax.pie(
    category_revenue["Revenue"],
    labels=category_revenue["Category"],
    autopct="%1.1f%%",
    startangle=90
)

fig.tight_layout()
st.pyplot(fig)
plt.close(fig)








# Display the transactions matching the selected filters
st.divider()
st.subheader("Sales Transactions")

st.write(f"Showing {len(filtered_df):,} transactions")

display_df = filtered_df.drop(columns=["Year_Month"])

st.dataframe(
    display_df,
    hide_index=True
)

# Allow users to export the filtered data
csv_data = display_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Sales Data",
    data=csv_data,
    file_name="filtered_sales.csv",
    mime="text/csv"
)

st.caption("Built with Python, Pandas, Matplotlib and Streamlit.")