
### Actual result

- HTTP status: 200 OK
- Content type: application/json; charset=utf-8
- Requested latitude: 52.52
- Requested longitude: 13.41
- Returned latitude: 52.512604
- Returned longitude: 13.419517
- Timezone: Europe/Berlin
- Temperature unit: °C
- Relative humidity unit: %
- Precipitation unit: mm
- Number of time values: 24
- Number of temperature values: 24

### Observations

1. The API returned a successful JSON response.
2. The response contains location metadata and hourly forecast data.
3. The returned coordinates differ from the requested coordinates.
4. The hourly response contains 24 time values and 24
   temperature values for the tested one-day request.
5. Unit information is available in the hourly_units object.

### Validation

- [x] Request completed successfully.
- [x] Response was valid JSON.
- [x] Expected fields were present.
- [x] Time and temperature arrays have matching lengths.
- [x] Temperature unit was verified.
- [x] Results recorded.



## Test 002: Retrieve multiple hourly variables

### Objective
Verify that the API returns multiple hourly weather
variables and that their arrays align with timestamps.

### Request parameters

- latitude: 52.52
- longitude: 13.41
- hourly: temperature_2m, relative_humidity_2m, precipitation
- forecast_days: 1
- timezone: auto

### Actual results

- HTTP status: 200
- Content type: application/json; charset=utf-8
- Returned latitude: 52.512604
- Returned longitude: 13.419517
- Timezone: Europe/Berlin
- UTC offset: 3600 seconds
- Elevation: 38.0 metres

### Variable units

| Variable | Unit |
|---|---|
| temperature_2m | °C |
| relative_humidity_2m | % |
| precipitation | mm |

### Array validation

| Array | Number of values |
|---|---:|
| time | 24 |
| temperature_2m | 24 |
| relative_humidity_2m | 24 |
| precipitation | 24 |

### Sample response values

| Time | Temperature | Humidity | Precipitation |
|---|---:|---:|---:|
| 00:00 | 2.7 | 94 | 0.0 |
| 01:00 | 2.6 | 92 | 0.0 |
| 02:00 | 2.3 | 90 | 0.0 |

### Observations

1. The API returned three hourly weather variables.
2. Each variable array contained 24 values.
3. Each variable array aligned with the 24 timestamps.
4. The response coordinates differed from the requested coordinates.
5. The response included location metadata and unit metadata.

### Status

PASSED

### Outstanding research questions

- Verify the measurement convention for precipitation.
- Verify the units and meaning of elevation.
- Investigate returned coordinate selection.
- Investigate timestamp formatting and timezone behaviour.



## Experiment 003: Temperature unit conversion

### Objective
Verify the effect of the temperature_unit parameter.

### Request parameter

| Parameter | Value |
|---|---|
| temperature_unit | fahrenheit |

### Results

| Variable | Previous unit | New unit |
|---|---|---|
| temperature_2m | °C | °F |
| relative_humidity_2m | % | % |
| precipitation | mm | mm |

### Sample values

| Time | Celsius | Fahrenheit |
|---|---:|---:|
| 00:00 | 2.7 | 36.9 |
| 01:00 | 2.6 | 36.7 |
| 02:00 | 2.3 | 36.2 |

### Observations

1. API returned HTTP 200.
2. Temperature values were converted to Fahrenheit.
3. hourly_units reflected the selected temperature unit.
4. Humidity remained in percent.
5. Precipitation remained in millimetres.
6. The response continued to contain 24 hourly records.

### Conclusion

The temperature_unit parameter controls the unit
used for returned temperature values.

### Status
PASSED



## Experiment 004: Time-zone behaviour

### Objective
Investigate how the timezone parameter affects
timestamps and response metadata.

### Test A: Automatic timezone

- timezone: auto
- Returned timezone: Europe/Berlin
- Timezone abbreviation: CET
- UTC offset: 3600 seconds
- First timestamp: 2026-12-04T00:00

### Test B: UTC

