import cv2
import numpy as np


class CenterKalman:
    """Constant-velocity Kalman filter for image-space target center (x, y)."""

    def __init__(self, frame_size=(640, 480)):
        self.frame_width, self.frame_height = frame_size
        self.filter = cv2.KalmanFilter(4, 2)
        self.filter.transitionMatrix = np.array([
            [1, 0, 1, 0], [0, 1, 0, 1],
            [0, 0, 1, 0], [0, 0, 0, 1]
        ], dtype=np.float32)
        self.filter.measurementMatrix = np.array([
            [1, 0, 0, 0], [0, 1, 0, 0]
        ], dtype=np.float32)
        self.filter.processNoiseCov = np.eye(4, dtype=np.float32) * 0.03
        self.filter.measurementNoiseCov = np.eye(2, dtype=np.float32) * 0.8
        self.filter.errorCovPost = np.eye(4, dtype=np.float32)
        self.initialized = False

    def _clamp_point(self, x, y):
        cx = max(0, min(self.frame_width - 1, int(round(float(x)))))
        cy = max(0, min(self.frame_height - 1, int(round(float(y)))))
        return cx, cy

    def update(self, x, y):
        if not self.initialized:
            self.filter.statePost = np.array(
                [[np.float32(x)], [np.float32(y)], [0.0], [0.0]],
                dtype=np.float32
            )
            self.initialized = True
            return self._clamp_point(x, y)

        self.filter.predict()
        measurement = np.array([[np.float32(x)], [np.float32(y)]], dtype=np.float32)
        corrected = self.filter.correct(measurement)
        return self._clamp_point(corrected[0, 0], corrected[1, 0])

    def predict(self):
        if not self.initialized:
            return None
        p = self.filter.predict()
        return self._clamp_point(p[0, 0], p[1, 0])