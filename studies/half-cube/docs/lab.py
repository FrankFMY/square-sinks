"""Build the offline calculator. All intervals are computed in JavaScript."""
from pathlib import Path

root = Path(__file__).resolve().parent
template = (root/'lab.template').read_text(encoding="utf8")
(root/'Half-Cube-Lab.html').write_text(template.replace('@EDITION@', '31.12.2026'), encoding="utf8")
