import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

for bundled in sorted(ROOT.glob("coworkers/*/skills/*/SKILL.md")):
    source = ROOT / "skills" / bundled.parent.name / "SKILL.md"
    if source.is_file():
        shutil.copyfile(source, bundled)
        print(f"synced {bundled.relative_to(ROOT)}")
