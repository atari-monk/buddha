import subprocess
import sys
from pathlib import Path

OUTPUT_FILE = Path.home() / "atari-monk/project/buddha/content/text.md"

try:
    result = subprocess.run(
        ["xclip", "-selection", "clipboard", "-o"],
        capture_output=True,
        text=True,
        check=True
    )

    text = result.stdout

except subprocess.CalledProcessError:
    print("Error: Could not read clipboard.")
    sys.exit(1)

if not text.strip():
    print("Clipboard is empty. Nothing to append.")
    sys.exit(0)

with OUTPUT_FILE.open("a", encoding="utf-8") as f:
    f.write(text.rstrip() + "\n\n")

print(f"Successfully appended {len(text)} characters to {OUTPUT_FILE.name}.")