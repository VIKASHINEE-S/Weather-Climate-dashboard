
import requests
import pandas as pd

# Tamil Nadu locations with latitude and longitude
cities = {
    "Chennai": (13.0827, 80.2707),
    "Coimbatore": (11.0168, 76.9558),
    "Madurai": (9.9252, 78.1198),
    "Salem": (11.6643, 78.1460),
    "Trichy": (10.7905, 78.7047),
    "Tirunelveli": (8.7139, 77.7567),
    "Vellore": (12.9165, 79.1325),
    "Erode": (11.3410, 77.7172),
    "Thanjavur": (10.7870, 79.1378),
    "Ooty": (11.4102, 76.6950),
    "Kanyakumari": (8.0883, 77.5385)
}

url = "https://api.open-meteo.com/v1/forecast"

all_weather_data = []

# Collect weather data for every city
for city, coordinates in cities.items():

    latitude, longitude = coordinates

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": [
            "temperature_2m",
            "relative_humidity_2m",
            "precipitation",
            "wind_speed_10m"
        ],
        "forecast_days": 7,
        "timezone": "Asia/Kolkata"
    }

    print("Collecting weather data for", city)

    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()

        city_df = pd.DataFrame({
            "City": city,
            "Date_Time": data["hourly"]["time"],
            "Temperature_C": data["hourly"]["temperature_2m"],
            "Humidity_Percent": data["hourly"]["relative_humidity_2m"],
            "Rainfall_mm": data["hourly"]["precipitation"],
            "Wind_Speed_kmh": data["hourly"]["wind_speed_10m"]
        })

        all_weather_data.append(city_df)

    except Exception as error:
        print("Error collecting", city, ":", error)

# Combine all city data
if all_weather_data:

    final_df = pd.concat(all_weather_data, ignore_index=True)

    final_df.to_csv(
        "Tamil_Nadu_Weather_Data.csv",
        index=False
    )

    print("\nTamil Nadu weather data collected successfully!")
    print("Total records:", len(final_df))
    print("\nPreview:")
    print(final_df.head())

else:
    print("No weather data was collected.")

