import os
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

os.makedirs("images", exist_ok=True)

data = pd.read_csv("D:\GITDEMO\SCT_ML_2\Mall_Customers.csv")

print("\nDataset Shape:", data.shape)
print("\nFirst Five Records:")
print(data.head())

X = data[["Annual Income (k$)", "Spending Score (1-100)"]]

wcss = []

for i in range(1, 11):
    kmeans = KMeans(
        n_clusters=i,
        init="k-means++",
        random_state=42,
        n_init=10
    )
    kmeans.fit(X)
    wcss.append(kmeans.inertia_)

plt.figure(figsize=(8, 5))
plt.plot(range(1, 11), wcss, marker="o")
plt.title("Elbow Method")
plt.xlabel("Number of Clusters")
plt.ylabel("WCSS")
plt.savefig("images/elbow_method.png", bbox_inches="tight")
plt.show()

kmeans = KMeans(
    n_clusters=5,
    init="k-means++",
    random_state=42,
    n_init=10
)

clusters = kmeans.fit_predict(X)

plt.figure(figsize=(8, 6))

for i in range(5):
    plt.scatter(
        X.iloc[clusters == i, 0],
        X.iloc[clusters == i, 1],
        label=f"Cluster {i + 1}"
    )

plt.scatter(
    kmeans.cluster_centers_[:, 0],
    kmeans.cluster_centers_[:, 1],
    s=200,
    marker="X",
    label="Centroids"
)

plt.title("Customer Segmentation using K-Means")
plt.xlabel("Annual Income (k$)")
plt.ylabel("Spending Score (1-100)")
plt.legend()

plt.savefig("images/customer_clusters.png", bbox_inches="tight")
plt.show()

data["Cluster"] = clusters

print("\nCluster Distribution:")
print(data["Cluster"].value_counts().sort_index())

print("\nCluster Centers:")
print(kmeans.cluster_centers_)