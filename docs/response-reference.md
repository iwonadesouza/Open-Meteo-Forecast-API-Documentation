# Response Reference

## Overview

The Open-Meteo Forecast API returns weather forecast data in JSON format.

The response contains location metadata, measurement units, and forecast values. Its structure depends on the parameters included in the request.

A single-location request returns a JSON object. A request containing multiple locations returns a JSON array containing one location object per requested location.

## Single-location response structure

For a successful request that includes hourly forecast variables, a single-location response contains the following top-level fields:

| Field | Description |
|---|---|
| `latitude` | Latitude of the returned location. |
| `longitude` | Longitude of the returned location. |
| `generationtime_ms` | Time taken to generate the response, in milliseconds. |
| `utc_offset_seconds` | UTC offset for the returned timezone, in seconds. |
| `timezone` | Timezone used for the forecast timestamps. |
| `timezone_abbreviation` | Abbreviation of the returned timezone. |
| `elevation` | Elevation of the location, in metres. |
| `hourly_units` | Measurement units for the requested hourly variables. |
| `hourly` | Hourly forecast data. |

The `hourly` and `hourly_units` fields are present when hourly data is requested. If the `hourly` parameter is omitted, these fields are not included in the response.

Other top-level fields, such as `current`, `current_units`, `daily`, and `daily_units`, may be included when the corresponding request parameters are specified.

## Location metadata

### `latitude` and `longitude`

These fields identify the coordinates of the returned location.

The API may return coordinates that differ slightly from the coordinates supplied in the request.

### `timezone`

Identifies the timezone used for the forecast timestamps.

For example, a request using `timezone=auto` returned:

- `Europe/Berlin` for the Berlin location.
- `Europe/Paris` for the Paris location.

### `utc_offset_seconds`

Specifies the difference between the returned timezone and UTC, in seconds. 

The returned UTC offset is fixed for the response. It does not automatically change if a daylight-saving transition occurs within the forecast period. Applications requiring daylight-saving-aware local times should account for this when processing timestamps.

For example, the Berlin response observed during testing returned an offset of `3600` seconds.

### `elevation`

Specifies the elevation of the returned location in metres.

## The `hourly` object

The `hourly` object contains arrays of timestamps and forecast values.

For example, a request containing the following hourly variables:

```text
hourly=temperature_2m,relative_humidity_2m,precipitation
```

returns corresponding arrays:

| Field | Description | Example unit |
|---|---|---|
| `time` | Forecast timestamps. | ISO 8601 date-time |
| `temperature_2m` | Temperature at 2 metres above ground. | °C |
| `relative_humidity_2m` | Relative humidity at 2 metres above ground. | % |
| `precipitation` | Precipitation amount. | mm |

The actual measurement units depend on the request parameters and API defaults.

## The `hourly_units` object

The `hourly_units` object identifies the measurement unit associated with each requested hourly variable.

For example, a response using the default temperature unit may contain:

```json
{
  "temperature_2m": "°C",
  "relative_humidity_2m": "%",
  "precipitation": "mm"
}
```

When `temperature_unit=fahrenheit` is specified, the temperature unit changes to `°F`.

## Multi-location responses

When a request contains multiple coordinate pairs, the API returns a JSON array.

Each array element represents one location and contains its own metadata and forecast data.

For example, the following request uses two locations:

The following simplified example uses the coordinates returned by the API during testing. These may differ slightly from the coordinates supplied in the request.

```text
latitude=52.52,48.85
longitude=13.41,2.35
```

The response has this general structure:

```json
[
  {
    "latitude": 52.512604,
    "longitude": 13.419517,
    "timezone": "Europe/Berlin",
    "hourly": {
      "time": [],
      "temperature_2m": [],
      "relative_humidity_2m": [],
      "precipitation": []
    }
  },
  {
    "latitude": 48.853382,
    "longitude": 2.355208,
    "timezone": "Europe/Paris",
    "hourly": {
      "time": [],
      "temperature_2m": [],
      "relative_humidity_2m": [],
      "precipitation": []
    }
  }
]
```

This is a simplified structural example, not a complete API response.

During testing, a three-day request returned 72 values in each hourly array for both locations.

## Understanding array alignment

The arrays inside the `hourly` object correspond by index.

For example:

- `time[0]` corresponds to `temperature_2m[0]`.
- `time[0]` corresponds to `relative_humidity_2m[0]`.
- `time[0]` corresponds to `precipitation[0]`.

When processing the response, use the same array index to associate a timestamp with its corresponding weather values.

For multi-location responses, perform this processing separately for each location object.

## Empty and missing hourly data

The response structure can vary depending on the request.

During testing, the following behaviours were observed:

| Request condition | Observed response |
|---|---|
| Valid hourly variables requested | Hourly data and unit information returned. |
| `hourly` parameter omitted | `hourly` and `hourly_units` fields absent. |
| `forecast_days=0` | HTTP 200; hourly arrays empty. |

Applications should check whether the expected fields exist and whether the arrays contain records before attempting to process them.

## Related documentation

- [Getting Started](getting-started.md)
- [API Reference](api-reference.md)
- [Python Tutorial](tutorials/python.md)
- [Errors and Troubleshooting](errors-troubleshooting.md)