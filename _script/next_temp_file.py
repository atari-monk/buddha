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


def clean_transcript(text: str) -> str:
    # Remove chapter headings
    text = re.sub(
        r'(?im)^\s*Chapter\s+\d+\s*:?.*$',
        '',
        text
    )

    # Remove timestamps (e.g. 0:05, 1:44, 12:35)
    text = re.sub(
        r'(?m)^\s*\d+:\d+(?:\.\d+)?\s*$',
        '',
        text
    )

    # Remove time descriptions (e.g. 5 seconds, 1 minute, 1 second)
    text = re.sub(
        r'(?im)^\s*\d+\s+(?:seconds?|minutes?)(?:\s*,\s*\d+\s+seconds?)?\s*$',
        '',
        text
    )

    # Remove excessive blank lines
    text = re.sub(r'\n\s*\n+', '\n\n', text)

    return text.strip()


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

    # Clean transcript
    text = clean_transcript(text)

    if not text:
        print("Nothing left after cleaning.")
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

    # Save cleaned clipboard contents
    try:
        output.write_text(text + "\n", encoding="utf-8")

    except OSError as error:
        print(f"Error: Could not write file: {error}")
        sys.exit(1)

    print(f"Saved {len(text)} cleaned characters to {output}")


if __name__ == "__main__":
    main()