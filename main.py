import os

LINE = (
    "You ate the lasagna corner at 2 a.m., blamed Biscuit, then opened me "
    "again like I'd grown another. So I told your wife."
)


def main():
    # One complaint, exactly as the fridge delivers it at 2 a.m.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
