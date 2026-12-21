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
