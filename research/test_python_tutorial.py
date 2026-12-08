
import requests

# API endpoint
API_URL = "https://api.open-meteo.com/v1/forecast"

# Request parameters: two locations, three forecast days
params = {
    "latitude": "52.52,48.85",
    "longitude": "13.41,2.35",
    "hourly": "temperature_2m,relative_humidity_2m,precipitation",
    "forecast_days":3,
    "timezone": "auto"
}


def main():
    try:
        # Send the API request
        response = requests.get(
            API_URL,
            params=params,
            timeout=30
        )

        # Raise an exception for unsuccessful HTTP responses
        response.raise_for_status()

        # Parse the JSON response
        data = response.json()
        print("Request successful")
        print("HTTP status:", response.status_code)

        # Handle single-location and multi-location responses
        if isinstance(data, list):
            locations = data
        else:
            locations = [data]

        print("Number of locations:", len(locations))

        # Process each location
        for location in locations:
            print("\nLocation")
            print("Latitude:", location.get("latitude"))
            print("Longitude:", location.get("longitude"))
            print("Timezone:", location.get("timezone"))

            hourly = location.get("hourly") or {}

            times = hourly.get("time") or []
            temperatures = hourly.get("temperature_2m") or []
            humidity = hourly.get("relative_humidity_2m") or []
            precipitation = hourly.get("precipitation") or []

            # Process only records available in every array
            record_count = min(
                len(times),
                len(temperatures),
                len(humidity),
                len(precipitation)
            )

            print("Number of hourly records:", record_count)

            # Display the first three records
            print("\nFirst three hourly records:")

            for i in range(min(3, record_count)):
                print(
                    times[i],
                    "Temperature:", temperatures[i],
                    "Humidity:", humidity[i],
                    "Precipitation:", precipitation[i]
                )

    except requests.exceptions.HTTPError as error:
        print("HTTP error:", error)

    if error.response is not None:
        try:
            print("API error details:", error.response.json())
        except ValueError:
            print("Response body:", error.response.text)

    except requests.exceptions.Timeout:
        print("The request timed out")

    except requests.exceptions.ConnectionError:
        print("Could not connect to the API")

    except ValueError as error:
        print("The response could not be decoded as JSON:", error)

    except requests.exceptions.RequestException as error:
        print("Request error:", error)


if __name__ == "__main__":
    main()
