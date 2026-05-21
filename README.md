# Sales Analytics Dashboard

## Overview

This project is an interactive sales analytics dashboard built using Python, Pandas, and Streamlit.

The dashboard analyzes sales data and provides key business insights such as total sales, profit, orders, customers, profit margin, monthly sales trends, category performance, regional sales, and top-selling products.

## Dashboard Preview

![Dashboard Preview](assets/dashboard_screenshot.png)

## Features

- Interactive sidebar filters for region and category
- KPI cards for total sales, profit, orders, customers, and profit margin
- Monthly sales trend chart
- Sales by category chart
- Sales by region chart
- Top products by sales chart
- Business insights summary
- Filtered sales data table

## Tech Stack

- Python
- Pandas
- Streamlit

## Dataset

The project uses a sample sales dataset with the following columns:

- Order_ID
- Order_Date
- Customer
- Product
- Category
- Region
- Quantity
- Sales
- Profit

## Key Metrics

The dashboard calculates:

- Total Sales
- Total Profit
- Total Orders
- Total Customers
- Profit Margin

## How to Run

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the Streamlit app:

```bash
streamlit run app.py
```

Or:

```bash
python -m streamlit run app.py
```

## Project Structure

```text
sales-analytics-dashboard/
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
└── data/
    └── sales_data.csv
```

## Business Insights From Sample Data

- Technology is the best-performing category.
- East is the best-performing region.
- Laptop is the top-selling product.
- Overall profit margin is 18.18%.

## What I Learned

- How to load CSV data using Pandas
- How to clean and transform date columns
- How to calculate business KPIs
- How to group and aggregate data
- How to build an interactive dashboard with Streamlit
- How to add filters and dynamic charts to a data application

## Conclusion

This project demonstrates how Python and Streamlit can be used to turn raw sales data into an interactive business analytics dashboard.
