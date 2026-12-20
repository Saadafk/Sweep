# Sweep

Hello
Welcome to the birth of SWEEP, an automatic ticketing system that uses a mix of AI and hardset rules to make your work efficient.

## How to run

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# add your Gemini key to .env
uvicorn app.main:app --reload
```

Then open http://localhost:8000/docs to try the API.

## What it can do so far

- create a ticket
- list all tickets
- view one ticket
- update a ticket's status, category or priority
- sorts each ticket by category and priority with the Gemini API, and falls back to keyword rules if the AI fails
- shows stats: total and open tickets, counts by category and priority
- suggests a help article for each ticket
- sample tickets script: python -m scripts.seed
- tests run automatically on GitHub Actions

-Also added docker yml and trying to configure that tonight

- trying to make the UI 20-12-2026
- also cleaned up the code
