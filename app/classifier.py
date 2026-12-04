import json
import os
import re

import httpx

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

CATEGORIES = ["password", "hardware", "software", "network", "access", "security", "other"]
PRIORITIES = ["low", "medium", "high"]


def classify_with_ai(title, description):
    api_key = os.getenv("GEMINI_API_KEY")
    model = os.getenv("GEMINI_MODEL", "gemini-flash-lite-latest")

    prompt = (
        "You are an IT helpdesk assistant. Sort this support ticket.\n"
        "Categories: " + ", ".join(CATEGORIES) + "\n"
        "Priorities: high (someone cant work, many users or security), "
        "medium (a problem with a workaround), low (a question or small request).\n"
        'Answer only with JSON like {"category": "network", "priority": "high"}\n'
        "Title: " + title + "\n"
        "Description: " + description
    )

    url = "https://generativelanguage.googleapis.com/v1beta/models/" + model + ":generateContent"
    body = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"responseMimeType": "application/json", "temperature": 0},
    }
    response = httpx.post(url, headers={"x-goog-api-key": api_key}, json=body, timeout=15)
    response.raise_for_status()

    answer = response.json()["candidates"][0]["content"]["parts"][0]["text"]
    data = json.loads(answer)
    category = data["category"].lower()
    priority = data["priority"].lower()

    if category not in CATEGORIES or priority not in PRIORITIES:
        raise ValueError("AI gave an answer we dont know: " + answer)
    return category, priority


def sort_ticket(title, description):
    if os.getenv("GEMINI_API_KEY"):
        try:
            category, priority = classify_with_ai(title, description)
            return category, priority, "ai"
        except Exception as e:
            print("AI failed, using keywords instead:", e)

    category, priority = classify(title + " " + description)
    return category, priority, "keywords"