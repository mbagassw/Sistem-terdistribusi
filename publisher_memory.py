import paho.mqtt.client as mqtt
import time
import psutil
import ssl

BROKER = "756f750434fc4902a62fef33e6d1eb12.s1.eu.hivemq.cloud"
PORT = 8883
USERNAME = "bagas"
PASSWORD = "Bagas123"

TOPIC_MEMORY = "bagassw_2026/server/memory"

client = mqtt.Client()
client.username_pw_set(USERNAME, PASSWORD)
client.tls_set(cert_reqs=ssl.CERT_REQUIRED)

client.connect(BROKER, PORT, 60)
client.loop_start()

while True:
    memory = psutil.virtual_memory().percent
    client.publish(TOPIC_MEMORY, memory, qos=1)
    print("Memory:", memory)
    time.sleep(10)