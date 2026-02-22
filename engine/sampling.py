import numpy as np

def sample_zones(face_img):

    h, w, _ = face_img.shape

    zones = {
        "forehead": face_img[int(h*0.15):int(h*0.30), int(w*0.35):int(w*0.65)],
        "left_cheek": face_img[int(h*0.40):int(h*0.65), int(w*0.10):int(w*0.35)],
        "right_cheek": face_img[int(h*0.40):int(h*0.65), int(w*0.65):int(w*0.90)],
        "under_eye": face_img[int(h*0.30):int(h*0.45), int(w*0.35):int(w*0.65)],
        "jaw": face_img[int(h*0.65):int(h*0.85), int(w*0.35):int(w*0.65)]
    }

    results = {}

    for name, zone in zones.items():
        avg_color = np.mean(zone, axis=(0,1))
        results[name] = avg_color

    return results