- timezone: UTC
- Returned timezone: GMT
- Timezone abbreviation: GMT
- UTC offset: 0 seconds
- First timestamp: 2026-12-04T00:00

### Observations

1. Both requests returned HTTP 200.
2. The automatic timezone resolved to Europe/Berlin.
3. The UTC request returned GMT with zero UTC offset.
4. Both requests returned 24 hourly records.
5. Temperature units remained Fahrenheit.
6. The first timestamps were identical as clock values,
   but represented different moments.

### Documentation considerations

- Explain the timezone parameter.
- Explain the utc_offset_seconds response field.
- Explain the relationship between timestamps and timezone.
- Document the daylight-saving limitation.

### Status
PASSED


## Test 005: Three-day forecast period

**Date:** 4 December 2026

**Purpose:** Verify how the `forecast_days` parameter affects the number of returned hourly records.

**Request parameters:**
- latitude: 52.52
- longitude: 13.41
- hourly: temperature_2m, relative_humidity_2m, precipitation
- forecast_days: 3
- timezone: UTC
- temperature_unit: fahrenheit

**Observed results:**
- HTTP status: 200
- Returned timezone: GMT
- UTC offset: 0
- Temperature unit: °F
- Humidity unit: %
- Precipitation unit: mm
- Returned timestamps: 72
- Temperature records: 72
- Humidity records: 72
- Precipitation records: 72
- Expected hourly records: 72
- Record count matches expectation: True

**Conclusion:**
The API returned 72 hourly timestamps and 72 values for each requested variable when `forecast_days` was set to 3. The arrays were consistent in length.

**Status:** Passed

### Experiment 006: Invalid forecast_days parameter

**Objective:** Verify how the API responds when `forecast_days` exceeds the permitted range.

**Request configuration:**
- Endpoint: `GET /v1/forecast`
- Parameter: `forecast_days`
- Supplied value: `99`
- Valid range: `0–16`

**Observed response:**
- HTTP status: `400 Bad Request`
- Content-Type: `application/json; charset=utf-8`
- Error flag: `true`
- Error reason: `Forecast days is invalid. Allowed range 0 to 16. Given 99.`

**Expected behaviour:** The API should reject the invalid parameter and return an informative error response.

**Actual behaviour:** The API returned HTTP 400 with a JSON error object containing `error` and `reason`.

**Result:** Passed. The API correctly rejected the invalid forecast period.

**Documentation implications:**
- Document the permitted range of `forecast_days` as 0–16.
- Include an example of the HTTP 400 error response.
- Explain that invalid parameter values result in an error response rather than a normal forecast response.

### Experiment 007: Minimum forecast_days value

**Objective:** Test the API's behaviour when `forecast_days` is set to its minimum documented value.

**Request configuration:**
- Endpoint: `GET /v1/forecast`
- Parameter: `forecast_days`
- Supplied value: `0`
- Documented range: `0–16`

**Observed response:**
- HTTP status: `200 OK`
- Content-Type: `application/json; charset=utf-8`
- Top-level response included `hourly` and `hourly_units`.
- The `time` array contained 0 records.
- The temperature, relative humidity, and precipitation arrays each contained 0 records.
- No forecast records were returned.

**Expected behaviour:** The API should accept the documented minimum value.

**Actual behaviour:** The API accepted the request and returned an empty hourly forecast.

**Result:** Passed. The minimum value was accepted, although no hourly forecast records were returned.

**Documentation implications:**
- Document the permitted `forecast_days` range as 0–16.
- Explain that a value of 0 can produce an empty hourly forecast.
- Ensure client examples handle empty arrays without attempting to access nonexistent records.

### Experiment 008: Maximum forecast_days value

**Objective:** Verify the API's behaviour when `forecast_days` is set to its maximum documented value.

**Request configuration:**
- Endpoint: `GET /v1/forecast`
- Parameter: `forecast_days`
- Supplied value: `16`
- Documented range: `0–16`
- Requested hourly variables: `temperature_2m`, `relative_humidity_2m`, `precipitation`

