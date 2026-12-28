"""Sorry I'm Late: The One-Line Excuse - entry.

Prints the entry (114 characters).
"""

ENTRY = 'Sorry for the late reply - I typed it three times, deleted it twice, and finally sent the version with less panic.'


def main() -> None:
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
