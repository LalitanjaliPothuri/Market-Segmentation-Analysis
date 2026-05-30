from src.preprocessing import load_data
from src.train_model import train_kmeans
from src.visualize import visualize_clusters
from src.cluster_analysis import analyze_clusters

df = load_data('data/customers.csv')
df, X_scaled = train_kmeans(df)
visualize_clusters(X_scaled, df)
analyze_clusters(df)

print('Project Completed Successfully')
