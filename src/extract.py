
import requests
import pandas as pd
import os

# Create data folder if it does not exist
os.makedirs("data", exist_ok=True)

# Weather API
API_URL = "https://api.open-meteo.com/v1/forecast"

# Cities and their coordinates
cities = {
    "Pune": {"latitude": 18.5204, "longitude": 73.8567},
    "Mumbai": {"latitude": 19.0760, "longitude": 72.8777},
    "Delhi": {"latitude": 28.6139, "longitude": 77.2090}
}

weather_data = []

print("Starting Weather Data Extraction...\n")

for city, coordinates in cities.items():

    params = {
        "latitude": coordinates["latitude"],
        "longitude": coordinates["longitude"],
        "daily": [
            "temperature_2m_max",
            "temperature_2m_min",
            "precipitation_sum",
            "wind_speed_10m_max"
        ],
        "past_days": 7,
        "forecast_days": 1,
        "timezone": "auto"
    }

    response = requests.get(API_URL, params=params, timeout=30)

    response.raise_for_status()

    data = response.json()

    daily = data["daily"]

    for i in range(len(daily["time"])):

        weather_data.append({
            "city": city,
            "date": daily["time"][i],
            "max_temperature": daily["temperature_2m_max"][i],
            "min_temperature": daily["temperature_2m_min"][i],
            "rainfall": daily["precipitation_sum"][i],
            "wind_speed": daily["wind_speed_10m_max"][i]
        })

    print(f"Data extracted successfully for {city}")

# Convert to DataFrame
df = pd.DataFrame(weather_data)

# Save raw data
df.to_csv("data/raw_weather.csv", index=False)

print("\nExtraction Completed!")
print("Total Records:", len(df))
print(df.head())

print("\nRaw data saved to data/raw_weather.csv")
