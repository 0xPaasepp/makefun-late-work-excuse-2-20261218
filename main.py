import os

TEXT = """Forgiven: Late Excuses That Work
Running late? Forgiven turns panic into one boss-proof excuse in seconds.
- Pick your disaster: traffic, toddler, or the snooze button
- Dial believability from 'mildly sorry' to 'method actor'
- Save favorites and send with one tap
Try: "Sorry I'm late — my GPS rerouted me through every bad decision I've made since 2019, and traffic was the least of them."
Download Forgiven today and arrive late like you meant it."""


def main():
    assert 1 <= len(TEXT) <= 500
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
