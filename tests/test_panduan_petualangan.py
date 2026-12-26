"""Uji konten pedagogis dan rendering dasar panduan (tanpa API, login, dan database)."""

from contextlib import contextmanager

from lughaverse.panduan_petualangan import (
    CONTOH_KALAM,
    LANGKAH_BELAJAR,
    ada_contoh_kalam,
    tampilkan_contoh_kalam,
    tampilkan_contoh_satu_kalimat,
    tampilkan_panduan_beranda,
)

EXPECTED = {f"w0{i}-kalam-01" for i in range(1, 7)}


def test_semua_world_tercakup():
    assert set(CONTOH_KALAM) == EXPECTED
    assert all(len(contoh.kalimat) == 6 for contoh in CONTOH_KALAM.values())


def test_teks_arab_dan_arahan_ada():
    for contoh in CONTOH_KALAM.values():
        assert contoh.tema.strip() and contoh.arahan.strip()
        assert all(any("\u0600" <= c <= "\u06ff" for c in s) for s in contoh.kalimat)
        assert all(s.strip().endswith(".") for s in contoh.kalimat)


def test_panduan_tepat_empat_langkah():
    assert [judul for judul, _ in LANGKAH_BELAJAR] == [
        "Pilih World", "Pelajari Materi", "Kerjakan Latihan", "Lihat Hasil"
    ]


class SessionState(dict):
    def __setattr__(self, name, value):
        self[name] = value


class FakeStreamlit:
    def __init__(self):
        self.events = []
        self.session_state = SessionState()
        self.clicked = False

    def button(self, label, **kwargs):
        self.events.append(("button", label, kwargs))
        return self.clicked

    @contextmanager
    def expander(self, label, expanded=False):
        self.events.append(("expander", label, expanded))
        yield

    def caption(self, text):
        self.events.append(("caption", text))

    def markdown(self, text):
        self.events.append(("markdown", text))

    def info(self, text):
        self.events.append(("info", text))


class FakeUi:
    def __init__(self):
        self.events = []

    def arabic(self, text, size):
        self.events.append((text, size))


def test_render_semua_contoh_tanpa_api():
    for identitas in EXPECTED:
        st = FakeStreamlit()
        ui = FakeUi()
        tampilkan_contoh_kalam(st, ui, identitas)
        assert len(ui.events) == 6
        assert "sebelum merekam" in st.events[0][1]


def test_unknown_activity_fails_open_gracefully():
    st, ui = FakeStreamlit(), FakeUi()
    tampilkan_contoh_kalam(st, ui, "other-kalam-01")
    assert not st.events and not ui.events


def test_panduan_dapat_dibuka_tanpa_mutasi():
    st = FakeStreamlit()
    tampilkan_panduan_beranda(st)
    assert st.events[0][0] == "button"
    assert st.events[0][2]["type"] == "primary"
    assert not st.session_state
    assert not any(e[0] == "markdown" for e in st.events)
    st.clicked = True
    tampilkan_panduan_beranda(st)
    assert len([e for e in st.events if e[0] == "markdown"]) == 4
    assert "minimal 75" in " ".join(str(e[1]) for e in st.events)

    assert st.session_state["lv_panduan_open"] is True
    st.events.clear()
    tampilkan_panduan_beranda(st)
    assert st.session_state["lv_panduan_open"] is False
    assert not any(e[0] == "markdown" for e in st.events)


def test_tahap_satu_hanya_kalimat_pertama():
    for identitas, contoh in CONTOH_KALAM.items():
        st, ui = FakeStreamlit(), FakeUi()
        tampilkan_contoh_satu_kalimat(st, ui, identitas)
        assert ui.events == [(contoh.kalimat[0], "1.35rem")]
        assert "satu kalimat" in st.events[0][1]
        assert not any(e[0] == "button" for e in st.events)


def test_tahap_satu_aman_untuk_tugas_tanpa_contoh():
    st, ui = FakeStreamlit(), FakeUi()
    tampilkan_contoh_satu_kalimat(st, ui, "other-kalam-01")
    assert not st.events and not ui.events
    assert not ada_contoh_kalam("other-kalam-01")
    assert all(ada_contoh_kalam(i) for i in EXPECTED)


def test_tahap_dua_menampilkan_tiga_kalimat_pertama():
    for identitas, contoh in CONTOH_KALAM.items():
        st, ui = FakeStreamlit(), FakeUi()
        tampilkan_contoh_satu_kalimat(st, ui, identitas, jumlah=3)
        assert ui.events == [(k, "1.35rem") for k in contoh.kalimat[:3]]
        assert not any(e[0] == "button" for e in st.events)
