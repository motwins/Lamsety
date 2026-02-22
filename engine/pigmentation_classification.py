def classify_pigmentation(pigmentation_severity: float, unevenness_score: float) -> dict:
    # تصنيف التصبغ
    if pigmentation_severity < 20:
        pigmentation_level = "Low"
        pigmentation_label_ar = "تصبغ منخفض"
    elif pigmentation_severity < 40:
        pigmentation_level = "Mild"
        pigmentation_label_ar = "تصبغ خفيف"
    elif pigmentation_severity < 65:
        pigmentation_level = "Moderate"
        pigmentation_label_ar = "تصبغ متوسط"
    else:
        pigmentation_level = "High"
        pigmentation_label_ar = "تصبغ مرتفع"

    # تصنيف تجانس اللون
    if unevenness_score < 35:
        tone_level = "Even"
        tone_label_ar = "تجانس ممتاز"
    elif unevenness_score < 55:
        tone_level = "Slightly Uneven"
        tone_label_ar = "تفاوت بسيط"
    elif unevenness_score < 75:
        tone_level = "Moderately Uneven"
        tone_label_ar = "تفاوت متوسط"
    else:
        tone_level = "Highly Uneven"
        tone_label_ar = "تفاوت مرتفع"

    # جملة تفسير قصيرة (للعميل)
    summary_ar = f"{pigmentation_label_ar} مع {tone_label_ar}."

    return {
        "pigmentation_level": pigmentation_level,
        "pigmentation_label_ar": pigmentation_label_ar,
        "tone_evenness_level": tone_level,
        "tone_evenness_label_ar": tone_label_ar,
        "summary_ar": summary_ar,
    }
