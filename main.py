"""Wisp Open golf card: 3 holes, 486 bytes."""

from pathlib import Path
import shutil

src = Path(__file__).with_name("entry.png")
out = Path("/output/entry.png")
out.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(src, out)
