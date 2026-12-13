"""Pratinjau visual TERISOLASI untuk Draft PR #3 Lughaverse Academy.

Entrypoint terpisah dari app.py. Tidak memanggil Supabase, Groq, autentikasi,
atau menyimpan progres. Menggunakan fungsi tampilan Beranda/kalām asli dengan
profil tiruan dan mengganti fungsi berisiko dengan stub lokal khusus proses QA.

Pakai hanya sebagai halaman uji sementara; hapus file dari branch sebelum merge.
"""

import streamlit as st

st.set_page_config(
    page_title="QA Visual Lughaverse — PR #3",
    page_icon=":material/fact_check:",
    layout="wide",
)

from lughaverse import gamification as g, ui  # noqa: E402
from lughaverse.content import load_world, load_worlds  # noqa: E402
from views import kalam, siswa  # noqa: E402


# Seluruh data di bawah FIKTIF; jangan gunakan akun/rekaman siswa asli.
DEMO_PROFILE = {
    "id": "qa-synthetic-student-not-a-real-uid",
    "full_name": "Siswa Contoh",
    "role": "siswa",
    "character": "hasan",
    "xp": 180,
    "dinar": 18,
    "current_streak": 2,
    "last_active_date": g.today_wib().isoformat(),
}


def _blokir_navigasi(nama: str, **_kwargs) -> None:
    """Mencegah tombol Beranda membuka halaman asli yang butuh login."""
    st.info(f"Mode QA: tombol menuju '{nama}' sengaja dinonaktifkan di preview.")


def pratinjau_beranda() -> None:
    """Panggil BERANDA ASLI, hanya sumber profil/progres diganti data sintetis."""
    siswa.current_profile = lambda: dict(DEMO_PROFILE)
    siswa.world_status_map = lambda _student_id: (
        {w["id"]: ("terbuka" if w["id"] == 1 else "terkunci") for w in load_worlds()},
        {},
    )
    siswa.nav.go = _blokir_navigasi
    siswa.beranda()


def pratinjau_kalam(world_id: int) -> None:
    """Panggil RENDER KALAM ASLI dengan input audio & layanan eksternal nonaktif."""
    world = load_world(world_id)
    if not world:
        st.error("World tidak ditemukan dalam materi.")
        return
    activity = next((a for a in world.get("latihan", []) if a.get("maharah") == "kalam"), None)
    if not activity:
        st.error("Aktivitas kalām tidak ditemukan dalam World ini.")
        return

    kalam.current_profile = lambda: dict(DEMO_PROFILE)
    kalam.kalam_ai.groq_ready = lambda: True  # hanya untuk tampilan; AI tidak dipanggil
    kalam._show_history = lambda *_args: None  # tidak mengakses tabel/rekaman
    kalam._previous_best = lambda *_args: None  # tidak mengakses tabel nilai
    kalam._submit_recording = lambda *_args: st.error("Pengiriman dinonaktifkan di preview.")

    # Tampilkan widget yang sama dengan layar asli, tetapi MIKROFON NONAKTIF.
    # Ini sekaligus mencegah tombol pengiriman/penilaian muncul.
    audio_input_asli = st.audio_input

    def mikrofon_nonaktif(*args, **kwargs):
        return audio_input_asli(*args, **{**kwargs, "disabled": True})

    st.audio_input = mikrofon_nonaktif
    try:
        ui.page_header(
            f"Kalām World {world_id:02d}",
            f"{world.get('judul_id', '')} — layar pembelajaran asli; rekaman dan AI nonaktif",
            icon_name="mic",
            eyebrow="QA VISUAL — DATA TIRUAN",
        )
        st.caption(f"Aktivitas: {activity['id']} · {activity['judul']}")
        kalam.render(activity, world_id)
    finally:
        st.audio_input = audio_input_asli


ui.setup()  # CSS Academy emerald–ivory–gold dari kode aplikasi utama
st.warning(
    "**PRATINJAU QA — BUKAN APLIKASI SISWA.** Semua profil dan progres bersifat tiruan. "
    "Tidak ada login, Supabase, AI, atau penyimpanan rekaman. Jangan masukkan data pribadi."
)

with st.sidebar:
    st.markdown("### QA Visual PR #3")
    halaman = st.radio("Layar yang diperiksa", ["Beranda siswa", "Kalām 6 World"])
    world_id = st.selectbox("Pilih World kalām", list(range(1, 7)),
                            format_func=lambda value: f"World {value:02d}",
                            disabled=(halaman != "Kalām 6 World"))
    st.divider()
    st.caption("Sumber: branch feature/final-kalam-panduan-20261213")
    st.caption("Entrypoint: qa_visual_preview.py (bukan app.py)")
    st.caption("Uji visual saja; tidak menguji login, penilaian AI, penyimpanan, atau integrasi database.")

if halaman == "Beranda siswa":
    pratinjau_beranda()
else:
    pratinjau_kalam(world_id)
