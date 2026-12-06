import pandas as pd
df = pd.read_csv("data.csv")
df = df.dropna()
df["date"] = pd.to_datetime(df["date"])
print(df.info())
