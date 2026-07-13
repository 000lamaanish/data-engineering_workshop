import pandas as pd

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / 'data' / "orders.csv"

df= pd.read_csv(DATA_PATH)
print(df)
print(DATA_PATH)
print(BASE_DIR)

df['revenue']=df['price']*df['quantity']
print(df)
total_revenue = df['revenue'].sum()
print(total_revenue)
df.to_csv("../reports/processed_orders.csv", index=False)