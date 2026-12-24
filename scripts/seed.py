from app.db import Base, engine, SessionLocal
from app.models import Ticket
from app.classifier import sort_ticket

SAMPLE_TICKETS = [
    ("Forgot my password", "I cant log in since this morning", "Anna"),
    ("Printer on 2nd floor not printing", "Paper jam again, no rush", "Tom"),
    ("VPN keeps dropping", "Cannot work from home, urgent", "Lisa"),
    ("Need Excel installed", "For the new reporting task", "Ali"),
    ("Strange email asking for my login", "Looks like phishing", "Sara"),
    ("Monitor flickering", "Second screen goes black sometimes", "Ben"),
    ("New employee starting Monday", "Needs an account and access to the shared folder", "Mia"),
    ("Outlook crashes on start", "Error every time I open it", "Jonas"),
]

Base.metadata.create_all(engine)
db = SessionLocal()

for title, description, requester in SAMPLE_TICKETS:
    category, priority, method = sort_ticket(title, description)
    ticket = Ticket(
        title=title,
        description=description,
        requester=requester,
        category=category,
        priority=priority,
        classified_by=method,
    )
    db.add(ticket)
    print(title, "->", category, priority, "(" + method + ")")

db.commit()
db.close()
print("Added", len(SAMPLE_TICKETS), "tickets")