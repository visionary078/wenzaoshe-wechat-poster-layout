#!/usr/bin/env python3
"""Embed Wenzaoshe Lab official logo & QR tail PNGs as base64 Data URIs into an HTML file."""

import argparse
import base64
from pathlib import Path


def to_data_uri(img_path: Path) -> str:
    raw = img_path.read_bytes()
    b64 = base64.b64encode(raw).decode("ascii")
    return f"data:image/png;base64,{b64}"


def main() -> None:
    parser = argparse.ArgumentParser(description="Inline Wenzaoshe Lab brand PNG assets into HTML.")
    parser.add_argument("html_file", type=Path, help="Input HTML file path.")
    parser.add_argument("-o", "--output", type=Path, default=None, help="Output HTML path (defaults to overwriting input).")
    parser.add_argument(
        "--assets-dir",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "assets",
        help="Path to the skill assets directory.",
    )
    args = parser.parse_args()

    header_png = args.assets_dir / "brand-header-logo.png"
    tail_png = args.assets_dir / "brand-tail-qrcode.png"
    if not header_png.exists() or not tail_png.exists():
        raise FileNotFoundError(f"Missing brand PNGs in {args.assets_dir}")

    html = args.html_file.read_text(encoding="utf-8")
    header_uri = to_data_uri(header_png)
    tail_uri = to_data_uri(tail_png)

    for token in ("{{BRAND_HEADER_SRC}}", "../assets/brand-header-logo.png", "assets/brand-header-logo.png"):
        html = html.replace(token, header_uri)
    for token in ("{{BRAND_TAIL_SRC}}", "../assets/brand-tail-qrcode.png", "assets/brand-tail-qrcode.png"):
        html = html.replace(token, tail_uri)

    out_path = args.output or args.html_file
    out_path.write_text(html, encoding="utf-8")
    print(f"Embedded brand assets into {out_path} ({out_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
