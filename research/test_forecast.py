
import requests

API_URL = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": "52.52,48.85",
    "longitude": "13.41,2.35",
    "hourly": "temperature_2m,relative_humidity_2m,precipitation",
    "forecast_days": 3,
    "timezone": "auto",
    "temperature_unit": "fahrenheit"
}

try:
    response = requests.get(API_URL, params=params, timeout=30)

    print("HTTP status:", response.status_code)
    print("Content-Type:", response.headers.get("Content-Type"))

    if response.status_code != 200:
        print("\nError response:")
        print("Response body:", response.json())

    else:
        data = response.json()

        print("\nResponse data type:", type(data).__name__)

        if isinstance(data, list):
            print("Number of location results:", len(data))

            for index, location_data in enumerate(data):
                print(f"\nLocation result {index + 1}:")
                print("Top-level fields:", list(location_data.keys()))
                print("Latitude:", location_data.get("latitude"))
                print("Longitude:", location_data.get("longitude"))
                print("Timezone:", location_data.get("timezone"))
                print("UTC offset:", location_data.get("utc_offset_seconds"))
                print("Timezone abbreviation:", location_data.get("timezone_abbreviation"))

                hourly = location_data.get("hourly", {})

                for variable in ["temperature_2m","relative_humidity_2m", "precipitation"]:
                    values = hourly.get(variable, [])
                    print(f"{variable} record count:", len(values))
                times = hourly.get("time", [])
                print("Time record count:", len(times))

        elif isinstance(data, dict):
            print("Top-level response fields:", list(data.keys()))

        else:
            print("Unexpected response structure.")

except requests.exceptions.RequestException as error:
    print("API request failed:", error)

except (ValueError, TypeError, AttributeError) as error:
    print("Response validation failed:", error)
