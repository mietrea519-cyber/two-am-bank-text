"""2 A.M. Bank Text: One Liner.

Draft candidates judged against the brief (bank voice, instant punch,
specific purchase/amount/balance, surprising angle, one text):
- Crystals shop: healing properties have not reached the account. Gentle.
- Build-A-Bear heartbeat vs. the account barely hanging on. Tender.
- Psychic hotline predicts the account will be drained. Sharpest twist,
  and the prediction is literally about the account itself.
"""

import os

LINE = (
    "ALERT 2:12 AM: $38.50 to 1-900-PSYCHIC. Balance: $9.04. "
    "She said I'd be drained soon. Accurate."
)


def main() -> None:
    # Polished for a dry, bank-alert voice: the one-word verdict lands harder
    # than explaining that the psychic was right.
    assert 1 <= len(LINE) <= 179
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
