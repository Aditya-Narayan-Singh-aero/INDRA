#include <Wire.h>
#include <LiquidCrystal_I2C.h>
LiquidCrystal_I2C lcd(0x27, 16, 2);

void setup() {
  lcd.init();
  lcd.backlight();
  lcd.clear();
  lcd.setCursor(2, 0);
  lcd.print("I.N.D.R.A.");
  lcd.setCursor(1, 1);
  lcd.print("RECEIVER READY");
}

void loop() {}
