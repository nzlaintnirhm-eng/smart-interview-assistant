
import streamlit as st

from database.db_connection import get_connection


# ==========================================
# KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="Dashboard | Smart Interview Assistant",
    page_icon="🎯",
    layout="wide"
)


# ==========================================
# FUNGSI MENGAMBIL STATISTIK DATABASE
# ==========================================

def get_table_count(table_name):
    conn = get_connection()

    try:
        result = conn.execute(
            f"SELECT COUNT(*) FROM {table_name}"
        ).fetchone()

        return result[0]

    except Exception:
        return 0

    finally:
        conn.close()


total_questions = get_table_count("questions")
total_sessions = get_table_count("interview_sessions")
total_evaluations = get_table_count("evaluations")


# ==========================================
# CSS DASHBOARD
# ==========================================

st.markdown("""
<style>

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.dashboard-header {
    background: linear-gradient(120deg, #163B70, #2878D0);
    padding: 32px;
    border-radius: 16px;
    color: white;
    margin-bottom: 25px;
}

.dashboard-header h1 {
    color: white;
    font-size: 30px;
    margin-bottom: 10px;
}

.dashboard-header p {
    color: #EAF2FF;
    font-size: 15px;
    margin-bottom: 0;
}

.stat-card {
    background: white;
    border: 1px solid #E2E8F0;
    border-radius: 14px;
    padding: 22px;
    min-height: 140px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.03);
}

.stat-title {
    color: #64748B;
    font-size: 14px;
    margin-bottom: 12px;
}

.stat-number {
    color: #163B70;
    font-size: 30px;
    font-weight: 700;
}

.section-title {
    color: #163B70;
    font-size: 22px;
    font-weight: 700;
    margin-top: 28px;
    margin-bottom: 15px;
}

.info-card {
    background: white;
    border: 1px solid #E2E8F0;
    border-radius: 14px;
    padding: 20px;
    min-height: 155px;
}

.info-card h4 {
    color: #163B70;
    margin-bottom: 10px;
    font-size: 17px;
}

.info-card p {
    color: #64748B;
    font-size: 14px;
    line-height: 1.6;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div class="dashboard-header">
    <h1>Selamat Datang di Smart Interview Assistant! 👋</h1>
    <p>
        Persiapkan diri menghadapi wawancara magang dan pekerjaan
        dengan latihan serta evaluasi berbasis Artificial Intelligence.
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# STATISTIK
# ==========================================

st.markdown(
    '<div class="section-title">Ringkasan Aktivitas</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="stat-card">
        <div class="stat-title">📝 Total Pertanyaan</div>
        <div class="stat-number">{total_questions}</div>
        <div class="stat-title">Pertanyaan dalam database</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="stat-card">
        <div class="stat-title">🎤 Total Latihan</div>
        <div class="stat-number">{total_sessions}</div>
        <div class="stat-title">Sesi wawancara tersimpan</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="stat-card">
        <div class="stat-title">📊 Total Evaluasi</div>
        <div class="stat-number">{total_evaluations}</div>
        <div class="stat-title">Hasil evaluasi tersimpan</div>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# MULAI SIMULASI
# ==========================================

st.markdown(
    '<div class="section-title">Mulai Persiapan Wawancara</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="info-card">
    <h4>🎯 Siap Menghadapi Wawancara?</h4>
    <p>
        Mulai latihan wawancara sesuai jenis pekerjaan atau program
        magang yang kamu inginkan. Jawabanmu akan dianalisis oleh
        Gemini AI dan dievaluasi menggunakan sistem Rule-Based Reasoning.
    </p>
</div>
""", unsafe_allow_html=True)

st.write("")

if st.button(
    "🚀 Mulai Simulasi Wawancara",
    type="primary",
    use_container_width=True
):
    st.switch_page("pages/simulasi_wawancara.py")


# ==========================================
# ALUR PENGGUNAAN
# ==========================================

st.markdown(
    '<div class="section-title">Bagaimana Cara Kerjanya?</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="info-card">
        <h4>01. Pilih Wawancara</h4>
        <p>
            Tentukan jenis wawancara, bidang yang dilamar,
            kategori pertanyaan, dan tingkat kesulitan.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card">
        <h4>02. Jawab Pertanyaan</h4>
        <p>
            Dapatkan pertanyaan dari Gemini AI dan tuliskan
            jawaban berdasarkan pengalamanmu sendiri.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="info-card">
        <h4>03. Lihat Evaluasi</h4>
        <p>
            Dapatkan penilaian, kesimpulan berdasarkan aturan
            Forward Chaining, dan rekomendasi perbaikan.
        </p>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# INFORMASI SISTEM
# ==========================================

st.markdown("---")

st.caption(
    "Smart Interview Assistant | AI-Powered Interview Preparation"
)
