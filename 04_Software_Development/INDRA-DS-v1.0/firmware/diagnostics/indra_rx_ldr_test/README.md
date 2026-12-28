# I.N.D.R.A. | Receiver brightness test v1.0

Standalone diagnostic for receiver Uno B only. Keep the servo controller, motors, laser and external supplies disconnected. Uploading replaces the LCD-only sketch on B. Preserve the original sketch folder.

After initialization, compare the LCD reading with the serial LDR samples. The intended divider gives lower readings in brighter light. The 250 ms refresh is for observing brightness only. It cannot verify the 120 Hz optical carrier or decode messages.

Record the physical results in TEST_RECORD.md. The virtual divider differs from the adjustable physical circuit.

Physical test passed on 25 December 2026. See [TEST_RECORD.md](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/indra_rx_ldr_test/TEST_RECORD.md).
