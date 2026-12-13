"""Tes regresi revisi materi P3 (tanpa koneksi database, audio, atau Groq)."""

from collections import Counter
from pathlib import Path

from lughaverse.content import load_world
from lughaverse.grading import grade_question


ROOT = Path(__file__).resolve().parent.parent


def _soal(world_id, activity_id, qid):
    world = load_world(world_id)
    activity = next(a for a in world["latihan"] if a["id"] == activity_id)
    return next(q for q in activity["soal"] if q["id"] == qid)


def test_world01_susun_q3_accepts_both_valid_orders():
    q = _soal(1, "w01-kitabah-02", "q3")
    assert len(q["jawaban"]) == 2
    for answer in q["jawaban"]:
        assert Counter(answer.split()) == Counter(q["kata"])
        assert grade_question(q, answer.split()) == 1.0
    assert grade_question(q, list(reversed(q["jawaban"][0].split()))) == 0.0


def test_world04_yaqut_q5_question_matches_choices():
    q = _soal(4, "w04-qiraah-02", "q5")
    assert q["pertanyaan"].startswith("كَيْفَ ")
    assert q["jawaban"] == 0
    assert len(q["pilihan"]) == 4
    assert q["pilihan"][0] == "رَأَى أَخَاهُ الْكَبِيْرَ يَكْتُبُ فِي اللَّوْحَةِ"
    assert all(choice.startswith(("رَأَى ", "تَعَلَّمَ ")) for choice in q["pilihan"])


def test_world06_mandi_vocab_unchanged_without_obsolete_note():
    world = load_world(6)
    words = [x["ar"] for material in world["materi"] if material.get("jenis") == "mufradat"
             for x in material["kata"]]
    assert "أَغْتَسِلُ فِي الْحَمَّامِ" in words
    checklist = (ROOT / "docs" / "daftar-cek-guru.md").read_text(encoding="utf-8")
    source = (ROOT / "content" / "world06.yaml").read_text(encoding="utf-8")
    generator = (ROOT / "scripts" / "buat_daftar_cek.py").read_text(encoding="utf-8")
    assert "World 06, kosakata:" not in checklist
    assert "World 06, kosakata:" not in generator
    assert 'Kosakata "أَغْتَسِلُ فِي الْحَمَّامِ"' not in source


def test_daftar_cek_reflects_both_revisions():
    checklist = (ROOT / "docs" / "daftar-cek-guru.md").read_text(encoding="utf-8")
    q1 = _soal(1, "w01-kitabah-02", "q3")
    q4 = _soal(4, "w04-qiraah-02", "q5")
    assert all(f"**{answer}**" in checklist for answer in q1["jawaban"])
    assert q4["pertanyaan"] in checklist
    assert all(choice in checklist for choice in q4["pilihan"])
