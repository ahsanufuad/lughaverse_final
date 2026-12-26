"""Guru hanya boleh mengatur ulang kata sandi siswa di kelasnya sendiri."""

from types import SimpleNamespace

import pytest

from views import guru


class _Q:
    def __init__(self, data, log, table):
        self._data, self._log, self._table = data, log, table

    def __getattr__(self, name):
        return lambda *a, **k: self

    def execute(self):
        return SimpleNamespace(data=self._data.get(self._table, []))


def _pasang(monkeypatch, data):
    log = []
    admin = SimpleNamespace(update_user_by_id=lambda uid, v: log.append((uid, v)))
    monkeypatch.setattr(guru, "user_client", lambda: SimpleNamespace(table=lambda t: _Q(data, log, t)))
    monkeypatch.setattr(guru, "service_client", lambda: SimpleNamespace(
        table=lambda t: _Q(data, log, t), auth=SimpleNamespace(admin=admin)))
    return log


GURU = {"id": "g1", "role": "guru"}
ADA = {"classes": [{"id": 1}], "class_members": [{"student_id": "s1"}], "profiles": [{"role": "siswa"}]}


def test_berhasil_untuk_siswa_di_kelas_sendiri(monkeypatch):
    log = _pasang(monkeypatch, ADA)
    assert guru.reset_sandi_siswa(GURU, 1, "s1", "rahasia123") is None
    assert log == [("s1", {"password": "rahasia123"})]


@pytest.mark.parametrize("data, guru_profile, pw", [
    ({**ADA, "classes": []}, GURU, "rahasia123"),                       # kelas bukan milik guru ini
    ({**ADA, "class_members": []}, GURU, "rahasia123"),                 # siswa bukan anggota kelas
    ({**ADA, "profiles": [{"role": "admin"}]}, GURU, "rahasia123"),     # target bukan siswa
    (ADA, {"id": "s9", "role": "siswa"}, "rahasia123"),                 # pemanggil bukan guru
    (ADA, None, "rahasia123"),
    (ADA, GURU, "pendek"),                                              # sandi terlalu pendek
])
def test_ditolak(monkeypatch, data, guru_profile, pw):
    log = _pasang(monkeypatch, data)
    assert guru.reset_sandi_siswa(guru_profile, 1, "s1", pw)
    assert log == []
