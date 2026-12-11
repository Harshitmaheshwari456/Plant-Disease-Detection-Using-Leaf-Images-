"""Weather-based plant disease risk evaluation and 3-day outlook helpers (English & Hindi)."""

from __future__ import annotations

WEATHER_DISEASE_CATALOG = {
    "Tomato_Late_blight": {
        "class_name": "Tomato_Late_blight",
        "crop_en": "Tomato",
        "crop_hi": "टमाटर",
        "name_en": "Late Blight",
        "name_hi": "पछेती झुलसा",
        "guide_name": "Tomato Early Blight",
    },
    "Tomato_Early_blight": {
        "class_name": "Tomato_Early_blight",
        "crop_en": "Tomato",
        "crop_hi": "टमाटर",
        "name_en": "Early Blight",
        "name_hi": "अगेती झुलसा",
        "guide_name": "Tomato Early Blight",
    },
    "Tomato_Leaf_Mold": {
        "class_name": "Tomato_Leaf_Mold",
        "crop_en": "Tomato",
        "crop_hi": "टमाटर",
        "name_en": "Leaf Mold",
        "name_hi": "पत्ती फफूंद",
        "guide_name": "Tomato Early Blight",
    },
    "Tomato_Septoria_leaf_spot": {
        "class_name": "Tomato_Septoria_leaf_spot",
        "crop_en": "Tomato",
        "crop_hi": "टमाटर",
        "name_en": "Septoria Leaf Spot",
        "name_hi": "सेप्टोरिया धब्बा",
        "guide_name": "Septoria Leaf Spot",
    },
    "Tomato_Bacterial_spot": {
        "class_name": "Tomato_Bacterial_spot",
        "crop_en": "Tomato",
        "crop_hi": "टमाटर",
        "name_en": "Bacterial Spot",
        "name_hi": "जीवाणु धब्बा",
        "guide_name": "Tomato Bacterial Spot",
    },
    "Tomato_Target_Spot": {
        "class_name": "Tomato_Target_Spot",
        "crop_en": "Tomato",
        "crop_hi": "टमाटर",
        "name_en": "Target Spot",
        "name_hi": "टारगेट स्पॉट",
        "guide_name": "Tomato Target Spot",
    },
    "Tomato_Spider_mites": {
        "class_name": "Tomato_Spider_mites",
        "crop_en": "Tomato",
        "crop_hi": "टमाटर",
        "name_en": "Spider Mites",
        "name_hi": "लाल मकड़ी (माइट्स)",
        "guide_name": "Tomato Early Blight",
    },
    "Tomato_Yellow_Leaf_Curl_Virus": {
        "class_name": "Tomato_Yellow_Leaf_Curl_Virus",
        "crop_en": "Tomato",
        "crop_hi": "टमाटर",
        "name_en": "Yellow Leaf Curl Virus",
        "name_hi": "पत्ता मरोड़ पीला वायरस",
        "guide_name": "Yellow Leaf Curl Virus",
    },
    "Apple_scab": {
        "class_name": "Apple_scab",
        "crop_en": "Apple",
        "crop_hi": "सेब",
        "name_en": "Apple Scab",
        "name_hi": "पपड़ी दाग रोग",
        "guide_name": "Apple Scab",
    },
    "Apple_Black_rot": {
        "class_name": "Apple_Black_rot",
        "crop_en": "Apple",
        "crop_hi": "सेब",
        "name_en": "Black Rot",
        "name_hi": "काला सड़न रोग",
        "guide_name": "Apple Black Rot",
    },
    "Apple_Cedar_apple_rust": {
        "class_name": "Apple_Cedar_apple_rust",
        "crop_en": "Apple",
        "crop_hi": "सेब",
        "name_en": "Cedar Apple Rust",
        "name_hi": "नारंगी रतुआ",
        "guide_name": "Cedar Apple Rust",
    },
}

DAY_LABELS = [
    {"en": "Today", "hi": "आज"},
    {"en": "Tomorrow", "hi": "कल"},
    {"en": "Day After", "hi": "परसों"},
]


