"""
Spatial Mapping Module
Determines object position relative to camera view
"""

import config


class SpatialMapper:
    """Maps object positions to spatial zones"""
    
    def __init__(self, frame_width):
        self.frame_width = frame_width
        self.left_boundary = int(frame_width * config.LEFT_ZONE_END)
        self.right_boundary = int(frame_width * config.RIGHT_ZONE_START)
    
    def get_spatial_zone(self, bbox):
        """Determine spatial zone of object"""
        x1, y1, x2, y2 = bbox
        centroid_x = (x1 + x2) // 2
        
        if centroid_x < self.left_boundary:
            return "left"
        elif centroid_x > self.right_boundary:
            return "right"
        else:
            return "center"
    
    def get_directional_phrase(self, zone):
        """Convert zone to natural language"""
        phrases = {
            "left": "on your left",
            "center": "ahead",
            "right": "on your right"
        }
        return phrases.get(zone, "nearby")
    
    def add_spatial_info(self, detections):
        """Add spatial zone information to detections"""
        for det in detections:
            zone = self.get_spatial_zone(det['bbox'])
            det['spatial_zone'] = zone
            det['direction'] = self.get_directional_phrase(zone)
        
        return detections
    
    def group_by_zone(self, detections):
        """Group detections by spatial zone"""
        grouped = {
            'left': [],
            'center': [],
            'right': []
        }
        
        for det in detections:
            zone = det.get('spatial_zone', 'center')
            grouped[zone].append(det)
        
        return grouped