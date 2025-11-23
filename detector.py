from ultralytics import YOLO
import cv2

class Detector:
    def __init__(self, model_path='yolov8s.pt'):
        self.model = YOLO(model_path)
        # COCO Class IDs: Knife: 43, Scissors: 76
        self.target_classes = [43, 76]
        self.class_names = self.model.names

    def detect(self, frame):
        """
        Detects target objects in the frame.
        Returns a list of detections: [(class_name, confidence, bbox), ...]
        """
        results = self.model(frame, verbose=False)
        detections = []

        for result in results:
            boxes = result.boxes
            for box in boxes:
                cls_id = int(box.cls[0])
                if cls_id in self.target_classes:
                    conf = float(box.conf[0])
                    # Filter weak detections
                    if conf > 0.45:
                        x1, y1, x2, y2 = map(int, box.xyxy[0])
                        class_name = self.class_names[cls_id]
                        detections.append({
                            'class_name': class_name,
                            'confidence': conf,
                            'bbox': (x1, y1, x2, y2)
                        })
        
        return detections
