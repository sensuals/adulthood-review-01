"""Write the adulthood review to entry.txt.

The review is one sentence in a store voice. It opens with
a one-star verdict, then proves it with a household
emergency: the grown-up who was supposed to handle it
turns out to be the buyer, plunger in hand.
"""

import os

ENTRY = (
    "One star: I looked for a grown-up and found me, "
    "already holding the plunger."
)
OUTPUT_NAME = "entry.txt"
MAX_WORDS = 25
MAX_CHARS = 160


def check_gate(text):
    # The contest gate: UTF-8 text of 1 to 160 characters, not
    # only white space. The brief also caps the review at 25
    # words in one sentence on one line, so fail loudly here
    # rather than write an entry the judge would never see.
    # One sentence means one full stop, at the very end.
    assert 1 <= len(text) <= MAX_CHARS, "entry outside 1-160 gate"
    assert text.strip(), "entry is only white space"
    assert len(text.split()) <= MAX_WORDS, "entry over 25 words"
    assert "\n" not in text, "entry must stay on one line"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be one sentence ending in a full stop"
    )
    text.encode("utf-8")


def write_entry():
    check_gate(ENTRY)
    # The harness runs this program twice and compares the
    # bytes, so the sentence above is a fixed constant: no
    # clock, no random choice, no input, no network.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_NAME)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


def main():
    write_entry()


if __name__ == "__main__":
    main()
