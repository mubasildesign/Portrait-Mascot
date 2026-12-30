"""Package two finished WebP sheets into a portable interactive preview."""

import argparse
import base64
from pathlib import Path


def image_url(path):
    data = path.read_bytes()
    if data[:4] != b"RIFF" or data[8:12] != b"WEBP":
        raise ValueError(f"Expected a WebP image: {path}")
    return "data:image/webp;base64," + base64.b64encode(data).decode("ascii")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("directions", "reactions", "output"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    embed = Path(__file__).with_name("embed.template.html").read_text()
    embed = embed.replace("DIRECTIONS_URL", image_url(args.directions))
    embed = embed.replace("REACTIONS_URL", image_url(args.reactions))
    args.output.mkdir(parents=True, exist_ok=False)
    (args.output / "embed.html").write_text(embed)
    header = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Mascot preview</title><style>body{min-height:95vh;display:grid;place-content:center;
text-align:center;font:1rem system-ui}button{margin:auto}</style><body><main>"""
    (args.output / "preview.html").write_text(header + embed +
        "<p>Move your pointer around the mascot. Click or tap for a reaction.</p></main></body></html>")


if __name__ == "__main__":
    main()
