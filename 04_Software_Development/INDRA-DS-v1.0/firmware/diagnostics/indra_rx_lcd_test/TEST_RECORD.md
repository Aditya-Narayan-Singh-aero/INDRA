# Test record | 25 December 2026

## Prerequisite verified by operator

Arduino B on the development laptop, COM8. A repeat scan at 115200 baud returned clean output.

```text
INDRA I2C SCANNER
Device found at 0x27
Total devices found = 1
```

The earlier garbled output disappeared after correcting the Serial Monitor baud setting. The LCD backlight was on.

## Physical display test

- [x] Sketch compiles on the development laptop
- [x] Upload to receiver B completed
- [x] First line matches the README
- [x] Second line matches the README
- [ ] Both lines remain legible after reset

Display passed on 25 December 2026. Readability after a separate reset was not recorded. [Session results](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/06_Testing_and_Verification/2026-12-25_RX_LCD_Test_Results.md)
