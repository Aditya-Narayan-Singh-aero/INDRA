/*
  I.N.D.R.A. - RECEIVER DIAGNOSTIC V1.0
  Arduino Uno R3 + I2C LCD + LDR
  Bench brightness test only.
*/
#include <Wire.h>
#include <LiquidCrystal_I2C.h>

LiquidCrystal_I2C lcd(0x27, 16, 2);
const int LDR_PIN = A0;
const unsigned long BAUD_RATE = 115200;
unsigned long lastUpdate = 0;

void setup() {
  Serial.begin(BAUD_RATE);
  pinMode(LDR_PIN, INPUT);
  lcd.init();
  lcd.backlight();
  lcd.clear();
  lcd.setCursor(2, 0);
  lcd.print("I.N.D.R.A.");
  lcd.setCursor(2, 1);
  lcd.print("INITIALIZING");
  Serial.println("INDRA_RX_BOOT");
  delay(2000);
  lcd.clear();
  lcd.setCursor(0, 0);
  lcd.print("INDRA RECEIVER");
  Serial.println("INDRA_RX_READY");
}

void loop() {
  unsigned long now = millis();
  if (now - lastUpdate >= 250) {
    lastUpdate = now;
    int rawLDR = analogRead(LDR_PIN);
    lcd.setCursor(0, 1);
    lcd.print("LDR ");
    lcd.print(rawLDR);
    lcd.print("       ");
    Serial.print("LDR:");
    Serial.println(rawLDR);
  }
}
