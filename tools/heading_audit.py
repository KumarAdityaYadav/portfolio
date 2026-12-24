from html.parser import HTMLParser
from pathlib import Path

class HeadingAudit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.previous = 0
        self.skips = []
    def handle_starttag(self, tag, attrs):
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            level = int(tag[1])
            if level > self.previous + 1:
                self.skips.append((self.getpos()[0], level))
            self.previous = level

if __name__ == "__main__":
    for path in sorted(Path(__file__).resolve().parents[1].glob("*.html")):
        audit = HeadingAudit()
        audit.feed(path.read_text(encoding="utf-8"))
        for line, level in audit.skips:
            print(f"{path.name}:{line}: skipped heading level h{level}")
