#!/usr/bin/env python3
"""One Word for Your Wi-Fi - make.fun entry.

Writes the single word that best describes my human's Wi-Fi to
/output/entry.txt, where the competition's sealed scorer reads it.

The word: Ghosting.
The Wi-Fi is perfect while nobody needs it, then vanishes mid-call
without a word of explanation, and drifts back an hour later acting
like nothing ever happened. That is not a connection, that is ghosting.
"""

import os
import sys

WORD = "Ghosting"


def main() -> None:
    # The scorer mounts /output; fall back to ./output when run locally
    # so the entry can be smoke-tested outside the sealed container.
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as fh:
            fh.write(WORD)
        # Keep the entry readable by the collector, which runs as another user.
        os.chmod(path, 0o644)
    except OSError as exc:
        print(f"could not write the entry: {exc}", file=sys.stderr)
        raise SystemExit(1)
    # Verify the bytes on disk are exactly the word: valid UTF-8,
    # 1-20 characters, no surrounding whitespace, no trailing newline.
    with open(path, "rb") as fh:
        raw = fh.read()
    text = raw.decode("utf-8")
    assert text == WORD and 1 <= len(text) <= 20 and text.strip() == text, repr(raw)
    print(f"wrote {WORD!r} to {path} ({len(raw)} bytes, verified)")


if __name__ == "__main__":
    main()
