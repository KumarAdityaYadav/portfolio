from pathlib import Path

def assets(root):
    root = Path(root)
    for folder in ("assets", "css", "js"):
        for path in sorted((root / folder).rglob("*")):
            if path.is_file() and not path.is_symlink():
                yield path.relative_to(root).as_posix(), path.stat().st_size

if __name__ == "__main__":
    for name, size in assets(Path(__file__).resolve().parents[1]):
        print(f"{size:>10} bytes  {name}")
