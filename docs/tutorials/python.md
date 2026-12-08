# Retrieve Forecast Data Using Python

## Overview

This tutorial explains how to retrieve and process weather forecast data from the Open-Meteo Forecast API using Python.

You will use the Python `requests` library to send an HTTP GET request and process the JSON response.

By the end of this tutorial, you will be able to:

- Send a request to the Forecast API using Python.
- Specify geographic coordinates and hourly variables.
- Configure forecast days and timezone.
- Handle HTTP errors.
- Process single-location and multi-location responses.
- Extract hourly forecast records.

## Prerequisites

Before starting, make sure you have:

- Python installed.
- Basic knowledge of Python.
- A code editor such as Visual Studio Code.
- An internet connection.

You should also have the `requests` library installed.

## Step 1: Install the requests library

Open your terminal and run:

```powershell
python -m pip install requests
```

To verify the installation, run:

```powershell
python -m pip show requests
```

## Step 2: Define the API request

Create a Python file named `forecast_request.py`.

Import the `requests` library and define the API endpoint and request parameters.

```python
import requests

API_URL = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 52.52,
    "longitude": 13.41,
    "hourly": (
        "temperature_2m,"
        "relative_humidity_2m,"
        "precipitation"
    ),
    "forecast_days": 3,
    "timezone": "Europe/Berlin"
}
```

The `params` dictionary contains the query parameters sent to the API.

The `requests` library automatically encodes these parameters when constructing the request URL.

## Step 3: Send the GET request

Use `requests.get()` to send the request.

```python
response = requests.get(
    API_URL,
    params=params,
    timeout=30
)

print("HTTP status:", response.status_code)
```

The `timeout` parameter prevents the application from waiting indefinitely for a response.

## Step 4: Handle the response

Check the HTTP status code before processing the response body.

```python
if response.status_code == 200:
    data = response.json()
    print("Request successful")

else:
    print("Request failed")
    print("Error response:", response.text)
```

A successful request returns HTTP `200`.

An invalid request may return HTTP `400`, with an error message in the response body.

## Step 5: Process a single-location response

A single-location request returns a JSON object.

You can inspect the location metadata and hourly data as follows:

```python
if response.status_code == 200:
    data = response.json()

    print("Latitude:", data["latitude"])
    print("Longitude:", data["longitude"])
    print("Timezone:", data["timezone"])

    hourly = data.get("hourly", {})

    times = hourly.get("time", [])
    temperatures = hourly.get("temperature_2m", [])
    humidity = hourly.get("relative_humidity_2m", [])
    precipitation = hourly.get("precipitation", [])

    for i in range(min(3, len(times))):
        print("Time:", times[i])
        print("Temperature:", temperatures[i])
        print("Humidity:", humidity[i])
        print("Precipitation:", precipitation[i])
```

The example uses the same array index to associate each timestamp with its corresponding weather measurements.

The `get()` method provides a default value when a field is absent.

## Step 6: Process multiple locations

When a request contains multiple coordinate pairs, the API returns a JSON array rather than a single JSON object.

Request

```python
params = {
    "latitude": "52.52,48.85",
    "longitude": "13.41,2.35",
    "hourly": "temperature_2m,relative_humidity_2m,precipitation",
    "forecast_days": 3,
    "timezone": "auto"
}

response = requests.get(API_URL, params=params, timeout=30)
response.raise_for_status()

data = response.json()
```

The following example demonstrates how to handle both response structures:

```python
data = response.json()

if isinstance(data, list):
    locations = data
else:
    locations = [data]

    for location in locations:
        print("\nLocation")
        print("Latitude:", location.get("latitude"))
        print("Longitude:", location.get("longitude"))
        print("Timezone:", location.get("timezone"))

        hourly = location.get("hourly", {})
        times = hourly.get("time", [])

        temperatures = hourly.get("temperature_2m", [])
        humidity = hourly.get("relative_humidity_2m", [])
        precipitation = hourly.get("precipitation", [])

        record_count = min(
            len(times),
            len(temperatures),
            len(humidity),
            len(precipitation)
        )

        print("Number of hourly records:", record_count)

        for i in range(min(3, record_count)):
            print(
                times[i],
                temperatures[i],
                humidity[i],
                precipitation[i]
            )
```

The `isinstance()` check identifies whether the response contains a list of locations or a single location object.

The code then processes each location separately.

The `min()` function prevents the example from attempting to access an array index that is unavailable in one of the returned fields.

## Step 7: Add exception handling

In addition to checking HTTP status codes, handle connection and timeout errors.

```python
try:
    response = requests.get(
        API_URL,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    data = response.json()
    print("Request successful")

except requests.exceptions.HTTPError as error:
    print("HTTP error:", error)

except requests.exceptions.Timeout:
    print("The request timed out")

except requests.exceptions.ConnectionError:
    print("Could not connect to the API")

except requests.exceptions.RequestException as error:
    print("Request error:", error)

except ValueError:
    print("The response could not be decoded as JSON")
```

`raise_for_status()` raises an HTTP error for unsuccessful status codes, allowing the application to handle them through the exception block.

## Step 8: Understand the returned data

The API response contains location metadata, information about the forecast, and hourly forecast data.

The following table shows how to access commonly used fields in a single-location response.

| Response field | Python access example |
|---|---|
| Latitude | `location.get("latitude")` |
| Longitude | `location.get("longitude")` |
| Timezone | `location.get("timezone")` |
| UTC offset | `location.get("utc_offset_seconds")` |
| Elevation | `location.get("elevation")` |
| Forecast timestamps | `hourly.get("time", [])` |
| Temperature | `hourly.get("temperature_2m", [])` |
| Relative humidity | `hourly.get("relative_humidity_2m", [])` |
| Precipitation | `hourly.get("precipitation", [])` |

The `hourly_units` object contains the units associated with the requested hourly variables. For example, temperature may be returned in degrees Celsius or Fahrenheit, depending on the request parameters.

When processing multiple locations, access these fields separately for each location object in the response array.