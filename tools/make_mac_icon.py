"""Build assets/DVSynq.icns from dvsynq/static/logo.svg on Apple's icon grid (824 px tile in a 1024 px canvas).

    python tools/make_mac_icon.py        (needs: pip install cairosvg pillow)
"""
import io
from pathlib import Path

import cairosvg
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
svg = (ROOT / "dvsynq" / "static" / "logo.svg").read_bytes()
tile = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg, output_width=824, output_height=824))).convert("RGBA")
icon = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
icon.alpha_composite(tile, (100, 100))
icon.save(ROOT / "assets" / "DVSynq.icns")
icon.resize((512, 512), Image.LANCZOS).save(ROOT / "assets" / "dvsynq.png")
print("icon written")
