"""One-off script: loads data/cases_seed.json into the Supabase `cases` table.

Usage:
    python -m scripts.seed_cases

Requires SUPABASE_URL / SUPABASE_KEY in your environment (.env).
Safe to re-run: upserts on the `id` column, so it won't create duplicates.
"""
import json
from pathlib import Path

from app.db import get_client

DATA_FILE = Path(__file__).parent.parent / "data" / "cases_seed.json"


def main():
    with open(DATA_FILE) as f:
        cases = json.load(f)

    client = get_client()
    result = client.table("cases").upsert(cases, on_conflict="id").execute()
    print(f"Upserted {len(result.data)} cases.")


if __name__ == "__main__":
    main()
