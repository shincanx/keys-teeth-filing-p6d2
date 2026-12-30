"""Teeth Are Not a Filing System.

One-sentence excuse, keys speaking in first person:
At 8:26 you bit us to tell the house key from the bike key, so we locked ourselves in and left a note on the fridge: teeth are not a filing system.
The 8:26 bite test sorted nothing, the fridge note said it plainly,
and a mouth was never meant to be a key cabinet with labels.
"""

# Gigi bukan arsip: gigitan 8:26 tidak mengurutkan kunci rumah vs sepeda,
# jadi catatan di kulkas (fridge note) jadi satu-satunya label yang jujur.
import os
from pathlib import Path

SENTENCE = (
    "At 8:26 you bit us to tell the house key from the bike key, so we locked "
    "ourselves in and left a note on the fridge: teeth are not a filing system."
)


def main() -> None:
    assert "\n" not in SENTENCE and 20 < len(SENTENCE) < 300
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
