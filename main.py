import os
from pathlib import Path


MESSAGE = "Quick, refill me before that second pen turns an honest mistake into a career."


if __name__ == "__main__":
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    entry = output / "entry.txt"
    entry.write_text(MESSAGE, encoding="utf-8")
    entry.chmod(0o644)
