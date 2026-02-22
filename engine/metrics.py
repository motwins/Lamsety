import numpy as np

def compute_skin_metrics(zones):

    metrics = {}

    brightness_scores = []
    redness_scores = []

    for name, color in zones.items():

        b, g, r = color

        # حساب الإضاءة (متوسط القنوات)
        brightness = np.mean([b, g, r])
        brightness_scores.append(brightness)

        # حساب درجة الاحمرار (فرق الأحمر عن الأخضر)
        redness = r - g
        redness_scores.append(redness)

    metrics["overall_brightness"] = np.mean(brightness_scores)
    metrics["overall_redness"] = np.mean(redness_scores)

    return metrics
