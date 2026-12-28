const int LED_PIN = 7;
const int BIT_TIME = 500;

const byte testData[] = {
  0, 255, 170, 85, 204, 165
};

void setup() {
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);
  Serial.begin(115200);
  Serial.println("INDRA_TX_MULTIBYTE_READY");
}

void loop() {
  for (int n = 0; n < 6; n++) {
    byte data = testData[n];

    digitalWrite(LED_PIN, LOW);
    delay(2000);

    // Start bit
    digitalWrite(LED_PIN, HIGH);
    delay(BIT_TIME);

    // Data bits
    for (int i = 7; i >= 0; i--) {
      digitalWrite(LED_PIN, bitRead(data, i));
      delay(BIT_TIME);
    }

    // Stop bit
    digitalWrite(LED_PIN, LOW);
    delay(BIT_TIME);

    Serial.print("TX=");
    Serial.println(data);
  }
}
