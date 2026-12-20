# Amarnath Pohanerkar
# Date - 12-14-2026
#Interactive Bar Chart for Sales Data

# Import required libraries
import pandas as pd
import plotly.express as px


# Step 1: Read dataset through CSV file.
df = pd.read_csv("product_sales_dataset.csv")

# Step 2: Display dataset
print("Product Sales Dataset:")
print(df)

# Step 3: Create Vertical Bar Chart
fig_vertical = px.bar(
    df,
    x='Product',
    y='Sales',
    color='Category',
    hover_data=['Category', 'Region', 'Sales'],
    title='Product Sales Analysis - Vertical Bar Chart',
    labels={
        'Product': 'Product Name',
        'Sales': 'Number of Sales',
        'Category': 'Product Category',
        'Region': 'Sales Region'
    },
    text='Sales'
)

# Display sales values on bars
fig_vertical.update_traces(textposition='outside')

# Customize layout
fig_vertical.update_layout(
    xaxis_title='Products',
    yaxis_title='Sales Count',
    template='plotly_white'
)

fig_vertical.show()


# Step 4: Create Horizontal Bar Chart
fig_horizontal = px.bar(
    df,
    x='Sales',
    y='Product',
    color='Category',
    orientation='h',
    hover_data=['Category', 'Region', 'Sales'],
    title='Product Sales Analysis - Horizontal Bar Chart',
    labels={
        'Product': 'Product Name',
        'Sales': 'Number of Sales',
        'Category': 'Product Category',
        'Region': 'Sales Region'
    },
    text='Sales'
)

# Display sales values on bars
fig_horizontal.update_traces(textposition='outside')

# Customize layout
fig_horizontal.update_layout(
    xaxis_title='Sales Count',
    yaxis_title='Products',
    template='plotly_white'
)

fig_horizontal.show()
