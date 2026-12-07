"""Check local links in generated HTML without requesting external URLs."""
import argparse
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class Document(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.ids = set()
        self.links = []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("name"):
            self.ids.add(attrs["name"])
        for field in ("href", "src"):
            if attrs.get(field):
                self.links.append(attrs[field])


def check(root):
    root = root.resolve()
    docs = {p: Document(p.read_text(encoding="utf-8")) for p in root.rglob("*.html")}
    if not docs:
        return ["No generated HTML found"]
    errors = []
    for source, doc in sorted(docs.items()):
        for link in doc.links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            path = unquote(url.path)
            target = ((root / path.lstrip("/") if path.startswith("/") else source.parent / path)
                      if path else source).resolve()
            if target.is_dir():
                target /= "index.html"
            if (not target.is_relative_to(root) or not target.is_file()
                    or (url.fragment and target in docs and unquote(url.fragment) not in docs[target].ids)):
                errors.append(f"{source.relative_to(root)}: {link}")
    return sorted(set(errors))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    errors = check(parser.parse_args().root)
    if errors:
        raise SystemExit("\n".join(errors))
    print("Generated local links and anchors passed")
