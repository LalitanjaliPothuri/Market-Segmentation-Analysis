import matplotlib.pyplot as plt
from sklearn.decomposition import PCA

def visualize_clusters(X_scaled, df):
    pca = PCA(n_components=2)
    components = pca.fit_transform(X_scaled)

    plt.figure(figsize=(8,6))
    plt.scatter(components[:,0], components[:,1], c=df['Cluster'])
    plt.title('Customer Segments using PCA')
    plt.xlabel('PCA 1')
    plt.ylabel('PCA 2')
    plt.savefig('outputs/pca_clusters.png')
    plt.close()
