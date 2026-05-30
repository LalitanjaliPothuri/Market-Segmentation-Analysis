# Market-Segmentation-Analysis
Analysis on marketing and the customers expenditure
# Market & Customer Segmentation Analysis using K-Means Clustering

## Project Overview

Customer segmentation is one of the most important marketing strategies used by businesses to identify different groups of customers based on their purchasing behavior.

This project uses Machine Learning techniques such as K-Means Clustering, PCA (Principal Component Analysis), and RFM Analysis to segment customers into meaningful groups. These segments help businesses design targeted marketing campaigns, improve customer retention, and increase profitability.

---

## Problem Statement

Businesses often have large customer databases but struggle to understand customer behavior patterns.

The objective of this project is to:

- Identify customer groups based on purchasing behavior
- Analyze spending habits
- Discover high-value customers
- Improve marketing strategies through data-driven insights

---

## Objectives

- Perform customer segmentation using K-Means Clustering
- Determine optimal clusters using Elbow Method
- Apply PCA for dimensionality reduction
- Perform RFM (Recency, Frequency, Monetary) Analysis
- Generate customer profiles
- Visualize clusters using Matplotlib and Seaborn
- Save trained model using Joblib

---

## Technologies Used

| Technology | Purpose |
|------------|----------|
| Python | Programming Language |
| Pandas | Data Processing |
| NumPy | Numerical Computation |
| Matplotlib | Data Visualization |
| Seaborn | Statistical Visualization |
| Scikit-Learn | Machine Learning |
| Joblib | Model Saving |
| VS Code | Development Environment |
| Git & GitHub | Version Control |

---

## Project Structure

```text
Market_Customer_Segmentation/
│
├── data/
│   └── customers.csv
│
├── src/
│   ├── preprocessing.py
│   ├── train_model.py
│   ├── visualize.py
│   ├── cluster_analysis.py
│   ├── predict.py
│   └── rfm_analysis.py
│
├── models/
│   ├── kmeans_model.pkl
│   └── scaler.pkl
│
├── outputs/
│   ├── elbow_plot.png
│   ├── pca_clusters.png
│   ├── customer_clusters.png
│   └── cluster_report.csv
│
├── reports/
│   └── Final_Report.pdf
│
├── requirements.txt
├── main.py
└── README.md
```

---

## Dataset Description

The dataset contains customer demographic and purchasing information.

### Features

| Feature | Description |
|----------|------------|
| CustomerID | Unique customer identifier |
| CustomerName | Customer name |
| Gender | Male/Female |
| Age | Customer age |
| AnnualIncome | Annual income in INR |
| SpendingScore | Spending behavior score |
| Recency | Days since last purchase |
| Frequency | Number of purchases |
| Monetary | Total spending amount |

### Sample Data

| CustomerID | CustomerName | Gender | Age | AnnualIncome |
|------------|--------------|---------|-----|-------------|
| 1 | Anjali Pothuri | Female | 21 | ₹4,50,000 |
| 2 | Rahul Sharma | Male | 25 | ₹5,20,000 |
| 3 | Priya Reddy | Female | 23 | ₹3,80,000 |

---

## Methodology

### 1. Data Collection

Customer data is collected from the Mall Customers Dataset and enhanced with:

- Customer Names
- Annual Income (INR)
- RFM Metrics

---

### 2. Data Preprocessing

Performed the following operations:

- Handling missing values
- Label Encoding
- Feature Selection
- Feature Scaling

Libraries Used:

```python
from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import StandardScaler
```

---

### 3. Exploratory Data Analysis

Visualizations created:

- Age Distribution
- Income Distribution
- Spending Score Distribution
- Correlation Heatmap

---

### 4. RFM Analysis

RFM stands for:

### Recency

How recently the customer purchased.

### Frequency

How often the customer purchases.

### Monetary

How much money the customer spends.

Formula:

```text
RFM = Recency + Frequency + Monetary
```

Purpose:

- Identify loyal customers
- Identify at-risk customers
- Identify premium customers

---

### 5. Elbow Method

Used to determine the optimal number of clusters.

Steps:

1. Train K-Means for K=1 to K=10
2. Calculate WCSS
3. Plot Elbow Curve
4. Select optimal K

Output:

```text
outputs/elbow_plot.png
```

---

### 6. K-Means Clustering

Algorithm:

1. Select K centroids
2. Assign customers to nearest centroid
3. Recalculate centroids
4. Repeat until convergence

Formula:

Distance Calculation:

```text
Euclidean Distance
```

---

### 7. PCA (Principal Component Analysis)

PCA is used to reduce dimensionality while preserving important information.

Benefits:

- Faster computation
- Better visualization
- Reduced noise

Output:

```text
outputs/pca_clusters.png
```

---

## Cluster Interpretation

| Cluster | Customer Type |
|-----------|--------------|
| Cluster 0 | High Income High Spending |
| Cluster 1 | Low Income High Spending |
| Cluster 2 | Average Customers |
| Cluster 3 | Premium Customers |
| Cluster 4 | Low Engagement Customers |

---

## Results

The model successfully segmented customers into meaningful groups.

Business Insights:

- Premium customers can be targeted with exclusive offers.
- Low engagement customers require retention campaigns.
- High spending customers should receive loyalty rewards.

---

## Output Files

### Elbow Plot

```text
outputs/elbow_plot.png
```

### PCA Visualization

```text
outputs/pca_clusters.png
```

### Cluster Report

```text
outputs/cluster_report.csv
```

### Trained Model

```text
models/kmeans_model.pkl
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/Market-Customer-Segmentation.git
```

Move into project folder:

```bash
cd Market-Customer-Segmentation
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run Project

Execute:

```bash
python main.py
```

Expected Output:

```text
Project Completed Successfully
```

---

## Future Enhancements

- Streamlit Dashboard
- Power BI Integration
- Customer Lifetime Value Prediction
- Deep Learning Based Segmentation
- Real-Time Customer Analytics
- Recommendation System

---

## Learning Outcomes

After completing this project, you will understand:

- Data Cleaning
- Feature Engineering
- Customer Analytics
- RFM Analysis
- K-Means Clustering
- PCA
- Data Visualization
- Model Deployment
- Git & GitHub Workflow

---

## Author

Anjali Shetty Pothuri

Machine Learning | Data Science | Customer Analytics

---

## License

This project is developed for educational and academic purposes.
