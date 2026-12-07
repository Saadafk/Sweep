from pathlib import Path

KB_FOLDER = Path(__file__).parent.parent / "knowledge_base"


def load_articles():
    articles = []
    for file in KB_FOLDER.glob("*.md"):
        text = file.read_text()
        parts = text.split("---")
        info = parts[1]
        body = parts[2].strip()

        article = {"file": file.name, "body": body}
        for line in info.strip().splitlines():
            key, value = line.split(":", 1)
            article[key.strip()] = value.strip()
        articles.append(article)
    return articles


ARTICLES = load_articles()


def suggest_article(category):
    for article in ARTICLES:
        if article["category"] == category:
            return article
    return None