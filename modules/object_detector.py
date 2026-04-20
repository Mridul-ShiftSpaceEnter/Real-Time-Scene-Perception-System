"""
Object Detection Module
Handles YOLOv8 object detection with performance optimization
"""

import cv2
import numpy as np
from ultralytics import YOLO
import config


class ObjectDetector:
    """YOLOv8-based object detection with temporal tracking"""
    
    def __init__(self):
        print("Loading YOLO model...")
        self.model = YOLO(config.YOLO_MODEL)
        print(f"✓ YOLO model loaded: {config.YOLO_MODEL}")
        
        self.last_announced = {}
        self.object_history = {}
        self.frame_count = 0
    
    def detect(self, frame, current_time):
        """Perform object detection on a frame"""
        self.frame_count += 1
        
        if self.frame_count % config.FRAME_SKIP != 0:
            return []
        
        results = self.model(frame, conf=config.CONFIDENCE_THRESHOLD, verbose=False)
        
        detections = []
        
        for result in results:
            boxes = result.boxes
            
            for box in boxes:
                class_id = int(box.cls[0])
                class_name = self.model.names[class_id]
                confidence = float(box.conf[0])
                
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                bbox = (x1, y1, x2, y2)
                
                bbox_area = (x2 - x1) * (y2 - y1)
                frame_area = frame.shape[0] * frame.shape[1]
                area_ratio = bbox_area / frame_area
                
                is_urgent = (area_ratio > config.URGENCY_THRESHOLD or 
                           class_name in config.PRIORITY_CLASSES)
                
                detection = {
                    'class': class_name,
                    'confidence': confidence,
                    'bbox': bbox,
                    'area_ratio': area_ratio,
                    'is_urgent': is_urgent
                }
                
                detections.append(detection)
        
        return detections
    
    def should_announce(self, class_name, current_time, is_urgent=False):
        """Temporal gating: Determine if object should be announced"""
        if is_urgent:
            self.last_announced[class_name] = current_time
            return True
        
        if class_name not in self.last_announced:
            self.last_announced[class_name] = current_time
            return True
        
        time_since_last = current_time - self.last_announced[class_name]
        
        if time_since_last >= config.ANNOUNCEMENT_COOLDOWN:
            self.last_announced[class_name] = current_time
            return True
        
        return False
    
    def draw_detections(self, frame, detections):
        """Draw bounding boxes and labels on frame"""
        annotated_frame = frame.copy()
        
        for det in detections:
            x1, y1, x2, y2 = det['bbox']
            class_name = det['class']
            confidence = det['confidence']
            is_urgent = det['is_urgent']
            
            color = config.COLORS['urgent'] if is_urgent else config.COLORS['normal']
            
            cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), color, 2)
            
            if config.SHOW_CONFIDENCE:
                label = f"{class_name} {confidence:.2f}"
            else:
                label = class_name
            
            label_size, _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 2)
            label_bg_rect = (x1, y1 - label_size[1] - 10, x1 + label_size[0], y1)
            
            cv2.rectangle(annotated_frame, 
                         (label_bg_rect[0], label_bg_rect[1]), 
                         (label_bg_rect[2], label_bg_rect[3]), 
                         color, -1)
            
            cv2.putText(annotated_frame, label, (x1, y1 - 5), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, 
                       config.COLORS['text'], 2)
        
        return annotated_frame
    
    def cleanup_old_objects(self, current_time):
        """Remove objects that haven't been seen recently"""
        to_remove = []
        for obj_class, last_time in self.last_announced.items():
            if current_time - last_time > config.OBJECT_PERSISTENCE_TIME:
                to_remove.append(obj_class)
        
        for obj_class in to_remove:
            del self.last_announced[obj_class]