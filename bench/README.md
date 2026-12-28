# Arduino optical bench experiments

These are the existing Day 3 sketches from the project records. Each folder is a standalone Arduino IDE sketch, not a set of modules to compile together.

| Sketch | Purpose |
| --- | --- |
| [LED blink](indra_led_blink/) | Confirm the D7 red LED output |
| [LCD display](indra_lcd_display/) | Confirm the I²C display |
| [LDR test](indra_rx_ldr_test/) | Observe raw analog sensor readings |
| [Optical response](indra_optical_response_test/) | Compare light-on and light-off samples |
| [Binary test](indra_optical_binary_test/) | Send and read a byte |
| [Multibyte test](indra_optical_multibyte_test/) | Test six byte patterns |
| [Multibyte debug](indra_optical_multibyte_debug/) | Record each bit and its sensor reading |
| [Five-run test](indra_optical_five_runs/) | Final bounded five-run experiment |

The documented bench used Arduino Uno B, a red LED with a 220 Ω series resistor, an LDR, a 10 kΩ potentiometer serving as a variable resistance in the divider, and a 16×2 I²C LCD at address 0x27. The small receiver breadboard and single Uno were used for these tests; a separate transmitter was not verified. LCD sketches use Wire and LiquidCrystal_I2C, and the optical sketches use the serial monitor at 115200 baud.

Before powering any recreated bench, check polarity, the resistor and the relevant [Day 3 diagram](../docs/circuits/D03_04_Optical_Loop.pdf). Unplug USB while changing wiring. Earlier Day 2 receiver wiring is a different revision and must not be mixed with the Day 3 divider. Use only a low-power red indicator LED in the experiment.

The final sketch uses threshold 223 and five fixed runs; it was calibrated for that specific setup, not every light level or sensor. See [recorded results](../docs/results/verification-summary.md). The archived sketches are unchanged.
