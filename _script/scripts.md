# Python Scripts

## append_text.py

```python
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
```

## merge_audio.py

```python
from pathlib import Path
import subprocess

directory = Path.home() / "Videos/buddha-en"
output = directory / "audio.mkv"
file_list = directory / "files.txt"

# Find and sort numbered MKV files
files = sorted(
    (f for f in directory.glob("*.mkv")
     if f.stem.isdigit() and f != output),
    key=lambda f: int(f.stem)
)

if not files:
    raise SystemExit("No MKV files found.")

# Create FFmpeg concat list
file_list.write_text(
    "".join(f"file '{f.resolve()}'\n" for f in files)
)

# Merge
subprocess.run([
    "ffmpeg",
    "-y",
    "-f", "concat",
    "-safe", "0",
    "-i", str(file_list),
    "-c", "copy",
    str(output)
], check=True)

file_list.unlink()

print(f"Merged {len(files)} files into {output}")
```

## merge_scripts.py

```python
from pathlib import Path

SCRIPT_DIR = Path.home() / "atari-monk/project/buddha/_script"
OUTPUT_FILE = SCRIPT_DIR / "scripts.md"

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

sections = ["# Python Scripts\n"]

for script in sorted(SCRIPT_DIR.glob("*.py")):
    code = script.read_text(encoding="utf-8").rstrip()

    sections.append(
        f"## {script.name}\n\n"
        f"```python\n{code}\n```\n"
    )

OUTPUT_FILE.write_text("\n".join(sections), encoding="utf-8")

print(f"Merged {len(sections) - 1} scripts into {OUTPUT_FILE}")
```

## next_temp_file.py

```python
import re
import subprocess
import sys
from pathlib import Path

TEMP_DIR = Path.home() / "atari-monk/project/buddha/temp"

def read_clipboard():
    try:
        result = subprocess.run(
            ["xclip", "-selection", "clipboard", "-o"],
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout

    except FileNotFoundError:
        print("Error: xclip is not installed.")
        sys.exit(1)

    except subprocess.CalledProcessError:
        print("Error: Could not read clipboard.")
        sys.exit(1)


def get_next_number():
    numbers = [
        int(match.group(1))
        for file in TEMP_DIR.glob("*.md")
        if (match := re.fullmatch(r"(\d+)\.md", file.name))
    ]

    return max(numbers, default=-1) + 1


def main():
    # Read clipboard
    text = read_clipboard()

    if not text.strip():
        print("Clipboard is empty. Nothing to save.")
        sys.exit(0)

    # Ensure temporary directory exists
    TEMP_DIR.mkdir(parents=True, exist_ok=True)

    # Generate next filename
    next_number = get_next_number()

    output = TEMP_DIR / f"{next_number:03d}.md"

    # Safety check: never overwrite an existing file
    if output.exists():
        print(f"Error: File already exists: {output}")
        sys.exit(1)

    # Save clipboard contents
    try:
        output.write_text(text.rstrip() + "\n", encoding="utf-8")

    except OSError as error:
        print(f"Error: Could not write file: {error}")
        sys.exit(1)

    print(f"Saved {len(text)} characters to {output}")


if __name__ == "__main__":
    main()
```
