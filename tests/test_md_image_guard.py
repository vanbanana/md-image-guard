from pathlib import Path

from md_image_guard import scan


def test_scan_finds_broken_and_ignores_remote(tmp_path: Path):
    ok_img = tmp_path / "ok.png"
    ok_img.write_bytes(b"x")

    md = tmp_path / "a.md"
    md.write_text(
        """
![ok](ok.png)
![broken](missing.png)
![remote](https://example.com/a.png)
""".strip(),
        encoding="utf-8",
    )

    result = scan(tmp_path)
    assert len(result) == 1
    assert result[0]["image"] == "missing.png"


def test_scan_single_file_mode(tmp_path: Path):
    md = tmp_path / "single.md"
    md.write_text("![x](not-found.jpg)", encoding="utf-8")

    result = scan(md)
    assert len(result) == 1
    assert result[0]["line"] == 1
