def analyze_clusters(df):
    report = df.groupby('Cluster').agg({
        'Age':'mean',
        'AnnualIncome':'mean',
        'SpendingScore':'mean'
    })
    report.to_csv('outputs/cluster_report.csv')
    print(report)
