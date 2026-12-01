import feedparser


def get_latest_news(
    feed_url: str = "https://feeds.bbci.co.uk/news/world/rss.xml",
    limit: int = 5,
) -> list[dict]:
    parsed = feedparser.parse(feed_url)
    articles = []

    for entry in parsed.entries[:limit]:
        articles.append({
            "title": entry.get("title", "Pa titull"),
            "summary": entry.get("summary", ""),
            "link": entry.get("link", ""),
        })

    return articles
