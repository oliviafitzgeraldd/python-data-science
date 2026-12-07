import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("data.csv")
df["sales"].plot(kind="bar")
plt.title("Sales by Product")
plt.show()
