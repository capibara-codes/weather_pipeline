import requests
import pandas as pd
import sqlite3

# Pune coordinates
latitude = 18.52
longitude = 73.85

# API URL
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true"

# Extract
response = requests.get(url)
data = response.json()

# Transform
weather = data['current_weather']
df = pd.DataFrame([weather])
df['time'] = pd.to_datetime(df['time'])
df['city'] = "Pune"

print(df)

# Load
conn = sqlite3.connect("weather.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS pune_weather_history (
    temperature REAL,
    windspeed REAL,
    weathercode INTEGER,
    time TEXT,
    city TEXT
)
""")

cursor.execute("""
INSERT INTO pune_weather_history VALUES (?, ?, ?, ?, ?)
""", (
    df['temperature'][0],
    df['windspeed'][0],
    df['weathercode'][0],
    str(df['time'][0]),
    df['city'][0]
))

conn.commit()
conn.close()

print("Data saved successfully!")
