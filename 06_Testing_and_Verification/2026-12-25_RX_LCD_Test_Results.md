# Receiver B | Physical display verification
25 December 2026 • Stages 4.70–4.87 • Operator-confirmed results

| Check | Observation | Result |
| --- | --- | --- |
| Port identification | COM8 appeared with receiver B attached and disappeared on unplug | Pass |
| I2C scan | One responding device at 0x27 | Pass |
| Repeatability | Initially garbled serial text cleared after selecting 115200 baud and resetting the board | Pass |
| LCD diagnostic | Both lines were visibly readable after upload | Pass |

## Serial monitor output
```
INDRA I2C SCANNER
Device found at 0x27
Total devices found = 1
```

## Confirmed LCD text
```
I.N.D.R.A. RX
LCD 0x27  16x2
```

## Scope
The display test confirms communication with the LCD. The subsequent LDR test passed. See [TEST_RECORD.md](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/04_Software_Development/INDRA-DS-v1.0/firmware/diagnostics/indra_rx_ldr_test/TEST_RECORD.md). Message decoding and two-laptop integration remain pending. COM8 applies only to the development setup. The operator used Arduino IDE 2.3.11.
