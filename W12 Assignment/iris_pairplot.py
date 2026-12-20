# Amarnath Pohanerkar
# Date - 11-28-2026
# Visualize the Iris Dataset with pair plot using Seaborn.


# Importing required libraries.
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris

# Load Seaborn's built-in iris dataset (a pandas DataFrame with columns: sepal_length, sepal_width, petal_length, petal_width, species)
iris = sns.load_dataset("iris")
print("First five rows of the iris dataset:")
print(iris.head())
print("\nSpecies counts:")
print(iris["species"].value_counts())

# pairplot draws a scatter plot for every pair of numeric columns, and a distribution (KDE) for each variable on the diagonal. hue="species" colors the points by species.
grid = sns.pairplot(iris, hue="species", palette="Set2",diag_kind="kde", height=2.3)

grid.figure.suptitle("Iris Dataset: Pairwise Relationships by Species",y=1.02, fontsize=14)

grid.savefig("iris_pairplot.png", dpi=150, bbox_inches="tight")

plt.show()



