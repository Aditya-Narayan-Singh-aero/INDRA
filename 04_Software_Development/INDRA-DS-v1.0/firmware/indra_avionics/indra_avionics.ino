/*
 =============================================================================
 I.N.D.R.A. - INTEGRATED NETWORK FOR DENIED-ENVIRONMENT RELAY AVIONICS
 SUBSYSTEM 2: AEROSPACE & HARDWARE AVIONICS FIRMWARE (ADITYA - TEAM LEAD)
 =============================================================================
 Hardware Target: Arduino Uno R3
 Pin Mapping:
   - Digital Pin 9  : Pan Servo (SG90 Base Azimuth 0 - 180 deg)
   - Digital Pin 10 : Tilt Servo (SG90 Orthogonal Elevation 0 - 180 deg)
   - Digital Pin 4  : High-Intensity Li-Fi Optical Transmitter LED (w/ 220 Ohm resistor)
   - Analog Pin A0  : LDR Optical Receiver Node (w/ 10k Ohm potentiometer voltage divider)
   - External Power : L7805 5V Regulator (9V Battery -> Clean 5V for Servos)

 Protocol Specifications:
   - Serial Baud Rate : 115200 bps
   - Command Packet   : <P:112,T:78> (Non-blocking parser)
   - Optical Carrier  : 120 Hz square-wave pulse modulation
   - Framing Header   : 3-bit Sync Header [1, 0, 1]
   - Error Correction : Hamming (7,4) Forward Error Correction
 =============================================================================
*/

#include <Servo.h>

// Pin Definitions
const int PAN_SERVO_PIN  = 9;
const int TILT_SERVO_PIN = 10;
const int LED_TX_PIN     = 4;
const int LDR_RX_PIN     = A0;

// Servos
Servo panServo;
Servo tiltServo;

// Operational States
int currentPanAngle  = 90;
int currentTiltAngle = 75;
int originPan        = 90;
int originTilt       = 75;

// Non-blocking serial reception buffer
const byte NUM_CHARS = 32;
char receivedChars[NUM_CHARS];
boolean newData = false;

// Optical Transmission Timing
const unsigned long BIT_PERIOD_MICROS = 20000; // 50 Hz bit rate (20ms per bit)
const unsigned long CARRIER_HALF_PERIOD_MICROS = 4166; // ~120 Hz carrier (4.16ms toggle)

// Hamming (7,4) Parity Generator
void encodeHamming74(byte nibble, byte &packet) {
  byte d1 = (nibble >> 3) & 1;
  byte d2 = (nibble >> 2) & 1;
  byte d3 = (nibble >> 1) & 1;
  byte d4 = (nibble >> 0) & 1;

  byte p1 = (d1 + d2 + d4) % 2;
  byte p2 = (d1 + d3 + d4) % 2;
  byte p3 = (d2 + d3 + d4) % 2;

  // Packet format: [p1, p2, d1, p3, d2, d3, d4]
  packet = (p1 << 6) | (p2 << 5) | (d1 << 4) | (p3 << 3) | (d2 << 2) | (d3 << 1) | d4;
}

// ---------------------------------------------------------------------------
// 2.3.1. BOOT CALIBRATION ROUTINE
// Sweeps Pan (45 to 135) and Tilt (60 to 120) in 5-degree increments.
// Locks max LDR voltage as physical (0,0,0) optical origin.
// ---------------------------------------------------------------------------
void runBootCalibration() {
  Serial.println(F("[AVIONICS] Initiating Boot Optical Alignment Sweep..."));

  int maxLightLevel = 0;
  int bestPan = 90;
  int bestTilt = 75;

  for (int p = 45; p <= 135; p += 5) {
    panServo.write(p);
    for (int t = 60; t <= 120; t += 5) {
      tiltServo.write(t);
      delay(40); // Brief settling time strictly for calibration

      // Pulse LED and sample LDR
      digitalWrite(LED_TX_PIN, HIGH);
      delayMicroseconds(2000);
      int lightReading = analogRead(LDR_RX_PIN);
      digitalWrite(LED_TX_PIN, LOW);

      if (lightReading > maxLightLevel) {
        maxLightLevel = lightReading;
        bestPan = p;
        bestTilt = t;
      }
    }
  }

  originPan = bestPan;
  originTilt = bestTilt;
  currentPanAngle = bestPan;
  currentTiltAngle = bestTilt;

  panServo.write(originPan);
  tiltServo.write(originTilt);

  Serial.print(F("[AVIONICS] Optical Lock Acquired. Origin (P,T): <"));
  Serial.print(originPan);
  Serial.print(F(","));
  Serial.print(originTilt);
  Serial.print(F("> Peak ADC: "));
  Serial.println(maxLightLevel);
}

