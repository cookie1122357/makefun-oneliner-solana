import os

# One line pitching Solana the network (not a coin or a price) to a first-timer.
LINE = "Think of Solana as the internet's express lane: send money to a friend, buy a ticket, or mint a doodle, and it's settled before your coffee cools — no queues, no toll booths."

def main():
    text = LINE.strip()
    if not text or len(text) > 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
