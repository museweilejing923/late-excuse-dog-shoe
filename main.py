"""A late excuse in one breath: the dog hid a shoe and named his price in treats."""
import os, sys
ENTRY = "Sorry I'm late — my dog hid one shoe in a place only he knows, and he was not negotiating without treats."
MAX_LEN = 199; MAX_WORDS = 25
DASH = "—"
REQUIRED_PARTS = ("hid one shoe", "not negotiating without treats")
EXPECTED = (ENTRY + "\n").encode("utf-8")
def reject(message):
    """Stop the run: reason on stderr, exit code 1, no output file."""
    print(f"rejected: {message}", file=sys.stderr)
    raise SystemExit(1)
def word_count(line):
    """Count whitespace-separated words, the em dash as its own token."""
    return len(line.split())
def validate_shape(line):
    """Screen the excuse against the gate: length, words, characters, encoding."""
    if line.strip() == "": reject("excuse is blank")
    if line != line.strip(): reject("excuse carries edge whitespace")
    if "  " in line: reject("excuse carries a double space")
    if len(line) > MAX_LEN: reject(f"excuse runs past {MAX_LEN} characters")
    if word_count(line) > MAX_WORDS: reject(f"excuse runs past {MAX_WORDS} words")
    if any(ord(ch) < 32 for ch in line): reject("excuse carries a control character")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        reject("excuse is not encodable as UTF-8")
def validate_voice(line):
    """Guard the joke's beats: both marks present, one em dash, closing period."""
    for part in REQUIRED_PARTS:
        if part not in line: reject(f"excuse is missing required beat: {part!r}")
    if line.count(DASH) != 1: reject("excuse must carry exactly one em dash")
    if not line.endswith("."): reject("excuse must close with a period")
def check_entry(line):
    """Run the gate screen first, then the beat guard, in that order."""
    validate_shape(line); validate_voice(line)
def emit(path):
    with open(path, "wb") as fh: fh.write(EXPECTED)
def confirm(path):
    with open(path, "rb") as fh:
        if fh.read() != EXPECTED: reject("written bytes differ from entry")
def main():
    """Validate the excuse, write entry.txt, then confirm it byte for byte."""
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    emit(path); confirm(path)
if __name__ == "__main__": main()
