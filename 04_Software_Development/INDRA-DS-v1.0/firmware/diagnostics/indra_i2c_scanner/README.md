# I.N.D.R.A. | Receiver I2C address scanner

**Version 1.0 · 25 December 2026 · Diagnostic only**

The scanner checks which I2C addresses respond on receiver Uno B. The LCD backpack is the only expected device during this test. The sketch runs once per reset and reports the responding addresses over USB. It does not initialize the LCD or measure light.

## Location

Keep this folder under `INDRA-DS-V1/firmware/diagnostics/`. Arduino IDE expects the sketch and its parent folder to share the same base name.

- `indra_i2c_scanner.ino` contains the standalone diagnostic.
- `REQUIREMENTS.md` lists the hardware and software.
- `README.md` records the purpose, scope and result.

## Safety and scope

Uploading a sketch replaces the firmware on the selected board. Reserve this diagnostic for receiver B. Keep servo controller A, the laser, servos and external power disconnected. Check LCD supply polarity before powering up. The scanner has no servo commands and makes no changes to the gimbal protocol.

## Result record

| Item | Status |
| --- | --- |
| Source | New sketch prepared on 25 December 2026 |
| Board | Receiver B, identified as COM8 during this session |
| LCD backlight | On, confirmed by operator |
| Compilation and upload | Pending |
| Physical I2C address | Pending |
| Acceptance | Exactly one responding address with only the LCD attached |

The serial report begins with `INDRA I2C SCANNER` and ends with a device count. Record the observed hexadecimal address here after the test. Zero or multiple responses need investigation. The Wokwi address 0x27 is a simulation setting only. A response confirms bus communication. A separate display test must verify readable text.
