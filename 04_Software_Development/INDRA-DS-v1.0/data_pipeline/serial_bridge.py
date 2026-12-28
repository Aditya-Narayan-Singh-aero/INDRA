"""
=============================================================================
I.N.D.R.A. - INTEGRATED NETWORK FOR DENIED-ENVIRONMENT RELAY AVIONICS
SUBSYSTEM 4: HARDWARE SERIAL INGEST BRIDGE (ABHINAV)
=============================================================================
Provides seamless dual-mode operation:
- Hardware Mode : Reads live ADC values from Arduino Uno over USB Serial (115200 baud).
- Simulation Mode: Generates synthetic optical carrier with 50 Hz room noise and bit-flips.
Allows Abhinav to present the dashboard anywhere with or without physical hardware.
=============================================================================
"""

import time
from typing import List, Tuple, Optional
import numpy as np

try:
    import serial
    import serial.tools.list_ports
    HAS_SERIAL = True
except ImportError:
    HAS_SERIAL = False


class SerialHardwareBridge:
    def __init__(self, port: Optional[str] = None, baudrate: int = 115200):
        self.port = port
        self.baudrate = baudrate
        self.ser = None
        self.is_connected = False
        self.buffer: List[int] = []

    @staticmethod
    def get_available_ports() -> List[str]:
        if not HAS_SERIAL:
            return []
        return [p.device for p in serial.tools.list_ports.comports()]

    def connect(self, port: str) -> bool:
        if not HAS_SERIAL:
            return False
        try:
            if self.ser and self.ser.is_open:
                self.ser.close()
            self.ser = serial.Serial(port, self.baudrate, timeout=0.02)
            self.port = port
            self.is_connected = True
            time.sleep(1.5)  # Allow Arduino reset
            return True
        except Exception:
            self.is_connected = False
            return False

    def disconnect(self):
        if self.ser and self.ser.is_open:
            self.ser.close()
        self.is_connected = False

    def read_samples(self, target_count: int = 200) -> List[int]:
        """
        Reads streaming 'LDR:<value>' lines from Arduino.
        """
        samples = []
        if not (self.is_connected and self.ser and self.ser.is_open):
            return samples

        try:
            start = time.time()
            while len(samples) < target_count and (time.time() - start) < 0.1:
                line = self.ser.readline().decode('utf-8', errors='ignore').strip()
                if line.startswith("LDR:"):
                    val_str = line.split(":")[1]
                    if val_str.isdigit():
                        samples.append(int(val_str))
        except Exception:
            pass

        return samples

