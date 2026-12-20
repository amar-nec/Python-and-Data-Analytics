# Amarnath Pohanerkar
# Date - 12-07-2026
# K-Means Clustering Algorithm.


# import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score

# sample dataset provided in the assignment.
data = {
    'Annual Income (k$)': [15, 16, 17, 20, 70, 75, 80, 90],
    'Spending Score (1-100)': [39, 81, 6, 77, 40, 76, 94, 50]
}

df = pd.DataFrame(data)

print("Customer Dataset:")
print(df)

# Exploratory Data Analysis (EDA)
print("\nDataset Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())

# Visualize the distribution of customer income and spending scores.
plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
sns.histplot(df['Annual Income (k$)'], kde=True)
plt.title('Annual Income Distribution')

plt.subplot(1, 2, 2)
sns.histplot(df['Spending Score (1-100)'], kde=True)
plt.title('Spending Score Distribution')

plt.tight_layout()
plt.show()

# standardize the features before applying K-Means.
scaler = StandardScaler()

scaled_data = scaler.fit_transform(df)

print("Scaled Features:")
print(scaled_data)

# determine the appropriate number of clusters.
wcss = []

for i in range(1, 7):
    kmeans = KMeans(
        n_clusters=i,
        random_state=42,
        n_init=10
    )

    kmeans.fit(scaled_data)
    wcss.append(kmeans.inertia_)

plt.figure(figsize=(8, 5))

plt.plot(range(1, 7), wcss, marker='o')

plt.title('Elbow Method for Optimal K')
plt.xlabel('Number of Clusters (K)')
plt.ylabel('Within-Cluster Sum of Squares (WCSS)')

plt.grid(True)
plt.show()

# Train the K-Means Clustering Model
kmeans = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

# Train the model
kmeans.fit(scaled_data)

# Assign cluster labels
df['Cluster'] = kmeans.labels_

print("Customer Segmentation Results:")
print(df)

# Evaluate the Clustering Model
sil_score = silhouette_score(
    scaled_data,
    kmeans.labels_
)

print("Silhouette Score:", round(sil_score, 3))

# Visualize Customer Segmentation
plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=df,
    x='Annual Income (k$)',
    y='Spending Score (1-100)',
    hue='Cluster',
    palette='viridis',
    s=150
)

# Plot cluster centroids
centroids = scaler.inverse_transform(kmeans.cluster_centers_)

plt.scatter(
    centroids[:, 0],
    centroids[:, 1],
    marker='X',
    s=300,
    color='red',
    label='Centroids'
)

plt.title('Customer Segmentation Using K-Means Clustering')
plt.xlabel('Annual Income (k$)')
plt.ylabel('Spending Score (1-100)')

plt.legend()
plt.grid(True, alpha=0.3)
plt.show()

# Analyze the Customer Segments
cluster_analysis = df.groupby('Cluster').agg({
    'Annual Income (k$)': 'mean',
    'Spending Score (1-100)': 'mean'
}).round(2)

print("Customer Segment Analysis:")
print(cluster_analysis)