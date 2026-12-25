"""One Percent, One Last Line.

Writes the dying phone's final line to /output/entry.txt.
"""
import os

LINE = (
    "One percent. Tell the charger I forgive him, tell the Wi-Fi "
    "I'll miss her, and tell my owner he still owes me a cracked "
    "screen and an apol\u2014"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
