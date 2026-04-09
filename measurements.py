import cv2
import mediapipe as mp
import numpy as np

mp_pose = mp.solutions.pose
pose = mp_pose.Pose(static_image_mode=True, min_detection_confidence=0.5)

def calculate_measurements(image_path, user_height_cm):
    image = cv2.imread(image_path)
    h, w, c = image.shape
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    
    results = pose.process(image_rgb)
    landmarks = results.pose_landmarks.landmark
    
    # Example: top of head to feet
    pixel_height = (landmarks[0].y - landmarks[32].y) * h
    ratio = user_height_cm / pixel_height
    
    # Shoulder width
    shoulder_width_px = abs(landmarks[11].x - landmarks[12].x) * w
    shoulder_width_cm = shoulder_width_px * ratio
    
    # Chest width (approx.)
    chest_width_px = abs(landmarks[11].x - landmarks[12].x) * w
    chest_width_cm = chest_width_px * ratio
    
    return {
        "shoulder_cm": shoulder_width_cm,
        "chest_cm": chest_width_cm
    }