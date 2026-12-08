# API Reference

## Overview

The Open-Meteo Forecast API provides weather forecast data for one or more geographic locations.

This reference describes the endpoint, request method, query parameters, and request behaviour.

## Endpoint

| Property | Value |
|---|---|
| Endpoint | `https://api.open-meteo.com/v1/forecast` |
| HTTP method | `GET` |
| Response format | JSON |

## Request parameters

The following parameters were used during the API research and testing phase.

### Location parameters

| Parameter | Type | Description | Example |
|---|---|---|---|
| `latitude` | Number or comma-separated numbers | Latitude of the requested location or locations. Valid range: -90 to 90. | `52.52` |
| `longitude` | Number or comma-separated numbers | Longitude of the requested location or locations. Valid range: -180 to 180. | `13.41` |

**Multiple locations:** You can provide multiple latitude and longitude values as comma-separated lists. The two lists must contain the same number of coordinates.

Example:

```text
latitude="52.52,48.85",
longitude="13.41,2.35"
```

The API returns a collection of location results for a multi-location request.

### Forecast parameters

| Parameter | Type | Description | Example |
|---|---|---|---|
| `hourly` | Comma-separated string | Specifies the hourly weather variables to retrieve. | `temperature_2m,precipitation` |
| `forecast_days` | Integer | Specifies the number of forecast days. The tested API accepted values from 0 to 16. | `3` |

Examples of hourly variables used in this project:

- `temperature_2m`
- `relative_humidity_2m`
- `precipitation`

The API rejects unrecognized hourly variable names with an HTTP 400 response.

### Unit and timezone parameters

| Parameter | Type | Description | Example |
|---|---|---|---|
| `temperature_unit` | String | Selects the temperature measurement unit. | `fahrenheit` |
| `timezone` | String | Specifies the timezone used for returned timestamps. | `Europe/Berlin` |

The temperature unit values tested in this project include:

- `celsius`
- `fahrenheit`

The API rejected `kelvin` during testing.

The following timezone configurations were tested:

- `Europe/Berlin`
- `UTC`
- `auto`

When `timezone=auto` was used with multiple locations, the API returned a local timezone for each location.

When the timezone parameter was omitted, the tested responses used GMT.

## Example request

The following request retrieves three days of hourly forecast data for Berlin:

```text
https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&hourly=temperature_2m,relative_humidity_2m,precipitation&forecast_days=3&timezone=Europe/Berlin
```

## Request validation and observed errors

The following behaviours were observed during API testing:

| Condition | Observed result |
|---|---|
| Latitude outside -90 to 90 | HTTP 400 |
| Longitude outside -180 to 180 | HTTP 400 |
| Different numbers of latitude and longitude values | HTTP 400 |
| Invalid hourly variable | HTTP 400 |
| Invalid temperature unit | HTTP 400 |
| Invalid timezone | HTTP 400 |
| `forecast_days=99` | HTTP 400; allowed range reported as 0 to 16 |
| `forecast_days=0` | HTTP 200; hourly arrays were empty |
| `forecast_days=16` | HTTP 200 |

These results describe the behaviour observed during this project's tests. They should not be treated as a complete list of all possible API validation rules.

## Important considerations

- Use matching numbers of latitude and longitude values when requesting multiple locations.
- Check the valid range of geographic coordinates before sending a request.
- Use supported variable names and parameter values.
- Check the HTTP status code before processing the response.
- Do not assume that a successful response always contains forecast records. For example, the tested request with `forecast_days=0` returned empty hourly arrays.

## Related documentation

- [Getting Started](getting-started.md)
- [Response Reference](response-reference.md)
- [Errors and Troubleshooting](errors-troubleshooting.md)
- [Python Tutorial](tutorials/python.md)