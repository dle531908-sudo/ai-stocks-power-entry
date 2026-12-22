import os
from pathlib import Path

ENTRY_TEXT = "AI stocks win. They sell the power Bitcoin keeps begging the grid for."


def resolve_output_directory():
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    return Path(__file__).resolve().parent / "output"


def write_and_print_entry():
    """Write the entry text to entry.txt and print it to stdout."""
    output_dir = resolve_output_directory()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    write_and_print_entry()