// ---------------------------------------------------------------------------
// 2.3.2. NON-BLOCKING SERIAL PARSER
// Listens for strict string format: <P:112,T:78>
// ---------------------------------------------------------------------------
void recvWithStartEndMarkers() {
  static boolean recvInProgress = false;
  static byte ndx = 0;
  char startMarker = '<';
  char endMarker = '>';
  char rc;

  while (Serial.available() > 0 && newData == false) {
    rc = Serial.read();

    if (recvInProgress == true) {
      if (rc != endMarker) {
        receivedChars[ndx] = rc;
        ndx++;
        if (ndx >= NUM_CHARS) {
          ndx = NUM_CHARS - 1;
        }
      } else {
        receivedChars[ndx] = '\0';
        recvInProgress = false;
        ndx = 0;
        newData = true;
      }
    } else if (rc == startMarker) {
      recvInProgress = true;
    }
  }
}

void parseAndActuate() {
  if (newData == true) {
    // Format expected: P:112,T:78
    char *strtokIndx;
    strtokIndx = strtok(receivedChars, ":,");
    if (strtokIndx != NULL && strcmp(strtokIndx, "P") == 0) {
      strtokIndx = strtok(NULL, ":,");
      if (strtokIndx != NULL) {
        int parsedPan = atoi(strtokIndx);
        strtokIndx = strtok(NULL, ":,");
        if (strtokIndx != NULL && strcmp(strtokIndx, "T") == 0) {
          strtokIndx = strtok(NULL, ":,");
          if (strtokIndx != NULL) {
            int parsedTilt = atoi(strtokIndx);

            // Bounds protection (SG90 physical limits)
            currentPanAngle = constrain(parsedPan, 0, 180);
            currentTiltAngle = constrain(parsedTilt, 15, 165);

            panServo.write(currentPanAngle);
            tiltServo.write(currentTiltAngle);
          }
        }
      }
    }
    newData = false;
  }
}

// ---------------------------------------------------------------------------
// 2.3.3. BIT-BANGED OPTICAL TRANSMISSION WITH 120 HZ CARRIER
// Modulates telemetry byte with 3-bit header and Hamming (7,4)
// ---------------------------------------------------------------------------
void transmitOpticalByte(byte dataByte) {
  byte highNibble = (dataByte >> 4) & 0x0F;
  byte lowNibble  = dataByte & 0x0F;

  byte pkt1, pkt2;
  encodeHamming74(highNibble, pkt1);
  encodeHamming74(lowNibble, pkt2);

  // Construct 17-bit frame: Header [1, 0, 1] + Pkt1 (7 bits) + Pkt2 (7 bits)
  byte frameBits[17];
  frameBits[0] = 1; frameBits[1] = 0; frameBits[2] = 1; // Sync Header

  for (int i = 0; i < 7; i++) {
    frameBits[3 + i]  = (pkt1 >> (6 - i)) & 1;
    frameBits[10 + i] = (pkt2 >> (6 - i)) & 1;
  }

  // Transmit bits using non-blocking microsecond pulse carrier
  for (int b = 0; b < 17; b++) {
    unsigned long bitStart = micros();
    byte bitVal = frameBits[b];

    while (micros() - bitStart < BIT_PERIOD_MICROS) {
      if (bitVal == 1) {
        // Toggle LED at ~120 Hz carrier rate
        digitalWrite(LED_TX_PIN, HIGH);
        delayMicroseconds(CARRIER_HALF_PERIOD_MICROS);
        digitalWrite(LED_TX_PIN, LOW);
        delayMicroseconds(CARRIER_HALF_PERIOD_MICROS);
      } else {
        digitalWrite(LED_TX_PIN, LOW);
        delayMicroseconds(CARRIER_HALF_PERIOD_MICROS * 2);
      }
    }
  }
}

// ---------------------------------------------------------------------------
// ARDUINO SETUP & MAIN LOOP
// ---------------------------------------------------------------------------
void setup() {
  Serial.begin(115200);

  pinMode(LED_TX_PIN, OUTPUT);
  pinMode(LDR_RX_PIN, INPUT);

  panServo.attach(PAN_SERVO_PIN);
  tiltServo.attach(TILT_SERVO_PIN);

  digitalWrite(LED_TX_PIN, LOW);

  // Run hardware auto-calibration sweep
  runBootCalibration();

  Serial.println(F("[AVIONICS] I.N.D.R.A. Flight Node Ready."));
}

unsigned long lastTelemetryTx = 0;
byte telemetryCounter = 0;

void loop() {
  // 1. Parse incoming serial commands from AI / Manual Override (<P:θ,T:φ>)
  recvWithStartEndMarkers();
  parseAndActuate();

  // 2. Stream optical telemetry pulses every 250ms
  unsigned long currentMillis = millis();
  if (currentMillis - lastTelemetryTx >= 250) {
    lastTelemetryTx = currentMillis;
    telemetryCounter++;
    transmitOpticalByte(telemetryCounter);

    // Stream LDR voltage back to Abhinav's Python dashboard via USB
    int rawLDR = analogRead(LDR_RX_PIN);
    Serial.print(F("LDR:"));
    Serial.println(rawLDR);
  }
}

