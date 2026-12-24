from pathlib import Path
from html.parser import HTMLParser

class Metadata(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = ""
        self.in_title = False
    def handle_starttag(self, tag, attrs):
        if tag == "title":
            self.in_title = True
    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
    def handle_data(self, data):
        if self.in_title:
            self.title += data

def inventory(root):
    for path in sorted(Path(root).glob("*.html")):
        parser = Metadata()
        parser.feed(path.read_text(encoding="utf-8"))
        parser.close()
        yield path.name, parser.title.strip()

if __name__ == "__main__":
    for name, title in inventory(Path(__file__).resolve().parents[1]):
        print(f"{name}: {title}")