def evaluate_weather_risk(temp: float, hum: float, precip: float = 0.0) -> dict:
    """Classify current or forecast weather into farmer-friendly disease risk tiers."""
    if (hum >= 75 and 12 <= temp <= 28) or (precip >= 2.0 and hum >= 70):
        favored_keys = [
            "Tomato_Late_blight",
            "Apple_scab",
            "Tomato_Leaf_Mold",
            "Tomato_Early_blight",
        ]
        return {
            "tier": "high",
            "en": {
                "risk": "High Blight & Fungal Risk",
                "note": "Cool-to-mild humid air lets fungal spores spread fast on damp leaves. Check lower leaves closely.",
            },
            "hi": {
                "risk": "तेज झुलसा व फफूंदी का खतरा",
                "note": "नमी भरा मौसम पत्ती के रोगों को बहुत तेजी से फैलाता है। निचली पत्तियों की रोज जांच करें।",
            },
            "favored_keys": favored_keys,
        }

    if hum >= 60 or precip >= 1.0:
        favored_keys = [
            "Tomato_Early_blight",
            "Tomato_Septoria_leaf_spot",
            "Tomato_Bacterial_spot",
            "Tomato_Target_Spot",
            "Apple_Black_rot",
            "Apple_Cedar_apple_rust",
        ]
        return {
            "tier": "moderate",
            "en": {
                "risk": "Moderate Leaf-Spot Risk",
                "note": "Moisture is enough for leaf spots to develop slowly. Keep airflow good between plants.",
            },
            "hi": {
                "risk": "मध्यम धब्बा रोग का खतरा",
                "note": "हवा में नमी से पत्तियों के धब्बे धीरे-धीरे बढ़ सकते हैं। पौधों के बीच हवा की जगह बनाए रखें।",
            },
            "favored_keys": favored_keys,
        }

    if temp >= 30 and hum < 55:
        favored_keys = [
            "Tomato_Spider_mites",
            "Tomato_Yellow_Leaf_Curl_Virus",
        ]
        return {
            "tier": "pest",
            "en": {
                "risk": "Hot & Dry — Pest Watch",
                "note": "Fungal risk is low, but hot dry weather favors Spider Mites and Whiteflies on tomato.",
            },
            "hi": {
                "risk": "गर्म व सूखा मौसम — कीट सावधानी",
                "note": "फफूंदी का खतरा कम है, लेकिन तेज गर्मी में लाल मकड़ी और सफेद मक्खी तेजी से बढ़ती हैं।",
            },
            "favored_keys": favored_keys,
        }

    return {
        "tier": "low",
        "en": {
            "risk": "Low Disease Risk",
            "note": "Weather conditions today are calm and less favorable for leaf disease spread.",
        },
        "hi": {
            "risk": "कम रोग खतरा",
            "note": "आज का मौसम सामान्य है और पत्ती रोग फैलने की संभावना कम है।",
        },
        "favored_keys": [],
    }


def build_weather_response(raw_data: dict) -> dict:
    """Transform Open-Meteo current + 3-day daily forecast into farmer-ready bilingual JSON."""
    current = raw_data.get("current", {})
    temp = current.get("temperature_2m")
    hum = current.get("relative_humidity_2m")
    precip = current.get("precipitation") or 0.0

    evaluated = evaluate_weather_risk(float(temp), float(hum), float(precip))
    favored_diseases = [
        WEATHER_DISEASE_CATALOG[k] for k in evaluated["favored_keys"] if k in WEATHER_DISEASE_CATALOG
    ]

    daily = raw_data.get("daily", {})
    times = daily.get("time") or []
    t_max_list = daily.get("temperature_2m_max") or []
    t_min_list = daily.get("temperature_2m_min") or []
    hum_max_list = daily.get("relative_humidity_2m_max") or []
    rain_list = daily.get("precipitation_sum") or []

    forecast = []
    for idx in range(min(3, len(times))):
        t_max = float(t_max_list[idx]) if idx < len(t_max_list) and t_max_list[idx] is not None else float(temp)
        t_min = float(t_min_list[idx]) if idx < len(t_min_list) and t_min_list[idx] is not None else float(temp)
        d_hum = float(hum_max_list[idx]) if idx < len(hum_max_list) and hum_max_list[idx] is not None else float(hum)
        d_rain = float(rain_list[idx]) if idx < len(rain_list) and rain_list[idx] is not None else 0.0
        mid_temp = (t_max + t_min) / 2.0

        day_eval = evaluate_weather_risk(mid_temp, d_hum, d_rain)
        day_label = DAY_LABELS[idx] if idx < len(DAY_LABELS) else {"en": times[idx], "hi": times[idx]}
        forecast.append({
            "date": times[idx],
            "day_en": day_label["en"],
            "day_hi": day_label["hi"],
            "temp_max": round(t_max, 1),
            "temp_min": round(t_min, 1),
            "humidity_max": round(d_hum),
            "rain_mm": round(d_rain, 1),
            "tier": day_eval["tier"],
            "risk_en": day_eval["en"]["risk"],
            "risk_hi": day_eval["hi"]["risk"],
        })

    return {
        "temperature": round(float(temp), 1),
        "humidity": round(float(hum)),
        "precipitation": round(float(precip), 1),
        "tier": evaluated["tier"],
        "risk": evaluated["en"]["risk"],
        "note": evaluated["en"]["note"],
        "en": evaluated["en"],
        "hi": evaluated["hi"],
        "favored_classes": evaluated["favored_keys"],
        "favored_diseases": favored_diseases,
        "forecast": forecast,
    }
