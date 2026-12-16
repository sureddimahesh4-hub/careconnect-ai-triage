import os
import re
import sqlite3
from contextlib import contextmanager
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash


def get_db_path() -> str:
    custom = os.getenv("CARECONNECT_DB_PATH", "").strip()
    if custom:
        return custom
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "careconnect_users.db")


@contextmanager
def _connect():
    conn = sqlite3.connect(get_db_path())
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()


def init_db() -> None:
    with _connect() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                mobile TEXT NOT NULL UNIQUE,
                email TEXT DEFAULT '',
                password_hash TEXT NOT NULL,
                age TEXT NOT NULL,
                gender TEXT NOT NULL,
                state TEXT NOT NULL,
                district TEXT NOT NULL,
                city_address TEXT DEFAULT '',
                blood_group TEXT DEFAULT '',
                known_conditions TEXT DEFAULT '',
                emergency_contact TEXT DEFAULT '',
                created_at TEXT NOT NULL
            )
            """
        )
        conn.commit()


def normalize_mobile(raw: str) -> str:
    digits = re.sub(r"\D", "", str(raw or ""))
    # Normalize Indian +91 / 0 prefix if 11-12 digits
    if len(digits) == 12 and digits.startswith("91"):
        digits = digits[2:]
    elif len(digits) == 11 and digits.startswith("0"):
        digits = digits[1:]
    return digits


def _row_to_public_user(row: sqlite3.Row | None) -> dict | None:
    if not row:
        return None
    return {
        "id": row["id"],
        "full_name": row["full_name"],
        "mobile": row["mobile"],
        "email": row["email"] or "",
        "age": row["age"],
        "gender": row["gender"],
        "state": row["state"],
        "district": row["district"],
        "city_address": row["city_address"] or "",
        "blood_group": row["blood_group"] or "",
        "known_conditions": row["known_conditions"] or "",
        "emergency_contact": row["emergency_contact"] or "",
        "created_at": row["created_at"],
    }


def register_user(data: dict) -> tuple[dict | None, str | None]:
    init_db()
    full_name = str(data.get("full_name", "")).strip()
    raw_mobile = str(data.get("mobile", "")).strip()
    mobile = normalize_mobile(raw_mobile)
    email = str(data.get("email", "")).strip().lower()
    password = str(data.get("password", ""))
    age = str(data.get("age", "")).strip()
    gender = str(data.get("gender", "")).strip()
    state = str(data.get("state", "")).strip()
    district = str(data.get("district", "")).strip()
    city_address = str(data.get("city_address", "")).strip()
    blood_group = str(data.get("blood_group", "")).strip()
    known_conditions = str(data.get("known_conditions", "")).strip()
    emergency_contact = str(data.get("emergency_contact", "")).strip()

    if len(full_name) < 2:
        return None, "Please enter your full name."
    if len(mobile) < 10 or len(mobile) > 15:
        return None, "Please enter a valid 10-digit mobile number so the hospital can contact you."
    if len(password) < 6:
        return None, "Password must be at least 6 characters long."
    if not age or not age.isdigit() or not (0 < int(age) <= 120):
        return None, "Please enter a valid age (1-120)."
    if gender not in {"Male", "Female", "Other"}:
        return None, "Please select your gender (Male, Female, or Other)."
    if len(state) < 2:
        return None, "Please enter your state."
    if len(district) < 2:
        return None, "Please enter your district."
    if email and "@" not in email:
        return None, "Please enter a valid email address or leave it blank."

    password_hash = generate_password_hash(password)
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        with _connect() as conn:
            existing = conn.execute("SELECT id FROM users WHERE mobile = ?", (mobile,)).fetchone()
            if existing:
                return None, "An account with this mobile number already exists. Please login."

            if email:
                existing_email = conn.execute("SELECT id FROM users WHERE lower(email) = ?", (email,)).fetchone()
                if existing_email:
                    return None, "An account with this email already exists. Please login."

            cur = conn.execute(
                """
                INSERT INTO users (
                    full_name, mobile, email, password_hash, age, gender,
                    state, district, city_address, blood_group, known_conditions,
                    emergency_contact, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    full_name, mobile, email, password_hash, age, gender,
                    state, district, city_address, blood_group, known_conditions,
                    emergency_contact, created_at,
                ),
            )
            conn.commit()
            user_row = conn.execute("SELECT * FROM users WHERE id = ?", (cur.lastrowid,)).fetchone()
            return _row_to_public_user(user_row), None
    except sqlite3.IntegrityError:
        return None, "Mobile number already registered. Please login."


def authenticate_user(identifier: str, password: str) -> tuple[dict | None, str | None]:
    init_db()
    ident = str(identifier or "").strip()
    if not ident or not password:
        return None, "Please enter your mobile number (or email) and password."

    norm_mobile = normalize_mobile(ident)
    with _connect() as conn:
        row = conn.execute(
            "SELECT * FROM users WHERE mobile = ? OR (email != '' AND lower(email) = ?)",
            (norm_mobile or ident, ident.lower()),
        ).fetchone()

    if not row or not check_password_hash(row["password_hash"], password):
        return None, "Invalid mobile number/email or password."

    return _row_to_public_user(row), None


def get_user_by_id(user_id: int | None) -> dict | None:
    if not user_id:
        return None
    init_db()
    with _connect() as conn:
        row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    return _row_to_public_user(row)
