"""Minimal API smoke tests.

These hit the real Supabase client, so they require SUPABASE_URL/SUPABASE_KEY
to be set and the `cases` table to be seeded. Kept intentionally small for
week 1 — expand with mocking once the API surface stabilizes.
"""
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}


def test_index_page_loads():
    res = client.get("/")
    assert res.status_code == 200
    assert "First Case" in res.text


def test_random_case_returns_a_case():
    res = client.get("/api/case/random")
    assert res.status_code == 200
    body = res.json()
    assert "prompt_text" in body
    assert "hints" in body


def test_random_case_respects_category_filter():
    res = client.get("/api/case/random?category=b2b")
    assert res.status_code == 200
    assert res.json()["category"] == "b2b"
