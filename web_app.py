import os
import uuid
from flask import Flask, render_template, request, redirect, url_for

from engine.face_detection import detect_and_crop_face
from engine.pigmentation import pigmentation_index
from engine.pigmentation_classification import classify_pigmentation

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.get("/")
def index_get():
    return render_template("index.html")


@app.post("/")
def index_post():
    return analyze_post()


@app.route("/analyze", methods=["GET", "POST"])
def analyze():
    # لو أحد دخل /analyze مباشرة GET لا تعطيه 405
    if request.method == "GET":
        return redirect(url_for("index_get") + "#start")
    return analyze_post()


def analyze_post():
    # تحقق موافقة الخصوصية
    if not request.form.get("agree"):
        return render_template("error.html",
                               message="لازم توافق على سياسة الخصوصية قبل التحليل.",
                               hint="فعّل مربع الموافقة ثم جرّب مرة ثانية.")

    # تحقق من الصورة
    file = request.files.get("image")
    if not file or file.filename.strip() == "":
        return render_template("error.html",
                               message="لم يتم اختيار صورة.",
                               hint="اختر صورة واضحة للوجه (JPG/PNG) ثم أعد المحاولة.")

    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in [".jpg", ".jpeg", ".png"]:
        return render_template("error.html",
                               message="صيغة الملف غير مدعومة.",
                               hint="ارفع JPG أو PNG فقط.")

    # احفظ الصورة
    filename = f"{uuid.uuid4().hex}{ext}"
    filepath = os.path.join(UPLOAD_FOLDER, filename)
    file.save(filepath)

    try:
        # قص الوجه
        cropped = detect_and_crop_face(filepath)
        if cropped is None:
            return render_template("error.html",
                                   message="No face detected.",
                                   hint="صوّر وجهك بوضوح، إضاءة جيدة، بدون فلتر قوي، والوجه قريب من الكاميرا.")

        # حساب المؤشرات
        metrics = pigmentation_index(cropped)

        # تصنيف/ملخص عربي
        labels = classify_pigmentation(
            metrics["pigmentation_severity"],
            metrics["unevenness_score"]
        )

        # درجة عرض (تجريبية)
        score = int(max(5, min(95, metrics["unevenness_score"])))

        # عرض “إثبات” أن التحليل يتغير: نرسل الأرقام للواجهة
        return render_template(
            "result.html",
            summary_ar=labels.get("summary_ar", ""),
            score=score,
            metrics=metrics,
            labels=labels
        )

    except Exception as e:
        return render_template("error.html",
                               message=f"حدث خطأ أثناء التحليل: {str(e)}",
                               hint="صوّر صورة وجه واضحة وجرب مرة ثانية.")
    finally:
        # حذف الصورة الأصلية بعد التحليل (خصوصية)
        try:
            if os.path.exists(filepath):
                os.remove(filepath)
        except:
            pass


@app.get("/privacy")
def privacy():
    return render_template("privacy.html")


@app.get("/terms")
def terms():
    # إذا ما عندك terms.html لسه، خله يرجع للخصوصية مؤقتًا
    if os.path.exists(os.path.join("templates", "terms.html")):
        return render_template("terms.html")
    return redirect(url_for("privacy"))


if __name__ == "__main__":
    app.run(debug=True)