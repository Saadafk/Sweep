# Sweep

Sweep is a small helpdesk tool that sorts IT tickets for you. You send in a ticket, and it decides what kind of problem it is (password, hardware, network...) and how urgent it is. It uses AI for that, and if the AI is down or slow, it falls back to simple keyword rules so no ticket gets lost.

![Sweep dashboard](docs/dashboard.png)

## Why I made it

During my IT internship people would email or call me with problems all day, and a lot of the time went into just figuring out what the problem was and what to do first. I wanted to see if I could automate that part.

## What it does

- create, list, view and update tickets through a REST API
- sorts every new ticket by category and priority with the Gemini API
- if the AI fails, keyword rules take over
- suggests a help article for the ticket (they live in `knowledge_base/`)
- stats: total, open, and counts by category and priority
- a dashboard with the numbers, charts, all tickets and a form to send a new one
- runs with Docker Compose and PostgreSQL
- tests run on every push with GitHub Actions
- Saves whether the AI or the keyword rules sorted each ticket
- Dashboard lets you filter tickets by status and close or update them
- Only accepts real status, category and priority values (anything else gets a 422)

## Running it

You need Python 3 and a free Gemini API key from aistudio.google.com.

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# put your Gemini key in .env
uvicorn app.main:app --reload
```

Then go to http://localhost:8000/docs to try the API.

Want some tickets to play with?

```
python -m scripts.seed
```

**Dashboard:** keep the API running, open a second terminal and run

```
source venv/bin/activate
streamlit run dashboard/dashboard.py
```

It opens on http://localhost:8501

**With Docker** (API + PostgreSQL):

```
docker compose up --build
```

Make sure Docker Desktop is open first. Stop it with Ctrl+C, then run `docker compose down`.

**Tests:**

```
pytest
```

## Built with

Python, FastAPI, SQLAlchemy, PostgreSQL, Gemini API, Streamlit, Docker, pytest, GitHub Actions

## Things I want to add

- a login so only IT staff can change tickets
- email alerts for high priority tickets
- better help article matching
