# Retrieve Forecast Data Using cURL

## Overview

This tutorial explains how to retrieve hourly weather forecast data from the Open-Meteo Forecast API using cURL.

cURL is a command-line tool that allows you to send HTTP requests and inspect server responses.

By the end of this tutorial, you will be able to:

- Send a GET request to the Forecast API.
- Specify geographic coordinates.
- Request multiple hourly weather variables.
- Configure the forecast period and timezone.
- Inspect the JSON response.

## Prerequisites

Before starting, make sure you have:

- cURL installed on your system.
- Access to a terminal or command prompt.
- An internet connection.

On Windows, open PowerShell and check whether cURL is available:

```powershell
curl.exe --version
```

## Step 1: Send a basic request

The following request retrieves hourly temperature, relative humidity, and precipitation data for a location near Berlin.

```powershell
curl.exe -G "https://api.open-meteo.com/v1/forecast" `
    --data-urlencode "latitude=52.52" `
    --data-urlencode "longitude=13.41" `
    --data-urlencode "hourly=temperature_2m,relative_humidity_2m,precipitation"
```

The API returns a JSON response containing location metadata and hourly forecast data.

## Step 2: Specify the forecast period

Use the `forecast_days` parameter to specify the number of forecast days.

For example, the following request retrieves three days of forecast data:

```powershell
curl.exe -G "https://api.open-meteo.com/v1/forecast" `
    --data-urlencode "latitude=52.52" `
    --data-urlencode "longitude=13.41" `
    --data-urlencode "hourly=temperature_2m,relative_humidity_2m,precipitation" `
    --data-urlencode "forecast_days=3"
```

A three-day hourly forecast contains 72 hourly records when all requested records are available.

## Step 3: Specify the timezone

Use the `timezone` parameter to control the timezone used for forecast timestamps.

For example:

```powershell
curl.exe -G "https://api.open-meteo.com/v1/forecast" `
    --data-urlencode "latitude=52.52" `
    --data-urlencode "longitude=13.41" `
    --data-urlencode "hourly=temperature_2m,precipitation" `
    --data-urlencode "forecast_days=3" `
    --data-urlencode "timezone=Europe/Berlin"
```

The example uses URL encoding for the slash in the timezone identifier.

You can also use `timezone=auto` to request the local timezone for the specified location.

## Step 4: Change the temperature unit

Use the `temperature_unit` parameter to request Fahrenheit instead of the default Celsius unit.

```powershell
curl.exe -G "https://api.open-meteo.com/v1/forecast"`
    --data-urlencode "latitude=52.52"`
    --data-urlencode "longitude=13.41"`
    --data-urlencode "hourly=temperature_2m"`
    --data-urlencode "temperature_unit=fahrenheit"
```

Check the `hourly_units` object in the response to confirm the returned measurement unit.

## Step 5: Retrieve forecasts for multiple locations

You can request forecast data for multiple locations by providing comma-separated latitude and longitude values.

```powershell
curl.exe -G "https://api.open-meteo.com/v1/forecast" `
  --data-urlencode "latitude=52.52,48.85" `
  --data-urlencode "longitude=13.41,2.35" `
  --data-urlencode "hourly=temperature_2m,relative_humidity_2m,precipitation" `
  --data-urlencode "forecast_days=3" `
  --data-urlencode "timezone=auto"
```

The response is a JSON array containing one result for each location.

Each location result contains its own metadata and hourly forecast data.

## Step 6: Inspect the response

When you send a request, inspect the response for:

- Location coordinates.
- Timezone information.
- Requested hourly variables.
- Measurement units.
- Forecast timestamps.
- HTTP status code.

A successful request returns HTTP `200`.

An invalid request may return HTTP `400`, accompanied by an error message.

## Troubleshooting

| Problem | What to check |
|---|---|
| cURL command not recognized | Confirm that cURL is installed and available in your system PATH. |
| HTTP 400 response | Review the query parameters and error message. |
| Invalid coordinate values | Check latitude and longitude ranges. |
| Invalid variable name | Verify the hourly variable name. |
| Unexpected response structure | Check whether the request contains one or multiple locations. |

## Next steps

- [API Reference](../api-reference.md)
- [Response Reference](../response-reference.md)
- [Errors and Troubleshooting](../errors-troubleshooting.md)
- [Python Tutorial](python.md)