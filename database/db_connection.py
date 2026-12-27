
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "database.db"


def get_connection():
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn


import json


def save_interview_result(config, question, answer, result):
    """
    Menyimpan satu sesi wawancara beserta jawaban
    dan hasil evaluasinya ke SQLite.
    """

    conn = get_connection()

    try:
        # 1. Membuat pengguna demo jika belum ada.
        conn.execute("""
            INSERT OR IGNORE INTO users
                (name, email, password, role)
            VALUES (?, ?, ?, ?)
        """, (
            "Pengguna Demo",
            "demo@smartinterview.local",
            "not-used",
            "user"
        ))

        user = conn.execute("""
            SELECT id FROM users
            WHERE email = ?
        """, ("demo@smartinterview.local",)).fetchone()

        user_id = user["id"]

        # 2. Mengambil kategori pertanyaan.
        category = conn.execute("""
            SELECT id FROM question_categories
            WHERE category_name = ?
        """, (config["category"],)).fetchone()

        category_id = category["id"] if category else None

        # 3. Menyimpan pertanyaan.
        cursor = conn.execute("""
            INSERT INTO questions (
                category_id,
                interview_type,
                question_text
            )
            VALUES (?, ?, ?)
        """, (
            category_id,
            config["interview_type"],
            question
        ))

        question_id = cursor.lastrowid

        # 4. Membuat sesi wawancara.
        cursor = conn.execute("""
            INSERT INTO interview_sessions (
                user_id,
                interview_type,
                status,
                completed_at
            )
            VALUES (?, ?, ?, CURRENT_TIMESTAMP)
        """, (
            user_id,
            config["interview_type"],
            "selesai"
        ))

        session_id = cursor.lastrowid

        # 5. Menyimpan jawaban pengguna.
        conn.execute("""
            INSERT INTO answers (
                session_id,
                question_id,
                answer_text
            )
            VALUES (?, ?, ?)
        """, (
            session_id,
            question_id,
            answer
        ))

        # 6. Menyimpan ringkasan evaluasi.
        summary = {
            "category": result["category"],
            "strengths": result.get("strengths", []),
            "weaknesses": result.get("weaknesses", []),
            "recommendations": result.get("recommendations", []),
            "analysis": result.get("analysis", {}),
            "facts": result.get("facts", {}),
            "conclusions": result.get("conclusions", [])
        }

        cursor = conn.execute("""
            INSERT INTO evaluations (
                session_id,
                total_score,
                summary
            )
            VALUES (?, ?, ?)
        """, (
            session_id,
            result["total_score"],
            json.dumps(summary, ensure_ascii=False)
        ))

        evaluation_id = cursor.lastrowid

        # 7. Menyimpan detail setiap indikator.
        weights = {
            "relevance": 0.30,
            "completeness": 0.25,
            "structure": 0.25,
            "example": 0.20
        }

        for indicator, detail in result["indicators"].items():

            conn.execute("""
                INSERT INTO evaluation_details (
                    evaluation_id,
                    indicator,
                    score,
                    weight,
                    conclusion,
                    recommendation
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                evaluation_id,
                indicator,
                detail["score"],
                weights.get(indicator, 0),
                detail["conclusion"],
                detail["recommendation"]
            ))

        conn.commit()

        return evaluation_id

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()
