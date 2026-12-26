import os
from pathlib import Path


MESSAGE = "Hurry with my 3pm refill—the pen in here just tapped my handle and told a pencil, 'The balcony's extra.'"


if __name__ == "__main__":
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    entry = output / "entry.txt"
    entry.write_text(MESSAGE, encoding="utf-8")
    entry.chmod(0o644)
