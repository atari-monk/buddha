# Workfolow

## 1. Compression

- copy part of text
- run script to store it:

```bash
python3 $HOME/atari-monk/project/buddha/_script/next_temp_file.py
```

- compress with llm using prompt:

````md
# task

- given text
- ignore timestamps
- compress text
- capture full meaning with minimal amount of words
- in english

## text

```md

```
````

- append result to content/text.md

```bash
python3 $HOME/atari-monk/project/buddha/_script/append_text.py
```

## 2. Record sound

- record sound with `Ctrl + F5`

- merge all mkv files to audio.mkv

```bash
python3 $HOME/atari-monk/project/buddha/_script/merge_audio.py
```

- convert to mp3 and copy audio to project

```bash
ffmpeg -y -i "$HOME/Videos/buddha-en/audio.mkv" -vn -q:a 2 "$HOME/Videos/buddha-en/audio.mp3" && cp "$HOME/Videos/buddha-en/audio.mp3" "$HOME/atari-monk/project/buddha/content/audio.mp3"
```

## 3. Check scripts (Optional maintenance only)

```bash
python3 $HOME/atari-monk/project/buddha/_script/merge_scripts.py
```