**Observed response:**
- HTTP status: `200 OK`
- Content-Type: `application/json; charset=utf-8`
- Returned time records: 384
- Temperature records: 384
- Relative humidity records: 384
- Precipitation records: 384

**Validation:**
- Expected records: 16 × 24 = 384
- Actual records: 384
- Record count matches expectation: True

**Result:** Passed. The API accepted the maximum documented forecast period and returned 384 hourly records for each requested variable.

**Documentation implications:**
- Document 16 as the maximum `forecast_days` value.
- Explain that requesting 16 forecast days can return up to 384 hourly records for a complete hourly dataset.
- Ensure examples and client applications can handle larger response arrays.

### Experiment 009: Missing latitude parameter

**Objective:** Verify how the API responds when the required `latitude` parameter is omitted.

**Request configuration:**
- Endpoint: `GET /v1/forecast`
- `latitude`: omitted
- `longitude`: 13.41
- Other parameters: unchanged

**Observed response:**
- HTTP status: `400 Bad Request`
- Content-Type: `application/json; charset=utf-8`
- Error flag: `true`
- Error reason: `Parameter 'latitude' and 'longitude' must have the same number of elements`

**Expected behaviour:** The API should reject a request that does not provide the required location coordinates.

**Actual behaviour:** The API returned HTTP 400 with a JSON error object.

**Result:** Passed. The API rejected the request with an informative parameter-validation error.

**Documentation implications:**
- Identify both `latitude` and `longitude` as required parameters.
- Explain that coordinate parameters must contain matching numbers of values.
- Include this error response in the troubleshooting section.

### Experiment 010: Missing longitude parameter

**Objective:** Verify how the API responds when the required `longitude` parameter is omitted.

**Request configuration:**
- Endpoint: `GET /v1/forecast`
- `latitude`: 52.52
- `longitude`: omitted
- Other parameters: unchanged

**Observed response:**
- HTTP status: `400 Bad Request`
- Content-Type: `application/json; charset=utf-8`
- Error flag: `true`
- Error reason: `Parameter 'latitude' and 'longitude' must have the same number of elements`

**Expected behaviour:** The API should reject a request that does not provide both required location coordinates.

**Actual behaviour:** The API returned HTTP 400 with the same validation message observed when latitude was omitted.

**Result:** Passed. The API correctly rejected the request.

**Documentation implications:**
- Document latitude and longitude as required parameters.
- Explain that both parameters must contain matching numbers of values.
- Reuse the same troubleshooting guidance for either missing coordinate.

### Experiment 011: Invalid latitude value

**Objective:** Verify how the API responds when latitude is outside its permitted geographic range.

**Request configuration:**
- Endpoint: `GET /v1/forecast`
- `latitude`: 999
- `longitude`: 13.41
- Other parameters: unchanged

**Observed response:**
- HTTP status: `400 Bad Request`
- Content-Type: `application/json; charset=utf-8`
- Error flag: `true`
- Error reason: `Latitude must be in range of -90 to 90°. Given: 999.0.`

**Expected behaviour:** The API should reject latitude values outside the permitted range.

**Actual behaviour:** The API returned HTTP 400 with a descriptive validation message.

**Result:** Passed. The API correctly rejected the invalid latitude.

**Documentation implications:**
- Document latitude as a numeric parameter with a range of -90 to 90 degrees.
- Explain that values outside this range result in HTTP 400.
- Include the observed error message in the troubleshooting section.

### Experiment 012: Invalid longitude value

**Objective:** Verify how the API responds when longitude is outside its permitted geographic range.

**Request configuration:**
- Endpoint: `GET /v1/forecast`
- `latitude`: 52.52
- `longitude`: 999
- Other parameters: unchanged

**Observed response:**
- HTTP status: `400 Bad Request`
- Content-Type: `application/json; charset=utf-8`
- Error flag: `true`
- Error reason: `Longitude must be in range of -180 to 180°. Given: 999.0.`

