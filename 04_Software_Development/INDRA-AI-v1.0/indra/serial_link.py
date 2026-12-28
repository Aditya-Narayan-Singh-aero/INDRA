import time
import serial

class ArduinoLink:
    """Sends one atomic line packet; Arduino sequences pan then tilt."""
    def __init__(self, port, baud_rate=115200, timeout=1):
        self.ser = serial.Serial(port, baud_rate, timeout=timeout, write_timeout=1)
        time.sleep(2.0)  # Arduino boards commonly reset when serial opens.
        self.last = None

    def send_angles(self, pan, tilt, force=False):
        pan, tilt = int(pan), int(tilt)
        if not (0 <= pan <= 180 and 0 <= tilt <= 180):
            raise ValueError("Servo angles must be between 0 and 180")
        if not force and self.last == (pan, tilt):
            return False
        packet = f"<P{pan},T{tilt}>\n".encode("ascii")
        self.ser.write(packet)
        self.ser.flush()
        self.last = (pan, tilt)
        return True

    def close(self):
        if self.ser and self.ser.is_open:
            self.ser.close()
