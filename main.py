import os

LINE = (
    "Morning boss — I dreamed I got fired for oversleeping, "
    "woke up relieved, celebrated, and slept two more hours. It was a trap."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
