# cSpell:disable
from datetime import datetime
import pandas as pd
import streamlit as st

from converters import (
    c_to_f,
    f_to_c,
    format_id,
    get_water_state,
    gram_to_kg,
    idr_to_usd,
    kg_to_gram,
    usd_to_idr,
)
from styles import CUSTOM_CSS

st.set_page_config(
    page_title="UniConvert",
    page_icon="⇄",
    layout="wide",
    initial_sidebar_state="expanded",
)
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


def init_state():
    defaults = {
        "page": "splash",
        "logged_in": False,
        "username": "admin",
        "kurs_usd": 16000.0,
        "history": [],
        "idr_input": 100000.0,
        "usd_input": 10.0,
        "kg_input": 2.5,
        "gram_input": 500.0,
        "c_input": 25.0,
        "f_input": 77.0,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def set_state_value(key: str, value: float):
    st.session_state[key] = float(value)


def add_history(kategori: str, input_str: str, hasil_str: str):
    st.session_state.history.insert(
        0,
        {
            "WAKTU": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "KATEGORI": kategori,
            "INPUT": input_str,
            "HASIL": hasil_str,
        },
    )


init_state()


def render_splash():
    st.markdown(
        """
        <div class="splash-box">
            <div class="splash-icon">⇄</div>
            <h1 style="color:white; margin:0; font-size:2.4rem; font-weight:800;">UniConvert</h1>
            <p style="opacity:0.88; margin-top:0.5rem; font-size:1.05rem;">
                Konversi Mata Uang, Berat, dan Suhu dalam satu aplikasi cepat &amp; rapi.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    _, col_c, _ = st.columns([2, 1, 2])
    with col_c:
        if st.button("Mulai Sekarang →", type="primary", width="stretch"):
            st.session_state.page = "login"
            st.rerun()


def render_login():
    st.write("")
    col_l, col_r = st.columns([1.15, 1], gap="large")
    with col_l:
        st.markdown(
            """
            <div class="login-left">
                <div style="font-weight:800; font-size:1.1rem; margin-bottom:2rem;">⇄ UniConvert</div>
                <h2>Konversi cepat, hasil tepat.</h2>
                <p style="opacity:0.88; margin-bottom:1.25rem;">
                    Satu aplikasi untuk mengubah mata uang, berat, dan suhu tanpa membuka kalkulator.
                </p>
                <ul>
                    <li>Rupiah ke Dollar dengan kurs yang bisa diatur</li>
                    <li>Kilogram ke Gram dalam sekali ketik</li>
                    <li>Celcius ke Fahrenheit lengkap dengan rumus</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("← Kembali"):
            st.session_state.page = "splash"
            st.rerun()

    with col_r:
        st.write("")
        st.subheader("Selamat datang")
        st.caption("Masuk untuk mulai menggunakan aplikasi (default: admin / 1234)")
        with st.form("login_form"):
            username = st.text_input("Username", placeholder="Masukkan Username", value="admin")
            password = st.text_input("Password", type="password", placeholder="Masukkan Password")
            submitted = st.form_submit_button("Masuk", type="primary", width="stretch")
            if submitted:
                if username.strip() and password == "1234":
                    st.session_state.logged_in = True
                    st.session_state.username = username.strip()
                    st.session_state.page = "home"
                    st.rerun()
                else:
                    st.error("Username tidak boleh kosong dan password demo adalah **1234**.")


def render_sidebar():
    with st.sidebar:
        st.markdown('<div class="brand-box">⇄ UniConvert</div>', unsafe_allow_html=True)
        st.markdown(
            f"""
            <div class="profile-card">
                <strong>{st.session_state.username}</strong>
                <span>Pengguna aktif</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        menus = [
            ("home", "⌂  Beranda"),
            ("currency", "⇄  Mata uang"),
            ("weight", "⚖  Berat"),
            ("temperature", "🌡  Suhu"),
            ("history", "◷  Riwayat"),
        ]
        for key, label in menus:
            cls = "nav-active" if st.session_state.page == key else ""
            st.markdown(f'<div class="{cls}">', unsafe_allow_html=True)
            if st.button(label, key=f"nav_{key}", width="stretch"):
                st.session_state.page = key
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<br><br>", unsafe_allow_html=True)
        if st.button("↪  Keluar", width="stretch"):
            st.session_state.logged_in = False
            st.session_state.page = "login"
            st.rerun()


def render_home():
    st.markdown(
        f"""
        <div class="hero-banner">
            <h1>Halo, {st.session_state.username}!</h1>
            <p>Konversi mata uang, berat, dan suhu dalam hitungan detik.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    c1, c2, c3 = st.columns(3, gap="medium")
    with c1:
        st.markdown(
            f"""
            <div class="white-card">
                <h3>⇄ Mata Uang</h3>
                <p>Rupiah ke Dollar AS dan sebaliknya dengan kurs fleksibel.</p>
                <span class="badge-info">1 USD = Rp {format_id(st.session_state.kurs_usd, 0)}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Buka Mata Uang", key="go_curr", width="stretch"):
            st.session_state.page = "currency"
            st.rerun()

    with c2:
        st.markdown(
            """
            <div class="white-card">
                <h3>⚖ Berat</h3>
                <p>Ubah Kilogram ke Gram atau Gram ke Kilogram secara instan.</p>
                <span class="badge-info">1 Kg = 1.000 Gram</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Buka Berat", key="go_weight", width="stretch"):
            st.session_state.page = "weight"
            st.rerun()

    with c3:
        st.markdown(
            """
            <div class="white-card">
                <h3>🌡 Suhu</h3>
                <p>Ubah Celcius ke Fahrenheit atau Fahrenheit ke Celcius.</p>
                <span class="badge-info">0°C = 32°F</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Buka Suhu", key="go_temp", width="stretch"):
            st.session_state.page = "temperature"
            st.rerun()

    st.write("")
    st.subheader("Aktivitas terakhir")
    if st.session_state.history:
        df = pd.DataFrame(st.session_state.history[:5])
        st.dataframe(df, width="stretch", hide_index=True)
    else:
        st.info("Belum ada riwayat konversi. Coba lakukan konversi dan tekan **Simpan ke riwayat**.")


def render_currency():
    st.title("Konversi Mata Uang")
    st.caption("Rupiah (IDR) ke Dollar Amerika (USD), dan sebaliknya.")

    col_l, col_r = st.columns([1.2, 1], gap="large")
    with col_l:
        arah = st.radio(
            "Arah Konversi",
            ["Rupiah → Dollar", "Dollar → Rupiah"],
            horizontal=True,
        )
        kurs = st.number_input(
            "Kurs (Rp per 1 USD)",
            min_value=1.0,
            key="kurs_usd",
            step=100.0,
        )

        if arah == "Rupiah → Dollar":
            jumlah = st.number_input("Jumlah (Rp)", min_value=0.0, key="idr_input", step=10000.0)
            st.caption("Preset cepat:")
            p1, p2, p3 = st.columns(3)
            p1.button(
                "Rp 50.000",
                key="preset_idr_50k",
                width="stretch",
                on_click=set_state_value,
                args=("idr_input", 50000.0),
            )
            p2.button(
                "Rp 100.000",
                key="preset_idr_100k",
                width="stretch",
                on_click=set_state_value,
                args=("idr_input", 100000.0),
            )
            p3.button(
                "Rp 1.000.000",
                key="preset_idr_1m",
                width="stretch",
                on_click=set_state_value,
                args=("idr_input", 1000000.0),
            )

            hasil = idr_to_usd(jumlah, kurs)
            hasil_str = f"$ {format_id(hasil, 2)}"
            input_str = f"Rp {format_id(jumlah, 0)}"
            rumus_str = f"{input_str} ÷ {format_id(kurs, 0)} = {hasil_str}"
        else:
            jumlah = st.number_input("Jumlah (USD)", min_value=0.0, key="usd_input", step=1.0)
            st.caption("Preset cepat:")
            p1, p2, p3 = st.columns(3)
            p1.button(
                "$ 1",
                key="preset_usd_1",
                width="stretch",
                on_click=set_state_value,
                args=("usd_input", 1.0),
            )
            p2.button(
                "$ 10",
                key="preset_usd_10",
                width="stretch",
                on_click=set_state_value,
                args=("usd_input", 10.0),
            )
            p3.button(
                "$ 100",
                key="preset_usd_100",
                width="stretch",
                on_click=set_state_value,
                args=("usd_input", 100.0),
            )

            hasil = usd_to_idr(jumlah, kurs)
            hasil_str = f"Rp {format_id(hasil, 0)}"
            input_str = f"$ {format_id(jumlah, 2)}"
            rumus_str = f"{input_str} × {format_id(kurs, 0)} = {hasil_str}"

    with col_r:
        st.markdown(
            f"""
            <div class="result-card">
                <div class="result-label">Hasil Konversi</div>
                <div class="result-value">{hasil_str}</div>
                <div class="result-formula">{rumus_str}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("💾 Simpan ke riwayat", type="primary", width="stretch", key="save_curr"):
            add_history("Mata Uang", input_str, hasil_str)
            st.success("Disimpan ke riwayat!")


def render_weight():
    st.title("Konversi Berat")
    st.caption("Kilogram (Kg) ke Gram (g), dan sebaliknya.")

    col_l, col_r = st.columns([1.2, 1], gap="large")
    with col_l:
        arah = st.radio(
            "Arah Konversi",
            ["Kg → Gram", "Gram → Kg"],
            horizontal=True,
        )
        if arah == "Kg → Gram":
            jumlah = st.number_input("Jumlah (Kg)", min_value=0.0, key="kg_input", step=0.5)
            st.caption("Preset cepat:")
            p1, p2, p3, p4 = st.columns(4)
            for col, val in zip((p1, p2, p3, p4), (0.5, 1.0, 2.5, 10.0)):
                label = f"{format_id(val, 1 if val % 1 else 0)} Kg"
                col.button(
                    label,
                    key=f"preset_kg_{val}",
                    width="stretch",
                    on_click=set_state_value,
                    args=("kg_input", val),
                )

            hasil = kg_to_gram(jumlah)
            input_str = f"{format_id(jumlah, 2)} Kg"
            hasil_str = f"{format_id(hasil, 2)} g"
            rumus_str = f"{input_str} × 1.000 = {hasil_str}"
        else:
            jumlah = st.number_input("Jumlah (Gram)", min_value=0.0, key="gram_input", step=100.0)
            st.caption("Preset cepat:")
            p1, p2, p3 = st.columns(3)
            for col, val in zip((p1, p2, p3), (250.0, 500.0, 1000.0)):
                label = f"{format_id(val, 0)} g"
                col.button(
                    label,
                    key=f"preset_gram_{val}",
                    width="stretch",
                    on_click=set_state_value,
                    args=("gram_input", val),
                )

            hasil = gram_to_kg(jumlah)
            input_str = f"{format_id(jumlah, 0)} g"
            hasil_str = f"{format_id(hasil, 3)} Kg"
            rumus_str = f"{input_str} ÷ 1.000 = {hasil_str}"

    with col_r:
        st.markdown(
            f"""
            <div class="result-card">
                <div class="result-label">Hasil Konversi</div>
                <div class="result-value">{hasil_str}</div>
                <div class="result-formula">{rumus_str}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("💾 Simpan ke riwayat", type="primary", width="stretch", key="save_weight"):
            add_history("Berat", input_str, hasil_str)
            st.success("Disimpan ke riwayat!")

        st.markdown("<br>", unsafe_allow_html=True)
        st.caption("Tabel referensi cepat")
        st.table(
            pd.DataFrame(
                [
                    {"Kilogram": "0,5 Kg", "Gram": "500 g"},
                    {"Kilogram": "1 Kg", "Gram": "1.000 g"},
                    {"Kilogram": "5 Kg", "Gram": "5.000 g"},
                ]
            )
        )


def render_temperature():
    st.title("Konversi Suhu")
    st.caption("Celcius (°C) ke Fahrenheit (°F), dan sebaliknya.")

    col_l, col_r = st.columns([1.2, 1], gap="large")
    with col_l:
        arah = st.radio(
            "Arah Konversi",
            ["Celcius → Fahrenheit", "Fahrenheit → Celcius"],
            horizontal=True,
        )
        if arah == "Celcius → Fahrenheit":
            suhu_c = st.number_input("Suhu (°C)", key="c_input", step=1.0)
            hasil = c_to_f(suhu_c)
            input_str = f"{format_id(suhu_c, 1)} °C"
            hasil_str = f"{format_id(hasil, 1)} °F"
            rumus_str = f"({format_id(suhu_c, 1)} × 9/5) + 32 = {hasil_str}"
        else:
            suhu_f = st.number_input("Suhu (°F)", key="f_input", step=1.0)
            suhu_c = f_to_c(suhu_f)
            input_str = f"{format_id(suhu_f, 1)} °F"
            hasil_str = f"{format_id(suhu_c, 1)} °C"
            rumus_str = f"({format_id(suhu_f, 1)} - 32) × 5/9 = {hasil_str}"

        status_text, status_cls = get_water_state(suhu_c)

    with col_r:
        st.markdown(
            f"""
            <div class="result-card">
                <div class="result-label">Hasil Konversi</div>
                <div class="result-value">{hasil_str}</div>
                <div class="result-formula">{rumus_str}</div>
            </div>
            <div class="state-pill {status_cls}">{status_text}</div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("💾 Simpan ke riwayat", type="primary", width="stretch", key="save_temp"):
            add_history("Suhu", input_str, hasil_str)
            st.success("Disimpan ke riwayat!")

        st.markdown("<br>", unsafe_allow_html=True)
        st.caption("Titik penting")
        st.table(
            pd.DataFrame(
                [
                    {"Keterangan": "Air membeku", "Nilai": "0°C = 32°F"},
                    {"Keterangan": "Suhu tubuh normal", "Nilai": "37°C = 98,6°F"},
                    {"Keterangan": "Air mendidih", "Nilai": "100°C = 212°F"},
                ]
            )
        )


def render_history():
    h_col, b_col = st.columns([3, 1])
    with h_col:
        st.title("Riwayat Konversi")
        st.caption("Daftar konversi yang Anda simpan pada sesi ini.")
    with b_col:
        st.write("")
        if st.button("🗑 Hapus semua riwayat", width="stretch"):
            st.session_state.history = []
            st.rerun()

    data = st.session_state.history
    m1, m2, m3 = st.columns(3)
    m1.metric("Mata Uang", sum(1 for r in data if r["KATEGORI"] == "Mata Uang"))
    m2.metric("Berat", sum(1 for r in data if r["KATEGORI"] == "Berat"))
    m3.metric("Suhu", sum(1 for r in data if r["KATEGORI"] == "Suhu"))

    kategori_filter = st.radio(
        "Filter kategori",
        ["Semua", "Mata Uang", "Berat", "Suhu"],
        horizontal=True,
    )
    filtered = data if kategori_filter == "Semua" else [r for r in data if r["KATEGORI"] == kategori_filter]

    if filtered:
        st.dataframe(pd.DataFrame(filtered), width="stretch", hide_index=True)
    else:
        st.info("Belum ada data pada kategori ini.")


if not st.session_state.logged_in and st.session_state.page not in ("splash", "login"):
    st.session_state.page = "login"

if st.session_state.page == "splash":
    render_splash()
elif st.session_state.page == "login":
    render_login()
else:
    render_sidebar()
    if st.session_state.page == "home":
        render_home()
    elif st.session_state.page == "currency":
        render_currency()
    elif st.session_state.page == "weight":
        render_weight()
    elif st.session_state.page == "temperature":
        render_temperature()
    elif st.session_state.page == "history":
        render_history()