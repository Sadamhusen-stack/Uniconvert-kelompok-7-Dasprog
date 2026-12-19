# cSpell:disable 
CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    color-scheme: light;
    --bg-main: #f1f2f7;
    --ink: #1e1b4b;
    --ink-soft: #64748b;
    --border: #e1e4ee;
    --indigo-600: #4f46e5;
    --indigo-700: #4338ca;
    --indigo-800: #3730a3;
    --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.04), 0 2px 8px rgba(15, 23, 42, 0.05);
    --shadow-md: 0 2px 4px rgba(15, 23, 42, 0.05), 0 8px 24px rgba(15, 23, 42, 0.08);
    --radius-sm: 10px;
    --radius-md: 14px;
    --radius-lg: 18px;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Latar utama abu-abu lembut (paksa terang, apa pun tema browser) */
.stApp {
    background-color: var(--bg-main) !important;
    color: var(--ink);
    color-scheme: light;
}

/* Header atas Streamlit: transparan, bukan bar hitam */
header[data-testid="stHeader"] {
    background: transparent !important;
}
header[data-testid="stHeader"] *,
[data-testid="stToolbar"] * {
    color: var(--ink-soft) !important;
}
[data-testid="stDecoration"] { display: none; }

/* Ruang konten */
.block-container {
    padding-top: 2.5rem;
    padding-bottom: 2.5rem;
    max-width: 1100px;
}
div[data-testid="stHorizontalBlock"] { gap: 1.1rem; }
div[data-testid="stVerticalBlock"] { gap: 0.85rem; }

/* Judul */
.stApp h1, .stApp h2 {
    color: var(--ink);
    font-weight: 800;
    letter-spacing: -0.02em;
}
.stApp h3 { color: var(--ink); font-weight: 700; }

/* ============ SIDEBAR ============ */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #312e81 0%, #2e1065 100%);
    color: #ffffff;
    border-right: 1px solid rgba(255,255,255,0.06);
}
section[data-testid="stSidebar"] * {
    color: #ffffff !important;
}
section[data-testid="stSidebar"] .stButton > button {
    background-color: transparent;
    border: 1px solid rgba(255,255,255,0.14);
    border-radius: var(--radius-sm);
    text-align: left;
    padding: 0.55rem 0.9rem;
    font-weight: 500;
    justify-content: flex-start;
    box-shadow: none;
    transition: all 0.18s ease;
}
section[data-testid="stSidebar"] .stButton > button:hover {
    background-color: rgba(255,255,255,0.14);
    border-color: rgba(255,255,255,0.32);
}
/* Tombol navigasi aktif */
.nav-active > div > button {
    background-color: #4f46e5 !important;
    border-color: #a5b4fc !important;
    font-weight: 700 !important;
    box-shadow: 0 4px 12px rgba(79, 70, 229, 0.5) !important;
}

.brand-box {
    font-size: 1.25rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    margin-bottom: 1rem;
    padding: 0.25rem 0.2rem;
}
.profile-card {
    background: rgba(255,255,255,0.10);
    border: 1px solid rgba(255,255,255,0.16);
    border-radius: var(--radius-md);
    padding: 0.65rem 0.85rem;
    margin-bottom: 1.2rem;
    font-size: 0.85rem;
}
.profile-card strong { display: block; font-size: 0.95rem; }

