
import streamlit as st

from database.db_connection import get_connection


st.set_page_config(
    page_title="Riwayat Latihan | SIA",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Riwayat Latihan")

st.write(
    "Lihat daftar latihan wawancara yang pernah kamu selesaikan."
)

st.divider()


# ==========================================
# AMBIL DATA RIWAYAT
# ==========================================

conn = get_connection()

history = conn.execute("""
    SELECT
        s.id AS session_id,
        s.interview_type,
        s.status,
        s.started_at,
        s.completed_at,
        e.total_score,
        e.id AS evaluation_id,
        q.question_text
    FROM interview_sessions s
    LEFT JOIN evaluations e
        ON e.session_id = s.id
    LEFT JOIN answers a
        ON a.session_id = s.id
    LEFT JOIN questions q
        ON a.question_id = q.id
    WHERE s.status = 'selesai'
    ORDER BY s.id DESC
""").fetchall()

conn.close()


# ==========================================
# STATISTIK RIWAYAT
# ==========================================

if history:

    total_sessions = len(history)

    scores = [
        row["total_score"]
        for row in history
        if row["total_score"] is not None
    ]

    average_score = (
        sum(scores) / len(scores)
        if scores else 0
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Total Latihan",
            total_sessions
        )

    with col2:
        st.metric(
            "Rata-rata Skor",
            f"{average_score:.1f}"
        )

    st.divider()

    # ======================================
    # DAFTAR RIWAYAT
    # ======================================

    st.subheader("Daftar Latihan")

    for row in history:

        score = row["total_score"]

        if score is not None and score >= 80:
            category = "Baik"
        elif score is not None and score >= 60:
            category = "Cukup"
        elif score is not None:
            category = "Perlu Ditingkatkan"
        else:
            category = "Belum dievaluasi"

        with st.container(border=True):

            col1, col2 = st.columns([3, 1])

            with col1:
                st.markdown(
                    f"### Latihan #{row['session_id']}"
                )

                st.write(
                    f"Jenis wawancara: {row['interview_type']}"
                )

                st.caption(
                    f"Tanggal: {row['completed_at'] or row['started_at']}"
                )

            with col2:
                if score is not None:
                    st.metric(
                        "Skor",
                        f"{score}/100"
                    )
                else:
                    st.metric("Skor", "-")

                st.caption(category)

            with st.expander("Lihat pertanyaan"):

                st.write(
                    row["question_text"] or
                    "Pertanyaan tidak tersedia."
                )

            if row["evaluation_id"] is not None:

                if st.button(
                    "Lihat Hasil Evaluasi",
                    key=f"evaluation_{row['evaluation_id']}"
                ):

                    st.session_state.selected_evaluation_id = (
                        row["evaluation_id"]
                    )

                    st.switch_page(
                        "pages/hasil_evaluasi.py"
                    )

else:

    st.info(
        "Belum ada riwayat latihan. "
        "Selesaikan simulasi wawancara pertamamu untuk melihat riwayat di sini."
    )

    if st.button("Mulai Simulasi Wawancara"):
        st.switch_page("pages/simulasi_wawancara.py")
