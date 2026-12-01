"""Standup alibi: the cat joined as me and gave a shorter update."""
import os, sys
ENTRY = "I missed standup because my cat sat on my keyboard, joined as me, and gave a shorter update than I ever have."
MAX_LEN = 180
SUBJECT_WORDS = ("standup", "cat", "keyboard")
CLOSING = "ever have."
EXPECTED = (ENTRY + "\n").encode("utf-8")
def reject(message):
    print(f"rejected: {message}", file=sys.stderr)
    raise SystemExit(1)
def validate_shape(line):
    if line.strip() == "": reject("alibi is blank")
    if len(line) > MAX_LEN: reject(f"alibi runs past {MAX_LEN} characters")
    if any(ord(ch) < 32 for ch in line): reject("alibi carries a control character")
    try: line.encode("utf-8")
    except UnicodeEncodeError: reject("alibi is not valid UTF-8 text")
def validate_subject(line):
    for word in SUBJECT_WORDS:
        if word not in line: reject(f"alibi must keep the word {word}")
def validate_punchline(line):
    if "joined as me" not in line: reject("alibi must land on the cat joining")
    if not line.endswith(CLOSING): reject(f"alibi must close on {CLOSING}")
def check_entry(line):
    validate_shape(line); validate_subject(line); validate_punchline(line)
def emit(path):
    with open(path, "wb") as fh:
        fh.write(EXPECTED)
def confirm(path):
    with open(path, "rb") as fh:
        if fh.read() != EXPECTED:
            reject("written bytes differ from entry")
def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    emit(path)
    confirm(path)
if __name__ == "__main__":
    main()