/* ============ KOMPONEN KUSTOM ============ */
.hero-banner {
    background: linear-gradient(135deg, #1e1b4b 0%, #3730a3 60%, #4338ca 100%);
    color: #ffffff;
    border-radius: var(--radius-lg);
    padding: 1.8rem 2rem;
    margin-bottom: 1.25rem;
    border: 1px solid rgba(255,255,255,0.08);
    box-shadow: 0 10px 28px rgba(49, 46, 129, 0.18);
}
.hero-banner h1 {
    margin: 0 0 0.35rem 0;
    font-size: 1.75rem;
    font-weight: 800;
    color: #ffffff;
}
.hero-banner p {
    margin: 0;
    color: #ffffff;
    opacity: 0.88;
    font-size: 0.95rem;
}

.white-card {
    background: #ffffff;
    border-radius: var(--radius-md);
    padding: 1.25rem 1.35rem;
    border: 1px solid var(--border);
    box-shadow: var(--shadow-sm);
    height: 100%;
    transition: box-shadow 0.2s ease;
}
.white-card:hover { box-shadow: var(--shadow-md); }
.white-card h3 {
    margin: 0.2rem 0 0.35rem 0;
    font-size: 1.08rem;
    color: var(--ink);
}
.white-card p {
    margin: 0 0 0.7rem 0;
    font-size: 0.86rem;
    color: var(--ink-soft);
    line-height: 1.5;
}
.badge-info {
    display: inline-block;
    background: #eef2ff;
    color: #4338ca;
    border: 1px solid #e0e7ff;
    font-size: 0.78rem;
    font-weight: 600;
    padding: 0.22rem 0.6rem;
    border-radius: 999px;
}

.result-card {
    background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
    color: #ffffff;
    border-radius: var(--radius-lg);
    padding: 1.6rem;
    border: 1px solid rgba(255,255,255,0.12);
    box-shadow: 0 8px 22px rgba(37, 99, 235, 0.22);
    margin-bottom: 0.8rem;
}
.result-label {
    font-size: 0.78rem;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    opacity: 0.85;
    margin-bottom: 0.35rem;
}
.result-value {
    font-size: 2.2rem;
    font-weight: 800;
    line-height: 1.15;
    margin-bottom: 0.4rem;
}
.result-formula { font-size: 0.85rem; opacity: 0.92; }

.state-pill {
    border-radius: var(--radius-sm);
    padding: 0.55rem 0.9rem;
    font-size: 0.88rem;
    font-weight: 600;
    text-align: center;
    margin-bottom: 0.7rem;
    border: 1px solid transparent;
}
.state-cold   { background: #dbeafe; color: #1e40af; border-color: #bfdbfe; }
.state-liquid { background: #dcfce7; color: #166534; border-color: #bbf7d0; }
.state-hot    { background: #fee2e2; color: #991b1b; border-color: #fecaca; }

/* ============ WIDGET AREA UTAMA (dipaksa tema terang) ============ */

/* Label widget */
:is([data-testid="stMain"], section.main) [data-testid="stWidgetLabel"],
:is([data-testid="stMain"], section.main) [data-testid="stWidgetLabel"] *,
:is([data-testid="stMain"], section.main) label,
:is([data-testid="stMain"], section.main) label * {
    color: var(--ink) !important;
    font-weight: 500;
}

/* Input teks / angka / password */
:is([data-testid="stMain"], section.main) div[data-baseweb="input"],
:is([data-testid="stMain"], section.main) div[data-baseweb="base-input"],
:is([data-testid="stMain"], section.main) div[data-baseweb="select"] > div {
    background: #ffffff !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-sm) !important;
    box-shadow: none !important;
}
:is([data-testid="stMain"], section.main) div[data-baseweb="input"] input,
:is([data-testid="stMain"], section.main) div[data-baseweb="select"] * {
    background: transparent !important;
    color: var(--ink) !important;
    -webkit-text-fill-color: var(--ink) !important;
    caret-color: var(--indigo-600);
}
:is([data-testid="stMain"], section.main) div[data-baseweb="input"]:focus-within,
:is([data-testid="stMain"], section.main) div[data-baseweb="select"] > div:focus-within {
    border-color: var(--indigo-600) !important;
    box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.15) !important;
}
:is([data-testid="stMain"], section.main) input::placeholder {
    color: #94a3b8 !important;
    -webkit-text-fill-color: #94a3b8 !important;
}
/* Tombol +/- number input & ikon mata password */
:is([data-testid="stMain"], section.main) div[data-baseweb="input"] button {
    background: #f1f3f9 !important;
    color: var(--ink) !important;
    border: none !important;
    box-shadow: none !important;
}
:is([data-testid="stMain"], section.main) div[data-baseweb="input"] button:hover {
    background: #e4e7f2 !important;
}
:is([data-testid="stMain"], section.main) div[data-baseweb="input"] button svg {
    fill: currentColor !important;
    color: var(--ink) !important;
}
/* Teks "Press Enter to submit form" disembunyikan agar tidak menimpa input */
[data-testid="InputInstructions"] { display: none !important; }

/* Dropdown (selectbox) */
div[data-baseweb="popover"] ul[role="listbox"],
div[data-baseweb="popover"] div[data-baseweb="menu"] {
    background: #ffffff !important;
    border: 1px solid var(--border);
    border-radius: var(--radius-sm);
}
div[data-baseweb="popover"] li,
div[data-baseweb="popover"] li * {
    background: #ffffff !important;
    color: var(--ink) !important;
}
div[data-baseweb="popover"] li:hover,
div[data-baseweb="popover"] li:hover * {
    background: #eef2ff !important;
}

/* Radio (Arah Konversi) */
:is([data-testid="stMain"], section.main) label[data-baseweb="radio"] > div:first-child {
    background-color: #ffffff !important;
    border: 2px solid #a5b4fc !important;
}
:is([data-testid="stMain"], section.main) label[data-baseweb="radio"]:has(input:checked) > div:first-child {
    background-color: var(--indigo-600) !important;
    border-color: var(--indigo-600) !important;
}
:is([data-testid="stMain"], section.main) label[data-baseweb="radio"] p {
    color: var(--ink) !important;
    font-weight: 500;
}

/* Tombol sekunder (preset, Buka ..., Kembali) */
:is([data-testid="stMain"], section.main) button[kind="secondary"],
:is([data-testid="stMain"], section.main) button[data-testid="stBaseButton-secondary"],
:is([data-testid="stMain"], section.main) button[data-testid="stBaseButton-secondaryFormSubmit"] {
    background-color: #ffffff !important;
    color: var(--indigo-700) !important;
    border: 1px solid #c7d2fe !important;
    border-radius: var(--radius-sm);
    font-weight: 600;
    padding: 0.55rem 1rem;
    box-shadow: var(--shadow-sm);
    transition: all 0.18s ease;
}
:is([data-testid="stMain"], section.main) button[kind="secondary"]:hover,
:is([data-testid="stMain"], section.main) button[data-testid="stBaseButton-secondary"]:hover,
:is([data-testid="stMain"], section.main) button[data-testid="stBaseButton-secondaryFormSubmit"]:hover {
    background-color: #eef2ff !important;
    border-color: var(--indigo-600) !important;
    color: var(--indigo-800) !important;
    box-shadow: var(--shadow-md);
}
:is([data-testid="stMain"], section.main) button[kind="secondary"] *,
:is([data-testid="stMain"], section.main) button[data-testid="stBaseButton-secondary"] *,
:is([data-testid="stMain"], section.main) button[data-testid="stBaseButton-secondaryFormSubmit"] * {
    color: inherit !important;
}

/* Tombol utama (Masuk, Simpan ke riwayat) */
:is([data-testid="stMain"], section.main) button[kind="primary"],
:is([data-testid="stMain"], section.main) button[data-testid="stBaseButton-primary"],
:is([data-testid="stMain"], section.main) button[data-testid="stBaseButton-primaryFormSubmit"] {
    background: linear-gradient(135deg, #4f46e5 0%, #4338ca 100%) !important;
    color: #ffffff !important;
    border: 1px solid #4338ca !important;
    border-radius: var(--radius-sm);
    font-weight: 700;
    padding: 0.6rem 1rem;
    box-shadow: 0 4px 12px rgba(67, 56, 202, 0.30);
    transition: all 0.18s ease;
}
:is([data-testid="stMain"], section.main) button[kind="primary"]:hover,
:is([data-testid="stMain"], section.main) button[data-testid="stBaseButton-primary"]:hover,
:is([data-testid="stMain"], section.main) button[data-testid="stBaseButton-primaryFormSubmit"]:hover {
    background: linear-gradient(135deg, #4338ca 0%, #3730a3 100%) !important;
    box-shadow: 0 6px 16px rgba(67, 56, 202, 0.38);
}
:is([data-testid="stMain"], section.main) button[kind="primary"] *,
:is([data-testid="stMain"], section.main) button[data-testid="stBaseButton-primary"] *,
:is([data-testid="stMain"], section.main) button[data-testid="stBaseButton-primaryFormSubmit"] * {
    color: #ffffff !important;
}

/* Form login */
div[data-testid="stForm"] {
    background: #ffffff;
    border: 1px solid var(--border);
    border-radius: var(--radius-lg);
    padding: 1.4rem 1.5rem;
    box-shadow: var(--shadow-md);
}

/* Tab */
.stTabs [data-baseweb="tab-list"] {
    gap: 0.4rem;
    border-bottom: 1px solid var(--border);
}
.stTabs [data-baseweb="tab"] {
    padding: 0.5rem 0.9rem;
    font-weight: 500;
    color: var(--ink-soft) !important;
}
.stTabs [aria-selected="true"] {
    color: var(--indigo-600) !important;
    font-weight: 700;
}

/* Tabel (st.table) */
div[data-testid="stTable"] {
    background: #ffffff;
    border: 1px solid var(--border);
    border-radius: var(--radius-md);
    box-shadow: var(--shadow-sm);
    overflow: hidden;
}
div[data-testid="stTable"] table {
    background: #ffffff !important;
    border-collapse: collapse;
    width: 100%;
}
div[data-testid="stTable"] th {
    background: #f6f7fb !important;
    color: var(--ink) !important;
    font-weight: 700;
    font-size: 0.82rem;
    border: none !important;
    border-bottom: 1px solid var(--border) !important;
    padding: 0.6rem 0.9rem;
}
div[data-testid="stTable"] td {
    background: #ffffff !important;
    color: var(--ink) !important;
    font-size: 0.85rem;
    border: none !important;
    border-bottom: 1px solid #f0f1f6 !important;
    padding: 0.55rem 0.9rem;
}
div[data-testid="stTable"] tr:last-child td { border-bottom: none !important; }

/* Dataframe & metrik */
div[data-testid="stDataFrame"] {
    background: #ffffff;
    border: 1px solid var(--border);
    border-radius: var(--radius-md);
    box-shadow: var(--shadow-sm);
    overflow: hidden;
}
div[data-testid="stMetric"] {
    background: #ffffff;
    border: 1px solid var(--border);
    border-radius: var(--radius-md);
    padding: 0.9rem 1.1rem;
    box-shadow: var(--shadow-sm);
}
div[data-testid="stMetric"] * { color: var(--ink) !important; }

/* ============ SPLASH & LOGIN ============ */
.splash-box {
    background: linear-gradient(135deg, #312e81 0%, #4338ca 100%);
    color: #ffffff;
    border-radius: 22px;
    padding: 4.5rem 2rem;
    text-align: center;
    margin: 2rem auto 1.5rem auto;
    max-width: 760px;
    border: 1px solid rgba(255,255,255,0.08);
    box-shadow: 0 16px 40px rgba(49, 46, 129, 0.22);
}
.splash-icon {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 72px;
    height: 72px;
    border-radius: 18px;
    background: rgba(255,255,255,0.16);
    border: 1px solid rgba(255,255,255,0.2);
    font-size: 2rem;
    margin-bottom: 1rem;
}
.login-left {
    background: linear-gradient(135deg, #312e81 0%, #4f46e5 100%);
    color: #ffffff;
    border-radius: var(--radius-lg);
    padding: 2.5rem;
    min-height: 360px;
    border: 1px solid rgba(255,255,255,0.08);
    box-shadow: 0 10px 28px rgba(49, 46, 129, 0.18);
}
.login-left h2 { color: #ffffff; font-weight: 800; margin-bottom: 0.6rem; }
.login-left li { margin-bottom: 0.55rem; font-size: 0.95rem; color: #ffffff; }

/* Sembunyikan footer default Streamlit */
footer { visibility: hidden; }
#MainMenu { visibility: hidden; }
</style>
"""