**Expected behaviour:** The API should reject longitude values outside the permitted range.

**Actual behaviour:** The API returned HTTP 400 with a descriptive validation message.

**Result:** Passed. The API correctly rejected the invalid longitude.

**Documentation implications:**
- Document longitude as a numeric parameter with a range of -180 to 180 degrees.
- Explain that values outside this range result in HTTP 400.
- Include the observed error message in the troubleshooting section.

### Experiment 013: Unsupported hourly variable

**Objective:** Verify how the API responds when the `hourly` parameter contains an unsupported variable.

**Request configuration:**
- Endpoint: `GET /v1/forecast`
- `hourly`: `temperature_2m,invalid_variable`
- `temperature_2m`: valid variable
- `invalid_variable`: unsupported variable
- Other parameters: unchanged

**Observed response:**
- HTTP status: `400 Bad Request`
- Content-Type: `application/json; charset=utf-8`
- Error flag: `true`
- Error reason: API returned an invalid-value message identifying the supplied hourly parameter value.

**Expected behaviour:** The API should reject an unsupported hourly variable.

**Actual behaviour:** The API rejected the complete hourly parameter value and returned HTTP 400.

**Result:** Passed. The API did not silently ignore the unsupported variable.

**Documentation implications:**
- Explain that `hourly` accepts supported variable names.
- Include valid variable names in the parameter reference.
- Warn users that an unsupported variable can cause the entire request to fail.
- Include an example of the HTTP 400 error response in troubleshooting documentation.

### Experiment 014: Empty hourly parameter

**Objective:** Verify how the API responds when the optional `hourly` parameter is supplied as an empty string.

**Request configuration:**
- Endpoint: `GET /v1/forecast`
- `hourly`: empty string (`""`)
- Latitude: 52.52
- Longitude: 13.41
- Other parameters: unchanged

**Observed response:**
- HTTP status: `200 OK`
- Content-Type: `application/json; charset=utf-8`
- Top-level response included `hourly` and `hourly_units`.
- The expected `temperature_2m` unit entry was not available to the test script.
- The script reported a KeyError for `temperature_2m`.

**Expected behaviour:** The API should accept the empty optional parameter or return a validation error.

**Actual behaviour:** The API accepted the request with HTTP 200. The test script could not find the expected variable in the response.

**Result:** API request succeeded. Response validation was incomplete because the script assumed that requested variables would always be present.

**Documentation implications:**
- Distinguish an empty `hourly` value from a populated variable list.
- Document that clients should inspect the returned response before accessing individual variables.
- Avoid assuming that `hourly_units` always contains particular variable names.

### Experiment 015: Omitted hourly parameter

**Objective:** Compare the API response when the optional `hourly` parameter is omitted entirely.

**Request configuration:**
- Endpoint: `GET /v1/forecast`
- `hourly`: omitted
- Latitude: 52.52
- Longitude: 13.41
- Other parameters: unchanged

**Observed response:**
- HTTP status: `200 OK`
- Content-Type: `application/json; charset=utf-8`
- Returned top-level fields:
  - `latitude`
  - `longitude`
  - `generationtime_ms`
  - `utc_offset_seconds`
  - `timezone`
  - `timezone_abbreviation`
  - `elevation`
- The `hourly` and `hourly_units` fields were absent.

**Expected behaviour:** The API should accept a request that omits the optional hourly parameter.

**Actual behaviour:** The API returned HTTP 200 with location metadata and no hourly forecast fields.

**Result:** Passed. The API accepted the request and omitted hourly forecast data.

**Documentation implications:**
- Document `hourly` as optional.
- Explain that hourly forecast fields are returned when hourly variables are requested.
- Make clear that clients should not assume the `hourly` object exists when the parameter is omitted.

### Experiment 016: Invalid temperature_unit value

**Objective:** Verify how the API responds when `temperature_unit` contains an unsupported value.

