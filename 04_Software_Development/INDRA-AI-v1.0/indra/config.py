from dataclasses import dataclass
import json
from pathlib import Path

@dataclass
class Config:
    camera_index: int = 0
    frame_width: int = 640
    frame_height: int = 480
    model: str = "yolov8n.pt"
    confidence: float = 0.45
    target_class: str = "person"
    serial_port: str = "COM3"
    baud_rate: int = 115200
    pan_min: int = 0
    pan_max: int = 180
    tilt_min: int = 0
    tilt_max: int = 180
    pan_center: int = 90
    tilt_center: int = 90
    pan_inverted: bool = False
    tilt_inverted: bool = False
    pan_gain: float = 0.55
    tilt_gain: float = 0.45
    deadband_pixels: int = 18
    command_interval_ms: int = 80
    servo_gap_ms: int = 20
    send_hardware_commands: bool = False

    @classmethod
    def load(cls, path="config.json"):
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        allowed = cls.__dataclass_fields__.keys()
        return cls(**{k: v for k, v in data.items() if k in allowed})

    def validate(self):
        if not 0 <= self.confidence <= 1:
            raise ValueError("confidence must be between 0 and 1")
        if self.pan_min >= self.pan_max or self.tilt_min >= self.tilt_max:
            raise ValueError("servo min must be less than servo max")
        if not self.pan_min <= self.pan_center <= self.pan_max:
            raise ValueError("pan_center is outside configured range")
        if not self.tilt_min <= self.tilt_center <= self.tilt_max:
            raise ValueError("tilt_center is outside configured range")
        if self.command_interval_ms < 40:
            raise ValueError("command_interval_ms must be at least 40 ms")
        if self.servo_gap_ms < 5 or self.servo_gap_ms > 100:
            raise ValueError("servo_gap_ms must be between 5 and 100 ms")
