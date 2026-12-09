import os
os.environ["MOCK_AI"] = "true"
os.environ["DATABASE_URL"] = "sqlite:////tmp/github-security-audit-20261209/speak-security.db"
os.environ["LOCAL_DATA_DIR"] = "/tmp/github-security-audit-20261209/speak-data"
from fastapi.testclient import TestClient
from app.main import app


def test_local_recordings_are_owned_and_playable():
    with TestClient(app) as a, TestClient(app) as b:
        response = a.post("/api/upload-audio",
            files={"audio": ("sample.wav", b"offline-wav", "audio/wav")},
            data={"duration_ms": 1000, "rms": 0})
        assert response.status_code == 200
        data = response.json()
        assert data["url"].startswith("/api/audio/local:recordings/")
        assert a.get(data["url"]).content == b"offline-wav"
        assert b.get(data["url"]).status_code == 404
        assert b.post("/api/asr", json={"audio_key": data["audio_key"],
            "duration_ms": 1000}).status_code == 404
        assert a.get("/audio/" + data["url"].rsplit("/", 1)[-1]).status_code == 404


def test_local_audio_rejects_traversal():
    from app.skills.tos_skill import resolve_audio
    import pytest
    with pytest.raises(ValueError):
        resolve_audio("local:recordings/1/../../private.wav")
