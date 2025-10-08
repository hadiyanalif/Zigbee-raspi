import json
import paho.mqtt.client as mqtt
import requests

# Konfigurasi MQTT
BROKER = 'mqtt://192.168.1.1' 
MQTT_PORT = 1883
MQTT_USER = 'mqtt2024'      
MQTT_PASSWORD = 'AJ2.05'  
MQTT_TOPIC = 'zigbee2mqtt/#'  # Topik Zigbee2MQTT
MQTT_CLIENT_ID = 'zigbee_bridge'  # ID Client MQTT

# Fungsi untuk menangani pesan MQTT yang diterima dari Zigbee2MQTT
def on_message(client, userdata, msg):
    try:
        # Parsing pesan yang diterima (harus dalam format JSON)
        payload = json.loads(msg.payload)
        print(f"Pesan diterima dari Zigbee2MQTT: {payload}")
        
        # Proses data sesuai kebutuhan (misalnya menambahkan logika atau filter)

        # Forward data ke server MQTT lainnya jika perlu
        forward_to_mqtt(payload)

    except json.JSONDecodeError:
        print("Pesan tidak dapat diparse ke dalam format JSON")
    except Exception as e:
        print(f"Error: {str(e)}")

# Fungsi untuk forward data ke server MQTT
def forward_to_mqtt(data):
    # Mempersiapkan topik dan payload untuk dikirim
    topic = 'wifi_gateway/data'
    payload = json.dumps(data)
    
    # Membuat koneksi ke broker MQTT
    client = mqtt.Client(MQTT_CLIENT_ID)
    client.username_pw_set(MQTT_USER, MQTT_PASSWORD)
    client.connect(BROKER, MQTT_PORT)
    
    # Mengirimkan data ke broker MQTT
    client.publish(topic, payload)
    print(f"Data berhasil diteruskan ke {topic}: {payload}")
    
    # Disconnect setelah pengiriman selesai
    client.disconnect()

# Setup MQTT client
def setup_mqtt_client():
    client = mqtt.Client(MQTT_CLIENT_ID)
    client.username_pw_set(MQTT_USER, MQTT_PASSWORD)
    
    # Daftarkan callback untuk menangani pesan masuk
    client.on_message = on_message
    
    # Koneksi ke broker MQTT
    client.connect(BROKER, MQTT_PORT)
    
    # Subscribe ke topik yang relevan (dalam hal ini semua data Zigbee)
    client.subscribe(MQTT_TOPIC)
    
    return client

if __name__ == "__main__":
    # Setup dan jalankan MQTT client
    client = setup_mqtt_client()
    print(f"Menunggu pesan dari Zigbee2MQTT di topik {MQTT_TOPIC}...")
    
    # Loop untuk menerima pesan
    client.loop_forever()
