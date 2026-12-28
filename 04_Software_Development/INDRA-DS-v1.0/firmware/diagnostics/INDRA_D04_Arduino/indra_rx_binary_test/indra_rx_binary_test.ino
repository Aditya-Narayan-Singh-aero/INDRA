#include <Wire.h>
#include <LiquidCrystal_I2C.h>

LiquidCrystal_I2C lcd(0x27, 16, 2);

const int LDR_PIN = A0;
const int THRESHOLD = 363;

void setup() {
  Serial.begin(115200);
  lcd.init();
  lcd.backlight();
  lcd.print("I.N.D.R.A. RX");
}

void loop() {
  long sum = 0;

  for (int i = 0; i < 10; i++) {
    sum += analogRead(LDR_PIN);
    delay(5);
  }

  int reading = sum / 10;
  int rxBit = reading >= THRESHOLD;

  lcd.setCursor(0, 1);
  lcd.print("LDR:");
  lcd.print(reading);
  lcd.print(" BIT:");
  lcd.print(rxBit);
  lcd.print("   ");

  Serial.print("LDR=");
  Serial.print(reading);
  Serial.print(" RX=");
  Serial.println(rxBit);

  delay(50);
}
