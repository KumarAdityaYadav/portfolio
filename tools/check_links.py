from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[1]
class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
    def handle_starttag(self, tag, attrs):
        self.links.extend(v for k,v in attrs if k in ('href','src') and v)

def main():
    missing = []
    for page in ROOT.glob('*.html'):
        parser = Links()
        parser.feed(page.read_text(encoding='utf-8'))
        for link in parser.links:
            url = urlsplit(link)
            if url.scheme or url.netloc or not url.path:
                continue
            target = ROOT / unquote(url.path.lstrip('/')) if url.path.startswith('/') else page.parent / unquote(url.path)
            if not target.exists():
                missing.append(f'{page.name}: {link}')
    print('\n'.join(missing) if missing else 'No missing local links found.')
    return int(bool(missing))

if __name__ == '__main__':
    raise SystemExit(main())
