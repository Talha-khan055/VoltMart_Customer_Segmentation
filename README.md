# VoltMart Customer Segmentation

## Project Overview
This project applies K-Means clustering to segment 500 VoltMart Electronics customers into four groups using RFM (Recency, Frequency, Monetary) scores.

## Technologies Used
- Python 3.11
- Pandas
- Scikit-learn
- Matplotlib
- Seaborn

## Project Structure
```text
VoltMart_Customer_Segmentation/
├── data/
│   ├── rfm_features.csv
│   ├── segmented_customers.csv
│   └── cluster_summary.csv
├── notebooks/
│   └── 01_customer_segmentation.py
├── reports/
│   └── segment_profiles.md
└── README.md
```

## Methodology
1. Loaded the RFM customer dataset.
2. Selected RFM score columns: `R_score`, `F_score`, and `M_score`.
3. Standardized the scores using `StandardScaler`.
4. Trained a K-Means model with four clusters.
5. Added cluster labels to the customer dataset.
6. Calculated average Recency, Frequency, and Monetary values for each cluster.
7. Saved the segmented data and cluster summary.

## Segment Profiles
- **Cluster 0 – Champions:** Recent, frequent, high-spending customers.
- **Cluster 1 – At-Risk / Low-Value:** Inactive customers with low spending.
- **Cluster 2 – New or Promising:** Recent customers with potential for growth.
- **Cluster 3 – Regular Customers:** Customers with moderate purchasing activity.

Detailed profiles and suggested marketing actions are available in `reports/segment_profiles.md`.

## Results
The K-Means model successfully divided 500 customers into four segments:

| Cluster | Customers |
|---|---:|
| 0 | 149 |
| 1 | 136 |
| 2 | 96 |
| 3 | 119 |
| **Total** | **500** |

## Conclusion
Customer segmentation helps VoltMart understand different customer groups and plan targeted marketing campaigns, improve retention, and encourage repeat purchases.