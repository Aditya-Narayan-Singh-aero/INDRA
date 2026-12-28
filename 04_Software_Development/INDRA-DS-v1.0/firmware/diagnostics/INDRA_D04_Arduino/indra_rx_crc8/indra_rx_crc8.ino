// INDRA receiver B, Arduino Uno. Pair with indra_tx_crc8 on A.
// A0 rises with light. LCD address 0x27. No actuator outputs.
// Bench protocol: 1 | data MSB first | CRC-8 MSB first | 1 | 0 | idle.
// Use the full gap after an end pulse, not the first long LOW.
// Byte 0 and its CRC together can keep the LED off for 8 seconds.
#include <Wire.h>
#include <LiquidCrystal_I2C.h>

LiquidCrystal_I2C lcd(0x27, 16, 2);
const int THRESHOLD = 363;
const unsigned long BIT_MS = 500;
const unsigned long GAP_MS = BIT_MS + 2000;
const unsigned long QUIET_MS = 10000;

bool level, candidate, sawFall = false;
bool active = false, quiet = false;
unsigned long changedAt, lastEdge, lowAt, startAt;
byte slot, payload, checkByte;
unsigned long sum;
byte samples;
bool startOK, endOK;

byte crc8(byte v) {
  for (byte i = 0; i < 8; ++i) {
    v = (v & 0x80) ? (v << 1) ^ 0x07 : v << 1;
  }
  return v;
}

void statusLine(const char *msg) {
  lcd.setCursor(0, 1);
  lcd.print("                ");
  lcd.setCursor(0, 1);
  lcd.print(msg);
}

void setup() {
  Serial.begin(115200);
  lcd.init();
  lcd.backlight();
  lcd.clear();
  lcd.print("I.N.D.R.A. RX");
  statusLine("WAITING FOR SYNC");
  level = candidate = analogRead(A0) >= THRESHOLD;
  lastEdge = changedAt = millis();
  Serial.println(F("INDRA_RX_CRC8_READY"));
}

void beginFrame(unsigned long t) {
  active = true;
  startAt = t;
  slot = samples = payload = checkByte = 0;
  sum = 0;
  startOK = endOK = false;
}

void finishFrame(bool stopBit) {
  active = false;
  if (!startOK || !endOK || stopBit) {
    Serial.println(F("REJECT FRAME ERROR"));
    statusLine("FRAME ERROR");
    return;
  }
  if (crc8(payload) != checkByte) {
    Serial.print(F("REJECT CRC ERROR data="));
    Serial.println(payload);
    statusLine("CRC ERROR");
    return;
  }
  Serial.print(F("RX="));
  Serial.print(payload);
  Serial.print(F(" CRC="));
  Serial.print(checkByte);
  Serial.println(F(" OK"));
  statusLine("RX:");
  lcd.print((int)payload);
  lcd.print(" CRC OK");
}

void loop() {
  int raw = analogRead(A0);
  unsigned long now = millis();
  bool high = raw >= THRESHOLD;

  // Reject short glitches. Keep tracking edges while sampling a frame.
  if (high != candidate) {
    candidate = high;
    changedAt = now;
  }
  if (candidate != level && now - changedAt >= 12) {
    level = candidate;
    lastEdge = changedAt;
    if (quiet) {
      quiet = false;
      statusLine("RESYNC...");
    }
    if (!level) {
      lowAt = lastEdge;
      sawFall = true;
    } else {
      unsigned long gap = lastEdge - lowAt;
      if (!active && sawFall && gap >= GAP_MS - 220 && gap <= GAP_MS + 220) {
        beginFrame(lastEdge);
      }
      sawFall = false;
    }
  }

  if (!quiet && now - lastEdge >= QUIET_MS) {
    active = sawFall = false;
    quiet = true;
    statusLine("NO SIGNAL");
    Serial.println(F("NO SIGNAL"));
  }
  if (!active) return;

  // Ten readings at 5 ms intervals near the middle of each bit.
  unsigned long due = slot * BIT_MS + 225UL + samples * 5UL;
  if (now - startAt < due) return;
  sum += raw;
  if (++samples < 10) return;
  bool bitValue = sum >= 10UL * THRESHOLD;
  samples = 0;
  sum = 0;
  if (slot == 0) startOK = bitValue;
  else if (slot <= 8) payload = (payload << 1) | bitValue;
  else if (slot <= 16) checkByte = (checkByte << 1) | bitValue;
  else if (slot == 17) endOK = bitValue;
  else finishFrame(bitValue);
  ++slot;
}
