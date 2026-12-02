from os import environ
from pathlib import Path

EXCUSE = "I missed my bus helping a man catch his hat. He caught both."


if __name__ == "__main__":
    output_dir = Path(environ.get("LATE_LINE_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(EXCUSE.encode("utf-8"))
