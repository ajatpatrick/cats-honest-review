from pathlib import Path

LINE = "Warm lap, skilled chin-scratcher, but delusional: he closes doors to rooms I own and objects to 3 a.m. kneading."


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
