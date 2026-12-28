/*
  I.N.D.R.A. | Receiver LCD test v1.0
  Standalone diagnostic for Uno B. No sensor or servo required.
*/
#include <Wire.h>
#include <LiquidCrystal_I2C.h>

LiquidCrystal_I2C lcd(0x27, 16, 2);

void setup() {
  Serial.begin(115200);
  lcd.init();
  lcd.backlight();
  lcd.clear();
  lcd.setCursor(0, 0);
  lcd.print("I.N.D.R.A. RX");
  lcd.setCursor(0, 1);
  lcd.print("LCD 0x27  16x2");
  Serial.println("LCD_TEST_SENT");
}

void loop() {
}
