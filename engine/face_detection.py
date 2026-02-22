import cv2

def detect_and_crop_face(image_path: str):
    image = cv2.imread(image_path)
    if image is None:
        raise ValueError("Image not found. Check the path.")

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Haar Cascade path comes with OpenCV
    cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    face_cascade = cv2.CascadeClassifier(cascade_path)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(120, 120)
    )

    if len(faces) == 0:
        raise ValueError("No face detected.")

    # اختر أكبر وجه (أكثر منطقية إذا الصورة فيها أكثر من وجه)
    x, y, w, h = max(faces, key=lambda f: f[2] * f[3])

    # توسعة بسيطة للقص (اختياري) عشان ما يقص قريب
    pad = int(0.15 * w)
    x1 = max(0, x - pad)
    y1 = max(0, y - pad)
    x2 = min(image.shape[1], x + w + pad)
    y2 = min(image.shape[0], y + h + pad)

    cropped = image[y1:y2, x1:x2]
    return cropped
