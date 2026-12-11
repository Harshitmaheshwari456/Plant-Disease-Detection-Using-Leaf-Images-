import os
import sqlite3
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "database.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                plant_name TEXT NOT NULL,
                disease_name TEXT NOT NULL,
                class_name TEXT DEFAULT '',
                affected_area_pct REAL DEFAULT 0.0,
                confidence REAL NOT NULL,
                severity TEXT NOT NULL,
                description TEXT NOT NULL,
                treatment TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
            )
            """
        )
        cols = {row[1] for row in conn.execute("PRAGMA table_info(predictions)").fetchall()}
        if "class_name" not in cols:
            conn.execute("ALTER TABLE predictions ADD COLUMN class_name TEXT DEFAULT ''")
        if "affected_area_pct" not in cols:
            conn.execute("ALTER TABLE predictions ADD COLUMN affected_area_pct REAL DEFAULT 0.0")
        conn.commit()


def create_user(full_name, email, password):
    email = email.strip().lower()
    password_hash = generate_password_hash(password)
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M")
    try:
        with get_connection() as conn:
            cur = conn.execute(
                "INSERT INTO users (full_name, email, password_hash, created_at) VALUES (?, ?, ?, ?)",
                (full_name.strip(), email, password_hash, created_at),
            )
            conn.commit()
            return {"id": cur.lastrowid, "full_name": full_name.strip(), "email": email, "created_at": created_at}, None
    except sqlite3.IntegrityError:
        return None, "An account with this email already exists."


def authenticate_user(email, password):
    email = email.strip().lower()
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
    if row and check_password_hash(row["password_hash"], password):
        return {
            "id": row["id"],
            "full_name": row["full_name"],
            "email": row["email"],
            "created_at": row["created_at"],
        }
    return None


def get_user_by_id(user_id):
    with get_connection() as conn:
        row = conn.execute(
            "SELECT id, full_name, email, created_at FROM users WHERE id = ?", (user_id,)
        ).fetchone()
    return dict(row) if row else None


def save_prediction(
    user_id,
    plant_name,
    disease_name,
    confidence,
    severity,
    description,
    treatment,
    class_name="",
    affected_area_pct=0.0,
):
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M")
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO predictions (
                user_id, plant_name, disease_name, class_name, affected_area_pct,
                confidence, severity, description, treatment, created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                user_id,
                plant_name,
                disease_name,
                class_name,
                float(affected_area_pct or 0.0),
                confidence,
                severity,
                description,
                treatment,
                created_at,
            ),
        )
        conn.commit()


def get_user_predictions(user_id):
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT id, plant_name, disease_name, class_name, affected_area_pct,
                   confidence, severity, description, treatment, created_at
            FROM predictions
            WHERE user_id = ?
            ORDER BY id DESC
            LIMIT 50
            """,
            (user_id,),
        ).fetchall()
    return [dict(r) for r in rows]


def clear_user_predictions(user_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM predictions WHERE user_id = ?", (user_id,))
        conn.commit()


def update_user_name(user_id, full_name):
    full_name = full_name.strip()
    with get_connection() as conn:
        conn.execute("UPDATE users SET full_name = ? WHERE id = ?", (full_name, user_id))
        conn.commit()
    return get_user_by_id(user_id)


def update_user_password(user_id, current_password, new_password):
    with get_connection() as conn:
        row = conn.execute("SELECT password_hash FROM users WHERE id = ?", (user_id,)).fetchone()
        if not row or not check_password_hash(row["password_hash"], current_password):
            return False, "Current password is incorrect."
        new_hash = generate_password_hash(new_password)
        conn.execute("UPDATE users SET password_hash = ? WHERE id = ?", (new_hash, user_id))
        conn.commit()
    return True, None


def delete_user_account(user_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM predictions WHERE user_id = ?", (user_id,))
        conn.execute("DELETE FROM users WHERE id = ?", (user_id,))
        conn.commit()
