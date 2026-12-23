import os

TEXT = (
    "Dad, I got the job you kept telling the neighbors I'd land someday, "
    "and I still almost call the house phone to tell you first."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
