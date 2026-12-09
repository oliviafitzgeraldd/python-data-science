import pandas as pd
df = pd.read_csv("data.csv")
corr = df.corr(numeric_only=True)
print(corr["target"].sort_values(ascending=False))
