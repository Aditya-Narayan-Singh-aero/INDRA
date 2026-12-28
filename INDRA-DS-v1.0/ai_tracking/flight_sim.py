"""
=============================================================================
I.N.D.R.A. - INTEGRATED NETWORK FOR DENIED-ENVIRONMENT RELAY AVIONICS
SUBSYSTEM 3: AI & MACHINE LEARNING FLIGHT TRAJECTORY SIMULATOR (PRINCE)
=============================================================================
Boundaries (Section 2.1.2):
- Real-world 6-Degrees-of-Freedom physics
- Maximum Roll Rate (p): Bounded to +/- 45 deg/sec
- Maximum Pitch Rate (q): Bounded to +/- 30 deg/sec
- Coordinated Turn Constraints: Radial acceleration <= 2.5G

Dataset Output Format:
[Timestamp, X, Y, Z, Pitch, Roll, Yaw]
=============================================================================
"""

import numpy as np
from typing import Tuple, Dict, Any


class UAVFlightSimulator:
    def __init__(self, dt: float = 0.05, orbit_radius: float = 40.0, base_altitude: float = 30.0):
        """
        Parameters:
            dt: Time step in seconds (50 ms = 20 Hz update loop)
            orbit_radius: Radius of orbital holding pattern in meters
            base_altitude: Base cruising altitude in meters
        """
        self.dt = dt
        self.radius = orbit_radius
        self.base_alt = base_altitude
        self.time = 0.0

        # Physical constraints (V-n envelope)
        self.max_roll_rate = 45.0   # deg/sec
        self.max_pitch_rate = 30.0  # deg/sec
        self.g_limit = 2.5 * 9.81   # 2.5G in m/s^2

        # State storage
        self.pitch = 0.0
        self.roll = 0.0
        self.yaw = 0.0

    def step(self, inject_evasion: bool = False) -> Dict[str, Any]:
        """
        Advances the 6-DoF flight dynamics by one time-step (50 ms).
        Returns telemetry dictionary: [Timestamp, X, Y, Z, Pitch, Roll, Yaw, Vx, Vy, Vz]
        """
        self.time += self.dt

        # Base 3D orbital holding pattern
        omega = 0.15  # angular velocity (rad/s)
        # Check radial acceleration: a_radial = omega^2 * radius
        a_radial = (omega ** 2) * self.radius
        assert a_radial <= self.g_limit, "Kinematic turn exceeds 2.5G limit!"

        x = self.radius * np.cos(omega * self.time)
        y = self.radius * np.sin(omega * self.time) * 0.85
        z = self.base_alt + 6.0 * np.sin(0.25 * self.time)

        # Velocities (Newtonian constant-velocity derivative)
        vx = -self.radius * omega * np.sin(omega * self.time)
        vy = self.radius * omega * 0.85 * np.cos(omega * self.time)
        vz = 6.0 * 0.25 * np.cos(0.25 * self.time)

        # Baseline Euler angles
        base_yaw = float(np.degrees(np.arctan2(vy, vx)) % 360)
        base_pitch = float(np.degrees(np.arctan2(vz, np.sqrt(vx**2 + vy**2))))
        base_roll = float(np.degrees(np.arctan2(a_radial, 9.81)))  # Coordinated bank angle

        # Tactical Evasion & Atmospheric Wind Gusts
        if inject_evasion:
            # Sudden tactical break maneuver
            gust_pitch = float(np.random.normal(0, 8.0))
            gust_roll = float(np.random.normal(0, 12.0))
            x += np.random.normal(0, 1.5)
            y += np.random.normal(0, 1.5)
        else:
            gust_pitch = float(np.random.normal(0, 1.0))
            gust_roll = float(np.random.normal(0, 1.5))

        # Apply rate limits
        target_pitch = np.clip(base_pitch + gust_pitch, -25.0, 25.0)
        target_roll = np.clip(base_roll + gust_roll, -40.0, 40.0)

        dpitch = np.clip((target_pitch - self.pitch) / self.dt, -self.max_pitch_rate, self.max_pitch_rate) * self.dt
        droll = np.clip((target_roll - self.roll) / self.dt, -self.max_roll_rate, self.max_roll_rate) * self.dt

        self.pitch += dpitch
        self.roll += droll
        self.yaw = base_yaw

        return {
            "timestamp": round(self.time, 3),
            "x": round(float(x), 2),
            "y": round(float(y), 2),
            "z": round(float(z), 2),
            "vx": round(float(vx), 2),
            "vy": round(float(vy), 2),
            "vz": round(float(vz), 2),
            "pitch": round(float(self.pitch), 2),
            "roll": round(float(self.roll), 2),
            "yaw": round(float(self.yaw), 2),
        }

