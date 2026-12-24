from pathlib import Path

def problems(text):
    for number, line in enumerate(text.splitlines(), 1):
        if line.endswith((" ", "\t")):
            yield number, "trailing whitespace"
    if text and not text.endswith("\n"):
        yield len(text.splitlines()), "missing final newline"

if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    for path in sorted(root.glob("*.html")):
        for number, issue in problems(path.read_text(encoding="utf-8")):
            print(f"{path.name}:{number}: {issue}")
