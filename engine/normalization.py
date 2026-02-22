import cv2
import numpy as np

def normalize_lighting(face_img):

    # تحويل إلى LAB color space
    lab = cv2.cvtColor(face_img, cv2.COLOR_BGR2LAB)

    l, a, b = cv2.split(lab)

    # تحسين الإضاءة باستخدام CLAHE
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    l_clahe = clahe.apply(l)

    # دمج القنوات مرة أخرى
    merged = cv2.merge((l_clahe, a, b))

    # الرجوع إلى BGR
    normalized = cv2.cvtColor(merged, cv2.COLOR_LAB2BGR)

    return normalized
