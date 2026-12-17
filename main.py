import os

ENTRY = (
    "I cut out mid final-boss fight because you've rebooted me 400 "
    "times and never once asked how I'm doing."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
