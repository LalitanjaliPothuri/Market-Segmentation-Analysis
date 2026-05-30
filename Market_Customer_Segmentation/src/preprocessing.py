import pandas as pd
from sklearn.preprocessing import LabelEncoder

def load_data(path):
    expected_cols = ['CustomerID', 'CustomerName', 'Gender', 'Age', 'AnnualIncome', 'SpendingScore']
    df = pd.read_csv(path, usecols=expected_cols)
    le = LabelEncoder()
    df['Gender'] = le.fit_transform(df['Gender'])
    return df
