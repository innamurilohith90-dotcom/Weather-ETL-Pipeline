
import pandas as pd
import numpy as np
import os

print("Starting Data Transformation...\n")

# 1. Read raw extracted data
input_file = "data/raw_weather.csv"

df = pd.read_csv(input_file)

print("Original Dataset:")
print(df.head())

print("\nOriginal Shape:", df.shape)

# 2. Standardize column names
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# 3. Standardize city names
df["city"] = df["city"].astype("string").str.strip().str.title()

# 4. Convert columns to correct data types
df["date"] = pd.to_datetime(df["date"], errors="coerce")

numeric_columns = [
    "max_temperature",
    "min_temperature",
    "rainfall",
    "wind_speed"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# 5. Handle missing values
for col in numeric_columns:
    df[col] = df[col].fillna(df[col].median())

# Remove records with missing city or date
df = df.dropna(subset=["city", "date"])

# 6. Remove duplicate records
before_duplicates = len(df)

df = df.drop_duplicates(subset=["city", "date"])

duplicates_removed = before_duplicates - len(df)

# 7. Validate temperature values
invalid_temperature = (
    (df["max_temperature"] < df["min_temperature"])
)

df = df[~invalid_temperature]

# 8. Validate rainfall and wind speed
df = df[
    (df["rainfall"] >= 0) &
    (df["wind_speed"] >= 0)
]

# 9. Feature Engineering

# Temperature difference
df["temperature_difference"] = (
    df["max_temperature"] - df["min_temperature"]
)

# Average temperature
df["average_temperature"] = (
    df["max_temperature"] + df["min_temperature"]
) / 2

# Rainfall category
df["rainfall_category"] = np.select(
    [
        df["rainfall"] == 0,
        (df["rainfall"] > 0) & (df["rainfall"] <= 10),
        df["rainfall"] > 10
    ],
    [
        "No Rain",
        "Light Rain",
        "Heavy Rain"
    ],
    default="Unknown"
)

# Temperature category
df["temperature_category"] = np.select(
    [
        df["max_temperature"] < 20,
        df["max_temperature"].between(20, 30),
        df["max_temperature"] > 30
    ],
    [
        "Cool",
        "Moderate",
        "Hot"
    ],
    default="Unknown"
)

# 10. Sort the dataset
df = df.sort_values(
    by=["city", "date"]
).reset_index(drop=True)

# 11. Final validation
print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:", df.duplicated().sum())

print("\nDuplicates Removed:", duplicates_removed)

print("\nCleaned Dataset:")
print(df.head())

print("\nFinal Shape:", df.shape)

# 12. Save cleaned data
os.makedirs("data", exist_ok=True)

df.to_csv(
    "data/cleaned_weather.csv",
    index=False
)

print("\nTransformation Completed Successfully!")
print("Cleaned data saved to data/cleaned_weather.csv")
