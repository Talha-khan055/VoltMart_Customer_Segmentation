# VoltMart Customer Segmentation – Segment Profiles

## Project Overview

K-Means clustering was applied to the VoltMart RFM dataset to divide 500 customers into four groups.

The RFM scores were standardized using StandardScaler before training the K-Means model with `k=4`.

## Cluster 0 – Champions

- **Customers:** 149
- **Average Recency:** 16.07 days
- **Average Frequency:** 14.58 transactions
- **Average Monetary:** 15,055.19

**Profile:** These customers purchase recently, shop frequently, and spend the most. They are highly valuable customers.

**Suggested Marketing Actions:**
- Offer exclusive loyalty rewards.
- Provide VIP discounts and early access to new products.
- Encourage referrals and repeat purchases.

## Cluster 1 – At-Risk / Low-Value Customers

- **Customers:** 136
- **Average Recency:** 173.78 days
- **Average Frequency:** 1.88 transactions
- **Average Monetary:** 1,865.62

**Profile:** These customers have not purchased for a long time and have low purchase frequency and spending.

**Suggested Marketing Actions:**
- Send personalized win-back campaigns.
- Offer limited-time discounts.
- Recommend products based on previous purchases.

## Cluster 2 – New or Promising Customers

- **Customers:** 96
- **Average Recency:** 25.21 days
- **Average Frequency:** 3.59 transactions
- **Average Monetary:** 3,289.88

**Profile:** These customers have purchased recently but have relatively low purchase frequency and spending. They may have potential to become regular customers.

**Suggested Marketing Actions:**
- Send personalized product recommendations.
- Offer second-purchase discounts.
- Introduce loyalty rewards to encourage repeat purchases.

## Cluster 3 – Regular Customers

- **Customers:** 119
- **Average Recency:** 85.31 days
- **Average Frequency:** 6.84 transactions
- **Average Monetary:** 6,850.23

**Profile:** These customers show moderate purchasing activity and spending. They have potential to become high-value customers.

**Suggested Marketing Actions:**
- Offer bundle deals and personalized promotions.
- Encourage more frequent purchases.
- Provide loyalty points and targeted offers.

## Conclusion

The K-Means model successfully segmented 500 VoltMart customers into four groups using standardized RFM scores.

The cluster profiles help identify valuable customers, inactive customers, promising customers, and regular customers. These insights can support targeted marketing strategies and improve customer retention.