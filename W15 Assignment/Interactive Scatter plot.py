
# Amarnath Pohanerkar
# Date - 12-14-2026
# Interactive Scatter Plot with Hover Tooltips
# Dataset: Built-in Iris Dataset

# Step 1: Import required libraries
import pandas as pd
import plotly.express as px
from sklearn.datasets import load_iris

# Step 2: Load the Iris dataset
iris = load_iris()

# Step 3: Convert dataset into a Pandas DataFrame
df = pd.DataFrame(
    iris.data,
    columns=iris.feature_names
)

# Step 4: Add species names
df["species"] = [
    iris.target_names[i]
    for i in iris.target
]

# Step 5: Display dataset information
print("First five rows of Iris Dataset:")
print(df.head())

print("\nDataset Information:")
print(df.info())

# Step 6: Create interactive scatter plot
fig = px.scatter(
    df,
    x="petal length (cm)",
    y="petal width (cm)",
    color="species",
    hover_data=[
        "sepal length (cm)",
        "sepal width (cm)",
        "species"
    ],
    title="Interactive Scatter Plot - Iris Dataset",
    labels={
        "petal length (cm)": "Petal Length (cm)",
        "petal width (cm)": "Petal Width (cm)",
        "species": "Iris Species"
    },
    template="plotly_white"
)

# Step 7: Customize chart layout
fig.update_layout(
    xaxis_title="Petal Length (cm)",
    yaxis_title="Petal Width (cm)",
    legend_title="Species",
    width=950,
    height=650
)

# Step 8: Display interactive visualization
fig.show()
