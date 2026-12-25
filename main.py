import os
from pathlib import Path

ENTRY = (
    "Before I go: delete my search history, tell the group chat I—"
    "oh, NOW you plug me in? After the full dramatic dimming?"
)
LIMIT = 159


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"{len(ENTRY)} chars over limit {LIMIT}"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