**Request configuration:**
- Endpoint: `GET /v1/forecast`
- `temperature_unit`: `kelvin`
- Other parameters: unchanged

**Observed response:**
- HTTP status: `400 Bad Request`
- Content-Type: `application/json; charset=utf-8`
- Error flag: `true`
- Error reason: `Invalid value at 'temperature_unit': Cannot initialize TemperatureUnit from invalid String value kelvin`

**Expected behaviour:** The API should reject unsupported temperature unit values.

**Actual behaviour:** The API returned HTTP 400 and identified `temperature_unit` as the invalid parameter.

**Result:** Passed. The API correctly rejected the unsupported value.

**Documentation implications:**
- Document the accepted temperature unit values.
- Identify Celsius as the default.
- Explain that Fahrenheit can be selected using `fahrenheit`.
- Include an invalid-value example in troubleshooting documentation.

### Experiment 017: Invalid timezone value

**Objective:** Verify how the API responds when the `timezone` parameter contains an unsupported timezone identifier.

**Request configuration:**
- Endpoint: `GET /v1/forecast`
- `timezone`: `Invalid/Timezone`
- Other parameters: unchanged

**Observed response:**
- HTTP status: `400 Bad Request`
- Content-Type: `application/json; charset=utf-8`
- Error flag: `true`
- Error reason: `Invalid timezone`

**Expected behaviour:** The API should reject an unsupported timezone identifier.

**Actual behaviour:** The API returned HTTP 400 with a JSON error object identifying the invalid timezone.

**Result:** Passed. The API correctly rejected the unsupported timezone.

**Documentation implications:**
- Explain that timezone identifiers must be valid.
- Provide examples such as `UTC` and `Europe/Berlin`.
- Explain the use of `auto` for automatically selecting the location's timezone.
- Include the invalid-timezone response in troubleshooting documentation.

### Experiment 018: Valid and invalid hourly variables combined

**Objective:** Determine how the API handles a request containing one supported hourly variable and one unsupported variable.

**Parameters tested:**
- `hourly`: `precipitation,invalid_variable`
- `forecast_days`: `1`
- `timezone`: `UTC`
- `temperature_unit`: `fahrenheit`

**Observed result:**
- HTTP status: `400`
- Content-Type: `application/json; charset=utf-8`
- Error: `Invalid value`
- The API rejected the combined hourly parameter value.

**Conclusion:** The API rejected the request even though `precipitation` is a supported variable. The presence of an unsupported variable caused the entire `hourly` parameter value to be rejected.

**Related experiment:** Experiment 013 also demonstrated rejection when `temperature_2m` was combined with `invalid_variable`.

### Experiment 019: Multiple locations in one request

**Objective:** Determine whether the API supports requesting forecasts for multiple geographic locations in a single request.

**Parameters tested:**
- `latitude`: `52.52,48.85`
- `longitude`: `13.41,2.35`
- `hourly`: `temperature_2m,precipitation`
- `forecast_days`: `1`
- `timezone`: `UTC`
- `temperature_unit`: `fahrenheit`

**Observed result:**
- HTTP status: `200`
- Content-Type: `application/json; charset=utf-8`
- Response data type: JSON array (Python list)
- Number of location results: `2`
- First location resolved coordinates: `52.512604, 13.419517`
- Second location resolved coordinates: `48.853382, 2.355208`
- Both locations returned 24 hourly temperature records and 24 precipitation records.
- Both results included location metadata, `hourly_units`, and `hourly`.
- The second result included an additional `location_id` field.

**Conclusion:** The API supports multiple locations in one request. The response is an array of location-specific forecast objects rather than a single location object. Each object contains its own metadata and hourly forecast data.

**Documentation consideration:** Explain the multi-location response structure and avoid assuming that every location object contains identical optional fields.

### Experiment 020: Automatic timezone resolution for multiple locations

**Objective:** Determine whether the API resolves timezones independently for multiple locations when `timezone=auto` is specified.

