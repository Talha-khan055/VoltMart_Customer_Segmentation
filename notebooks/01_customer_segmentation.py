
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# Load the RFM dataset
df = pd.read_csv("data/rfm_features.csv")

print("RFM dataset loaded successfully!")
print("Dataset shape:", df.shape)

# Select RFM score columns for clustering
features = ["R_score", "F_score", "M_score"]
X = df[features]

# Standardize the RFM scores
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Train K-Means with exactly 4 clusters
kmeans = KMeans(
    n_clusters=4,
    random_state=42,
    n_init=10
)

df["Cluster"] = kmeans.fit_predict(X_scaled)

# Calculate average RFM values for each cluster
cluster_summary = df.groupby("Cluster").agg(
    Recency=("Recency", "mean"),
    Frequency=("Frequency", "mean"),
    Monetary=("Monetary", "mean"),
    Customer_Count=("CustomerID", "count")
).round(2)

# Save customer labels
df.to_csv("data/segmented_customers.csv", index=False)

# Save cluster summary
cluster_summary.to_csv("data/cluster_summary.csv")

print("\nK-Means clustering completed!")
print("\nCluster summary:")
print(cluster_summary)

print("\nCustomer counts:")
print(df["Cluster"].value_counts().sort_index())
