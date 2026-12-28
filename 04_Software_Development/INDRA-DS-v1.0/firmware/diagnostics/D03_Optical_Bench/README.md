# Day 3 • Single-board optical tests

Session 26–27 December 2026 IST. Arduino Uno B drives the D7 LED and reads A0 using a shared clock. The red LED and LDR face each other across about 1–2 cm. The final run matched 30 bytes and 240 bits.

## Using the archive

Download the Arduino sketch folders (omitted). Extract the ZIP and open the .ino inside its matching folder. The loose files are for browsing. These copies follow the session snippets, with spacing normalized and the debug and five-run edits applied. The last filename identifies the final variant.

- Arduino Uno, Wire and LiquidCrystal I2C with lcd.init(). LCD 0x27, 16 × 2. Serial Monitor 115200 baud. COM8 was the receiver port on the bench laptop.
- Use Uno B only. Uploading replaces its current sketch. Disconnect USB for wiring changes. Keep servos, laser and external supplies disconnected.
- [Bench drawings](https://github.com/Aditya-Narayan-Singh-aero/INDRA/tree/main/03_Hardware_Development/D03_Circuit_Diagrams) cover the four wiring stages. Breadboard labels refer to the temporary layout. D7 is the digital LED pin.
- D7 drives a red LED through 220 Ω. The 10 kΩ potentiometer connects the A0 junction to ground. More light raises A0 in this setup.

## Sketches in test order

1. [indra_led_blink.ino](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/D03_Optical_Bench/indra_led_blink.ino) — One second on and one second off.
2. [indra_lcd_display.ino](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/D03_Optical_Bench/indra_lcd_display.ino) — Display startup text.
3. [indra_rx_ldr_test.ino](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/D03_Optical_Bench/indra_rx_ldr_test.ino) — Show A0 every 250 ms.
4. [indra_optical_response_test.ino](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/D03_Optical_Bench/indra_optical_response_test.ino) — Average 20 samples per state.
5. [indra_optical_binary_test.ino](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/D03_Optical_Bench/indra_optical_binary_test.ino) — Compare byte 170 with the received byte at threshold 230.
6. [indra_optical_multibyte_test.ino](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/D03_Optical_Bench/indra_optical_multibyte_test.ino) — Repeat 0, 255, 170, 85, 204 and 165 at threshold 230.
7. [indra_optical_multibyte_debug.ino](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/D03_Optical_Bench/indra_optical_multibyte_debug.ino) — Log each bit and reading at threshold 230.
8. [indra_optical_five_runs.ino](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/D03_Optical_Bench/indra_optical_five_runs.ino) — Threshold 223. Stop after five sweeps and show totals. Reset restarts the run.

The five-run sketch uses fixed denominators for six bytes per sweep and five sweeps. Recalculate them if either constant changes. The bit interval includes 400 ms settling and 20 readings spaced approximately 5 ms apart. Independent timing and frame checks remain open.

Archive validation used desktop C++ with Arduino interface stubs and synthetic inputs. Physical test results come from the bench records. No separate AVR build was performed on the archived copies.
