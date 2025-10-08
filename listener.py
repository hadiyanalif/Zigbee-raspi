import paho.mqtt.client as mqtt
from config.config import *

# Fungsi callback ketika terhubung ke broker
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print(f"Berhasil terhubung ke broker MQTT pada {MQTT_BROKER}")
        client.subscribe(ZIGBEE2MQTT_TOPIC)  # Subscribe topik Zigbee2MQTT
    else:
        print(f"Gagal terhubung dengan kode {rc}")

# Fungsi callback untuk menangani pesan yang diterima
def on_message(client, userdata, msg):
    try:
        # Mengurai data yang diterima
        payload = msg.payload.decode('utf-8')
        print(f"Pesan diterima dari Zigbee2MQTT: {payload}")
        # Kirim data ke server MQTT
        # Anda dapat memproses atau meneruskan data di sini
    except Exception as e:
        print(f"Error saat memproses pesan: {str(e)}")

# Setup dan jalankan client MQTT
def setup_listener():
    client = mqtt.Client("zigbee_listener")
    client.username_pw_set(MQTT_USER, MQTT_PASSWORD)
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect(MQTT_BROKER, MQTT_PORT, 60)
    return client
