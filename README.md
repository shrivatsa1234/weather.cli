# weather.cli

A lightweight terminal-based Python application built for that connects to the Open-Meteo public weather API, fetches 24 hour forecast data of whole day in JSON format, and displays it directly in the terminal.

---

## Project Description

This program uses Python's standard library (`urllib.request` and `json`) to send an HTTP GET request to a keyless public REST API, process the received JSON response, and display the 24 hours  of temperature, relative humidity, and wind speed in the terminal of that day.

---

## API Name and Endpoint Used

* **API Name:** Open-Meteo Weather Forecast API
* **Endpoint:** `https://api.open-meteo.com/v1/forecast`
* **Full Request URL:**

  ```text
  https://api.open-meteo.com/v1/forecast?latitude=12.9172&longitude=74.856&hourly=temperature_2m,relative_humidity_2m,wind_speed_10m
  ```
* **Authentication:** None required (public API).

---

## Repository Structure

```text
weather.cli/
└── weather.py/
    ├── README.md
    └── weather1.py
```

* **File containing API integration code:** `weather.py/weather1.py` (or `weather1.py` when inside the `weather.py` folder)
* **File used to store the API key (Bonus Track):** Not applicable — this project uses a keyless public API and does not require a `.env` file or API key.

---

## Prerequisites

* Python 3.x
* No external packages required (uses only `urllib.request` and `json` from the standard library).

---

## Instructions to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/shrivatsa1234/weather.cli.git
   cd weather.cli/weather.py
   ```
2. Run the application:

   ```bash
   python weather1.py
   ```

   

---

## Expected Output

The script displays the first 6 hourly forecast entries in the following format:

```text
<time>|<temperature>°C|<relative_humidity>% RH |<wind_speed> Km/h
```

---

## Security Note

No API keys or `.env` files are stored in this repository because the Open-Meteo endpoint is publicly accessible without authentication.
