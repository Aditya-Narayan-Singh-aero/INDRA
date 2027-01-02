# INDRA-AI v1.0 — software package

## Day 8 • Optical text and offline replay

For camera-only calibration, use the [V2 tracker](INDRA_LDR_DryRun_v2.py) with the [USB camera test](INDRA_USB_Camera.py). Camera indices vary by host. See the [Day 8 bench notes](INDRA_D08/README.md) for the dashboard revisions. The 5× selector improves placement but does not establish closed-loop alignment.

## Day 4 • 28–29 December 2026 IST

Run `python main.py --config config.example.json --dry-run`. This profile uses 95° centers, inverted axes, gains 0.13 and 0.105, an 18 px deadband and 0.60 confidence. The sample port is unassigned. Do not run test.py on the optical receiver port. The camera still misidentified a chair. Keep actuators and laser disconnected.

[Report](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/07_Project_Reports/INDRA_Verification_Report_2026-12-29.pdf) · [Next tests](https://github.com/Aditya-Narayan-Singh-aero/INDRA/blob/main/01_Project_Overview/D04_Next_Steps.md)

INDRA is a vision-guided pan/tilt prototype. The laptop runs Python (camera, YOLO object detection, Kalman smoothing, angle calculation and serial output). An Arduino runs the `.ino` firmware and drives the two servos.

## Important status

This is a complete **software baseline**, not a claim of hardware validation. The default configuration has hardware output disabled. Verify your exact Arduino board, servo model, power supply, wiring, camera orientation and mechanical limits before enabling servo output.

## 1. Requirements

- Windows 10/11, Linux or macOS
- Python 3.10+
- VS Code (recommended)
- USB camera or laptop webcam
- Arduino UNO or Mega for the included firmware
- Two compatible hobby servos and a suitable external servo power supply

The included `.ino` is for Arduino UNO/Mega using the standard `Servo` library. ESP32 needs a board-specific servo library and firmware adaptation.

## 2. Install

```bash
python -m venv .venv
```

Windows:
```powershell
.venv\Scripts\activate
```

Linux/macOS:
```bash
source .venv/bin/activate
```

Then:
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Ultralytics may download the small `yolov8n.pt` model on first run. Internet access is needed for that first model download unless you supply a local compatible model file.

## 3. Camera-only dry run

Keep `send_hardware_commands` set to `false` in `config.json`.

```bash
python main.py --config config.example.json --dry-run
```

Press `q` or Escape to quit. The default target class is `person`. Change `target_class` in `config.json` to a COCO class such as `car`, `bicycle`, `cat`, or `dog`. Use an empty string to accept all detected classes.

## 4. Upload Arduino firmware

1. Open `firmware/arduino_uno_mega/indra_servo_controller/indra_servo_controller.ino` in Arduino IDE.
2. Select the correct UNO or Mega board and COM port.
3. Verify and upload.
4. Open Serial Monitor at 115200 baud to check for `INDRA_READY`.
5. Close Serial Monitor before starting Python (only one program can own the serial port).

The firmware expects line packets like:
```text
<P90,T45>
```
Python sends the packet at 115200 baud. Arduino writes pan, waits `SERVO_GAP_MS` (default 20 ms), then writes tilt. This separates the command updates; it does not guarantee the first servo has physically finished moving before the second starts.

## 5. Hardware enablement — do this only after bench testing

1. Confirm actual board, servo model, signal pins, mechanical travel and external power.
2. Use a suitable regulated external supply for servos; do not power two servos from the Arduino 5V pin. Connect supply ground and Arduino ground together.
3. Keep the gimbal unloaded or disconnected while checking direction and limits.
4. Edit `config.json`: set `serial_port` to your actual port and `send_hardware_commands` to `true`.
5. Start at conservative gains, with the gimbal physically clear of obstructions.
6. Run:
```bash
python main.py --port COM3
```
Replace `COM3` with your actual port, e.g. `/dev/ttyACM0`.

The Python app clamps angles to configured 0–180 degree limits, sends updates no faster than `command_interval_ms`, and uses a dead-simple change threshold to avoid unnecessary writes. Adjust `pan_inverted` and `tilt_inverted` if the camera moves in the wrong direction. Tune gains and centers only in small steps.

## 6. Configuration

Edit `config.json`. Important values:
- `camera_index`: usually 0 for built-in camera; try 1 for external camera.
- `model`: Ultralytics-compatible model path.
- `target_class`: `person` by default.
- `pan_center`, `tilt_center`: neutral positions.
- `pan_gain`, `tilt_gain`: degrees per pixel from image center.
- `pan_inverted`, `tilt_inverted`: reverse axis direction.
- `command_interval_ms`: minimum time between servo command updates.
- `servo_gap_ms`: Arduino-side delay between pan and tilt writes.
- `send_hardware_commands`: stays false until hardware checks are complete.

## 7. Logs and tests

CSV tracking logs are written to `logs/`.

Run unit tests:
```bash
python -m unittest discover -s tests -v
```

## Known limitations / next engineering work

- Current target selection chooses the largest detection; multi-object identity tracking is not implemented.
- Kalman filtering smooths image-center measurements; it is not a trained trajectory forecasting model.
- Camera-to-servo mapping is proportional and needs physical calibration for the actual gimbal geometry and camera field of view.
- No limit switches, collision detection, emergency stop input or watchdog are included. Add these before unattended operation.
- The Arduino firmware provided is a UNO/Mega baseline only.
- Validate serial protocol, electrical power, servo directions and end stops on the actual assembly before live operation.
