import json
import os
import sys
import urllib.parse
import urllib.request
from flask import Flask, render_template, request, jsonify, session

sys.path.insert(0, os.path.dirname(__file__))
from utils.model_utils import load_model, predict, demo_predict, DISEASE_INFO, get_treatment_tip
from utils.farmer_guides import build_farmer_report
from utils.weather_utils import build_weather_response
from utils.db import (
    init_db,
    create_user,
    authenticate_user,
    get_user_by_id,
    save_prediction,
    get_user_predictions,
    clear_user_predictions,
    update_user_name,
    update_user_password,
    delete_user_account,
)

app = Flask(__name__, template_folder=".", static_folder=".", static_url_path="")
app.secret_key = os.environ.get("SECRET_KEY", "plant-disease-detection-secret-key")
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024

ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png", "webp", "bmp"}

init_db()

MODEL_DIR = os.path.join(os.path.dirname(__file__), "model")
model, class_names, device, is_demo = load_model(MODEL_DIR)

if is_demo:
    print("WARNING: model not found, running in demo mode")
else:
    print(f"Model loaded - {len(class_names)} classes on {device}")


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/")
def index():
    return render_template("index.html", demo_mode=is_demo, num_classes=len(class_names))


@app.route("/api/signup", methods=["POST"])
def signup():
    data = request.get_json(silent=True) or {}
    full_name = (data.get("full_name") or "").strip()
    email = (data.get("email") or "").strip()
    password = data.get("password") or ""

    if len(full_name) < 2:
        return jsonify({"error": "Please enter your full name."}), 400
    if "@" not in email or "." not in email:
        return jsonify({"error": "Please enter a valid email address."}), 400
    if len(password) < 6:
        return jsonify({"error": "Password must be at least 6 characters long."}), 400

    user, err = create_user(full_name, email, password)
    if err:
        return jsonify({"error": err}), 409

    session["user_id"] = user["id"]
    return jsonify({"user": user}), 201


@app.route("/api/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    email = (data.get("email") or "").strip()
    password = data.get("password") or ""
    remember = bool(data.get("remember", False))

    if not email or not password:
        return jsonify({"error": "Email and password are required."}), 400

    user = authenticate_user(email, password)
    if not user:
        return jsonify({"error": "Invalid email or password."}), 401

    session.permanent = remember
    session["user_id"] = user["id"]
    return jsonify({"user": user})


@app.route("/api/logout", methods=["POST"])
def logout():
    session.pop("user_id", None)
    return jsonify({"ok": True})


@app.route("/api/me", methods=["GET"])
def me():
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"user": None})
    user = get_user_by_id(user_id)
    if not user:
        session.pop("user_id", None)
        return jsonify({"user": None})
    return jsonify({"user": user})


DISPLAY_TO_CLASS = {info["display"]: key for key, info in DISEASE_INFO.items()}


@app.route("/api/history", methods=["GET", "DELETE"])
def history():
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"error": "Authentication required."}), 401

    if request.method == "DELETE":
        clear_user_predictions(user_id)
        return jsonify({"ok": True})

    records = get_user_predictions(user_id)
    for rec in records:
        resolved_class = (rec.get("class_name") or "").strip() or DISPLAY_TO_CLASS.get(rec.get("disease_name", ""), "unknown")
        rec["class_name"] = resolved_class
        rec["farmer_report"] = build_farmer_report(
            class_name=resolved_class,
            severity=rec.get("severity", "Unknown"),
            confidence_pct=float(rec.get("confidence") or 0.0),
            affected_area_pct=float(rec.get("affected_area_pct") or 0.0),
        )
    return jsonify({"history": records})


@app.route("/api/profile", methods=["PUT"])
def update_profile():
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"error": "Authentication required."}), 401
    data = request.get_json(silent=True) or {}
    full_name = (data.get("full_name") or "").strip()
    if len(full_name) < 2:
        return jsonify({"error": "Name must be at least 2 characters."}), 400
    user = update_user_name(user_id, full_name)
    return jsonify({"user": user})


@app.route("/api/profile/password", methods=["POST"])
def change_password():
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"error": "Authentication required."}), 401
    data = request.get_json(silent=True) or {}
    current_pw = data.get("current_password") or ""
    new_pw = data.get("new_password") or ""
    if len(new_pw) < 6:
        return jsonify({"error": "New password must be at least 6 characters."}), 400
    ok, err = update_user_password(user_id, current_pw, new_pw)
    if not ok:
        return jsonify({"error": err}), 400
    return jsonify({"ok": True})


@app.route("/api/profile/export", methods=["GET"])
def export_profile_data():
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"error": "Authentication required."}), 401
    user = get_user_by_id(user_id)
    records = get_user_predictions(user_id)
    return jsonify({"user": user, "predictions": records})


