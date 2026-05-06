import psutil
import time
import json
import paho.mqtt.client as mqtt

BROKER = "10.0.2.2"            # IP do host
PORT = 1883                    # Porta padrão MQTT
TOPIC = "device/telemetry"     # Tópico MQTT

# Cria cliente MQTT
client = mqtt.Client()

# Conecta ao broker
client.connect(BROKER, PORT, 60)

while True:
    # Coleta dados do sistema
    data = {
        "cpu": psutil.cpu_percent(),
        "mem": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage('/').percent
    }

    try:
        # Publica dados no tópico
        client.publish(TOPIC, json.dumps(data))
    except Exception:
        pass

    time.sleep(5)