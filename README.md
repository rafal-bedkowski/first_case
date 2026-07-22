# First Case

Product sense interview practice tool — for people who've never done one before.
Click "give me a case", get a random prompt (consumer / B2B / AI-LLM / growth)
plus a beginner-friendly framework guide to work through it.

## Stack

FastAPI + Jinja2 (single service, no separate frontend) + Supabase (Postgres)
+ Render.

## Supabase setup

Create a project at supabase.com, then run this SQL in the SQL editor to
create the three tables:

```sql
create table cases (
  id text primary key,
  category text not null,
  difficulty text not null,
  prompt_text text not null,
  hints jsonb not null,
  created_at timestamptz default now()
);

create table events (
  id bigint generated always as identity primary key,
  event_type text not null,
  case_id text references cases(id),
  category text,
  meta jsonb,
  created_at timestamptz default now()
);

create table feedback (
  id bigint generated always as identity primary key,
  case_id text references cases(id),
  rating int not null,
  comment text,
  created_at timestamptz default now()
);
```

Grab the project URL and the **service_role** key (Settings → API) and put
them in `.env` (copy `.env.example`).

## Local setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # fill in your Supabase values

python -m scripts.seed_cases   # loads the 20 seed cases into Supabase

uvicorn app.main:app --reload
```

Then open http://localhost:8000.

## Deploy

`render.yaml` is set up for a single Render web service. Connect the repo in
the Render dashboard, set `SUPABASE_URL` / `SUPABASE_KEY` as env vars there
(they're marked `sync: false` so Render prompts for them rather than storing
them in the repo).

## Status

Week 1 MVP: random case + framework guide + basic event logging.
Feedback form (table already exists) is week 2.
# first_case
