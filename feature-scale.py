import pandas as pd
from sklearn.preprocessing import StandardScaler
df = pd.read_csv("data.csv")
scaler = StandardScaler()
scaled = scaler.fit_transform(df[["age", "income"]])
print(pd.DataFrame(scaled, columns=["age", "income"]).describe())
