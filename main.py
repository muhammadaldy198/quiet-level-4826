import os

TEXT = "I should've sat with you in Dad's hospital room instead of texting you 'level 3' like that counted as showing up."


def main():
    # One unsent sentence, written exactly as the text itself.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT.strip() + "\n")


if __name__ == "__main__":
    main()
