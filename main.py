"""Release Notes From Real Life - one-line changelog writer (stdlib only)."""
import os

RELEASE_PARTS = [
    "v2.4.1 - Fixed: 9-minute snooze now lasts 47 minutes.",
    "Known issue: user still in bed;",
    "fix scheduled for a Monday that never ships.",
]


def assemble_release_line():
    return " ".join(RELEASE_PARTS)


def resolve_output_path():
    """ENTRY_OUT (file or dir) -> MAKEFUN_OUTPUT_DIR -> /output -> cwd."""
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if makefun_dir:
        return os.path.join(makefun_dir, "entry.txt")
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        return os.path.join(os.getcwd(), "entry.txt")


def main():
    text = assemble_release_line()
    target = resolve_output_path()
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
