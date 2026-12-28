"""
=============================================================================
I.N.D.R.A. - INTEGRATED NETWORK FOR DENIED-ENVIRONMENT RELAY AVIONICS
SUBSYSTEM 3: CLOSED-LOOP HARDWARE INTEGRATION & COMMS BRIDGE (PRINCE)
=============================================================================
Runs every 50 ms (20 Hz):
1. Ingests simulated 6-DoF wingman telemetry
2. Predicts future state using Newtonian Kalman Filter
3. Converts to spherical angles <P:θ,T:φ>
4. Streams bytes to Arduino Uno COM port (or simulated serial loopback)
5. Executes Loss of Lock Failsafe if prediction error > 15°
=============================================================================
"""

import time
import sys
import os
import numpy as np

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ai_tracking.flight_sim import UAVFlightSimulator
from ai_tracking.kalman_tracker import KalmanPredictor

try:
    import serial
    import serial.tools.list_ports
    HAS_SERIAL = True
except ImportError:
    HAS_SERIAL = False


class AvionicsCommsBridge:
    def __init__(self, port: str = None, baudrate: int = 115200):
        self.port = port
        self.baudrate = baudrate
        self.ser = None
        self.is_connected = False

        if HAS_SERIAL:
            self._connect()

    def _connect(self):
        if not self.port:
            ports = list(serial.tools.list_ports.comports())
            if ports:
                self.port = ports[0].device
                print(f"[BRIDGE] Auto-detected serial port: {self.port}")
            else:
                print("[BRIDGE] No hardware COM port detected. Running in SIMULATED LOOPBACK mode.")
                return

        try:
            self.ser = serial.Serial(self.port, self.baudrate, timeout=0.05)
            self.is_connected = True
            time.sleep(2.0)  # Wait for Arduino bootloader reset
            print(f"[BRIDGE] Connected to Arduino on {self.port} at {self.baudrate} baud.")
        except Exception as e:
            print(f"[BRIDGE] Serial connection failed ({e}). Defaulting to SIMULATED LOOPBACK.")
            self.is_connected = False

    def send_angles(self, pan: int, tilt: int):
        """
        Formats packet according to strict protocol: <P:θ,T:φ>
        Includes buffer flush (serial.flushOutput()) to prevent queue lag.
        """
        packet_str = f"<P:{pan},T:{tilt}>\n"
        if self.is_connected and self.ser and self.ser.is_open:
            try:
                self.ser.flushOutput()
                self.ser.write(packet_str.encode("utf-8"))
            except Exception as e:
                print(f"[BRIDGE ERROR] Write failed: {e}")
        return packet_str.strip()


def run_tracker(duration_sec: float = 10.0):
    print("=" * 70)
    print("  I.N.D.R.A. AI PREDICTIVE KALMAN TRACKER RUNNER (PRINCE)")
    print("=" * 70)

    sim = UAVFlightSimulator(dt=0.05)
    kalman = KalmanPredictor(dt=0.05)
    bridge = AvionicsCommsBridge()

    start_time = time.time()
    steps = 0

    while time.time() - start_time < duration_sec:
        step_start = time.time()

        # 1. Simulate Wingman Drone 6-DoF Position
        telem = sim.step(inject_evasion=(steps % 40 == 0 and steps > 0))
        measured_pos = np.array([telem["x"], telem["y"], telem["z"]])

        # 2. Kalman Prediction & Update
        predicted_state = kalman.predict()
        updated_state = kalman.update(measured_pos)

        # 3. Check Tracking Error for Loss of Lock Protocol (> 15 deg)
        pred_x = float(updated_state[0].item())
        pred_y = float(updated_state[1].item())
        pred_z = float(updated_state[2].item())
        pan, tilt = kalman.cartesian_to_spherical(pred_x, pred_y, pred_z)

        true_pan, true_tilt = kalman.cartesian_to_spherical(telem["x"], telem["y"], telem["z"])
        tracking_error = np.sqrt((pan - true_pan)**2 + (tilt - true_tilt)**2)

        if tracking_error > 15.0:
            # Loss of Lock Protocol engaged!
            pan, tilt = kalman.get_spiral_search_angles(center_pan=true_pan, center_tilt=true_tilt)
            status_tag = "[LOCK LOST - SPIRAL SEARCH]"
        else:
            kalman.spiral_step = 0
            status_tag = "[LOCK NOMINAL]"

        # 4. Stream to Arduino Hardware Gimbal
        cmd = bridge.send_angles(pan, tilt)

        if steps % 10 == 0:
            print(f"[T={telem['timestamp']:05.2f}s] Pos:({telem['x']:+05.1f}, {telem['y']:+05.1f}, {telem['z']:04.1f}) | Cmd:{cmd} | Err:{tracking_error:.1f}° {status_tag}")

        steps += 1
        elapsed = time.time() - step_start
        sleep_time = max(0.0, 0.05 - elapsed)
        time.sleep(sleep_time)

    print("\n✓ AI KALMAN TRACKER TEST COMPLETED SUCCESSFULLY!")
    print("=" * 70)


if __name__ == "__main__":
    run_tracker(5.0)
