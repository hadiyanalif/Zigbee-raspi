import paho.mqtt.client as mqtt
import json
from src.forwarder import forward_to_mqtt
from config.config import *

# Fungsi callback untuk saat terhubung dengan broker MQTT
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Koneksi berhasil ke broker MQTT.")
        client.subscribe(ZIGBEE2MQTT_TOPIC)  # Subscribe ke topik Zigbee2MQTT
    else:
        print(f"Error koneksi: {rc}")

# Fungsi callback untuk menerima pesan dari broker MQTT
def on_message(client, userdata, msg):
    try:
        # Mengurai pesan yang diterima
        payload = json.loads(msg.payload.decode('utf-8'))
        print(f"Pesan diterima: {payload}")
        # Meneruskan data ke server MQTT lainnya
        forward_to_mqtt(payload)
    except json.JSONDecodeError:
        print("Pesan tidak bisa diparse ke dalam format JSON.")
    except Exception as e:
        print(f"Error: {str(e)}")

# Fungsi untuk setup MQTT client
def setup_mqtt_client():
    client = mqtt.Client("zigbee_bridge")
    client.username_pw_set(MQTT_USER, MQTT_PASSWORD)
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect(MQTT_BROKER, MQTT_PORT, 60)
    return client
