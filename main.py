import os
from pathlib import Path

LINE = (
    "A full sprint of fixing flaky tests and red pipelines left our CI "
    "dashboard so green it practically needs mowing!"
)


def main() -> None:
    """Write the CI standup one-liner to entry.txt."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE, encoding="utf-8", newline="")
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
