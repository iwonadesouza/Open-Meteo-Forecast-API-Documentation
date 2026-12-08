# Errors and Troubleshooting

## Overview

The Open-Meteo Forecast API returns HTTP status codes to indicate whether a request was successful.

When a request contains invalid parameters, the API may return an HTTP 400 response with an error message describing the problem.

This guide covers common errors observed during API testing and explains how to troubleshoot them.

## Common HTTP status codes

| Status code | Meaning | Recommended action |
|---|---|---|
| `200` | Request successful. | Process the JSON response and validate the expected fields. |
| `400` | Invalid request or parameter value. | Review the request parameters and error message. |

## Common errors and solutions

### 1. Invalid latitude

**Observed error condition:** Latitude is outside the supported range.

**Example:**

```text
latitude=999
```

**Observed result:** HTTP 400.

**Solution:** Provide a latitude value between -90 and 90.

### 2. Invalid longitude

**Observed error condition:** Longitude is outside the supported range.

**Example:**

```text
longitude=999
```

**Observed result:** HTTP 400.

**Solution:** Provide a longitude value between -180 and 180.

### 3. Mismatched latitude and longitude values

**Observed error condition:** The request contains different numbers of latitude and longitude values.

**Example:**

```text
latitude=52.52,48.85
longitude=13.41
```

**Observed result:** HTTP 400.

**Solution:** Provide the same number of latitude and longitude values. Each latitude must have a corresponding longitude.

### 4. Invalid hourly variable

**Observed error condition:** The `hourly` parameter contains an unsupported variable name.

**Example:**

```text
hourly=temperature_2m,invalid_variable
```

**Observed result:** HTTP 400.

**Solution:** Check the variable name against the supported hourly variables in the official API documentation.

### 5. Invalid temperature unit

**Observed error condition:** An unsupported temperature unit is specified.

**Example:**

```text
temperature_unit=kelvin
```

**Observed result:** HTTP 400.

**Solution:** Use a supported value, such as `celsius` or `fahrenheit`.

### 6. Invalid timezone

**Observed error condition:** The request specifies an invalid timezone.

**Example:**

```text
timezone=Invalid/Timezone
```

**Observed result:** HTTP 400.

**Solution:** Use a valid timezone identifier, such as `Europe/Berlin`, or use `auto` where appropriate.

### 7. Invalid forecast period

**Observed error condition:** The requested forecast period exceeds the tested range.

**Example:**

```text
forecast_days=99
```

**Observed result:** HTTP 400. The error message reported an allowed range of 0 to 16.

**Solution:** Use a value within the supported range. Verify the current API specification before relying on this range.

## Successful requests that return unexpected data

Not every unexpected response is an HTTP error.

### Empty hourly arrays

**Observed condition:** The request uses:

```text
forecast_days=0
```

**Observed result:** HTTP 200, with empty hourly arrays.

**Solution:** Check that the response arrays contain records before accessing individual elements.

### Missing hourly fields

**Observed condition:** The request omits the `hourly` parameter.

**Observed result:** HTTP 200, but the response does not contain the `hourly` and `hourly_units` fields.

**Solution:** Include the required hourly variables in the request if your application needs hourly forecast data.

### Unexpected response structure for multiple locations

**Observed condition:** The request contains multiple latitude and longitude values.

**Observed result:** The response is a JSON array rather than a single JSON object.

**Solution:** Check the response data type before processing it. Iterate through the location results when the response is an array.

## General troubleshooting checklist

Before investigating an API integration issue, check the following:

- [ ] Confirm that the endpoint URL is correct.
- [ ] Confirm that the HTTP method is `GET`.
- [ ] Check that latitude and longitude values are valid.
- [ ] Ensure that multiple coordinate lists have matching lengths.
- [ ] Verify hourly variable names.
- [ ] Check supported temperature units.
- [ ] Verify timezone identifiers.
- [ ] Check the forecast period.
- [ ] Inspect the HTTP status code.
- [ ] Read the error response body.
- [ ] Validate the JSON structure before processing it.
- [ ] Check for missing fields and empty arrays.

## Recommended error-handling approach

Applications should not assume that every API request succeeds or returns the same response structure.

A robust integration should:

1. Send the API request.
2. Check the HTTP status code.
3. Handle unsuccessful responses.
4. Parse the JSON response only when appropriate.
5. Validate that the expected fields exist.
6. Check that forecast arrays contain data before accessing records.
7. Handle single-location and multi-location responses appropriately.

## Related documentation

- [Getting Started](getting-started.md)
- [API Reference](api-reference.md)
- [Response Reference](response-reference.md)
- [Python Tutorial](tutorials/python.md)