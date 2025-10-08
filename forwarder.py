import paho.mqtt.client as mqtt
import json
from config.config import *

# Fungsi untuk meneruskan data ke server MQTT
def forward_to_mqtt(data):
    try:
        # Membuat koneksi ke server MQTT tujuan
        client = mqtt.Client("zigbee_bridge_forward")
        client.username_pw_set(MQTT_USER, MQTT_PASSWORD)
        client.connect(MQTT_BROKER, MQTT_PORT, 60)
        
        # Mengonversi data ke JSON dan mengirim ke topik server
        payload = json.dumps(data)
        client.publish(SERVER_TOPIC, payload)
        print(f"Data diteruskan ke {SERVER_TOPIC}: {payload}")
        
        client.disconnect()  # Disconnect setelah pengiriman selesai
    except Exception as e:
        print(f"Error saat forward data: {str(e)}")
