"""Late excuse: the dog hid one shoe and would not negotiate without treats."""
import os, sys
ENTRY = "Sorry I'm late — my dog hid one shoe in a place only he knows, and he was not negotiating without treats."
MAX_LEN = 199
DASH = "—"
REQUIRED_PARTS = ("hid one shoe", "not negotiating without treats")
EXPECTED = (ENTRY + "\n").encode("utf-8")
def reject(message):
    print(f"rejected: {message}", file=sys.stderr)
    raise SystemExit(1)
def validate_shape(line):
    """Check the excuse fits the gate shape."""
    if line.strip() == "": reject("excuse is blank")
    if line != line.strip(): reject("excuse carries edge whitespace")
    if len(line) > MAX_LEN: reject(f"excuse runs past {MAX_LEN} characters")
    if any(ord(ch) < 32 for ch in line): reject("excuse carries a control character")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        reject("excuse is not encodable as UTF-8")
def validate_voice(line):
    """Check the excuse keeps its dog, its shoe and its punchline."""
    for part in REQUIRED_PARTS:
        if part not in line: reject(f"excuse must keep {part}")
    if line.count(DASH) != 1: reject("excuse must carry exactly one em dash")
    if not line.endswith("."): reject("excuse must close with a period")
def check_entry(line):
    """Run every excuse check in order."""
    validate_shape(line)
    validate_voice(line)
def emit(path):
    with open(path, "wb") as fh:
        fh.write(EXPECTED)
def confirm(path):
    with open(path, "rb") as fh:
        if fh.read() != EXPECTED: reject("written bytes differ from entry")
def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    emit(path); confirm(path)
if __name__ == "__main__":
    main()
