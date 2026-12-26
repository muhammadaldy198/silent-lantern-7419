"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself the umbrella in my bag is enough, then at 8:31 "
    "the wind turns it into a satellite dish collecting rain "
    "for my shoes."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
