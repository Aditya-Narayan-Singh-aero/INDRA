# I.N.D.R.A. | Receiver LCD test v1.0

25 December 2026 • Receiver diagnostics • Arduino B

This standalone test checks whether two lines of text are readable on the physical LCD. The earlier Wokwi receiver sketch also read a light sensor. This test leaves that input unused because the sensor is not yet connected.

## Project location

Keep this folder under `INDRA-DS-V1/firmware/diagnostics/`, next to `indra_i2c_scanner`. See REQUIREMENTS.md for dependencies and TEST_RECORD.md for evidence.

## Scope and safety

Keep the gimbal board, laser, motors and external power disconnected. Use only the previously checked USB-powered receiver and LCD. Disconnect USB before changing any wiring. Confirm the power labels to avoid reverse polarity. Uploading replaces the current sketch on board B. The scanner source remains available separately.

## Expected display

```text
I.N.D.R.A. RX
LCD 0x27  16x2
```

Both lines should remain legible. The serial message `LCD_TEST_SENT` only confirms that the sketch issued the display calls. It does not confirm that the panel shows text. This test makes no claim about optical reception.
