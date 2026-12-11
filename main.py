"""Write the dying laptop's last line to /output/entry.txt."""

import os

LINE = "I'm not flickering, I'm winking at the router one last time — tell her the signal was real."


def main() -> None:
    assert 1 <= len(LINE) <= 120, "entry must be 1-120 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
