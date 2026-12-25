"""Checks settings.yml after a merge: no conflict markers left, region is known."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from report import write_report
root = pathlib.Path(__file__).parent.parent
text = (root / 'settings.yml').read_text()
ok = '<<<<<<<' not in text and any(r in text for r in ('north', 'south', 'west', 'east'))
write_report(root, ok)
print('settings ok' if ok else 'settings broken')
