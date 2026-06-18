
#include <PubSubClient.h>
#include <WiFi.h>

#define WIFI_SSID "MIWIFI_5G_FvTj"
#define WIFI_PSSWRD "FkJh37D7"

#define CLIENT_NAME "ESP32client_02938102938102381029"

const char *mqtt_server = "broker.hivemq.com";

WiFiClient espClient;
PubSubClient client(espClient);

void setup() {
  Serial.begin(115200);

  setup_wifi();
  setup_mqtt();
}

void loop() {
  if (!client.connected()) {
    try_reconnect_client();
  }

  client.loop();
}

void setup_wifi() {
  delay(10);
  WiFi.begin(WIFI_SSID, WIFI_PSSWRD);

  while (true) {

    switch (WiFi.status()) {
    case WL_NO_SSID_AVAIL:
      Serial.println("[WiFi] SSID not found");
      break;
    case WL_CONNECT_FAILED:
      Serial.print("[WiFi] Failed - WiFi not connected! Reason: ");
      return;
      break;
    case WL_CONNECTION_LOST:
      Serial.println("[WiFi] Connection was lost");
      break;
    case WL_SCAN_COMPLETED:
      Serial.println("[WiFi] Scan is completed");
      break;
    case WL_DISCONNECTED:
      Serial.println("[WiFi] WiFi is disconnected");
      break;
    case WL_CONNECTED:
      Serial.println("[WiFi] WiFi is connected!");
      Serial.print("[WiFi] IP address: ");
      Serial.println(WiFi.localIP());
      return;
      break;

    default:
      Serial.print("[WiFi] WiFi Status: ");
      Serial.println(WiFi.status());
      break;
    }
    delay(1000);
  }
}

void setup_mqtt() {

  client.setServer(mqtt_server, 1883);
  client.setCallback(callback);
  client.setBufferSize(4128);
}

void try_reconnect_client() {

  while (!client.connected()) {
    Serial.print("Attempting MQTT connection...");
    // Attempt to connect
    if (client.connect(CLIENT_NAME)) {
      Serial.println("connected");

      client.subscribe("esp32/cover");

    } else {
      Serial.print("failed, rc=");
      Serial.print(client.state());
      Serial.println(" try again in 5 seconds");
      delay(5000);
    }
  }
}

void print_Image(const uint8_t *image, uint16_t width, uint16_t height) {

  Serial.println("");
  uint16_t o = 0;
  for (uint16_t i = 0; i < height * width; i++) {
    o++;
    if (image[i] == 0) {
      Serial.print("  ");
    } else {
      Serial.print("@@");
    }

    if (o == width) {
      o = 0;
      Serial.println("");
    }
  }
  Serial.println("");
}

void callback(char *topic, byte *message, unsigned int length) {

  Serial.print("Message arrived on topic: ");
  Serial.println(topic);

  uint8_t messageTemp[length]; // nota: lenght siempre será de 64x64 si el topic
                               // es "esp32/cover"

  for (int i = 0; i < length; ++i)
    messageTemp[i] = (uint8_t)message[i];

  if (String(topic) == "esp32/cover")
    print_Image(messageTemp, 64, 64);

  // AGREGAR LOGICA PARA LOS DISTINTOS TOPICS AQUI
  // ej.
  /*

  if (String(topic) == "topico/ejemplo")
    foo()

  */
}
