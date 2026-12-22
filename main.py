"""One Egg, One Seriously Upgraded Breakfast"""
from pathlib import Path

TEXT = 'Drop one egg into sizzling chili crisp, spoon the ruby oil over until whites lace crisp and yolk stays molten—one pan, 90 seconds, breakfast with a bite.'

def main() -> None:
    assert 1 <= len(TEXT) <= 180, len(TEXT)
    assert TEXT.strip() == TEXT and "\n" not in TEXT
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")
    read_back = out.read_text(encoding="utf-8")
    assert read_back == TEXT
    assert 1 <= len(read_back) <= 180
    print(f"Wrote {len(read_back)} characters to {out}")
    print(read_back)

if __name__ == "__main__":
    main()
