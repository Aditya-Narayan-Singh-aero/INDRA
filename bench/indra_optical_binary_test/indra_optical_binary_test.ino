#include <Wire.h>
#include <LiquidCrystal_I2C.h>
LiquidCrystal_I2C lcd(0x27, 16, 2);
const int LED_PIN = 7;
const int LDR_PIN = A0;
const int THRESHOLD = 230;
const byte txData = 0b10101010;

void setup() {
  Serial.begin(115200);
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);
  lcd.init();
  lcd.backlight();
  lcd.clear();
  lcd.print("INDRA OPTICAL");
  delay(1500);
  Serial.println("INDRA_BINARY_READY");
}

void loop() {
  byte rxData = 0;
  for (int i = 7; i >= 0; i--) {
    int txBit = bitRead(txData, i);
    digitalWrite(LED_PIN, txBit);
    delay(400);
    long sum = 0;
    for (int j = 0; j < 20; j++) {
      sum += analogRead(LDR_PIN);
      delay(5);
    }
    int reading = sum / 20;
    int rxBit = reading >= THRESHOLD;
    rxData = (rxData << 1) | rxBit;
    Serial.print("TX=");
    Serial.print(txBit);
    Serial.print(" LDR=");
    Serial.print(reading);
    Serial.print(" RX=");
    Serial.println(rxBit);
  }
  digitalWrite(LED_PIN, LOW);
  lcd.clear();
  lcd.setCursor(0, 0);
  lcd.print("TX:170 RX:");
  lcd.print(rxData);
  lcd.setCursor(0, 1);
  Serial.print("TX=170 RX=");
  Serial.println(rxData);
  if (rxData == txData) {
    lcd.print("MATCH");
    Serial.println("MATCH");
  } else {
    lcd.print("MISMATCH");
    Serial.println("MISMATCH");
  }
  delay(2000);
}