@app.route("/api/weather", methods=["GET"])
def weather_risk():
    try:
        lat = float(request.args.get("lat", "28.61"))
        lon = float(request.args.get("lon", "77.20"))
        if not (-90.0 <= lat <= 90.0 and -180.0 <= lon <= 180.0):
            raise ValueError("Coordinates out of range")
    except (TypeError, ValueError):
        return jsonify({"error": "Invalid location coordinates."}), 400

    url = (
        f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}"
        "&current=temperature_2m,relative_humidity_2m,precipitation"
        "&daily=temperature_2m_max,temperature_2m_min,relative_humidity_2m_max,precipitation_sum"
        "&timezone=auto&forecast_days=3"
    )
    try:
        with urllib.request.urlopen(url, timeout=8) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        current = data.get("current", {})
        if current.get("temperature_2m") is None or current.get("relative_humidity_2m") is None:
            return jsonify({"error": "Weather data unavailable."}), 502
        return jsonify(build_weather_response(data))
    except Exception:
        return jsonify({"error": "Could not fetch live weather data."}), 502


@app.route("/api/weather/search", methods=["GET"])
def weather_location_search():
    query = (request.args.get("q") or "").strip()
    if len(query) < 2:
        return jsonify({"error": "Please enter at least 2 letters of your city or town."}), 400

    encoded = urllib.parse.quote(query)
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={encoded}&count=5&language=en&format=json"
    try:
        with urllib.request.urlopen(url, timeout=6) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        results = []
        for item in data.get("results") or []:
            parts = [item.get("name"), item.get("admin1"), item.get("country")]
            label = ", ".join(p for p in parts if p)
            results.append({
                "label": label,
                "name": item.get("name", query),
                "lat": item.get("latitude"),
                "lon": item.get("longitude"),
            })
        return jsonify({"results": results})
    except Exception:
        return jsonify({"error": "Could not search location right now."}), 502


@app.route("/api/weather/reverse", methods=["GET"])
def weather_reverse_lookup():
    try:
        lat = float(request.args.get("lat", ""))
        lon = float(request.args.get("lon", ""))
        if not (-90.0 <= lat <= 90.0 and -180.0 <= lon <= 180.0):
            raise ValueError("Coordinates out of range")
    except (TypeError, ValueError):
        return jsonify({"error": "Invalid coordinates."}), 400

    url = (
        "https://api.bigdatacloud.net/data/reverse-geocode-client"
        f"?latitude={lat}&longitude={lon}&localityLanguage=en"
    )
    try:
        with urllib.request.urlopen(url, timeout=3) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        place = data.get("city") or data.get("locality") or ""
        region = data.get("principalSubdivision") or ""
        label = ", ".join(p for p in (place, region) if p)
        return jsonify({"label": label})
    except Exception:
        return jsonify({"label": ""})


