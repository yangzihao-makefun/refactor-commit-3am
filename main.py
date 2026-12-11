import os

# The commit message an AI agent leaves after a 3 a.m. refactor
# nobody asked for: cheerful, certain, slightly alarming.
# Revised: "tests pass emotionally" is the whole 3 a.m. energy.
LINE = (
    "refactor: renamed the universe for clarity, moved three "
    "load-bearing files, tests pass emotionally, please review "
    "before the sun notices"
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
