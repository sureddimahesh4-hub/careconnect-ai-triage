import os
import json
import uuid
import webbrowser
from threading import Timer
from werkzeug.utils import secure_filename
from flask import Flask, render_template, request, jsonify, session, send_from_directory
from dotenv import load_dotenv
from clinical_kb import SPECIALTIES, EMERGENCY_HELPLINES
from aws_services import generate_medical_guidance
from alert_service import send_emergency_alert
from auth_db import init_db, register_user, authenticate_user, get_user_by_id

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "careconnect-dev-secret-key")
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024  # 10 MB max upload

UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp"}

init_db()


def allowed_file(filename: str) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def _parse_patient_profile(raw_profile) -> dict:
    if isinstance(raw_profile, dict):
        return raw_profile
    if isinstance(raw_profile, str) and raw_profile.strip():
        try:
            parsed = json.loads(raw_profile)
            return parsed if isinstance(parsed, dict) else {}
        except json.JSONDecodeError:
            return {}
    return {}


def _get_helplines() -> list[dict]:
    helplines = list(EMERGENCY_HELPLINES)
    custom_hospital_num = os.getenv("HOSPITAL_EMERGENCY_PHONE", "").strip()
    if custom_hospital_num:
        helplines.insert(
            0,
            {
                "number": custom_hospital_num,
                "label": "Hospital Triage Desk (Direct)",
                "category": "Hospital Emergency",
            },
        )
    return helplines


def _current_user() -> dict | None:
    user_id = session.get("user_id")
    if not user_id:
        return None
    return get_user_by_id(user_id)


@app.errorhandler(413)
def file_too_large(_error):
    return jsonify({"error": "Uploaded image is too large (max 10 MB)."}), 413


@app.route("/")
def index():
    if "session_id" not in session:
        session["session_id"] = str(uuid.uuid4())
    if "history" not in session:
        session["history"] = []
    user = _current_user()
    if not user:
        session.pop("user_id", None)
    return render_template("index.html", current_user=user, helplines=_get_helplines())


@app.route("/register", methods=["POST"])
def register():
    data = request.get_json(silent=True) or {}
    user, error = register_user(data)
    if error:
        return jsonify({"error": error}), 400

    session["user_id"] = user["id"]
    session["session_id"] = str(uuid.uuid4())
    session["history"] = []
    return jsonify({"user": user, "message": "Registration successful."})


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    identifier = data.get("identifier") or data.get("mobile") or data.get("email") or ""
    password = data.get("password") or ""
    user, error = authenticate_user(identifier, password)
    if error:
        return jsonify({"error": error}), 401

    session["user_id"] = user["id"]
    session["session_id"] = str(uuid.uuid4())
    session["history"] = []
    return jsonify({"user": user, "message": "Login successful."})


@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return jsonify({"status": "Logged out successfully."})


@app.route("/me", methods=["GET"])
def me():
    user = _current_user()
    if not user:
        return jsonify({"error": "Authentication required."}), 401
    return jsonify({"user": user, "helplines": _get_helplines()})


@app.route("/helplines", methods=["GET"])
def helplines():
    return jsonify({"helplines": _get_helplines()})


@app.route("/specialties", methods=["GET"])
def get_specialties():
    return jsonify({"specialties": list(SPECIALTIES.values())})


@app.route("/uploads/<path:filename>")
def uploaded_file(filename):
    if not _current_user():
        return jsonify({"error": "Please login first."}), 401
    return send_from_directory(UPLOAD_FOLDER, filename)


