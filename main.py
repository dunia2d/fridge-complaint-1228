"""Entry for make.fun bounty: Your Fridge's Funniest One-Line Complaint About You"""
import os

ENTRY = 'You open me every ten minutes hoping new food moved in, ignore the spinach you bought to become a better person, and still act surprised that I smell like your decisions.'


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
