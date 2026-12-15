import json

import pytest

import run


@pytest.mark.parametrize("encoding", ["utf-8", "utf-8-sig", "utf-16", "utf-16-be"])
def test_gen_data_with_team_encoding(tmp_path, monkeypatch, encoding):
    data = " NguyenThuyLam\n".encode(encoding)
    if encoding == "utf-16-be":
        data = b"\xfe\xff" + data
    (tmp_path / "TEAM.txt").write_bytes(data)
    monkeypatch.setattr(run, "LAB", tmp_path)
    monkeypatch.setattr(run, "SLICE", tmp_path / "data" / "my_slice")

    assert run.main(["gen-data"]) == 0

    manifest = json.loads((run.SLICE / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["team"] == "NGUYENTHUYLAM"
    assert manifest["n_cases"] == 40


def test_missing_team_file(tmp_path, monkeypatch):
    monkeypatch.setattr(run, "LAB", tmp_path)
    assert run.read_team() == ""
