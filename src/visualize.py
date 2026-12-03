
import pandas as pd
import matplotlib

# Use non-interactive backend
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns
import os

print("Starting Weather Data Visualization...\n")

# Read cleaned dataset
df = pd.read_csv("data/cleaned_weather.csv")
df["date"] = pd.to_datetime(df["date"])

# Create folder
os.makedirs("visualizations", exist_ok=True)

sns.set_theme(style="whitegrid")

# 1. Average Temperature by City
plt.figure(figsize=(8, 5))

sns.barplot(
    data=df,
    x="city",
    y="average_temperature",
    errorbar=None
)

plt.title("Average Temperature by City")
plt.xlabel("City")
plt.ylabel("Temperature (°C)")

plt.tight_layout()
plt.savefig("visualizations/average_temperature.png")
plt.close()

print("1. Average temperature chart saved.")

# 2. Maximum Temperature Trend
plt.figure(figsize=(10, 5))

sns.lineplot(
    data=df,
    x="date",
    y="max_temperature",
    hue="city",
    marker="o"
)

plt.title("Daily Maximum Temperature Trend")
plt.xlabel("Date")
plt.ylabel("Maximum Temperature (°C)")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("visualizations/temperature_trend.png")
plt.close()

print("2. Temperature trend chart saved.")

# 3. Average Wind Speed
plt.figure(figsize=(8, 5))

sns.barplot(
    data=df,
    x="city",
    y="wind_speed",
    errorbar=None
)

plt.title("Average Wind Speed by City")
plt.xlabel("City")
plt.ylabel("Wind Speed (km/h)")

plt.tight_layout()
plt.savefig("visualizations/average_wind_speed.png")
plt.close()

print("3. Wind speed chart saved.")

# 4. Total Rainfall
rainfall_summary = (
    df.groupby("city")["rainfall"]
    .sum()
    .reset_index()
)

plt.figure(figsize=(8, 5))

sns.barplot(
    data=rainfall_summary,
    x="city",
    y="rainfall"
)

plt.title("Total Rainfall by City")
plt.xlabel("City")
plt.ylabel("Total Rainfall (mm)")

plt.tight_layout()
plt.savefig("visualizations/total_rainfall.png")
plt.close()

print("4. Rainfall chart saved.")

print("\nAll visualizations created successfully!")
print("Check the visualizations folder.")
