import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Unemployment in India.csv")


df.columns = df.columns.str.strip()


print("Dataset Shape:", df.shape)
print("\nColumns:")
print(df.columns.tolist())


avg_unemployment = df.groupby("Region")["Estimated Unemployment Rate (%)"].mean()

top5 = avg_unemployment.sort_values(ascending=False).head(5)

plt.figure(figsize=(8,5))
top5.plot(kind="bar")
plt.title("Top 5 Regions by Average Unemployment Rate")
plt.ylabel("Unemployment Rate (%)")
plt.xlabel("Region")
plt.tight_layout()
plt.show()

if "Area" in df.columns:
    area_avg = df.groupby("Area")["Estimated Unemployment Rate (%)"].mean()

    plt.figure(figsize=(6,4))
    area_avg.plot(kind="bar")
    plt.title("Rural vs Urban Unemployment Rate")
    plt.ylabel("Unemployment Rate (%)")
    plt.tight_layout()
    plt.show()


top10 = avg_unemployment.sort_values(ascending=False).head(10)

plt.figure(figsize=(10,5))
top10.plot(kind="bar")
plt.title("Top 10 Regions by Average Unemployment Rate")
plt.ylabel("Unemployment Rate (%)")
plt.xlabel("Region")
plt.tight_layout()
plt.show()

print("\nTop 5 Regions with Highest Unemployment:")
print(top5)
print("\nColumns:")
print(df.columns.tolist())