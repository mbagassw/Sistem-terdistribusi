import paho.mqtt.client as mqtt
import time
import psutil
import ssl

BROKER = "756f750434fc4902a62fef33e6d1eb12.s1.eu.hivemq.cloud"
PORT = 8883
USERNAME = "bagas"
PASSWORD = "Bagas123"

TOPIC_BATTERY = "bagassw_2026/server/battery"
TOPIC_STATUS = "bagassw_2026/server/battery_status"

client = mqtt.Client()
client.username_pw_set(USERNAME, PASSWORD)
client.tls_set(cert_reqs=ssl.CERT_REQUIRED)

client.connect(BROKER, PORT, 60)
client.loop_start()

while True:
    battery = psutil.sensors_battery()

    if battery:
        percent = battery.percent
        status = "IN CHARGE" if battery.power_plugged else "ON BATTERY"
    else:
        percent = 0
        status = "UNKNOWN"

    client.publish(TOPIC_BATTERY, percent, qos=1)
    client.publish(TOPIC_STATUS, status, qos=1)

    print("Battery:", percent, status)

    time.sleep(10)