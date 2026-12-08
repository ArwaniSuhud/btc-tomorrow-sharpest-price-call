"""BTC Tomorrow: Sharpest Price Call Wins.

A tiny program that writes tomorrow's BTC call to /output/entry.txt.
The call commits to one direction and one price path in two sentences:
a breakdown to $45,000, driven by the sell-off from $52,000, with an
exact invalidation level at $48,500. No hedge, no second call.
"""

import os

ENTRY = (
    "Tomorrow BTC breaks down to $45,000 as the sell-off from $52,000 "
    "extends and buyers fail to defend $47,000. Invalid if BTC reclaims "
    "$48,500 \u2014 that kills the breakdown."
)


def resolve_output_dir():
    """Pick the output directory: MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main():
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    # Set the mode on the entry file only. Never chmod the output
    # directory itself: in the grader sandbox /output is a root-owned
    # mount point and chmodding it fails with EPERM.
    os.chmod(entry_path, 0o644)
    print(f"Wrote {len(ENTRY)} characters to {entry_path}")


if __name__ == "__main__":
    main()
