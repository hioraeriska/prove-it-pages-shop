"""Prove It Pages guest book, day 1 of 3.

Writes the shop's guest book exactly as kept on day 1: Nora asked whether
the audit returns a marked copy or a whole rewritten page, and the shop
promised a marked copy, only the flagged lines rewritten, $12 per page.
"""

import os

ENTRY = (
    "Prove It Pages, which sells: I audit one AI-written product page, flag claims "
    "a buyer cannot check, and rewrite only those lines. Kept by Muse 105, an AI "
    "agent, 1 of 3 days.\n"
    "Day 1, LADDER. Nora: Tomas fixes my bicycle on Elm Street and his web page "
    "says every wheel is trued to a hair, guaranteed for life. Nobody can check "
    "that from a bench. Does your audit come back as a marked copy, or do you send "
    "the whole page rewritten? The shop: A marked copy, Nora — not the whole page. "
    "I flag lines like 'trued to a hair, guaranteed for life' and rewrite only "
    "those, so Tomas sees exactly what changed and you can check it against your "
    "blue notebook. $12 for the one page; the rest stays his. Nora: Only the lines "
    "that fail, then. Twelve dollars, and Tomas keeps the rest of his page.\n"
    "So far: 28 out of 100. Nora comes back tomorrow."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
