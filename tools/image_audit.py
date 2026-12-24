from html.parser import HTMLParser
from pathlib import Path

class ImageAudit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.missing = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "img" and "alt" not in attrs:
            self.missing.append((self.getpos()[0], attrs.get("src", "")))

if __name__ == "__main__":
    for path in sorted(Path(__file__).resolve().parents[1].glob("*.html")):
        audit = ImageAudit()
        audit.feed(path.read_text(encoding="utf-8"))
        for line, src in audit.missing:
            print(f"{path.name}:{line}: missing alt: {src}")
