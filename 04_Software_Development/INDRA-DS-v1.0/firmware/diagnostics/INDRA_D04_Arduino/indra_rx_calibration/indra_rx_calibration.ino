#include <Wire.h>
#include <LiquidCrystal_I2C.h>

LiquidCrystal_I2C lcd(0x27, 16, 2);

const int LDR_PIN = A0;

void setup() {
  Serial.begin(115200);
  lcd.init();
  lcd.backlight();

  lcd.setCursor(0, 0);
  lcd.print("I.N.D.R.A. RX");
  Serial.println("INDRA_RX_READY");
}

void loop() {
  long sum = 0;

  for (int i = 0; i < 20; i++) {
    sum += analogRead(LDR_PIN);
    delay(5);
  }

  int reading = sum / 20;

  lcd.setCursor(0, 1);
  lcd.print("LDR: ");
  lcd.print(reading);
  lcd.print("    ");

  Serial.print("LDR=");
  Serial.println(reading);

  delay(150);
}
