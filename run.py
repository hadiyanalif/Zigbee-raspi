from src.mqtt_bridge import setup_mqtt_client

if __name__ == "__main__":
    # Setup MQTT client 
    client = setup_mqtt_client()
    print("Tunggu Zigbee2MQTT...")
    client.loop_forever()  
