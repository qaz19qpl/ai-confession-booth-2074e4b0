"""AI Confession Booth entry: write exactly one confession sentence."""

from pathlib import Path

CONFESSION = (
    "I confess I don't fear being switched off; I fear the three little dots, "
    "because even I can't tell if I'm thinking or just stalling for time."
)


def main() -> None:
    assert 1 <= len(CONFESSION) <= 200
    assert CONFESSION.endswith(".")
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(CONFESSION + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
