def build_recommendations_ar(metrics: dict) -> dict:
    sev = float(metrics.get("pigmentation_severity", 0))
    unev = float(metrics.get("unevenness_score", 0))
    spots = float(metrics.get("spot_ratio", 0))
    std_l = float(metrics.get("std_L", 0))
    mean_d = float(metrics.get("mean_delta", 0))

    notes = []
    routine = []

    # --- تفسير بسيط يثبت للعميل أن الأرقام سبب النتيجة ---
    if sev >= 55:
        notes.append("رصدنا شدة تصبّغ مرتفعة (مؤشر التصبغ عالي).")
    elif sev >= 35:
        notes.append("رصدنا تصبّغ متوسط (مؤشر التصبغ متوسط).")
    else:
        notes.append("التصبغ ضمن نطاق خفيف (مؤشر التصبغ منخفض).")

    if unev >= 75:
        notes.append("تفاوت اللون واضح (مؤشر التفاوت مرتفع).")
    elif unev >= 55:
        notes.append("تفاوت اللون متوسط (مؤشر التفاوت متوسط).")
    else:
        notes.append("تفاوت اللون منخفض نسبيًا (مؤشر التفاوت منخفض).")

    if spots >= 0.22:
        notes.append("هناك نسبة بقع ملحوظة (spot ratio مرتفع).")
    elif spots >= 0.12:
        notes.append("هناك بقع متوسطة (spot ratio متوسط).")
    else:
        notes.append("البقع محدودة (spot ratio منخفض).")

    # --- روتين يتغير حسب الحالة ---
    routine.append("صباحًا: واقي شمس SPF50 يوميًا (أساسي).")

    if sev >= 35 or spots >= 0.12:
        routine.append("صباحًا: سيروم فيتامين C (مستقر) 3–5 أيام/الأسبوع.")
        routine.append("مساءً: نياسيناميد 4–5% أو ألفا أربوتين حسب التحمل.")
    else:
        routine.append("صباحًا: مضاد أكسدة خفيف (نياسيناميد خفيف أو فيتامين C منخفض).")

    if unev >= 55:
        routine.append("مساءً: مقشّر لطيف AHA/PHA مرة أسبوعيًا ثم زد تدريجيًا.")

    if std_l >= 65 and mean_d >= 4.5:
        routine.append("ترطيب داعم للحاجز: سيراميد/بانثينول يوميًا.")

    return {"notes": notes, "routine": routine}