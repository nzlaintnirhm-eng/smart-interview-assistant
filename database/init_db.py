
from database.db_connection import get_connection


def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()

    # Tabel pengguna
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT DEFAULT 'user',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Kategori pertanyaan
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS question_categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category_name TEXT NOT NULL,
            description TEXT
        )
    """)

    # Pertanyaan wawancara
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category_id INTEGER,
            interview_type TEXT NOT NULL,
            question_text TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (category_id)
                REFERENCES question_categories(id)
        )
    """)

    # Sesi wawancara
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS interview_sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            interview_type TEXT NOT NULL,
            status TEXT DEFAULT 'berlangsung',
            started_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            completed_at TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    # Jawaban pengguna
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS answers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id INTEGER NOT NULL,
            question_id INTEGER NOT NULL,
            answer_text TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (session_id)
                REFERENCES interview_sessions(id),
            FOREIGN KEY (question_id)
                REFERENCES questions(id)
        )
    """)

    # Knowledge Base
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS knowledge_rules (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            rule_code TEXT UNIQUE NOT NULL,
            rule_name TEXT NOT NULL,
            indicator TEXT NOT NULL,
            condition_type TEXT NOT NULL,
            condition_value TEXT NOT NULL,
            conclusion TEXT NOT NULL,
            score INTEGER NOT NULL,
            recommendation TEXT,
            status TEXT DEFAULT 'aktif',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Hasil evaluasi
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS evaluations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id INTEGER UNIQUE NOT NULL,
            total_score REAL DEFAULT 0,
            summary TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (session_id)
                REFERENCES interview_sessions(id)
        )
    """)

    # Detail evaluasi
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS evaluation_details (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            evaluation_id INTEGER NOT NULL,
            indicator TEXT NOT NULL,
            score REAL NOT NULL,
            weight REAL NOT NULL,
            conclusion TEXT,
            recommendation TEXT,
            FOREIGN KEY (evaluation_id)
                REFERENCES evaluations(id)
        )
    """)

    # Data kategori awal
    cursor.execute("""
        INSERT INTO question_categories
        (category_name, description)
        SELECT ?, ?
        WHERE NOT EXISTS (
            SELECT 1 FROM question_categories
            WHERE category_name = ?
        )
    """, (
        "Perkenalan Diri",
        "Pertanyaan tentang identitas dan latar belakang",
        "Perkenalan Diri"
    ))

    cursor.execute("""
        INSERT INTO question_categories
        (category_name, description)
        SELECT ?, ?
        WHERE NOT EXISTS (
            SELECT 1 FROM question_categories
            WHERE category_name = ?
        )
    """, (
        "Pengalaman",
        "Pertanyaan tentang pengalaman dan proyek",
        "Pengalaman"
    ))

    cursor.execute("""
        INSERT INTO question_categories
        (category_name, description)
        SELECT ?, ?
        WHERE NOT EXISTS (
            SELECT 1 FROM question_categories
            WHERE category_name = ?
        )
    """, (
        "Kemampuan",
        "Pertanyaan tentang kemampuan dan keterampilan",
        "Kemampuan"
    ))

    cursor.execute("""
        INSERT INTO question_categories
        (category_name, description)
        SELECT ?, ?
        WHERE NOT EXISTS (
            SELECT 1 FROM question_categories
            WHERE category_name = ?
        )
    """, (
        "Motivasi",
        "Pertanyaan tentang tujuan dan motivasi",
        "Motivasi"
    ))

    cursor.execute("""
        INSERT INTO question_categories
        (category_name, description)
        SELECT ?, ?
        WHERE NOT EXISTS (
            SELECT 1 FROM question_categories
            WHERE category_name = ?
        )
    """, (
        "Pemecahan Masalah",
        "Pertanyaan tentang penyelesaian masalah",
        "Pemecahan Masalah"
    ))

    conn.commit()
    conn.close()

    print("Database berhasil dibuat dan diinisialisasi.")


if __name__ == "__main__":
    initialize_database()
