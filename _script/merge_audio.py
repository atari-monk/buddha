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