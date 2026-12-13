# rideau-canal-sensor-simulation

## Overview
Python-based IoT sensor simulator for the Rideau Canal Skateway monitoring system.

The simulator generates readings from three locations:
- Dow's Lake
- Fifth Avenue
- NAC

## Technologies
- Python
- Azure IoT Device SDK
- JSON

## Sensor Measurements
Each sensor generates:
- Ice thickness (cm)
- Surface temperature (C)
- Snow accumulation (cm)
- External temperature (C)
- Timestamp

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Copy `.env.example` to `.env` and add the Azure IoT Hub device connection strings.

The simulator can also run locally without Azure credentials.

## Usage

Run:

```bash
python sensor_simulator.py
```

The simulator sends readings every 10 seconds.

Press CTRL+C to stop.

## Project Structure

- sensor_simulator.py: Main simulation script
- config/sensor_config.json: Sensor configuration
- requirements.txt: Python dependencies
- .env.example: Environment variable template

## Data Format

Example:

```json
{
  "deviceId": "sensor-dows-lake",
  "location": "Dows Lake",
  "timestamp": "2026-12-12T18:00:00+00:00",
  "iceThicknessCm": 32.15,
  "surfaceTemperatureC": -4.5,
  "snowAccumulationCm": 3.2,
  "externalTemperatureC": -9.5
}
```

## Troubleshooting

- Connection errors: Check the IoT Hub device connection strings.
- Missing packages: Run `pip install -r requirements.txt`.
- PowerShell activation blocked: Run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned`.
- IoT Hub Connectivity: Had issues connecting the Python simulator to Azure IoT Hub. Resolved by checking device connection strings and environment variables.
- PowerShell Configuration: Encountered execution policy restrictions when activating the Python virtual environment. Resolved using a temporary process-level execution policy change.
- Azure App Service Deployment: Initially encountered HTTP 403 and 500 errors. Resolved by configuring `web.config` and correcting application settings.
- GitHub Actions: The deployment workflow initially failed because the project did not have a test script. Added a basic test script to `package.json`.

