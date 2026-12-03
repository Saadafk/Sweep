import re

CATEGORY_KEYWORDS = {
    "security": ["phishing", "virus", "hacked", "scam", "malware"],
    "password": ["password", "locked out", "reset", "login", "log in", "2fa", "mfa"],
    "hardware": ["printer", "monitor", "screen", "keyboard", "mouse", "laptop", "headset", "dock"],
    "network": ["wifi", "internet", "network", "vpn", "offline"],
    "access": ["access", "permission", "shared folder", "new employee"],
    "software": ["install", "update", "outlook", "excel", "teams", "crash", "error"],
}

HIGH_WORDS = ["urgent", "asap", "cannot work", "can't work", "everyone", "down", "hacked"]
LOW_WORDS = ["no rush", "not urgent", "when you have time", "question"]


def has_word(text, word):
    return re.search(r"\b" + re.escape(word) + r"\b", text) is not None


def classify(text):
    text = text.lower()

    best_category = "other"
    best_score = 0
    for category, words in CATEGORY_KEYWORDS.items():
        score = 0
        for word in words:
            if has_word(text, word):
                score += 1
        if score > best_score:
            best_score = score
            best_category = category

    priority = "medium"
    for word in HIGH_WORDS:
        if has_word(text, word):
            priority = "high"
    if priority == "medium":
        for word in LOW_WORDS:
            if has_word(text, word):
                priority = "low"

    return best_category, priority