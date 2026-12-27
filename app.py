
import streamlit as st

from reasoning.knowledge_base import QUESTIONS
from reasoning.inference_engine import analyze_answer
from reasoning.evaluator import evaluate_answer

# ==============================
# KONFIGURASI
# ==============================

st.set_page_config(
    page_title="Smart Interview Assistant",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==============================
# DESAIN / CSS
# ==============================

st.markdown("""
<style>
    .stApp {
        background-color: #F5F7FB;
    }

    [data-testid="stSidebar"] {
        background-color: #FFFFFF;
        border-right: 1px solid #E5EAF2;
    }

    [data-testid="stSidebar"] .block-container {
        padding-top: 2rem;
    }

    .brand {
        font-size: 22px;
        font-weight: 800;
        color: #2447A8;
        margin-bottom: 4px;
    }

    .brand-desc {
        color: #8993A5;
        font-size: 12px;
        margin-bottom: 28px;
    }

    .main-header {
        background: linear-gradient(120deg, #2447A8, #4169E1);
        padding: 30px;
        border-radius: 18px;
        color: white;
        margin-bottom: 25px;
    }

    .main-header h1 {
        color: white;
        font-size: 30px;
        margin-bottom: 8px;
    }

    .main-header p {
        color: #E5ECFF;
        font-size: 14px;
        margin-bottom: 0;
    }

    .section-title {
        color: #253858;
        font-size: 21px;
        font-weight: 700;
        margin-top: 20px;
        margin-bottom: 15px;
    }

    .stat-card {
        background: white;
        padding: 22px;
        border-radius: 14px;
        border: 1px solid #E8EDF5;
        min-height: 125px;
    }

    .stat-label {
        color: #8290A5;
        font-size: 13px;
        margin-bottom: 12px;
    }

    .stat-value {
        color: #2447A8;
        font-size: 25px;
        font-weight: 750;
    }

    .info-card {
        background: white;
        padding: 22px;
        border: 1px solid #E8EDF5;
        border-radius: 14px;
        margin-bottom: 15px;
    }

    .info-card h3 {
        color: #253858;
        font-size: 17px;
    }

    .info-card p {
        color: #718096;
        font-size: 13px;
        line-height: 1.7;
    }

    .small-note {
        color: #8993A5;
        font-size: 12px;
    }

    div.stButton > button {
        background: #3158C9;
        color: white;
        border: none;
        border-radius: 9px;
        padding: 9px 22px;
        font-weight: 600;
    }

    div.stButton > button:hover {
        background: #2447A8;
        color: white;
        border: none;
    }

    h1, h2, h3 {
        color: #253858;
    }

    [data-testid="stMetric"] {
        background: white;
        padding: 15px;
        border: 1px solid #E8EDF5;
        border-radius: 12px;
    }
</style>
""", unsafe_allow_html=True)


# ==============================
# SIDEBAR
# ==============================

with st.sidebar:
    st.markdown("""
    <div class="brand">🎯 Smart Interview</div>
    <div class="brand-desc">INTERVIEW PREPARATION SYSTEM</div>
    """, unsafe_allow_html=True)

    st.markdown("### MENU UTAMA")

    menu = st.radio(
        "Navigasi",
        [
            "Dashboard",
            "Simulasi Wawancara",
            "Hasil Evaluasi",
            "Knowledge Base",
            "Riwayat Latihan",
            "Tentang Aplikasi"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.caption("SMART INTERVIEW ASSISTANT")
    st.caption("Rule-Based Expert System")


# ==============================
# SESSION STATE
# ==============================

if "evaluation" not in st.session_state:
    st.session_state.evaluation = None

if "facts" not in st.session_state:
    st.session_state.facts = []

if "rules" not in st.session_state:
    st.session_state.rules = []

if "history" not in st.session_state:
    st.session_state.history = []


# ==============================
# DASHBOARD
# ==============================

if menu == "Dashboard":

    st.markdown("""
    <div class="main-header">
        <h1>Selamat Datang!</h1>
        <p>
            Persiapkan diri menghadapi wawancara dengan latihan
            dan evaluasi jawaban secara sistematis.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Ringkasan Aplikasi</div>',
                unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-label">Jenis Wawancara</div>
            <div class="stat-value">02</div>
            <div class="small-note">Magang dan Pekerjaan</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        total_questions = sum(len(q) for q in QUESTIONS.values())
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-label">Bank Pertanyaan</div>
            <div class="stat-value">{total_questions:02}</div>
            <div class="small-note">Pertanyaan tersedia</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-label">Latihan Dilakukan</div>
            <div class="stat-value">{len(st.session_state.history):02}</div>
            <div class="small-note">Sesi evaluasi tersimpan</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Fitur Aplikasi</div>',
                unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="info-card">
            <h3>📝 Simulasi Wawancara</h3>
            <p>
                Berlatih menjawab pertanyaan berdasarkan jenis
                wawancara dan bidang yang dipilih.
            </p>
        </div>
        <div class="info-card">
            <h3>📚 Knowledge Base</h3>
            <p>
                Melihat kumpulan pertanyaan, indikator jawaban,
                dan aturan penilaian sistem.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-card">
            <h3>📊 Hasil Evaluasi</h3>
            <p>
                Mendapatkan nilai, analisis jawaban, dan
                rekomendasi perbaikan.
            </p>
        </div>
        <div class="info-card">
            <h3>📋 Riwayat Latihan</h3>
            <p>
                Melihat kembali hasil latihan wawancara
                yang sudah dilakukan.
            </p>
        </div>
        """, unsafe_allow_html=True)


# ==============================
# SIMULASI WAWANCARA
# ==============================

elif menu == "Simulasi Wawancara":

    st.title("Simulasi Wawancara")
    st.write("Pilih jenis wawancara dan mulailah latihan.")

    col1, col2 = st.columns(2)

    with col1:
        interview_type = st.selectbox(
            "Jenis Wawancara",
            list(QUESTIONS.keys())
        )

    with col2:
        difficulty = st.selectbox(
            "Tingkat Kesulitan",
            ["Mudah", "Sedang", "Sulit"]
        )

    question_data = QUESTIONS[interview_type]

    question_index = st.selectbox(
        "Pilih Pertanyaan",
        range(len(question_data)),
        format_func=lambda x: f"Pertanyaan {x + 1}"
    )

    selected_question = question_data[question_index]

    st.markdown('<div class="section-title">Pertanyaan Wawancara</div>',
                unsafe_allow_html=True)

    st.info(selected_question["question"])

    answer = st.text_area(
        "Tuliskan jawaban Anda",
        height=200,
        placeholder="Tuliskan jawaban wawancara Anda secara lengkap..."
    )

    if st.button("Analisis Jawaban", use_container_width=True):

        if not answer.strip():
            st.warning("Silakan masukkan jawaban terlebih dahulu.")

        else:
            facts, results = analyze_answer(
                answer,
                selected_question["keywords"]
            )

            evaluation = evaluate_answer(
                answer,
                selected_question["keywords"],
                results
            )

            st.session_state.evaluation = evaluation
            st.session_state.facts = facts
            st.session_state.rules = results

            st.session_state.history.append({
                "jenis": interview_type,
                "pertanyaan": selected_question["question"],
                "nilai": evaluation["score"],
                "kategori": evaluation["category"]
            })

            st.success("Jawaban berhasil dianalisis!")
            st.info("Buka menu Hasil Evaluasi untuk melihat hasil analisis.")


# ==============================
# HASIL EVALUASI
# ==============================

elif menu == "Hasil Evaluasi":

    st.title("Hasil Evaluasi")

    evaluation = st.session_state.evaluation

    if evaluation is None:
        st.info("Belum ada hasil evaluasi. Silakan lakukan simulasi wawancara terlebih dahulu.")

    else:
        st.markdown('<div class="section-title">Ringkasan Penilaian</div>',
                    unsafe_allow_html=True)

        col1, col2 = st.columns([1, 2])

        with col1:
            st.metric("Nilai Akhir", f'{evaluation["score"]}/100')

        with col2:
            st.subheader(evaluation["category"])
            st.write("Hasil analisis berdasarkan indikator dan aturan sistem.")

        st.divider()

        st.subheader("Aspek Penilaian")

        labels = {
            "relevance": "Relevansi Jawaban",
            "completeness": "Kelengkapan Jawaban",
            "structure": "Struktur Jawaban",
            "example": "Contoh Pengalaman"
        }

        for key, label in labels.items():
            st.write(f"**{label}**")
            st.progress(evaluation[key] / 100)

        st.divider()

        st.subheader("Fakta yang Ditemukan")
        st.write(st.session_state.facts or "Belum ditemukan fakta.")

        st.subheader("Aturan yang Terpenuhi")
        st.write(st.session_state.rules or "Belum ada aturan yang terpenuhi.")

        st.subheader("Rekomendasi Perbaikan")

        if evaluation["suggestions"]:
            for suggestion in evaluation["suggestions"]:
                st.warning(suggestion)
        else:
            st.success("Semua indikator penilaian telah terpenuhi.")


# ==============================
# KNOWLEDGE BASE
# ==============================

elif menu == "Knowledge Base":

    st.title("Knowledge Base")
    st.write("Basis pengetahuan yang digunakan dalam proses evaluasi.")

    for category, questions in QUESTIONS.items():

        with st.expander(f"📂 Wawancara {category}", expanded=True):

            for index, item in enumerate(questions):

                st.markdown(f"**Pertanyaan {index + 1}**")
                st.write(item["question"])

                st.caption(
                    "Indikator: " + ", ".join(item["keywords"])
                )

                st.divider()

    st.subheader("Aturan Penilaian")

    rules = [
        ("R01", "Relevansi", "Minimal dua indikator kata kunci ditemukan."),
        ("R02", "Kelengkapan", "Jawaban memiliki minimal 30 kata."),
        ("R03", "Struktur", "Terdapat penanda urutan penjelasan."),
        ("R04", "Contoh", "Terdapat contoh atau pengalaman.")
    ]

    for rule_id, name, description in rules:
        st.markdown(f"**{rule_id} — {name}**")
        st.write(description)


# ==============================
# RIWAYAT LATIHAN
# ==============================

elif menu == "Riwayat Latihan":

    st.title("Riwayat Latihan")
    st.write("Daftar hasil latihan selama sesi aplikasi berjalan.")

    if not st.session_state.history:
        st.info("Belum ada riwayat latihan.")

    else:
        for index, item in enumerate(
            reversed(st.session_state.history), start=1
        ):

            with st.expander(
                f"Latihan {index} — Nilai {item['nilai']}/100"
            ):
                st.write("**Jenis:**", item["jenis"])
                st.write("**Pertanyaan:**", item["pertanyaan"])
                st.write("**Nilai:**", item["nilai"])
                st.write("**Kategori:**", item["kategori"])


# ==============================
# TENTANG APLIKASI
# ==============================

elif menu == "Tentang Aplikasi":

    st.title("Tentang Aplikasi")

    st.markdown("""
    <div class="info-card">
        <h3>Smart Interview Assistant</h3>
        <p>
            Smart Interview Assistant merupakan aplikasi pendamping
            latihan wawancara yang menerapkan pendekatan sistem pakar
            berbasis aturan.
        </p>
        <p>
            Sistem menggunakan metode Forward Chaining untuk
            mengolah fakta dari jawaban pengguna dan mencocokkannya
            dengan aturan penilaian yang telah ditentukan.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Teknologi yang Digunakan")

    st.write("- Python")
    st.write("- Streamlit")
    st.write("- Rule-Based System")
    st.write("- Forward Chaining")
    st.write("- Session State untuk menyimpan hasil selama sesi berjalan")
