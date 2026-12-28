#include <Wire.h>
#include <LiquidCrystal_I2C.h>
LiquidCrystal_I2C lcd(0x27, 16, 2);
const int LED_PIN = 7;
const int LDR_PIN = A0;
const int THRESHOLD = 230;
const byte testData[] = {0, 255, 170, 85, 204, 165};
const int TOTAL = sizeof(testData) / sizeof(testData[0]);

void setup() {
  Serial.begin(115200);
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);
  lcd.init();
  lcd.backlight();
  lcd.clear();
  lcd.print("INDRA OPTICAL");
  delay(1500);
  Serial.println("INDRA_MULTIBYTE_READY");
}

void loop() {
  int passed = 0;
  int correctBits = 0;
  Serial.println("--- TEST START ---");
  for (int n = 0; n < TOTAL; n++) {
    byte txData = testData[n];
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
      Serial.print("TX=");
      Serial.print(txBit);
      Serial.print(" LDR=");
      Serial.print(reading);
      Serial.print(" RX=");
      Serial.print(rxBit);
      if (txBit != rxBit) {
        Serial.println(" ERROR");
      } else {
        Serial.println(" OK");
      }
      rxData = (rxData << 1) | rxBit;
      if (rxBit == txBit) {
        correctBits++;
      }
    }
    digitalWrite(LED_PIN, LOW);
    bool match = (txData == rxData);
    if (match) {
      passed++;
    }
    Serial.print("TX=");
    Serial.print(txData);
    Serial.print(" RX=");
    Serial.print(rxData);
    Serial.println(match ? " MATCH" : " MISMATCH");
    lcd.clear();
    lcd.setCursor(0, 0);
    lcd.print("TX:");
    lcd.print(txData);
    lcd.print(" RX:");
    lcd.print(rxData);
    lcd.setCursor(0, 1);
    lcd.print(match ? "MATCH" : "MISMATCH");
    delay(1000);
  }
  Serial.println("--- RESULTS ---");
  Serial.print("BYTES PASSED: ");
  Serial.print(passed);
  Serial.print("/");
  Serial.println(TOTAL);
  Serial.print("BITS CORRECT: ");
  Serial.print(correctBits);
  Serial.print("/");
  Serial.println(TOTAL * 8);
  lcd.clear();
  lcd.print("PASSED: ");
  lcd.print(passed);
  lcd.print("/");
  lcd.print(TOTAL);
  lcd.setCursor(0, 1);
  lcd.print("BITS: ");
  lcd.print(correctBits);
  lcd.print("/");
  lcd.print(TOTAL * 8);
  delay(5000);
}
