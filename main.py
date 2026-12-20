import os

ENTRY = (
    "Sorry, I can't come in \u2014 I practiced my sick voice at 6:40 "
    "and my smart speaker called an ambulance."
)


def main():
    # One line only: the excuse is spoken straight to the boss.
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 160, "entry must fit the 160 character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
