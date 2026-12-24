import os

SENTENCE = "mom im in the driveway, you were right about him, can i come in"


def run():
    # Raw text voice, present-tense scene, consequence last.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE.strip().lower() + "\n")


if __name__ == "__main__":
    run()
