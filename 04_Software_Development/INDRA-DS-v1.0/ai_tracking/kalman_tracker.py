"""
=============================================================================
I.N.D.R.A. - INTEGRATED NETWORK FOR DENIED-ENVIRONMENT RELAY AVIONICS
SUBSYSTEM 3: KALMAN FILTER PREDICTIVE TRACKER & GIMBAL TARGETING (PRINCE)
=============================================================================
Theory (Section 3.1):
1. State Vector (x_k): [X, Y, Z, Vx, Vy, Vz]^T
2. Prediction: x̂_k|k-1 = F * x̂_k-1|k-1
3. Spherical Transformation:
   - Pan (Azimuth θ)  : θ = arctan2(Y, X) -> mapped to 0° - 180°
   - Tilt (Elevation φ): φ = arccos(Z / sqrt(X^2 + Y^2 + Z^2)) -> mapped to 0° - 180°
4. Loss of Lock Protocol:
   If prediction error > 15°, initiate expanding Archimedean spiral search.
=============================================================================
"""

import numpy as np
from typing import Tuple, Dict, Any


class KalmanPredictor:
    def __init__(self, dt: float = 0.05):
        self.dt = dt

        # State: [X, Y, Z, Vx, Vy, Vz]^T
        self.x = np.zeros((6, 1))

        # State Transition Matrix F (Constant Velocity Physics)
        self.F = np.array([
            [1, 0, 0, dt,  0,  0],
            [0, 1, 0,  0, dt,  0],
            [0, 0, 1,  0,  0, dt],
            [0, 0, 0,  1,  0,  0],
            [0, 0, 0,  0,  1,  0],
            [0, 0, 0,  0,  0,  1]
        ], dtype=float)

        # Measurement Matrix H (We observe X, Y, Z directly)
        self.H = np.array([
            [1, 0, 0, 0, 0, 0],
            [0, 1, 0, 0, 0, 0],
            [0, 0, 1, 0, 0, 0]
        ], dtype=float)

        # Covariance Matrices
        self.P = np.eye(6) * 50.0  # State uncertainty
        self.Q = np.eye(6) * 0.1   # Process noise
        self.R = np.eye(3) * 1.5   # Measurement noise (optical jitter)

        # Loss of lock tracking
        self.lock_lost = False
        self.spiral_step = 0

    def predict(self) -> np.ndarray:
        """
        Newtonian Kinematic Prediction:
        x̂_k|k-1 = F * x̂_k-1|k-1
        P_k|k-1 = F * P_k-1|k-1 * F^T + Q
        """
        self.x = np.dot(self.F, self.x)
        self.P = np.dot(np.dot(self.F, self.P), self.F.T) + self.Q
        return self.x

    def update(self, measurement: np.ndarray) -> np.ndarray:
        """
        Kalman Update Step:
        Innovation y = z - H * x
        Innovation Covariance S = H * P * H^T + R
        Kalman Gain K = P * H^T * inv(S)
        x = x + K * y
        P = (I - K * H) * P
        """
        z = measurement.reshape((3, 1))
        y = z - np.dot(self.H, self.x)
        S = np.dot(np.dot(self.H, self.P), self.H.T) + self.R
        K = np.dot(np.dot(self.P, self.H.T), np.linalg.inv(S))

        self.x = self.x + np.dot(K, y)
        I = np.eye(6)
        self.P = np.dot(I - np.dot(K, self.H), self.P)
        return self.x

    def cartesian_to_spherical(self, x: float, y: float, z: float) -> Tuple[int, int]:
        """
        Transforms 3D Cartesian coordinates to Pan (0-180°) and Tilt (0-180°) angles.
        """
        # Azimuth (Pan θ): arctan2(y, x) mapped from [-pi, pi] to [0, 180]
        theta_rad = np.arctan2(y, x)
        theta_deg = np.degrees(theta_rad)
        pan_angle = int(np.clip((theta_deg + 180.0) / 2.0, 0, 180))

        # Elevation (Tilt φ): arccos(z / distance)
        dist = np.sqrt(x**2 + y**2 + z**2)
        if dist < 1e-4:
            dist = 1e-4
        phi_rad = np.arccos(np.clip(z / dist, -1.0, 1.0))
        tilt_angle = int(np.clip(np.degrees(phi_rad), 0, 180))

        return pan_angle, tilt_angle

    def get_spiral_search_angles(self, center_pan: int = 90, center_tilt: int = 75) -> Tuple[int, int]:
        """
        Failsafe Expanding Archimedean Spiral Search Pattern.
        Executes when optical lock is broken to re-acquire target mathematically.
        """
        self.spiral_step += 1
        theta = self.spiral_step * 0.4
        r = min(35.0, 2.0 * np.sqrt(self.spiral_step))

        d_pan = r * np.cos(theta)
        d_tilt = r * np.sin(theta)

        pan = int(np.clip(center_pan + d_pan, 10, 170))
        tilt = int(np.clip(center_tilt + d_tilt, 20, 160))
        return pan, tilt

