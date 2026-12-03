
import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

print("Starting Data Loading...\n")

load_dotenv()

df = pd.read_csv("data/cleaned_weather.csv")

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

required_settings = {
    "DB_USER": DB_USER,
    "DB_PASSWORD": "lohith9014",
    "DB_HOST": DB_HOST,
    "DB_PORT": DB_PORT,
    "DB_NAME": DB_NAME
}

missing_settings = [
    key for key, value in required_settings.items()
    if not value
]

if missing_settings:
    raise ValueError(
        "Missing settings in .env: " + ", ".join(missing_settings)
    )

DATABASE_URL = URL.create(
    drivername="postgresql+psycopg2",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=int(DB_PORT),
    database=DB_NAME
)

try:
    # Connect to PostgreSQL
    engine = create_engine(DATABASE_URL)

    # Load data into PostgreSQL
    df.to_sql(
        "weather_data",
        engine,
        if_exists="replace",
        index=False
    )

    print("Data loaded successfully!")

    # Verify records
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT COUNT(*) FROM weather_data")
        )

        print("Total records in database:", result.scalar())

    engine.dispose()

except Exception as error:
    print("Database loading failed:")
    print(error)