@app.route("/chat", methods=["POST"])
def chat():
    user = _current_user()
    if not user:
        return jsonify({"error": "Please login or register first to start medical triage."}), 401

    # Supports both JSON and FormData (for image uploads)
    if request.content_type and "multipart/form-data" in request.content_type:
        user_message = request.form.get("message", "").strip()
        language = request.form.get("language", "en").strip()
        specialty_hint = request.form.get("specialty", "auto").strip()
        extra_profile = _parse_patient_profile(request.form.get("patient_profile", ""))
        uploaded_img = request.files.get("image")
    else:
        data = request.get_json(silent=True) or {}
        user_message = str(data.get("message", "")).strip()
        language = str(data.get("language", "en")).strip()
        specialty_hint = str(data.get("specialty", "auto")).strip()
        extra_profile = _parse_patient_profile(data.get("patient_profile"))
        uploaded_img = None

    has_image = False
    saved_filename = ""
    image_url = None

    if uploaded_img and uploaded_img.filename:
        if not allowed_file(uploaded_img.filename):
            return jsonify({"error": "Please upload a valid image (PNG, JPG, JPEG, GIF, WEBP)."}), 400
        safe_name = f"{uuid.uuid4().hex[:8]}_{secure_filename(uploaded_img.filename)}"
        uploaded_img.save(os.path.join(UPLOAD_FOLDER, safe_name))
        has_image = True
        saved_filename = uploaded_img.filename
        image_url = f"/uploads/{safe_name}"

    if not user_message and not has_image:
        return jsonify({"error": "Please enter symptoms, speak via mic, or upload a photo."}), 400

    if "session_id" not in session:
        session["session_id"] = str(uuid.uuid4())
    if "history" not in session:
        session["history"] = []

    merged_profile = {
        "full_name": user["full_name"],
        "mobile": user["mobile"],
        "email": user["email"],
        "age": user["age"],
        "gender": user["gender"],
        "state": user["state"],
        "district": user["district"],
        "city_address": user["city_address"],
        "blood_group": user["blood_group"],
        "emergency_contact": user["emergency_contact"],
        "known_conditions": extra_profile.get("conditions") or user["known_conditions"],
        "pregnant": bool(extra_profile.get("pregnant")),
    }

    history = session["history"]
    session_id = session["session_id"]

    result = generate_medical_guidance(
        user_input=user_message,
        conversation_history=history,
        session_id=session_id,
        has_image=has_image,
        image_filename=saved_filename,
        language=language,
        specialty_hint=specialty_hint,
        patient_profile=merged_profile,
    )

    # Strictly send SMTP emails ONLY for severe (EMERGENCY) conditions
    alert_info = None
    if result["severity"] == "EMERGENCY" and result["is_emergency"]:
        alert_report = f"{user_message} [Image: {saved_filename}]" if has_image else user_message
        alert_info = send_emergency_alert(
            patient_message=alert_report,
            categories=result["matched_categories"],
            session_id=session_id,
            severity="EMERGENCY",
            specialty_name=result["primary_specialty"]["name"],
            precautions=result.get("precautions", []),
            patient_profile=merged_profile,
        )

    history.append({"role": "patient", "content": user_message or f"[Uploaded Image: {saved_filename}]"})
    history.append({"role": "assistant", "content": result["response_text"]})
    session["history"] = history[-10:]

    return jsonify({
        "reply": result["response_text"],
        "severity": result["severity"],
        "is_emergency": result["is_emergency"],
        "categories": result["matched_categories"],
        "primary_specialty": result["primary_specialty"],
        "all_specialties": result["all_specialties"],
        "assessment": result["assessment"],
        "precautions": result["precautions"],
        "solutions": result["solutions"],
        "red_flags": result["red_flags"],
        "follow_up": result["follow_up"],
        "emergency_helplines": _get_helplines() if result["severity"] in ("EMERGENCY", "URGENT") else [],
        "spelling_corrections": result["spelling_corrections"],
        "source": result["source"],
        "image_url": image_url,
        "alert_info": alert_info,
    })


@app.route("/reset", methods=["POST"])
def reset_chat():
    if not _current_user():
        return jsonify({"error": "Authentication required."}), 401
    session["session_id"] = str(uuid.uuid4())
    session["history"] = []
    return jsonify({"status": "Conversation cleared."})


def open_browser():
    webbrowser.open_new("http://127.0.0.1:5000")


if __name__ == "__main__":
    if os.environ.get("WERKZEUG_RUN_MAIN") != "true" and os.environ.get("CARECONNECT_NO_BROWSER") != "1":
        Timer(1.2, open_browser).start()
    app.run(debug=True, port=5000)
