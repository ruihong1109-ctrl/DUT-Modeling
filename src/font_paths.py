"""Resolve locally supplied fonts for both Blender and standalone scripts."""
import os
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FONT_DIR = ROOT / Path(os.environ.get("DUT_FONT_DIR") or "env/fonts").expanduser()


def font_path(name):
    return str(FONT_DIR / name)
