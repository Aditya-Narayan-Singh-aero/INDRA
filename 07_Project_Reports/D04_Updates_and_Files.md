# I.N.D.R.A. — Day 4 Progress Update

28–29 December 2026 IST

## Hardware completed

- Two Arduino Unos exchanged data using a red LED and an LDR.
- The receiver sent live results to the dashboard.
- The LCD and dashboard showed signal loss and recovery.

## Testing results

- The receiver rejected a corrupted byte and accepted the next valid message.
- All 18 frames in the final combined test arrived in order and passed CRC checks.
- The camera tracker ran alongside the dashboard with servo output disabled.
- At the 0.60 setting, the tracker still mistook a chair for a person.

## Importance

- Both boards now work on separate clocks.
- Optical data kept arriving even when the camera stopped detecting a person.

## Drive and GitHub updates

- Added two wiring diagrams, eight sketches, the receiver page, the test summary and the engineering report.
- Updated the project guides and indexes. Raw logs and backup files are stored separately.

## Videos

- [Optical signal loss and recovery](https://www.youtube.com/watch?v=17WiAS-QTxw)
- [Camera tracking and false detection](https://www.youtube.com/watch?v=daj5HGH1M9w)

## Next milestone

- Test a printed marker beside the LDR so the camera can track the receiver.
- Verify power and mounting before moving the servos.
