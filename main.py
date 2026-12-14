"""Bathroom mirror note — entry program. Writes the one-liner to /output/entry.txt."""
import os

TEXT = "Reminder: nobody at work knows you rehearsed 'good morning' in this mirror. Chin up — you've got this."

def main() -> None:
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    # Atomic write: a judge never reads a half-written entry.
    for base in ("/output", "output"):
        try:
            os.makedirs(base, exist_ok=True)
            tmp = os.path.join(base, ".entry.txt.tmp")
            with open(tmp, "w", encoding="utf-8") as fh:
                fh.write(TEXT + "\n")
            os.replace(tmp, os.path.join(base, "entry.txt"))
            return
        except OSError:
            continue
    raise OSError("no writable output directory")

if __name__ == "__main__":
    main()
