import json
import os
import random
import time
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv
from azure.iot.device import IoTHubDeviceClient, Message

# Load environment variables
load_dotenv()

# Load sensor configuration
BASE_DIR = Path(__file__).resolve().parent

with open(BASE_DIR / "config" / "sensor_config.json", "r") as file:
    config = json.load(file)

INTERVAL = config["interval_seconds"]

# Azure connection strings
CONNECTION_STRINGS = {
    "sensor-dows-lake": os.getenv("IOTHUB_CONNECTION_STRING_SENSOR_DOWS"),
    "sensor-fifth-avenue": os.getenv("IOTHUB_CONNECTION_STRING_SENSOR_FIFTH"),
    "sensor-nac": os.getenv("IOTHUB_CONNECTION_STRING_SENSOR_NAC")
}

# Connect to Azure when connection strings are available
clients = {}

for device_id, connection_string in CONNECTION_STRINGS.items():
    if connection_string:
        clients[device_id] = IoTHubDeviceClient.create_from_connection_string(
            connection_string
        )
        clients[device_id].connect()
        print(f"Connected to Azure: {device_id}")


def generate_sensor_data(sensor):
    """Generate a simulated sensor reading."""

    ice = sensor["ice_thickness_cm"] + random.uniform(-0.5, 0.5)

    data = {
        "deviceId": sensor["device_id"],
        "location": sensor["location"],
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "iceThicknessCm": round(ice, 2),
        "surfaceTemperatureC": round(random.uniform(-8, 1), 2),
        "snowAccumulationCm": round(random.uniform(0, 10), 2),
        "externalTemperatureC": round(random.uniform(-15, 2), 2)
    }

    return data


def send_sensor_data(sensor):
    """Generate and send one sensor reading."""

    data = generate_sensor_data(sensor)
    message = json.dumps(data)

    client = clients.get(sensor["device_id"])

    if client:
        client.send_message(Message(message))
        destination = "Azure IoT Hub"
    else:
        destination = "Local test mode"

    print(f"\nSending to {destination}:")
    print(json.dumps(data, indent=2))


try:
    print("Rideau Canal Sensor Simulator Started")
    print(f"Sending readings every {INTERVAL} seconds.")
    print(f"Number of sensors: {len(config['sensors'])}")

    if not clients:
        print("No Azure connections configured. Running locally.")

    while True:
        for sensor in config["sensors"]:
            send_sensor_data(sensor)

        print("\nWaiting for next readings...\n")
        time.sleep(INTERVAL)

except KeyboardInterrupt:
    print("\nSensor simulator stopped.")

finally:
    for client in clients.values():
        client.shutdown()
