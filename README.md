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

## Streamlit Dashboard

**Live Dashboard:** https://voltmartcustomersegmentation-dvrhevsrcmechxzuungiqb.streamlit.app/

### Run Locally

1. Clone the repository:
   ```bash
   git clone https://github.com/Talha-khan055/VoltMart_Customer_Segmentation.git
   ```

2. Open the project folder:
   ```bash
   cd VoltMart_Customer_Segmentation
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the Streamlit dashboard:
   ```bash
   streamlit run app.py
   ```

### Deploy on Streamlit Community Cloud

1. Visit https://share.streamlit.io/
2. Sign in with GitHub.
3. Select the `VoltMart_Customer_Segmentation` repository.
4. Select the `main` branch.
5. Set the main file path to `app.py`.
6. Click Deploy.
7. Open the public dashboard URL.

### Dashboard Features

- RFM score heatmap.
- Customer segment distribution pie chart.
- Interactive segment filtering.
- Filtered customer records.

## Demo Video

Watch the dashboard walkthrough: [dashboard_demo.mp4](dashboard_demo.mp4)

## Live Dashboard

https://voltmartcustomersegmentation-dvrhevsrcmechxzuungiqb.streamlit.app/