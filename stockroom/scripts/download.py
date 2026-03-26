import importlib
import sys
from pathlib import Path

DOWNLOADS_DIR = Path(__file__).parent / "downloads"


def main():
    sources = {p.stem: importlib.import_module(f"downloads.{p.stem}") for p in DOWNLOADS_DIR.glob("[!_]*.py")}

    for name, module in sources.items():
        print(f"\n=== {name} ===")
        module.download()


if __name__ == "__main__":
    main()
