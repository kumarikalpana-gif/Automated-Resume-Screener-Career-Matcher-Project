from pathlib import Path

import pytest

from app.storage import local_storage


def test_save_resume_creates_file(tmp_path, monkeypatch):
    monkeypatch.setattr(
        local_storage,
        "STORAGE_DIRECTORY",
        tmp_path
    )

    file_bytes = b"sample resume content"

    storage_key = local_storage.save_resume(
        file_bytes,
        ".pdf"
    )

    filename = storage_key.split("/")[-1]
    saved_file = tmp_path / filename

    assert saved_file.exists()
    assert saved_file.read_bytes() == file_bytes
    assert storage_key.startswith("resumes/")


def test_save_resume_generates_unique_filenames(tmp_path, monkeypatch):
    monkeypatch.setattr(
        local_storage,
        "STORAGE_DIRECTORY",
        tmp_path
    )

    first_key = local_storage.save_resume(b"resume one", ".pdf")
    second_key = local_storage.save_resume(b"resume two", ".pdf")

    assert first_key != second_key


def test_save_resume_rejects_empty_content():
    with pytest.raises(ValueError):
        local_storage.save_resume(b"", ".pdf")


def test_save_resume_rejects_unsupported_extension():
    with pytest.raises(ValueError):
        local_storage.save_resume(b"sample content", ".txt")



def test_delete_resume_removes_file(tmp_path, monkeypatch):
    monkeypatch.setattr(
        local_storage,
        "STORAGE_DIRECTORY",
        tmp_path
    )

    storage_key = local_storage.save_resume(
        b"sample resume",
        ".pdf"
    )

    filename = storage_key.split("/")[-1]

    local_storage.delete_resume(storage_key)

    assert not (tmp_path / filename).exists()


def test_delete_resume_rejects_invalid_storage_key():
    with pytest.raises(ValueError):
        local_storage.delete_resume("../secret.pdf")


def test_delete_resume_handles_missing_file(tmp_path, monkeypatch):
    monkeypatch.setattr(
        local_storage,
        "STORAGE_DIRECTORY",
        tmp_path
    )

    local_storage.delete_resume("resumes/missing.pdf")

    assert not (tmp_path / "missing.pdf").exists()