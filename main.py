"""Write the fridge's complaint to the grader's output file."""

import os

COMPLAINT = (
    "You open me at 2 a.m., stare for a full minute like I am a streaming "
    "service, then close me and eat the same sad cheese slice you rejected "
    "yesterday — I have feelings and a light bill."
)
assert 1 <= len(COMPLAINT) <= 280 and "\n" not in COMPLAINT


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(COMPLAINT)


if __name__ == "__main__":
    main()
