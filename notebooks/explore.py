import json
import pandas as pd





# --- StatCan gas prices ---
df = pd.read_csv("data/raw/statcan_gas_prices.csv", encoding="utf-8-sig")
print(df.shape)              # how many rows and columns
print(df.columns.tolist())   # column names
print(df["GEO"].unique()[:30])

fuel_col = [c for c in df.columns if "fuel" in c.lower()][0]
print(df[fuel_col].unique())

calgary = df[df["GEO"].str.contains("Calgary", na=False)]
print(calgary[["REF_DATE", fuel_col, "VALUE"]].tail(12))





# --- Calgary communities ---
with open("data/raw/calgary_communities.geojson", encoding="utf-8") as f:
    geo = json.load(f)
print(len(geo["features"]), "communities")
print(geo["features"][0]["properties"].keys())