@app.route("/api/weather/ip-location", methods=["GET"])
def weather_ip_location():
    forwarded = (request.headers.get("X-Forwarded-For") or "").split(",")[0].strip()
    client_ip = forwarded or (request.remote_addr or "")
    is_local = client_ip in ("", "127.0.0.1", "::1") or client_ip.startswith(("10.", "192.168.", "172."))
    url = "https://ipwho.is/" if is_local else f"https://ipwho.is/{urllib.parse.quote(client_ip)}"
    try:
        with urllib.request.urlopen(url, timeout=4) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        if not data.get("success") or data.get("latitude") is None or data.get("longitude") is None:
            return jsonify({"error": "Could not detect current location."}), 502
        city = data.get("city") or ""
        region = data.get("region") or ""
        label = ", ".join(p for p in (city, region) if p) or "Current Location"
        return jsonify({
            "lat": data.get("latitude"),
            "lon": data.get("longitude"),
            "label": label,
        })
    except Exception:
        return jsonify({"error": "Could not detect current location."}), 502


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()
    language = (data.get("language") or "en-US").strip()
    latest = data.get("latest_detection")

    if not message:
        return jsonify({"error": "Please enter a question."}), 400

    # Local Knowledge Fallback Mode (English & Hindi)
    q = message.lower()
    is_hindi = language.startswith("hi")
    reply = ""

    if "latest" in q or "detection" in q or "result" in q or "जांच" in q or "परिणाम" in q:
        if latest and latest.get("display_name"):
            farmer_report = latest.get("farmer_report") or {}
            lang_key = "hi" if is_hindi else "en"
            localized = farmer_report.get(lang_key)
            if localized:
                steps = localized.get("steps", {})
                if is_hindi:
                    reply = (
                        f"आपकी पिछली जांच: {localized.get('display_name', latest['display_name'])}। "
                        f"गंभीरता: {localized.get('intensity_headline', '')}। "
                        f"{localized.get('what_is_it', '')} "
                        f"आज क्या करें: {steps.get('do_today', '')} "
                        f"इलाज: {steps.get('how_to_treat', '')}"
                    )
                else:
                    reply = (
                        f"Your latest scan: {localized.get('display_name', latest['display_name'])}. "
                        f"Intensity: {localized.get('intensity_headline', '')}. "
                        f"{localized.get('what_is_it', '')} "
                        f"Do today: {steps.get('do_today', '')} "
                        f"How to treat: {steps.get('how_to_treat', '')}"
                    )
            elif is_hindi:
                reply = (
                    f"आपकी पिछली जांच में {latest['display_name']} पाया गया है। "
                    f"सुझाया गया उपचार: {latest.get('treatment', '')}"
                )
            else:
                reply = (
                    f"Your latest scan detected {latest['display_name']}. "
                    f"{latest.get('description', '')} "
                    f"Recommended action: {latest.get('treatment', '')}"
                )
        else:
            reply = (
                "अभी तक कोई पत्ती स्कैन नहीं हुई है। कृपया पहले Detect पेज पर सेब या टमाटर की पत्ती अपलोड करें।"
                if is_hindi
                else "No leaf scan has been run in this session yet. Upload an Apple or Tomato leaf on the Detect page first."
            )
    else:
        matched_key = None
        for key, info in DISEASE_INFO.items():
            if key == "unknown":
                continue
            name_clean = info["display"].lower().replace("—", " ")
            if any(word in q for word in name_clean.split() if len(word) > 3):
                matched_key = key
                break

        if matched_key:
            info = DISEASE_INFO[matched_key]
            if is_hindi:
                reply = f"{info['display']}: {info['description']} उपचार: {get_treatment_tip(matched_key)}"
            else:
                reply = f"{info['display']}: {info['description']} Recommended treatment: {get_treatment_tip(matched_key)}"
        elif "yellow" in q or "पीले" in q or "पीला" in q:
            reply = (
                "टमाटर या सेब की पत्तियां पीली पड़ने का कारण Yellow Leaf Curl Virus, Early Blight या पानी/पोषक तत्वों की कमी हो सकती है। सटीक जांच के लिए पत्ती की फोटो अपलोड करें।"
                if is_hindi
                else "Yellowing leaves on Tomato or Apple can be caused by Tomato Yellow Leaf Curl Virus, Early Blight, or nutrient/watering stress. Upload a clear leaf photo on the Detect page for an accurate CNN diagnosis."
            )
        elif "healthy" in q or "स्वस्थ" in q:
            reply = (
                "स्वस्थ पत्तियां एकसमान हरी होती हैं और उन पर कोई धब्बे या सिकुड़न नहीं होती। पौधों के बीच उचित दूरी और जड़ों में सिंचाई बनाए रखें।"
                if is_hindi
                else "Healthy leaves have uniform green color without spots, lesions, or curling. Maintain proper spacing, root-zone watering, and regular inspection."
            )
        else:
            reply = (
                "मैं LeafGuard Assistant हूँ। मैं सेब और टमाटर की पत्तियों के रोगों (जैसे Apple Scab, Black Rot, Early Blight, Late Blight) के बारे में हिंदी में जानकारी दे सकता हूँ। कृपया अपना प्रश्न पूछें।"
                if is_hindi
                else "I am LeafGuard Assistant (Local Knowledge Mode). I can help with Apple and Tomato leaf diseases (such as Apple Scab, Black Rot, Cedar Apple Rust, Early Blight, Late Blight, and Septoria Leaf Spot). Ask about a specific disease or upload a leaf image for diagnosis."
            )

    return jsonify({
        "reply": reply,
        "mode": "local_knowledge",
        "language": language,
    })


@app.route("/api/profile/delete", methods=["DELETE"])
def delete_profile():
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"error": "Authentication required."}), 401
    delete_user_account(user_id)
    session.pop("user_id", None)
    return jsonify({"ok": True})


@app.route("/predict", methods=["POST"])
def predict_route():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded. Please select a leaf image."}), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({"error": "No file selected."}), 400

    if not allowed_file(file.filename):
        return jsonify({"error": "Please upload a JPG, PNG, or WEBP image."}), 400

    image_bytes = file.read()

    if len(image_bytes) == 0:
        return jsonify({"error": "The uploaded file is empty."}), 400

    try:
        if is_demo:
            result = demo_predict(image_bytes, class_names)
        else:
            result = predict(image_bytes, model, class_names, device)
    except Exception as e:
        return jsonify({"error": f"Prediction failed: {str(e)}"}), 500

    if result.get("validation_failed"):
        return jsonify(result), 422

    user_id = session.get("user_id")
    if user_id and result.get("class_name") not in ("unknown", "invalid", "unsupported"):
        display = result.get("display_name", "")
        plant_name = display.split("—")[0].strip() if "—" in display else "Plant"
        save_prediction(
            user_id=user_id,
            plant_name=plant_name,
            disease_name=display,
            confidence=result.get("confidence", 0.0),
            severity=result.get("severity", "Unknown"),
            description=result.get("description", ""),
            treatment=result.get("treatment", ""),
            class_name=result.get("class_name", ""),
            affected_area_pct=result.get("affected_area_pct", 0.0),
        )

    return jsonify(result)


if __name__ == "__main__":
    app.run(host="127.0.0.1", debug=True, port=5000)
