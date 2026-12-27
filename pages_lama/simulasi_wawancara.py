
import streamlit as st

from services.ai_service import (
    generate_interview_question,
    analyze_interview_answer
)

from reasoning.evaluator import evaluate_answer
import streamlit as st

from services.ai_service import (
    generate_interview_question,
    analyze_interview_answer
)

from reasoning.evaluator import evaluate_answer

from database.db_connection import save_interview_result

# ==========================================
# KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="Simulasi Wawancara | SIA",
    page_icon="🎤",
    layout="wide"
)


# ==========================================
# SESSION STATE
# ==========================================

if "current_question" not in st.session_state:
    st.session_state.current_question = None

if "evaluation_result" not in st.session_state:
    st.session_state.evaluation_result = None

if "simulation_config" not in st.session_state:
    st.session_state.simulation_config = None


# ==========================================
# JUDUL HALAMAN
# ==========================================

st.title("🎤 Simulasi Wawancara")

st.write(
    "Latih kemampuan wawancaramu dengan bantuan "
    "Gemini AI dan sistem evaluasi berbasis Forward Chaining."
)

st.divider()


# ==========================================
# PENGATURAN WAWANCARA
# ==========================================

st.subheader("1. Pengaturan Wawancara")

with st.form("interview_settings"):

    col1, col2 = st.columns(2)

    with col1:
        interview_type = st.selectbox(
            "Jenis Wawancara",
            ["Magang", "Pekerjaan"]
        )

        field = st.selectbox(
            "Bidang yang Dilamar",
            [
                "Informatika",
                "UI/UX Designer",
                "Web Developer",
                "Mobile Developer",
                "Data Analyst",
                "Software Engineer",
                "Administrasi",
                "Lainnya"
            ]
        )

    with col2:
        category = st.selectbox(
            "Kategori Pertanyaan",
            [
                "Perkenalan Diri",
                "Pengalaman",
                "Kemampuan",
                "Motivasi",
                "Pemecahan Masalah"
            ]
        )

        difficulty = st.selectbox(
            "Tingkat Kesulitan",
            [
                "Mudah",
                "Menengah",
                "Sulit"
            ]
        )

    generate_button = st.form_submit_button(
        "✨ Buat Pertanyaan Wawancara",
        use_container_width=True
    )


# ==========================================
# GENERATE PERTANYAAN DARI GEMINI
# ==========================================

if generate_button:

    try:
        with st.spinner("Gemini AI sedang membuat pertanyaan..."):

            question = generate_interview_question(
                interview_type,
                field,
                category,
                difficulty
            )

        st.session_state.current_question = question

        st.session_state.simulation_config = {
            "interview_type": interview_type,
            "field": field,
            "category": category,
            "difficulty": difficulty
        }

        st.session_state.evaluation_result = None
        st.session_state.user_answer = ""

        st.success("Pertanyaan berhasil dibuat!")

    except Exception as error:
        st.error(
            f"Gagal membuat pertanyaan: {error}"
        )


# ==========================================
# TAMPILKAN PERTANYAAN
# ==========================================

if st.session_state.current_question:

    st.divider()

    st.subheader("2. Pertanyaan Wawancara")

    config = st.session_state.simulation_config

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info(f"Jenis: {config['interview_type']}")

    with col2:
        st.info(f"Bidang: {config['field']}")

    with col3:
        st.info(f"Kesulitan: {config['difficulty']}")

    st.markdown(
        f"""
        <div style="
            background-color: white;
            border-left: 5px solid #2878D0;
            padding: 25px;
            border-radius: 10px;
            margin-top: 15px;
            margin-bottom: 20px;
            border-top: 1px solid #E2E8F0;
            border-right: 1px solid #E2E8F0;
            border-bottom: 1px solid #E2E8F0;
        ">
            <p style="color:#64748B; font-size:13px;">
                PERTANYAAN DARI GEMINI AI
            </p>
            <h3 style="color:#163B70;">
                {st.session_state.current_question}
            </h3>
        </div>
        """,
        unsafe_allow_html=True
    )

    # ======================================
    # INPUT JAWABAN PENGGUNA
    # ======================================

    st.subheader("3. Jawaban Anda")

    st.write(
        "Tuliskan jawaban berdasarkan pengalaman dan "
        "kemampuan yang benar-benar kamu miliki."
    )

    answer = st.text_area(
        "Masukkan jawaban wawancara:",
        key="user_answer",
        height=180,
        placeholder=(
            "Contoh: Saya tertarik mengikuti program "
            "magang ini karena..."
        )
    )

    if st.button(
        "📊 Analisis Jawaban Saya",
        use_container_width=True
    ):

        if not answer.strip():

            st.warning(
                "Silakan tuliskan jawaban terlebih dahulu."
            )

        else:

            try:
                with st.spinner(
                    "Gemini AI sedang menganalisis jawaban..."
                ):

                    # ANALISIS GEMINI
                    ai_result = analyze_interview_answer(
                        st.session_state.current_question,
                        answer
                    )

                    # FORWARD CHAINING DAN EVALUATOR
                    result = evaluate_answer(ai_result)

                    # SIMPAN HASIL SEMENTARA
                    st.session_state.evaluation_result = result
                    st.session_state.last_question = (
                        st.session_state.current_question
                    )
                    st.session_state.last_answer = answer

                st.success(
                    "Jawaban berhasil dianalisis!"
                )

            except Exception as error:
                st.error(
                    f"Terjadi kesalahan saat evaluasi: {error}"
                )


# ==========================================
# TAMPILKAN HASIL EVALUASI
# ==========================================

if st.session_state.evaluation_result:

    result = st.session_state.evaluation_result

    st.divider()

    st.subheader("4. Hasil Evaluasi")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Skor Akhir",
            f"{result['total_score']}/100"
        )

    with col2:
        st.metric(
            "Kategori Penilaian",
            result["category"]
        )

    st.write("### Detail Penilaian")

    for indicator, detail in result["indicators"].items():

        st.write(
            f"**{indicator.capitalize()}**"
        )

        st.progress(
            max(0, min(100, int(detail["score"])))
        )

        st.write(
            f"Skor: {detail['score']}/100"
        )

        st.caption(
            detail["conclusion"]
        )

    st.divider()

    # ======================================
    # KELEBIHAN
    # ======================================

    st.subheader("Kelebihan Jawaban")

    if result["strengths"]:

        for item in result["strengths"]:
            st.success(item)

    else:
        st.info("Belum ada kelebihan yang dicatat.")

    # ======================================
    # KEKURANGAN
    # ======================================

    st.subheader("Hal yang Perlu Ditingkatkan")

    if result["weaknesses"]:

        for item in result["weaknesses"]:
            st.warning(item)

    else:
        st.info("Belum ada kekurangan yang dicatat.")

    # ======================================
    # REKOMENDASI
    # ======================================

    st.subheader("Rekomendasi AI")

    if result["recommendations"]:

        for index, item in enumerate(
            result["recommendations"], start=1
        ):
            st.write(f"{index}. {item}")

    else:
        st.info("Belum ada rekomendasi.")

    st.divider()

    if st.button(
        "🔄 Buat Pertanyaan Baru",
        use_container_width=True
    ):

        st.session_state.current_question = None
        st.session_state.evaluation_result = None
        st.session_state.simulation_config = None
        st.session_state.user_answer = ""

        st.rerun()
