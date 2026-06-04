import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Unemployment in India.csv")

df.columns = df.columns.str.strip()

print("Dataset Shape:", df.shape)
print(df.head())

avg_unemployment = df.groupby("Region")["Estimated Unemployment Rate (%)"].mean()

top10 = avg_unemployment.sort_values(ascending=False).head(10)

plt.figure(figsize=(10,5))
top10.plot(kind="bar")
plt.title("Top 10 Regions by Average Unemployment Rate")
plt.ylabel("Unemployment Rate (%)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
# Top 5 Regions
print("\nTop 5 Regions by Average Unemployment Rate:")
print(top10.head())