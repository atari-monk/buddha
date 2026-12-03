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