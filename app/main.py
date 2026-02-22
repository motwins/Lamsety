import cv2
from engine.face_detection import detect_and_crop_face
from engine.pigmentation import pigmentation_index
from engine.pigmentation_classification import classify_pigmentation

cropped = detect_and_crop_face("newface.jpg")
cv2.imwrite("cropped_face.jpg", cropped)
print("✅ Saved: cropped_face.jpg")

metrics = pigmentation_index(cropped)
print("Pigmentation Metrics:", metrics)

labels = classify_pigmentation(
    pigmentation_severity=metrics["pigmentation_severity"],
    unevenness_score=metrics["unevenness_score"],
)

print("✅ Pigmentation Labels:", labels)
print("📌 Customer Summary:", labels["summary_ar"])
from engine.report_pdf import generate_report_pdf

generate_report_pdf("Lamsety_Report.pdf", labels=labels, metrics=metrics)
print("✅ PDF Saved: Lamsety_Report.pdf")
