import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent

TOOLS = {"code_files", "files", "git", "search", "shell", "todo"}
MODES = {"discuss", "plan", "interactive", "custom", "auto", "auto-approve", "bypass-approvals", "dangerously-bypass-approvals"}
GROUPS = {"general", "engineering", "security"}
TEAMS = {"lead", "worker"}
TIERS = {"core", "optional"}
COWORKER_ID = re.compile(r"^[a-z0-9][a-z0-9_-]{0,63}$")
SKILL_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")


def split_frontmatter(text):
    if not text.startswith("---"):
        return None, text
    end = text.find("\n---", 3)
    if end == -1:
        return None, text
    return text[3:end], text[end + 4:].lstrip("\n")


def as_list(value):
    if value is None:
        return []
    if isinstance(value, str):
        return [v.strip() for v in value.split(",") if v.strip()]
    return [str(v).strip() for v in value]


def check_skill(path):
    problems = []
    raw, body = split_frontmatter(path.read_text(encoding="utf-8"))
    if raw is None:
        return ["missing frontmatter"]
    try:
        meta = yaml.safe_load(raw) or {}
    except yaml.YAMLError as error:
        return [f"frontmatter is not valid YAML: {error}"]
    lines = [line for line in raw.splitlines() if line.strip()]
    name = str(meta.get("name") or path.parent.name)
    description = meta.get("description")
    if not SKILL_NAME.match(name):
        problems.append(f"name {name!r} has characters OpenWorker won't accept")
    if name != path.parent.name:
        problems.append(f"name {name!r} doesn't match its folder {path.parent.name!r}")
    if not isinstance(description, str) or not description.strip():
        problems.append("description is missing")
    elif "\n" in description.strip():
        problems.append("description must be on one line")
    for line in lines:
        if line.lower().startswith("description:"):
            value = line.split(":", 1)[1].strip()
            if value[:1] in ("'", '"', ">", "|"):
                problems.append("description shouldn't be quoted or folded, OpenWorker reads it literally")
    if not body.strip():
        problems.append("no instructions after the frontmatter")
    return problems


def check_coworker(path):
    problems = []
    raw, body = split_frontmatter(path.read_text(encoding="utf-8"))
    if raw is None:
        return ["manifest must start with a --- frontmatter block"]
    try:
        meta = yaml.safe_load(raw) or {}
    except yaml.YAMLError as error:
        return [f"frontmatter is not valid YAML: {error}"]
    if not isinstance(meta, dict):
        return ["frontmatter must be key: value pairs"]

    coworker_id = str(meta.get("id") or "").strip()
    if not COWORKER_ID.match(coworker_id):
        problems.append(f"id {coworker_id!r} must be lowercase letters, digits, - or _")
    if not body.strip():
        problems.append("the system prompt (body) is empty")

    unknown = [t for t in as_list(meta.get("tools")) if t not in TOOLS]
    if unknown:
        problems.append(f"unknown tools {unknown}, use only {sorted(TOOLS)}")

    mode = str(meta.get("default_permission_mode", "interactive")).lower()
    if mode not in MODES:
        problems.append(f"default_permission_mode {mode!r} isn't valid")
    group = str(meta.get("group", "general") or "general").lower()
    if group not in GROUPS:
        problems.append(f"group {group!r} isn't valid")
    team = str(meta.get("team", "") or "").lower()
    if team and team not in TEAMS:
        problems.append(f"team {team!r} isn't valid")
    guidance = meta.get("approval_guidance", "")
    if not isinstance(guidance, str) or len(guidance) > 2400:
        problems.append("approval_guidance must be text under 2400 characters")

    connectors = meta.get("connectors")
    if isinstance(connectors, str):
        problems.append("connectors must be a list, 'all' only works for built-in coworkers")
        granted = set()
    else:
        granted = set(as_list(connectors)) if isinstance(connectors, list) else set()

    for item in meta.get("recommends") or []:
        if not isinstance(item, dict) or not ({"connector", "mcp"} & item.keys()):
            problems.append("each recommends item needs connector: or mcp:")
            continue
        if str(item.get("tier", "optional")).lower() not in TIERS:
            problems.append("recommends tier must be core or optional")
        if "connector" in item and item["connector"] not in granted:
            problems.append(f"recommends connector {item['connector']!r} but it isn't in connectors")

    skills_dir = path.parent / "skills"
    for skill in as_list(meta.get("skills")):
        if not (skills_dir / skill / "SKILL.md").is_file():
            problems.append(f"skill {skill!r} is listed but skills/{skill}/SKILL.md is missing")
    others = [p.name for p in path.parent.glob("*.md") if p != path]
    if others:
        problems.append(f"other .md files next to the manifest would be installed as coworkers too: {others}")
    return problems


def main():
    failures = 0
    checked = 0
    for path in sorted(ROOT.glob("skills/*/SKILL.md")) + sorted(ROOT.glob("coworkers/*/skills/*/SKILL.md")):
        checked += 1
        for problem in check_skill(path):
            failures += 1
            print(f"{path.relative_to(ROOT)}: {problem}")
    for path in sorted(ROOT.glob("coworkers/*/manifest.md")):
        checked += 1
        for problem in check_coworker(path):
            failures += 1
            print(f"{path.relative_to(ROOT)}: {problem}")
    for bundled in sorted(ROOT.glob("coworkers/*/skills/*/SKILL.md")):
        source = ROOT / "skills" / bundled.parent.name / "SKILL.md"
        if source.is_file() and source.read_text(encoding="utf-8") != bundled.read_text(encoding="utf-8"):
            failures += 1
            print(f"{bundled.relative_to(ROOT)}: out of sync with skills/{bundled.parent.name}, run scripts/sync.py")
    print(f"checked {checked} files, {failures} problem{'s' if failures != 1 else ''}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
