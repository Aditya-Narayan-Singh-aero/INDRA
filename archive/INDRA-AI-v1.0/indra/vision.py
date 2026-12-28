from ultralytics import YOLO

class Detector:
    def __init__(self, model_path, confidence=0.45, target_class="person"):
        self.model = YOLO(model_path)
        self.confidence = confidence
        self.target_class = target_class.lower()

    def detect(self, frame):
        results = self.model.predict(frame, conf=self.confidence, verbose=False, imgsz=480)
        detections = []
        for result in results:
            names = result.names
            if result.boxes is None:
                continue
            for box in result.boxes:
                cls_id = int(box.cls[0].item())
                label = str(names.get(cls_id, cls_id))
                if self.target_class and label.lower() != self.target_class:
                    continue
                x1, y1, x2, y2 = [int(v) for v in box.xyxy[0].tolist()]
                confidence = float(box.conf[0].item())
                detections.append({
                    "box": (x1, y1, x2, y2),
                    "center": ((x1 + x2) // 2, (y1 + y2) // 2),
                    "label": label,
                    "confidence": confidence
                })
        return detections
