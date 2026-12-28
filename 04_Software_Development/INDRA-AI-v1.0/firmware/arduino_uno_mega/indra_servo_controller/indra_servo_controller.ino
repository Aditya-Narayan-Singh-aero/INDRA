/*
  INDRA Arduino UNO / Mega baseline firmware.
  USB serial contract: <P90,T45>\n at 115200 baud.
  Commands are sequenced: pan write, short gap, then tilt write.
  Confirm servo power, pins, board, and mechanics before connecting.
*/
#include <Servo.h>

const byte PAN_PIN = 9;
const byte TILT_PIN = 10;
const unsigned long BAUD_RATE = 115200;
const unsigned int SERVO_GAP_MS = 20; // Tune 5-30 ms after hardware testing.

Servo panServo;
Servo tiltServo;
String inputLine = "";

int clampAngle(int angle) {
  return constrain(angle, 0, 180);
}

bool parsePacket(const String &s, int &pan, int &tilt) {
  // Expected: <P90,T45>
  if (s.length() < 8 || s[0] != '<' || s[s.length()-1] != '>') return false;
  int comma = s.indexOf(',');
  if (comma < 0) return false;
  if (s[1] != 'P' || s[comma+1] != 'T') return false;
  String p = s.substring(2, comma);
  String t = s.substring(comma+2, s.length()-1);
  if (!p.length() || !t.length()) return false;
  for (unsigned int i=0; i<p.length(); i++) if (!isDigit(p[i])) return false;
  for (unsigned int i=0; i<t.length(); i++) if (!isDigit(t[i])) return false;
  pan = clampAngle(p.toInt());
  tilt = clampAngle(t.toInt());
  return true;
}

void setup() {
  Serial.begin(BAUD_RATE);
  panServo.attach(PAN_PIN);
  tiltServo.attach(TILT_PIN);
  panServo.write(90);
  delay(SERVO_GAP_MS);
  tiltServo.write(90);
  Serial.println("INDRA_READY");
}

void loop() {
  while (Serial.available() > 0) {
    char c = (char)Serial.read();
    if (c == '\n') {
      int pan = 90, tilt = 90;
      inputLine.trim();
      if (parsePacket(inputLine, pan, tilt)) {
        panServo.write(pan);
        delay(SERVO_GAP_MS);
        tiltServo.write(tilt);
        
        Serial.println("OK");
      } else if (inputLine.length() > 0) {
        Serial.println("ERR");
      }
      inputLine = "";
    } else if (c != '\r') {
      if (inputLine.length() < 40) inputLine += c;
      else inputLine = ""; // Drop overlong/corrupt packet.
    }
  }
}
