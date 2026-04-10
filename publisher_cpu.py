import paho.mqtt.client as mqtt
import time
import psutil
import ssl

BROKER = "756f750434fc4902a62fef33e6d1eb12.s1.eu.hivemq.cloud"
PORT = 8883
USERNAME = "bagas"
PASSWORD = "Bagas123"

TOPIC_CPU = "bagassw_2026/server/cpu"

client = mqtt.Client()
client.username_pw_set(USERNAME, PASSWORD)
client.tls_set(cert_reqs=ssl.CERT_REQUIRED)

client.connect(BROKER, PORT, 60)
client.loop_start()

while True:
    cpu = psutil.cpu_percent(interval=1)
    client.publish(TOPIC_CPU, cpu, qos=1)
    print("CPU:", cpu)
    time.sleep(10)