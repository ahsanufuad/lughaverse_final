"""Panduan belajar dan contoh kalām Lughaverse Academy.

Tambahan UI saja: tidak membaca/menulis DB, tidak menyentuh nilai, XP, API AI,
atau alur autentikasi. Contoh dibuat sebagai scaffolding editorial, bukan
kutipan verbatim Buku Kemenag 2025; tetap wajib diperiksa ahli materi.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ContohKalam:
    tema: str
    kalimat: tuple[str, ...]
    arahan: str


CONTOH_KALAM: dict[str, ContohKalam] = {
    "w01-kalam-01": ContohKalam(
        tema="Perkenalan diri",
        kalimat=(
            "السَّلَامُ عَلَيْكُمْ.",
            "اِسْمِي أَحْمَدُ.",
            "أَنَا مِنْ يُوجْيَاكَرْتَا.",
            "عُنْوَانِي شَارِعُ مَالِيُوبُورُو.",
            "أَنَا مُتَخَرِّجٌ مِنَ الْمَدْرَسَةِ الْمُتَوَسِّطَةِ الْإِسْلَامِيَّةِ.",
            "أَسْكُنُ الْآنَ فِي مَدِينَةِ يُوجْيَاكَرْتَا.",
        ),
        arahan="Ganti nama, kota asal, alamat, sekolah asal, dan tempat tinggal dengan data dirimu sendiri. Sesuaikan bentuk mudzakkar atau muannats bila perlu.",
    ),
    "w02-kalam-01": ContohKalam(
        tema="Keluargaku",
        kalimat=(
            "هٰذِهِ أُسْرَتِي.",
            "هٰذَا أَبِي وَاسْمُهُ عَلِيٌّ.",
            "أَبِي مُدَرِّسٌ.",
            "هٰذِهِ أُمِّي وَاسْمُهَا فَاطِمَةُ.",
            "أُمِّي طَبِيبَةٌ.",
            "لِي أُخْتٌ صَغِيرَةٌ.",
        ),
        arahan="Ceritakan keluargamu sendiri. Ubah anggota keluarga, nama, pekerjaan, dan sifat sesuai kenyataan.",
    ),
    "w03-kalam-01": ContohKalam(
        tema="Sekolah dan kelasku",
        kalimat=(
            "أَدْرُسُ فِي مَدْرَسَةِ النُّورِ.",
            "أَنَا طَالِبٌ فِي الصَّفِّ الْعَاشِرِ.",
            "فِي فَصْلِي ثَلَاثُونَ طَالِبًا.",
            "فِي فَصْلِي سَبُّورَةٌ وَمَكَاتِبُ.",
            "فِي مَدْرَسَتِي مَكْتَبَةٌ وَمَلْعَبٌ.",
            "أُحِبُّ دَرْسَ اللُّغَةِ الْعَرَبِيَّةِ.",
        ),
        arahan="Sesuaikan nama sekolah, kelas, jumlah siswa, fasilitas, dan pelajaran favoritmu. Bentuk طَالِبٌ adalah contoh untuk siswa laki-laki; siswi dapat memakai طَالِبَةٌ.",
    ),
    "w04-kalam-01": ContohKalam(
        tema="Hobiku",
        kalimat=(
            "هِوَايَتِي كُرَةُ الْقَدَمِ.",
            "أُفَضِّلُ هٰذِهِ الْهِوَايَةَ.",
            "أُمَارِسُ كُرَةَ الْقَدَمِ بَعْدَ الدِّرَاسَةِ.",
            "أَلْعَبُ فِي الْمَلْعَبِ.",
            "أَشْتَرِكُ فِي جَمْعِيَّةِ كُرَةِ الْقَدَمِ.",
            "هٰذِهِ الْهِوَايَةُ مُفِيدَةٌ لِصِحَّتِي.",
        ),
        arahan="Gunakan hobimu sendiri, waktu dan tempat melakukannya, serta manfaat yang kamu rasakan.",
    ),
    "w05-kalam-01": ContohKalam(
        tema="Cita-cita profesi",
        kalimat=(
            "أُرِيدُ أَنْ أَكُونَ طَبِيبًا.",
            "الطَّبِيبُ يَعْمَلُ فِي الْمُسْتَشْفَى.",
            "هُوَ يُعَالِجُ الْمَرْضَى.",
            "أُحِبُّ هٰذِهِ الْمِهْنَةَ لِأَنَّهَا تُسَاعِدُ النَّاسَ.",
            "أَدْرُسُ الْعُلُومَ بِجِدٍّ.",
            "أَرْجُو أَنْ أُحَقِّقَ حُلْمِي.",
        ),
        arahan="Ganti profesi, tempat kerja, tugas, alasan, dan usaha meraih cita-cita sesuai pilihanmu. Sesuaikan bentuk profesi untuk penutur laki-laki/perempuan.",
    ),
    "w06-kalam-01": ContohKalam(
        tema="Kegiatan sehari-hari",
        kalimat=(
            "أَسْتَيْقِظُ فِي السَّاعَةِ الْخَامِسَةِ صَبَاحًا.",
            "أُصَلِّي الصُّبْحَ.",
            "أَتَنَاوَلُ الْفُطُورَ فِي السَّاعَةِ السَّادِسَةِ.",
            "أَذْهَبُ إِلَى الْمَدْرَسَةِ فِي السَّاعَةِ السَّابِعَةِ.",
            "أُذَاكِرُ دُرُوسِي مَسَاءً.",
            "أَنَامُ فِي السَّاعَةِ الْعَاشِرَةِ لَيْلًا.",
        ),
        arahan="Ceritakan kegiatanmu dari pagi sampai malam; sesuaikan aktivitas dan waktunya.",
    ),
}


LANGKAH_BELAJAR: tuple[tuple[str, str], ...] = (
    ("Pilih World", "Buka Peta World dan masuk ke tema yang sudah terbuka."),
    ("Pelajari Materi", "Baca mufradat, hiwār, dan tarākīb. Putar media pembelajaran bila tersedia."),
    ("Kerjakan Latihan", "Latih istimā’, kalām, qirā’ah, dan kitābah sesuai petunjuk tiap aktivitas."),
    ("Lihat Hasil", "Periksa pembahasan, skor, XP, Dinar, dan riwayat belajar di Jurnal."),
)


def tampilkan_contoh_kalam(st, ui, activity_id: str) -> None:
    """Tampilkan contoh di atas mikrofon, tanpa mengubah tugas atau penilaian."""
    contoh = CONTOH_KALAM.get(activity_id)
    if contoh is None:
        return  # Aman jika suatu hari ada tugas kalām baru tanpa contoh.
    with st.expander("Contoh kalām — pelajari sebelum merekam", expanded=False):
        st.caption(f"Contoh {contoh.tema.lower()} (6 kalimat); bukan jawaban yang harus disalin.")
        for i, teks in enumerate(contoh.kalimat, start=1):
            st.markdown(f"**{i}.**")
            ui.arabic(teks, size="1.35rem")
        st.info(contoh.arahan)
        st.caption("Contoh ini disusun sebagai pendamping pembelajaran dan perlu ditelaah ahli materi.")


def ada_contoh_kalam(activity_id: str) -> bool:
    return activity_id in CONTOH_KALAM


def tampilkan_contoh_satu_kalimat(st, ui, activity_id: str, jumlah: int = 1) -> None:
    """Tahap pemanasan: hanya `jumlah` kalimat pertama; tidak merekam dan tidak menilai."""
    contoh = CONTOH_KALAM.get(activity_id)
    if contoh is None:
        return
    jumlah = max(1, min(jumlah, len(contoh.kalimat)))
    judul = "satu kalimat" if jumlah == 1 else f"{jumlah} kalimat"
    with st.expander(f"Contoh kalām — mulai dari {judul}", expanded=True):
        if jumlah == 1:
            st.caption(f"Contoh {contoh.tema.lower()}; ucapkan dulu satu kalimat ini dengan suara keras.")
        else:
            st.caption(f"Contoh {contoh.tema.lower()}; ucapkan {jumlah} kalimat ini berurutan dengan suara keras.")
        for i, teks in enumerate(contoh.kalimat[:jumlah], start=1):
            if jumlah > 1:
                st.markdown(f"**{i}.**")
            ui.arabic(teks, size="1.35rem")
        st.caption("Pemanasan ini tidak direkam dan tidak dinilai.")


def tampilkan_panduan_beranda(st) -> None:
    """Panduan opsional satu panel; tidak menambah halaman atau menyimpan data."""
    if st.button("Panduan Petualangan — Cara Belajar", type="primary", width="stretch", key="lv_panduan_toggle"):
        st.session_state.lv_panduan_open = not st.session_state.get("lv_panduan_open", False)
    if st.session_state.get("lv_panduan_open", False):
        for nomor, (judul, uraian) in enumerate(LANGKAH_BELAJAR, start=1):
            st.markdown(f"**{nomor}. {judul}** — {uraian}")
        st.info(
            "World berikutnya terbuka jika rata-rata skor terbaik seluruh latihan "
            "wajib di World sebelumnya mencapai minimal 75. "
            "Latihan yang belum dikerjakan dihitung 0."
        )
        st.caption(
            "Mini-game Harian bersifat opsional untuk pengayaan. "
            "XP, Dinar, Level, dan Streak memotivasi belajar; bukan nilai akademik."
        )
