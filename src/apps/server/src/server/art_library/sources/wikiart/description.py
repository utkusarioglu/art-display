import re
import html
import bbcode
from urllib.parse import urlparse

_parser = bbcode.Parser()


def _italic(tag, value, options, parent, context):
    return f"*{value}*"


def _bold(tag, value, options, parent, context):
    return f"**{value}**"


def _underline(tag, value, options, parent, context):
    return f"<u>{value}</u>"


def _strike(tag, value, options, parent, context):
    return f"~~{value}~~"


def _sup(tag, value, options, parent, context):
    return f"<sup>{value}</sup>"


def _sub(tag, value, options, parent, context):
    return f"<sub>{value}</sub>"


def _url(tag, value, options, parent, context):
    href = options.get("href") or options.get("url") or ""

    # Support conventional [url=...] syntax too.
    if not href:
        href = options.get("value", "")

    parsed = urlparse(href)

    if parsed.scheme not in ("http", "https"):
        return value

    # Escape Markdown-sensitive characters in the URL.
    href = href.replace("\\", "\\\\").replace(")", "\\)")

    return f"[{value}]({href})"


_parser.add_formatter("i", _italic)
_parser.add_formatter("b", _bold)
_parser.add_formatter("u", _underline)
_parser.add_formatter("s", _strike)
_parser.add_formatter("strike", _strike)
_parser.add_formatter("sup", _sup)
_parser.add_formatter("sub", _sub)
_parser.add_formatter("url", _url)


def wikiart_to_markdown(text: str) -> str:
    if not text:
        return ""

    # Normalize line endings.
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Parse BBCode.
    result = _parser.format(text)

    # Decode HTML entities.
    result = html.unescape(result)

    # Normalize excessive whitespace without destroying paragraphs.
    result = re.sub(r"\n{3,}", "\n\n", result)

    return result.strip()
