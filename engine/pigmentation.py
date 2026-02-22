import cv2
import numpy as np

def pigmentation_index(face_bgr: np.ndarray) -> dict:
    """
    Returns:
      pigmentation_severity: 0-100 (higher = more pigmentation)
      unevenness_score: 0-100 (higher = more uneven tone)
      spot_ratio: 0-1 (area fraction of dark spots)
    """
    if face_bgr is None or face_bgr.size == 0:
        raise ValueError("Empty face image.")

    # 1) LAB
    lab = cv2.cvtColor(face_bgr, cv2.COLOR_BGR2LAB)
    L = lab[:, :, 0].astype(np.float32)  # 0..255

    # 2) baseline via large blur (estimates "normal" tone)
    baseline = cv2.GaussianBlur(L, (0, 0), sigmaX=15, sigmaY=15)

    # 3) dark-spot delta: baseline - actual (positive means darker than expected)
    delta = baseline - L
    delta = np.clip(delta, 0, 255)

    # 4) robust stats
    mean_delta = float(np.mean(delta))
    std_L = float(np.std(L))

    # 5) spot mask: pixels significantly darker than baseline
    # threshold based on delta distribution to adapt per image
    thr = float(np.percentile(delta, 85))  # top 15% darkest deviations
    spot_mask = (delta >= thr).astype(np.uint8)

    spot_ratio = float(np.mean(spot_mask))  # 0..1

    # 6) map to 0-100 scales (MVP calibration)
    # Severity emphasizes mean darkness deviations + spot area
    pigmentation_severity = (mean_delta * 2.0) + (spot_ratio * 120.0)
    pigmentation_severity = float(np.clip(pigmentation_severity, 0, 100))

    # Unevenness based on L* variability (tone inconsistency)
    unevenness_score = float(np.clip(std_L * 1.2, 0, 100))

    return {
        "pigmentation_severity": round(pigmentation_severity, 2),
        "unevenness_score": round(unevenness_score, 2),
        "spot_ratio": round(spot_ratio, 4),
        "mean_delta": round(mean_delta, 2),
        "std_L": round(std_L, 2),
    }
