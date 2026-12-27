
import streamlit as st
import json

from database.db_connection import get_connection


st.set_page_config(
    page_title="Hasil Evaluasi | SIA",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Hasil Evaluasi")
st.write(
    "Lihat hasil penilaian dan rekomendasi dari latihan wawancara."
)

st.divider()



# ==========================================
# AMBIL DATA EVALUASI
# ==========================================

conn = get_connection()

selected_id = st.session_state.get(
    "selected_evaluation_id"
)

if selected_id is not None:

    evaluation = conn.execute("""
        SELECT
            e.id AS evaluation_id,
            e.total_score,
            e.summary,
            e.created_at,
            s.interview_type,
            s.status,
            q.question_text,
            a.answer_text
        FROM evaluations e
        JOIN interview_sessions s
            ON e.session_id = s.id
        JOIN answers a
            ON a.session_id = s.id
        JOIN questions q
            ON a.question_id = q.id
        WHERE e.id = ?
        LIMIT 1
    """, (selected_id,)).fetchone()

else:

    evaluation = conn.execute("""
        SELECT
            e.id AS evaluation_id,
            e.total_score,
            e.summary,
            e.created_at,
            s.interview_type,
            s.status,
            q.question_text,
            a.answer_text
        FROM evaluations e
        JOIN interview_sessions s
            ON e.session_id = s.id
        JOIN answers a
            ON a.session_id = s.id
        JOIN questions q
            ON a.question_id = q.id
        ORDER BY e.id DESC
        LIMIT 1
    """).fetchone()

if evaluation:
    details = conn.execute("""
        SELECT *
        FROM evaluation_details
        WHERE evaluation_id = ?
        ORDER BY id
    """, (evaluation["evaluation_id"],)).fetchall()

conn.close()



# ==========================================
# TAMPILKAN HASIL
# ==========================================

if not evaluation:

    st.info(
        "Belum ada hasil evaluasi. "
        "Silakan lakukan simulasi wawancara terlebih dahulu."
    )

    if st.button("Mulai Simulasi Wawancara"):
        st.switch_page("pages/simulasi_wawancara.py")

else:

    summary = json.loads(evaluation["summary"])

    score = evaluation["total_score"]

    # ======================================
    # RINGKASAN
    # ======================================

    st.subheader("Ringkasan Hasil")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Skor Akhir",
            f"{score}/100"
        )

    with col2:
        st.metric(
            "Kategori",
            summary.get("category", "-")
        )

    with col3:
        st.metric(
            "Jenis Wawancara",
            evaluation["interview_type"]
        )

    st.progress(
        max(0, min(100, int(score)))
    )

    st.caption(
        f"Tanggal evaluasi: {evaluation['created_at']}"
    )

    st.divider()

    # ======================================
    # PERTANYAAN DAN JAWABAN
    # ======================================

    st.subheader("Pertanyaan Wawancara")

    st.info(evaluation["question_text"])

    st.subheader("Jawaban Pengguna")

    st.write(evaluation["answer_text"])

    st.divider()

    # ======================================
    # DETAIL PENILAIAN
    # ======================================

    st.subheader("Detail Penilaian")

    for detail in details:

        indicator = detail["indicator"].capitalize()

        score_indicator = detail["score"]

        with st.container(border=True):

            col1, col2 = st.columns([3, 1])

            with col1:
                st.markdown(f"**{indicator}**")

            with col2:
                st.markdown(
                    f"**{score_indicator}/100**"
                )

            st.progress(
                max(0, min(100, int(score_indicator)))
            )

            st.write(detail["conclusion"])

            st.caption(
                f"Bobot penilaian: {detail['weight'] * 100:.0f}%"
            )

            if detail["recommendation"]:
                st.caption(
                    f"Rekomendasi aturan: {detail['recommendation']}"
                )

    st.divider()

    # ======================================
    # KELEBIHAN
    # ======================================

    st.subheader("Kelebihan Jawaban")

    strengths = summary.get("strengths", [])

    if strengths:
        for item in strengths:
            st.success(item)
    else:
        st.info("Belum ada kelebihan yang dicatat.")

    # ======================================
    # KEKURANGAN
    # ======================================

    st.subheader("Hal yang Perlu Ditingkatkan")

    weaknesses = summary.get("weaknesses", [])

    if weaknesses:
        for item in weaknesses:
            st.warning(item)
    else:
        st.info("Belum ada kekurangan yang dicatat.")

    # ======================================
    # REKOMENDASI AI
    # ======================================

    st.subheader("Rekomendasi Gemini AI")

    recommendations = summary.get("recommendations", [])

    if recommendations:
        for index, item in enumerate(
            recommendations, start=1
        ):
            st.write(f"**{index}.** {item}")
    else:
        st.info("Belum ada rekomendasi.")

    # ======================================
    # HASIL REASONING
    # ======================================

    st.divider()

    st.subheader("Kesimpulan Forward Chaining")

    conclusions = summary.get("conclusions", [])

    if conclusions:

        for item in conclusions:

            st.markdown(
                f"**{item['rule_code']} — {item['indicator'].capitalize()}**"
            )

            st.write(item["conclusion"])

    else:
        st.info("Belum ada kesimpulan aturan.")

    st.divider()

    if st.button(
        "Mulai Latihan Baru",
        use_container_width=True
    ):
        st.switch_page("pages/simulasi_wawancara.py")
