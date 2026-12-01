def escape_html(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def format_news_message(articles: list[dict]) -> str:
    if not articles:
        return "Nuk u gjeten lajme te reja per momentin."

    lines = ["<b>Lajmet e fundit:</b>\n"]
    for idx, item in enumerate(articles, start=1):
        title = escape_html(item.get("title", "Pa titull"))
        link = escape_html(item.get("link", ""))
        if link:
            lines.append(f"{idx}. <b>{title}</b>\n<a href=\"{link}\">Lexo me shume</a>\n")
        else:
            lines.append(f"{idx}. <b>{title}</b>\n")

    return "\n".join(lines)
