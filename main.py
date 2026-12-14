import os

LINE = (
    "My AI assistant now finishes my sentences, my emails, and occasionally "
    "my excuses for not answering emails."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
