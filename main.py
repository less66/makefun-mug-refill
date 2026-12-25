import os

LINE = "3:00 p.m. status report: empty since 11:40, morale critical, the intern's energy drink is starting to look like a promotion. Refill, please."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
