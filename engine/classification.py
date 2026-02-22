def classify_skin(metrics):

    brightness = metrics["overall_brightness"]
    redness = metrics["overall_redness"]

    result = {}

    # تصنيف لون البشرة حسب السطوع
    if brightness < 80:
        tone = "Dark"
    elif brightness < 120:
        tone = "Medium"
    else:
        tone = "Bright"

    # تصنيف الاحمرار
    if redness < 5:
        redness_level = "Low"
    elif redness < 20:
        redness_level = "Moderate"
    else:
        redness_level = "High"

    # وصف عام
    summary = f"Skin tone is {tone} with {redness_level} redness."

    result["skin_tone"] = tone
    result["redness_level"] = redness_level
    result["summary"] = summary

    return result
