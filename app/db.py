"""Supabase client setup.

Reads SUPABASE_URL and SUPABASE_KEY from environment (.env locally, Render
env vars in production). Uses the service-role key server-side since this
app has no user auth yet — never expose this key to the frontend.
"""
import os

from dotenv import load_dotenv
from supabase import Client, create_client

load_dotenv()

SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY")

_client: Client | None = None


def get_client() -> Client:
    global _client
    if _client is None:
        if not SUPABASE_URL or not SUPABASE_KEY:
            raise RuntimeError(
                "SUPABASE_URL / SUPABASE_KEY not set — copy .env.example to .env "
                "and fill in your project's values."
            )
        _client = create_client(SUPABASE_URL, SUPABASE_KEY)
    return _client
