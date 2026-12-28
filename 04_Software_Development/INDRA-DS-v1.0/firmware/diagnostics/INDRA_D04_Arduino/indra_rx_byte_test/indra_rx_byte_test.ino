#include <Wire.h>
#include <LiquidCrystal_I2C.h>

LiquidCrystal_I2C lcd(0x27, 16, 2);

const int LDR_PIN = A0;
const int THRESHOLD = 363;
const int BIT_TIME = 500;

bool readLight() {
  return analogRead(LDR_PIN) >= THRESHOLD;
}

int sampleBit(unsigned long target) {
  while ((long)(millis() - target) < 0) {
    delay(1);
  }

  long sum = 0;

  for (int i = 0; i < 10; i++) {
    sum += analogRead(LDR_PIN);
    delay(5);
  }

  return (sum / 10) >= THRESHOLD;
}

void setup() {
  Serial.begin(115200);
  lcd.init();
  lcd.backlight();

  lcd.print("I.N.D.R.A. RX");
  lcd.setCursor(0, 1);
  lcd.print("WAITING...");

  Serial.println("INDRA_RX_READY");
}

void loop() {
  // Wait for a continuous dark idle period
  unsigned long idleStart = millis();

  while (millis() - idleStart < 1200) {
    if (readLight()) {
      idleStart = millis();
    }
    delay(1);
  }

  // Detect rising edge of start bit
  while (!readLight()) {
    delay(1);
  }

  unsigned long startTime = millis();

  // Validate start bit
  if (!sampleBit(startTime + 225)) {
    Serial.println("START ERROR");
    return;
  }

  byte rxData = 0;

  // Read eight independent data bits
  for (int i = 0; i < 8; i++) {
    int rxBit = sampleBit(
      startTime + (i + 1) * BIT_TIME + 225
    );

    rxData = (rxData << 1) | rxBit;
  }

  // Validate stop bit
  if (sampleBit(startTime + 9 * BIT_TIME + 225)) {
    Serial.println("STOP ERROR");
    return;
  }

  Serial.print("RX=");
  Serial.print(rxData);

  lcd.clear();
  lcd.print("I.N.D.R.A. RX");
  lcd.setCursor(0, 1);
  lcd.print("RX:");
  lcd.print(rxData);

  if (rxData == 170) {
    Serial.println(" MATCH");
    lcd.print(" MATCH");
  } else {
    Serial.println(" MISMATCH");
    lcd.print(" ERROR");
  }
}
