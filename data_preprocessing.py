import pandas as pd

df = pd.read_excel("data/retail_orders.xlsx")

region_demand = (
    df.groupby("Region")["Quantity"]
    .sum()
    .reset_index()
)

region_demand.columns = ["store", "demand"]

region_demand.to_csv("data/stores_demand.csv", index=False)

print("Region Demand:")
print(region_demand)
