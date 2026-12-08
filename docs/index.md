# Open-Meteo Forecast API

This guide explains how to work with the Open-Meteo Forecast API. It covers the request structure, available parameters, response format, practical integration examples, and common errors.

> **Project note:** This is an independent technical documentation portfolio project. It is not official Open-Meteo documentation and is not affiliated with or endorsed by Open-Meteo.

## What is the Forecast API?

The Open-Meteo Forecast API provides weather forecast data for specified geographic coordinates.

You can use the API to:

- Request hourly weather variables for a location.
- Retrieve forecasts for multiple locations in one request.
- Configure forecast duration and timezone.
- Select measurement units for supported variables.
- Process the returned data in an application or script.

The API returns data in JSON format.

## API endpoint

The Forecast API uses the following endpoint:

`https://api.open-meteo.com/v1/forecast`

**HTTP method:** `GET`

A request includes geographic coordinates and the forecast parameters you want to retrieve.

## Who is this guide for?

This guide is intended primarily for developers who have some programming experience but are new to the Open-Meteo Forecast API.

It may also be useful to technical leads and software architects evaluating how to retrieve and integrate forecast data into an application.

You should be familiar with basic HTTP requests and JSON. Experience with Python is helpful for the Python tutorial, but it is not required to understand the API concepts.

## What you'll learn

By following this guide, you will learn how to:

- Construct a request to the Forecast API.
- Specify latitude, longitude, and forecast parameters.
- Select hourly weather variables.
- Configure forecast duration, timezone, and supported units.
- Understand the structure of a successful JSON response.
- Retrieve and process forecast data using Python or cURL.
- Recognize common request errors and troubleshoot them.

## Documentation structure

Use the following sections to find the information you need:

| Section | Description |
|---|---|
| [Getting Started](getting-started.md) | Make your first Forecast API request. |
| [API Reference](api-reference.md) | Understand the endpoint and request parameters. |
| [Response Reference](response-reference.md) | Explore the response structure and returned fields. |
| [cURL Tutorial](tutorials/curl.md) | Send a request from the command line. |
| [Python Tutorial](tutorials/python.md) | Send a request and process the response using Python. |
| [Errors and Troubleshooting](errors-troubleshooting.md) | Understand common errors and how to resolve them. |
| [Usage and Licensing](usage-licensing.md) | Review usage considerations and licensing information. |

## About this project

This documentation project was created as a technical writing portfolio exercise. The API was explored through practical requests and response validation before the documentation was drafted.

The examples and explanations in this guide are based on that research and should be checked against the current [Open-Meteo documentation](https://open-meteo.com/en/docs) before being used in production.