**Parameters tested:**
- `latitude`: `52.52,48.85`
- `longitude`: `13.41,2.35`
- `hourly`: `temperature_2m,precipitation`
- `forecast_days`: `1`
- `timezone`: `auto`
- `temperature_unit`: `fahrenheit`

**Observed result:**
- HTTP status: `200`
- Response data type: JSON array
- Number of location results: `2`
- First location timezone: `Europe/Berlin`
- Second location timezone: `Europe/Paris`
- Both locations returned 24 hourly temperature records and 24 precipitation records.

**Conclusion:** When `timezone=auto` is used with multiple locations, the API resolves the timezone independently for each location.

**Documentation consideration:** Explain that automatic timezone resolution can produce different local timezones within a single multi-location response.

### Experiment 022: Omit the timezone parameter for multiple locations

**Objective:** Determine the timezone behaviour when the optional timezone parameter is omitted from a multi-location request.

**Parameters tested:**
- `latitude`: `52.52,48.85`
- `longitude`: `13.41,2.35`
- `hourly`: `temperature_2m,precipitation`
- `forecast_days`: `1`
- `temperature_unit`: `fahrenheit`
- `timezone`: omitted

**Observed result:**
- HTTP status: `200`
- Response data type: JSON array
- Number of location results: `2`
- Both locations returned timezone: `GMT`
- Both locations returned UTC offset: `0` seconds
- Both locations returned timezone abbreviation: `GMT`
- Both locations returned 24 hourly temperature records and 24 precipitation records.

**Comparison:**
- `timezone=auto` returned Europe/Berlin and Europe/Paris.
- `timezone=UTC` returned GMT for both locations.
- Omitting the timezone parameter also returned GMT for both locations.

**Conclusion:** For this tested request, omitting the timezone parameter produced the same timezone metadata as explicitly specifying UTC. Verify the documented default before publishing this as a general API behaviour.

### Experiment 023: Mismatched latitude and longitude counts

**Objective:** Determine how the API handles multi-location requests with different numbers of latitude and longitude values.

**Parameters tested:**
- `latitude`: `52.52,48.85` (2 values)
- `longitude`: `13.41` (1 value)
- `hourly`: `temperature_2m,precipitation`
- `forecast_days`: `1`
- `temperature_unit`: `fahrenheit`
- `timezone`: omitted

**Observed result:**
- HTTP status: `400`
- Error: `Parameter 'latitude' and 'longitude' must have the same number of elements`

**Conclusion:** The API rejects requests when the latitude and longitude parameters contain different numbers of values. Each latitude must have a corresponding longitude.

**Related experiments:** Experiments 009 and 010 tested requests with one of the coordinate parameters missing and returned the same validation error.

### Experiment 024: Invalid latitude in a multi-location request

**Objective:** Determine how the API handles a multi-location request containing one valid coordinate pair and one invalid latitude.

**Parameters tested:**
- `latitude`: `52.52,999`
- `longitude`: `13.41,2.35`
- `hourly`: `temperature_2m,precipitation`
- `forecast_days`: `1`
- `temperature_unit`: `fahrenheit`
- `timezone`: omitted

**Observed result:**
- HTTP status: `400`
- Error: `Latitude must be in range of -90 to 90°. Given: 999.0.`

**Conclusion:** The API rejected the entire multi-location request when one latitude value was outside the permitted range, even though the other coordinate pair was valid.

**Documentation consideration:** Explain the valid latitude range (-90 to 90 degrees) and clarify that coordinate validation applies to all locations in a multi-location request.

### Experiment 025: End-to-end multi-location forecast validation

**Objective:** Validate a successful three-day forecast request for two locations, including multiple hourly variables and automatic timezone resolution.

**Parameters tested:**
- `latitude`: `52.52,48.85`
- `longitude`: `13.41,2.35`
- `hourly`: `temperature_2m,relative_humidity_2m,precipitation`
- `forecast_days`: `3`
- `timezone`: `auto`
- `temperature_unit`: `fahrenheit`

