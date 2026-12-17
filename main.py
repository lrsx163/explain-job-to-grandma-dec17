import os

ENTRY = (
    "I'm a content moderator, Grandma: I guard the internet's front porch "
    "all day, shooing rude strangers before they track mud inside."
)

# Entry gate: one sentence, 130 characters; keep ENTRY byte-for-byte stable.
OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    path = OUTPUT_PATH
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
