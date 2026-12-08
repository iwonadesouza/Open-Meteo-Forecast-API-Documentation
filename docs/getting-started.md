# Getting Started

This guide walks you through making your first request to the Open-Meteo Forecast API and examining the response.

## Prerequisites

Before you begin, make sure you have:

- An internet connection.
- Access to a command-line terminal.
- A basic understanding of HTTP requests and JSON.

For the Python example, you will also need Python installed.

## Step 1: Understand the API endpoint

The Forecast API uses this endpoint:

`https://api.open-meteo.com/v1/forecast`

The API accepts HTTP GET requests. You provide the required geographic coordinates and specify the weather data you want to retrieve through query parameters.

## Step 2: Make your first request

The following example requests hourly temperature, relative humidity, and precipitation data for a location near Berlin, Germany.

### Request URL

```text
https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&hourly=temperature_2m,relative_humidity_2m,precipitation
```

### Request parameters

| Parameter | Example value | Description |
|---|---|---|
| `latitude` | `52.52` | Geographic latitude of the requested location. |
| `longitude` | `13.41` | Geographic longitude of the requested location. |
| `hourly` | `temperature_2m,relative_humidity_2m,precipitation` | Comma-separated list of hourly weather variables. |

## Step 3: Send the request using cURL

Run the following command in your terminal:

```bash
curl "https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&hourly=temperature_2m,relative_humidity_2m,precipitation"
```

A successful request returns a JSON response containing location metadata and the requested hourly forecast data.

## Step 4: Understand the response

The response contains two main types of information:

**Location metadata**

- `latitude` and `longitude`: coordinates of the returned location.
- `timezone`: timezone used for the forecast timestamps.
- `utc_offset_seconds`: offset from UTC in seconds.
- `elevation`: elevation of the location in metres.

**Hourly forecast data**

- `time`: timestamps for the forecast records.
- `temperature_2m`: temperature measured at 2 metres above ground.
- `relative_humidity_2m`: relative humidity at 2 metres above ground.
- `precipitation`: precipitation amount.

The `hourly_units` object provides the measurement units associated with the requested variables.

## Step 5: Check the HTTP response

When testing the API, inspect the HTTP status code before processing the response body.

| Status code | Meaning |
|---|---|
| `200` | The request was successful. |
| `400` | The request contains invalid or unsupported parameter values. |

A successful response should contain valid JSON data. If the request fails, inspect the error response for information about the invalid parameter.

## Next steps

After making your first successful request, continue with:

- [API Reference](api-reference.md) to learn about request parameters.
- [Response Reference](response-reference.md) to understand the response structure.
- [cURL Tutorial](tutorials/curl.md) for more command-line examples.
- [Python Tutorial](tutorials/python.md) to retrieve and process forecast data using Python.