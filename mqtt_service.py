from paho.mqtt import client as mqtt_client

MQTT_HOST = "localhost"
MQTT_PORT = 1883
MQTT_CLIENT_ID = "mqtt-service"

topic_clients_status = "test/clients/+/status"
topic_clients_cmd_ping = "test/clients/+/cmd/ping"
topic_clients_resp_ping = "test/clients/+/resp/ping"

class MQTTService():
    def __init__(self):
        self.client = mqtt_client.Client(callback_api_version=mqtt_client.CallbackAPIVersion.VERSION2,
                                         client_id = MQTT_CLIENT_ID)
        self.client.on_connect = self._on_connect
        self.client.on_message = self._on_message
        self.client.message_callback_add(topic_clients_status, self._on_status)
        self.client.message_callback_add(topic_clients_resp_ping, self._on_ping_resp)
        self.client.connect(host=MQTT_HOST, port=MQTT_PORT, keepalive=60)
        self.client.loop_forever()

    @staticmethod
    def _on_connect(client, userdata, flags, reason_code, properties):
        print('Service on connect.')
        client.subscribe([(topic_clients_resp_ping, 1),
                          (topic_clients_status, 1)])
        
    @staticmethod
    def _on_message(client, userdata, msg):
        payload = msg.payload.decode("utf-8")
        print(f"Service got message on topic {msg.topic}: {payload}.")

    @staticmethod
    def _on_status(client, userdata, msg):
        payload = msg.payload.decode("utf-8")
        client_id = MQTTService.get_client(msg.topic)
        print(f"Client: {client_id} has changed status: {payload}")
        if payload == "online":
            topic = MQTTService.build_topic_with_client(topic_clients_cmd_ping, client_id)
            client.publish(topic, "ping")
            print(f"Service sent ping on topic {topic} to client: {client_id}")
        

    @staticmethod
    def _on_ping_resp(client, userdata, msg):
        client_id = MQTTService.get_client(msg.topic)
        print(f"Client: {client_id} sent response with pong")

    @staticmethod
    def get_client(topic):
        parts = topic.split("/")
        try:
            index = parts.index("clients")
            client_id = parts[index+1]
            return client_id
        except (ValueError, IndexError):
            return None

    @staticmethod
    def build_topic_with_client(topic, client_id):
        return topic.replace("clients/+", f"clients/{client_id}")
    
if __name__ == "__main__":
    service = MQTTService()