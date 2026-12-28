# I.N.D.R.A.

**Integrated Network for Denied-Environment Relay Avionics**

An experimental team engineering project exploring optical communication, signal processing, computer vision and simulation. This repository contains a curated development snapshot; it is not a deployed or flight-qualified system.

## Development log

| Day | Work verified |
| --- | --- |
| 1 | Software environment, servo simulation, vision dry-run and dashboard/signal-processing checks. |
| 2 | Receiver LCD and light-sensor bench diagnostics. |
| 3 | LED, LCD and LDR tests; shared-clock optical bit and byte transmission. The final five runs recorded 30/30 bytes and 240/240 bits correct. Earlier errors and obstruction tests are retained. |

![Final optical test terminal output](docs/evidence/D03_HW_07_Optimized_Optical_Test.png)

The 100% result refers only to the final 240 tested bits in a controlled, single-board setup. It does not establish independent transmitter/receiver communication, general reliability, or interference immunity.

## Explore

- [Arduino bench sketches](bench/) — individual LED, display, sensor and optical-loop experiments
- [Dashboard and signal-processing snapshot](INDRA-DS-v1.0/) — synthetic optical channel, DSP, Hamming decoding and receiver diagnostics
- [Historical AI modules](archive/INDRA-AI-v1.0/) — computer-vision and geometry experiments; not the current hardware controller
- [Circuit diagrams and evidence](docs/) — wiring PDFs, terminal captures and chronological test records
- [Verification summary](docs/results/verification-summary.md) and [original optical test CSV](docs/results/D03_Optical_Test_Log.csv)

## Getting started

For the software-only data pipeline, follow the [dashboard instructions](INDRA-DS-v1.0/README.md). For an ordinary red-LED/LDR laboratory experiment, see the [bench notes](bench/README.md). Keep hardware outputs disconnected during simulation. Historical code is not a substitute for verified current firmware.

## Status and contribution

Day 3 bench work is complete; the independent optical link and broader validation remain unverified. Report observed results, distinguish simulation from physical evidence, and retain failures alongside successes. Keep virtual environments, credentials, private team records, model weights and raw personal media out of Git history.

Repository snapshot: 28 December 2026 (IST). Review team permissions, third-party terms and source attribution before external publication. No open-source license is declared here yet.
