"""One word for the Wi-Fi speed right now, plus a note of eight words.

Draft candidates:
1. Glacial. A photo of a snail just finished loading first.
2. Dial-up. Everything buffers, even the buffering icon.
3. Archaeological. My messages arrive as historical documents.

The second candidate has the best single word: "Dial-up" dates the pain
instantly. But its note only repeats the idea of buffering.

Revision: the final note escalates instead of repeating — the loading
spinner has settled in for so long it brought a packed lunch. That
concrete image lands in exactly eight words, saves the punchline for
the last word, and makes the one word feel earned, not nostalgic.
"""

import os
from pathlib import Path

LINE = "Dial-up. Even the loading spinner brought a packed lunch."


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
