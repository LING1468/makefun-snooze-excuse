import os

# Asking the alarm for five more minutes, as a film critic would.
# Nobody walks out before the credits.
LINE = (
    "Five more minutes, please — my dreams just reached the good part "
    "and the credits haven't rolled."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

# Why this line: everyone has left a film before the ending and
# felt cheated, so asking the alarm to wait for the credits
# borrows that feeling for a dream. Five more minutes is the
# exact snooze bargain, and "please" keeps it a negotiation
# with the alarm rather than a complaint about it.
