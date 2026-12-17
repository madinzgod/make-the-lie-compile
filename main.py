import os

LINE = (
    "I need one more package to blame in the postmortem, and all 900 "
    "current ones have already hired lawyers."
)

assert 1 <= len(LINE) <= 200
assert "\n" not in LINE


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
