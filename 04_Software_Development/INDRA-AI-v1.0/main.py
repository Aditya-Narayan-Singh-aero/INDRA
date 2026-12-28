import argparse
import csv
import time
from pathlib import Path

import cv2

from indra.config import Config
from indra.kalman import CenterKalman
from indra.servo_math import target_to_angles
from indra.vision import Detector


def main():
    parser = argparse.ArgumentParser(description="INDRA vision-guided pan/tilt tracker")
    parser.add_argument("--config", default="config.json")
    parser.add_argument("--port", help="Arduino serial port, e.g. COM3 or /dev/ttyACM0")
    parser.add_argument("--camera", type=int)
    parser.add_argument("--model")
    parser.add_argument("--dry-run", action="store_true", help="Do not send commands to Arduino")
    parser.add_argument("--no-display", action="store_true")
    args = parser.parse_args()

    cfg = Config.load(args.config)
    if args.port:
        cfg.serial_port = args.port
    if args.camera is not None:
        cfg.camera_index = args.camera
    if args.model:
        cfg.model = args.model
    cfg.validate()

    print("INDRA v1.0 starting...")
    print("Hardware output:", "DISABLED (dry run)" if args.dry_run or not cfg.send_hardware_commands else "ENABLED")
    detector = Detector(cfg.model, cfg.confidence, cfg.target_class)
    cap = cv2.VideoCapture(cfg.camera_index)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, cfg.frame_width)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, cfg.frame_height)
    if not cap.isOpened():
        raise RuntimeError(f"Could not open camera index {cfg.camera_index}")

    link = None
    if cfg.send_hardware_commands and not args.dry_run:
        from indra.serial_link import ArduinoLink
        link = ArduinoLink(cfg.serial_port, cfg.baud_rate)

    kalman = CenterKalman(frame_size=(cfg.frame_width, cfg.frame_height))
    last_command_time = 0.0
    last_angles = (cfg.pan_center, cfg.tilt_center)
    log_path = Path("logs")
    log_path.mkdir(exist_ok=True)
    csv_file = (log_path / f"indra_{time.strftime('%Y%m%d_%H%M%S')}.csv").open(
        "w", newline="", encoding="utf-8"
    )
    logger = csv.writer(csv_file)
    logger.writerow(["timestamp", "target_x", "target_y", "pan_deg", "tilt_deg", "confidence"])

    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                print("Camera frame unavailable; stopping.")
                break
            detections = detector.detect(frame)
            h, w = frame.shape[:2]

            if detections:
                # Select the largest detected target for a stable first version.
                target = max(detections, key=lambda d: (d["box"][2] - d["box"][0]) * (d["box"][3] - d["box"][1]))
                x, y = target["center"]
                smooth_x, smooth_y = kalman.update(x, y)
                pan, tilt = target_to_angles(
                    (smooth_x, smooth_y), (w, h),
                    cfg.pan_center, cfg.tilt_center,
                    cfg.pan_gain, cfg.tilt_gain,
                    cfg.pan_min, cfg.pan_max, cfg.tilt_min, cfg.tilt_max,
                    cfg.pan_inverted, cfg.tilt_inverted,
                    deadband_pixels=cfg.deadband_pixels
                )
                now = time.monotonic()
                moved_enough = abs(pan - last_angles[0]) + abs(tilt - last_angles[1]) >= 2
                if moved_enough and (now - last_command_time) * 1000 >= cfg.command_interval_ms:
                    if link:
                        link.send_angles(int(pan), int(tilt))
                    last_angles = (pan, tilt)
                    last_command_time = now
                x1, y1, x2, y2 = target["box"]
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.circle(frame, (smooth_x, smooth_y), 5, (0, 0, 255), -1)
                cv2.putText(frame, f'{target["label"]} {target["confidence"]:.2f}',
                            (x1, max(20, y1 - 8)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                logger.writerow([time.time(), smooth_x, smooth_y, pan, tilt, target["confidence"]])
            else:
                cv2.putText(frame, "Target not detected", (20, 35),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 165, 255), 2)

            cv2.putText(frame, f"INDRA | PAN {last_angles[0]} | TILT {last_angles[1]}",
                        (15, h - 18), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
            if not args.no_display:
                cv2.imshow("INDRA - AI Pan/Tilt Tracker", frame)
                key = cv2.waitKey(1) & 0xFF
                if key in (ord("q"), 27):
                    break

    finally:
        cap.release()
        cv2.destroyAllWindows()
        csv_file.close()
        if link:
            link.close()
        print(f"Tracking log saved in {log_path.resolve()}")


if __name__ == "__main__":
    main()