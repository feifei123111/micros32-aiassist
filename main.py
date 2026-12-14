import os

# Polish pass: escalated the list so the excuse-writing lands last.
LINE = (
    "My AI finishes my sentences, drafts my emails, and now writes "
    "my excuses for not answering them."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