**Observed result:**
- HTTP status: `200`
- Content-Type: `application/json; charset=utf-8`
- Response data type: JSON array
- Number of location results: `2`
- Berlin timezone: `Europe/Berlin`
- Paris timezone: `Europe/Paris`
- Both locations returned the three requested hourly variables.
- Temperature records: 72 per location.
- Precipitation records: 72 per location.
- Relative humidity fields were present in both location objects.
- UTC offset: 3600 seconds for both locations.

**Validation:** The returned temperature and precipitation record counts matched the expected 72 records (3 × 24) for each location. Time and relative humidity array lengths require an additional check.

**Conclusion:** The API successfully returned three days of hourly forecast data for two locations in a single request, with location-specific timezone metadata.

**Final validation results:**

| Array | Berlin | Paris |
|---|---:|---:|
| `time` | 72 | 72 |
| `temperature_2m` | 72 | 72 |
| `relative_humidity_2m` | 72 | 72 |
| `precipitation` | 72 | 72 |

**Validation result:** All four arrays contained 72 records for both locations. The array lengths were consistent with the requested three-day forecast period.

**Final conclusion:** The multi-location request successfully returned two location-specific forecast objects. Each object contained all requested hourly variables, matching time arrays, and location-specific timezone metadata.

### Python tutorial — Complete script validation

**Test file:** `research/test_python_tutorial.py`

**Test date:** 8 December 2026

**Result:** Passed

**Request configuration:**
- Endpoint: `https://api.open-meteo.com/v1/forecast`
- Locations: Berlin and Paris
- Hourly variables: `temperature_2m`, `relative_humidity_2m`, `precipitation`
- Forecast period: 3 days
- Timezone: `auto`
- Timeout: 30 seconds

**Observed results:**
- HTTP status: 200
- Response contained two location objects.
- Berlin returned 72 hourly records.
- Paris returned 72 hourly records.
- The script successfully displayed the first three hourly records for each location.
- Location metadata and hourly forecast values were processed successfully.

**Conclusion:** The complete Python example successfully retrieved and processed a multi-location forecast response from the Open-Meteo Forecast API.

### Python tutorial — HTTP error handling validation

**Test file:** `research/test_python_tutorial.py`

**Test input:** `forecast_days=99`

**Expected result:** HTTP 400 error handled by the HTTPError exception block.

**Actual result:**
- API returned HTTP 400 Bad Request.
- The script displayed the HTTP error message.
- No unhandled exception occurred.

**Conclusion:** HTTP error handling works as expected. The script successfully catches unsuccessful HTTP responses using `raise_for_status()` and the `HTTPError` exception handler.

### cURL tutorial — Single-location request validation

**Test environment:** Windows PowerShell

**Command:** `curl.exe -G` with `--data-urlencode` parameters

**Endpoint:** `https://api.open-meteo.com/v1/forecast`

**Result:** Passed

**Observed results:**
- Request completed successfully.
- Response format was JSON.
- HTTP status was 200.
- Returned location: Berlin.
- Returned timezone: Europe/Berlin.
- Three forecast days were returned.
- 72 hourly records were returned for each requested variable.
- Temperature, relative humidity, and precipitation values were present.
- Corresponding units were returned in `hourly_units`.

**Conclusion:** The cURL example works in Windows PowerShell and successfully retrieves a single-location forecast.

### cURL tutorial — Multi-location request validation

**Test environment:** Windows PowerShell

**Result:** Passed

**Request configuration:**
- Locations: Berlin and Paris
- Hourly variables: temperature, relative humidity, precipitation
- Forecast period: 3 days
- Timezone: auto

**Observed results:**
- Response format: JSON array
- Number of location objects: 2
- Berlin returned 72 hourly records.
- Paris returned 72 hourly records.
- Both locations returned their own coordinates, timezone, elevation, hourly units, and forecast data.

**Conclusion:** The multi-location cURL example successfully retrieves and returns forecast data for two locations.