import os

ENTRY = "After forty-one failed loaves, the apprentice pulled the forty-second from the oven, tapped its crust, and finally heard it sing back."

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def resolve_output_path() -> str:
    """Return the entry file path, honouring the grader's output dir."""
    out_dir = os.environ.get(
        "MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    )
    return os.path.join(out_dir, ENTRY_FILENAME)


def main():
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
