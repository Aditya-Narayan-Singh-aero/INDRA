#include <Wire.h>
#include <LiquidCrystal_I2C.h>
LiquidCrystal_I2C lcd(0x27, 16, 2);
const int LED_PIN = 7;
const int LDR_PIN = A0;

int readLDR() {
  long sum = 0;
  for (int i = 0; i < 20; i++) {
    sum += analogRead(LDR_PIN);
    delay(5);
  }
  return sum / 20;
}

void setup() {
  Serial.begin(115200);
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);
  lcd.init();
  lcd.backlight();
  lcd.clear();
  lcd.print("INDRA OPTICAL");
  delay(1500);
  Serial.println("INDRA_OPTICAL_READY");
}

void loop() {
  digitalWrite(LED_PIN, LOW);
  delay(900);
  int offValue = readLDR();
  digitalWrite(LED_PIN, HIGH);
  delay(900);
  int onValue = readLDR();
  int difference = onValue - offValue;

  lcd.clear();
  lcd.setCursor(0, 0);
  lcd.print("OFF:");
  lcd.print(offValue);
  lcd.print(" ON:");
  lcd.print(onValue);
  lcd.setCursor(0, 1);
  lcd.print("DELTA:");
  lcd.print(difference);
  Serial.print("OFF=");
  Serial.print(offValue);
  Serial.print(" ON=");
  Serial.print(onValue);
  Serial.print(" DELTA=");
  Serial.println(difference);
}
