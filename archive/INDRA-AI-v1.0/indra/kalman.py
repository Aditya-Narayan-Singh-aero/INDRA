import cv2
import numpy as np

class CenterKalman:
    """Constant-velocity Kalman filter for image-space target center (x, y)."""
    def __init__(self):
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

    def update(self, x, y):
        if not self.initialized:
            self.filter.statePost = np.array([[x], [y], [0], [0]], dtype=np.float32)
            self.initialized = True
        prediction = self.filter.predict()
        measurement = np.array([[np.float32(x)], [np.float32(y)]])
        corrected = self.filter.correct(measurement)
        return int(corrected[0, 0]), int(corrected[1, 0])

    def predict(self):
        if not self.initialized:
            return None
        p = self.filter.predict()
        return int(p[0, 0]), int(p[1, 0])
