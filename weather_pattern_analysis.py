import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df=pd.read_csv("weatherHistory.csv")

print(df.head())
print(df.shape)
print(df.columns)

print("\nDataset Information:")
print(df.info())

print("\nstatistical summary:")
print(df.describe())

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate values:")
print(df.duplicated().sum())

#remove duplicate rows
df=df.drop_duplicates()
print("\nNew shape after removing duplicates:")
print(df.shape)

print(df.columns.tolist())

plt.figure(figsize=(8,5))
sns.histplot(df["Temperature (C)"], bins=30, kde=True)
plt.title("Temperature Distribution")
plt.xlabel("Temperature (C)")
plt.ylabel("count")
plt.savefig("temperature_distribution.png")
plt.show()

plt.figure(figsize=(8,5))
sns.histplot(data=df, x="Humidity", bins=30, kde=True)
plt.title("Humidity Distribution")
plt.xlabel("Humidity")
plt.ylabel("Count")
plt.savefig("humidity_distribution.png")
plt.show()

plt.figure(figsize=(12,6))
sns.countplot(data=df, y="Summary", order=df["Summary"].value_counts().head(10).index)
plt.title("Top 10 weather conditions")
plt.savefig("Weather_Summary.png")
plt.show()

plt.figure(figsize=(10,6))
numeric_df=df.select_dtypes(include=["number"])
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.savefig("correlation_heatmap.png")
plt.show()

plt.figure(figsize=(8,5))
sns.histplot(data=df, x="Wind Speed (km/h)", bins=30, kde=True)
plt.title("Wind Speed Distribution")
plt.xlabel("Wind Speed (km/h)")
plt.ylabel("Count")
plt.savefig("wind_speed_distribution.png")
plt.show()

plt.figure(figsize=(8,5))
sns.scatterplot(data=df, x="Temperature (C)", y="Humidity")
plt.title("Temperature vs Humidity")
plt.savefig("temperature_vs_humidity.png")
plt.show()