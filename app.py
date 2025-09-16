import streamlit as st
from schedule_generator import generate_weekly_schedule

# =========================
# SUBJECT LIST
# =========================
subjects = [
    "Bahasa Melayu",
    "English",
    "Chinese",
    "Science",
    "Mathematics",
    "Sejarah",
    "Geografi",
    "Account",
    "Pendidikan Seni Visual",
    "Sains Komputer",
    "Pendidikan Moral",
    "Pendidikan Islam",
    "Additional Mathematics",
    "Physics",
    "Biologi",
    "Chemistry"
]

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(page_title="📚 Penjana Jadual Ulang Kaji", layout="centered")

# =========================
# CUSTOM CSS (dark theme + motion bg)
# =========================
st.markdown(
    """
    <style>
    body {
        background: linear-gradient(-45deg, #1a1a1a, #0f2027, #203a43, #2c5364);
        background-size: 400% 400%;
        animation: gradientBG 15s ease infinite;
        color: white;
    }

    @keyframes gradientBG {
        0% {background-position: 0% 50%;}
        50% {background-position: 100% 50%;}
        100% {background-position: 0% 50%;}
    }

    .stButton>button {
        background: linear-gradient(45deg, #06beb6, #48b1bf);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5em 1em;
        font-weight: bold;
        transition: 0.3s;
    }
    .stButton>button:hover {
        transform: scale(1.05);
        background: linear-gradient(45deg, #48b1bf, #06beb6);
    }

    .stSelectbox, .stMultiSelect, .stNumberInput {
        background-color: #222 !important;
        color: white !important;
        border-radius: 8px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# =========================
# TITLE
# =========================
st.title("📚 Penjana Jadual Ulang Kaji")

# =========================
# CATEGORY SELECTION
# =========================
categories = ["Tingkatan 1-3", "Sastera", "Sains"]
selected_category = st.selectbox("Pilih Kategori", categories)

# =========================
# SUBJECT SELECTION
# =========================
st.subheader("Pilih Subjek")

if "selected_subjects" not in st.session_state:
    st.session_state.selected_subjects = []

col1, col2 = st.columns(2)
with col1:
    if st.button("Pilih Semua"):
        st.session_state.selected_subjects = subjects.copy()
with col2:
    if st.button("Kosongkan Semua"):
        st.session_state.selected_subjects = []

selected_subjects = st.multiselect(
    "Subjek yang dipilih:",
    options=subjects,
    default=st.session_state.selected_subjects,
)
st.session_state.selected_subjects = selected_subjects

# =========================
# DIFFICULTY SELECTION
# =========================
st.subheader("Tahap Kesukaran")
difficulties = {}
if selected_subjects:
    for subject in selected_subjects:
        difficulties[subject] = st.slider(
            f"Kesukaran {subject}",
            min_value=1, max_value=5, value=3
        )

# =========================
# STUDY SETTINGS
# =========================
st.subheader("Tetapan Masa Belajar")
daily_hours = st.number_input("Jam Belajar Sehari", min_value=1, max_value=12, value=4)
subjects_per_day = st.number_input("Bilangan Subjek Sehari", min_value=1, max_value=6, value=3)

# =========================
# GENERATE SCHEDULE
# =========================
if st.button("Jana Jadual"):
    if selected_subjects:
        schedule = generate_weekly_schedule(
            selected_subjects,
            difficulties,
            daily_hours,
            subjects_per_day
        )
        st.success("✅ Jadual berjaya dijana!")
        st.write(schedule)
    else:
        st.warning("⚠️ Sila pilih sekurang-kurangnya satu subjek.")
