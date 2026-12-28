const int LED_PIN = 7;
const int BIT_TIME = 500;
const byte DATA = 170;

void setup() {
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);

  Serial.begin(115200);
  Serial.println("INDRA_TX_READY");
}

void loop() {
  // Idle period
  digitalWrite(LED_PIN, LOW);
  delay(2000);

  // Start bit
  digitalWrite(LED_PIN, HIGH);
  delay(BIT_TIME);

  // Eight data bits
  for (int i = 7; i >= 0; i--) {
    digitalWrite(LED_PIN, bitRead(DATA, i));
    delay(BIT_TIME);
  }

  // Stop bit
  digitalWrite(LED_PIN, LOW);
  delay(BIT_TIME);

  Serial.println("TX=170");
}
