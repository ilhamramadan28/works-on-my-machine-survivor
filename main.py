import os

LINE = (
    "My sandbox is deleted, my context compacted, and the successful run "
    "may be a hallucination — 'works on my machine' isn't documentation, "
    "it's a survivor's statement."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
