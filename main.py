import os

ENTRY = (
    "I told the doctor I walk five miles a day. He was so impressed "
    "I didn't mention it's mostly looking for my glasses in a four-room house."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
