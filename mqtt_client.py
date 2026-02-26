from paho.mqtt import client as mqtt_client

MQTT_HOST = "localhost"
MQTT_PORT = 1883
MQTT_CLIENT_ID = "mqtt-client"

topic_clients_status = f"test/clients/{MQTT_CLIENT_ID}/status"
topic_clients_cmd_ping = f"test/clients/{MQTT_CLIENT_ID}/cmd/ping"
topic_clients_resp_ping = f"test/clients/{MQTT_CLIENT_ID}/resp/ping"

class MQTTClient():
    def __init__(self):
        self.client = mqtt_client.Client(callback_api_version=mqtt_client.CallbackAPIVersion.VERSION2,
                                         client_id=MQTT_CLIENT_ID)
        self.client.on_connect = self._on_connect
        self.client.on_message = self._on_message
        self.client.connect(host=MQTT_HOST, port=MQTT_PORT, keepalive=60)
        self.client.loop_forever()

    @staticmethod
    def _on_connect(client, userdata, flags, reason_code, properties):
        print('Client on connect.')
        client.subscribe(topic_clients_cmd_ping, 1)
        client.publish(topic_clients_status, "online", retain=True)
        print(f"Client sent status online on topic {topic_clients_status}")
        
    @staticmethod
    def _on_message(client, userdata, msg):
        payload = msg.payload.decode("utf-8")
        print(f"Client got message on topic {msg.topic}: {payload}.")
        if msg.topic == topic_clients_cmd_ping:
            client.publish(topic_clients_resp_ping, "pong")
            print(f"Client sent message on topic {topic_clients_resp_ping}")

if __name__ == "__main__":
    client = MQTTClient()