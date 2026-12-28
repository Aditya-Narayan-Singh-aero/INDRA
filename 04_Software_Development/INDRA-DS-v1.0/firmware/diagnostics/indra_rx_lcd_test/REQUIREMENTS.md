# Receiver LCD test requirements

- Arduino Uno B and JHD 162A display with HW-61 backpack at the verified address 0x27
- Arduino IDE 2.3.11 in the development environment, Arduino AVR Boards and the bundled Wire library
- LiquidCrystal I2C with LiquidCrystal_I2C.h and lcd.init() support. The same library was used for the Wokwi LCD test.
- USB data cable and the existing four LCD connections
- Optional Serial Monitor at 115200 baud

No Python dependencies or changes to requirements.txt. The sketch does not hardcode a Windows COM port. Identify the receiver port again on the demonstration laptop.
