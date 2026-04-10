from flask import Flask, jsonify
import paho.mqtt.client as mqtt
import time
import ssl

# ======================
# CONFIG MQTT
# ======================
BROKER = "756f750434fc4902a62fef33e6d1eb12.s1.eu.hivemq.cloud"
PORT = 8883
USERNAME = "bagas"
PASSWORD = "Bagas123"

TOPIC_CPU = "bagassw_2026/server/cpu"
TOPIC_MEMORY = "bagassw_2026/server/memory"

app = Flask(__name__)

# ======================
# DATA STORE
# ======================
data_store = {
    "cpu": 0,
    "memory": 0
}

last_update = {
    "cpu": 0,
    "memory": 0
}

TIMEOUT = 30


# ======================
# MQTT CALLBACK
# ======================
def on_connect(client, userdata, flags, rc):
    print("Connected:", rc)

    # 🔥 Subscribe hanya CPU & Memory
    client.subscribe(TOPIC_CPU, qos=1)
    client.subscribe(TOPIC_MEMORY, qos=1)


def on_message(client, userdata, msg):
    topic = msg.topic
    payload = msg.payload.decode()
    now = time.time()

    print("📩", topic, payload)

    if topic == TOPIC_CPU:
        data_store["cpu"] = float(payload)
        last_update["cpu"] = now

    elif topic == TOPIC_MEMORY:
        data_store["memory"] = float(payload)
        last_update["memory"] = now


# ======================
# MQTT SETUP
# ======================
client = mqtt.Client()
client.username_pw_set(USERNAME, PASSWORD)
client.tls_set(cert_reqs=ssl.CERT_REQUIRED)
client.connect(BROKER, PORT, 60)
client.on_connect = on_connect
client.on_message = on_message


client.loop_start()


# ======================
# API DATA
# ======================
@app.route("/data")
def data():
    now = time.time()

    def status_check(key):
        return "ONLINE" if now - last_update[key] < TIMEOUT else "OFFLINE"

    return jsonify({
        "cpu": data_store["cpu"],
        "memory": data_store["memory"],
        "cpu_status": status_check("cpu"),
        "memory_status": status_check("memory")
    })


# ======================
# DASHBOARD UI
# ======================
@app.route("/")
def dashboard():
    return """
    <html>
    <head>
    <style>
    body {
        font-family: 'Segoe UI';
        background: linear-gradient(135deg, #1d2b64, #f8cdda);
        text-align: center;
        color: white;
    }

    h1 { margin-top: 30px; }

    .container {
        display: flex;
        justify-content: center;
        gap: 30px;
        margin-top: 50px;
    }

    .card {
        width: 220px;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 10px 20px rgba(0,0,0,0.2);
    }

    .cpu { background: #3498db; }
    .memory { background: #2ecc71; }

    .value {
        font-size: 40px;
        margin-top: 10px;
    }

    .status {
        margin-top: 10px;
        font-weight: bold;
    }

    .online { color: #00ff88; }
    .offline { color: #ff4d4d; }
    </style>
    </head>

    <body>

    <h1>📊 Monitoring Subscriber Terbatas(CPU & Memory Only)</h1>

    <div class="container">

        <div class="card cpu">
            CPU
            <div id="cpu" class="value">0%</div>
            <div id="cpu_status" class="status">...</div>
        </div>

        <div class="card memory">
            Memory
            <div id="memory" class="value">0%</div>
            <div id="memory_status" class="status">...</div>
        </div>

    </div>

    <script>
    function updateData() {
        fetch('/data')
        .then(res => res.json())
        .then(data => {

            document.getElementById('cpu').innerText = data.cpu + "%";
            document.getElementById('memory').innerText = data.memory + "%";

            function setStatus(id, status) {
                let el = document.getElementById(id);
                el.innerText = status;
                el.className = "status " + (status === "ONLINE" ? "online" : "offline");
            }

            setStatus("cpu_status", data.cpu_status);
            setStatus("memory_status", data.memory_status);
        });
    }

    updateData();
    setInterval(updateData, 10000); // tetap 10 detik

    </script>

    </body>
    </html>
    """


# ======================
# RUN
# ======================
if __name__ == "__main__":
    app.run(debug=True, port=5001)