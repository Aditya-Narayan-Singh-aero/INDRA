# Historical AI modules — not current hardware firmware

A partial snapshot of earlier computer-vision, image-space Kalman, and angle-mapping experiments. Included for development history only; it is not a runnable hardware controller. No runtime config, model weights, actuator serial interface or firmware is bundled.

The earlier solver uses 90-degree default centers and different gains; its Kalman code does not include the later frame-bound clamping. These are not the latest Windows checkout or the code used for the later Day 1 verification. Do not use this historical snapshot to control real hardware.

The pure-Python geometry tests can be run from this directory:

```sh
python -m unittest discover -s tests -v
```

All three passed during the repository migration on 28 December 2026. OpenCV and Ultralytics are optional upstream dependencies of the archived image-space and detector modules; model weights are not supplied. No camera or full tracking run was performed during the migration.
