from html.parser import HTMLParser
from urllib.parse import urlsplit
from pathlib import Path

class ExternalLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = set()
    def handle_starttag(self, tag, attrs):
        href = dict(attrs).get("href") or ""
        if tag == "a" and urlsplit(href).scheme in ("http", "https"):
            self.links.add(href)

if __name__ == "__main__":
    for path in sorted(Path(__file__).resolve().parents[1].glob("*.html")):
        parser = ExternalLinks()
        parser.feed(path.read_text(encoding="utf-8"))
        for link in sorted(parser.links):
            print(f"{path.name}: {link}")
