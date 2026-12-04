#!/usr/bin/env python3
"""Validate BLRX Studio skill repository structure, frontmatter, links, exclusions, and secret hygiene."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

MAX_SKILL_CHARS = 12_000
MAX_DESC_CHARS = 350
MAX_REPO_BYTES = 5 * 1024 * 1024

REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SECURITY.md",
    "THIRD_PARTY_NOTICES.md",
    ".gitignore",
    ".gitattributes",
    "rules/00_always_on.md",
    "tools/validate.py",
    "tools/make_assets.py",
    "assets/logo-dark.svg",
    "assets/logo-light.svg",
    "assets/banner-dark.png",
    "assets/banner-light.png",
    "assets/social-preview.png",
    ".github/workflows/validate.yml",
]

EXPECTED_SKILLS = [
    "blrx-start",
    "blrx-create",
    "blrx-edit",
    "blrx-master-system",
    "blrx-style-profiles",
    "blrx-qa-scorecard",
    "blrx-audio",
    "blrx-visuals",
    "blrx-free-resources",
    "blrx-story-direction",
    "blrx-posting-package",
]

FORBIDDEN_STRINGS = [
    r"C:\\Users\\Dell",
    r"C:/Users/Dell",
    r"\bRudresh\b",
    r"\bJarvis\b",
    r"\bmyagent\b",
    r"\breel-studio\b",
    r"G:\\My Drive",
    r"G:/My Drive",
    r"D:\\BLRX-Skills",
    r"D:/BLRX-Skills",
    r"mcp_config\.json",
    r"woopsocial",
    r"vyralcontent\.com",
    r"utm_source",
    r"change numbers, not structure",
    r"distraction test",
    r"slide-deck",
    r"maker and checker",
    r"\bthe spine\b",
    r"quality bar",
]

SECRET_PATTERNS = [
    r"ghp_[A-Za-z0-9]{20,}",
    r"github_pat_[A-Za-z0-9_]{20,}",
    r"sk-[A-Za-z0-9]{20,}",
    r"AIza[0-9A-Za-z\-_]{20,}",
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
]

FORBIDDEN_EXTS = {".mp4", ".mov", ".mkv", ".wav", ".mp3", ".m4a", ".ttf", ".otf", ".woff2", ".pdf", ".zip"}


def check_frontmatter(skill_md: Path, errors: list[str]) -> None:
    text = skill_md.read_text(encoding="utf-8")
    if len(text) > MAX_SKILL_CHARS:
        errors.append(f"{skill_md}: {len(text)} chars exceeds {MAX_SKILL_CHARS}")
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, flags=re.S)
    if not m:
        errors.append(f"{skill_md}: missing YAML frontmatter")
        return
    fm = m.group(1)
    name_m = re.search(r"^name:\s*(.+)$", fm, flags=re.M)
    desc_m = re.search(r"^description:\s*(.+)$", fm, flags=re.M)
    if not name_m:
        errors.append(f"{skill_md}: missing 'name' in frontmatter")
    elif name_m.group(1).strip() != skill_md.parent.name:
        errors.append(f"{skill_md}: name '{name_m.group(1).strip()}' != folder '{skill_md.parent.name}'")
    if not desc_m:
        errors.append(f"{skill_md}: missing single-line 'description' in frontmatter")
    else:
        raw_desc = desc_m.group(1).strip()
        if not ((raw_desc.startswith('"') and raw_desc.endswith('"')) or (raw_desc.startswith("'") and raw_desc.endswith("'"))) and ": " in raw_desc:
            errors.append(f"{skill_md}: unquoted description contains ': ' (breaks strict YAML parsers)")
        desc = raw_desc.strip('"').strip("'")
        if len(desc) > MAX_DESC_CHARS:
            errors.append(f"{skill_md}: description length {len(desc)} > {MAX_DESC_CHARS}")


def check_links(md_file: Path, errors: list[str]) -> int:
    text = md_file.read_text(encoding="utf-8")
    count = 0
    for m in re.finditer(r"!?\[[^\]]*\]\(([^)]+)\)", text):
        target = m.group(1).strip().split("#")[0]
        if not target or target.startswith(("http://", "https://", "mailto:", "customization://")):
            continue
        resolved = (md_file.parent / target).resolve()
        count += 1
        if not resolved.exists():
            errors.append(f"{md_file.relative_to(ROOT)}: broken link '{target}' -> '{resolved}'")
    return count


def main() -> int:
    errors: list[str] = []

    for rel in REQUIRED_FILES:
        if not (ROOT / rel).exists():
            errors.append(f"Missing required file: {rel}")

    skill_dirs = sorted(p.name for p in (ROOT / "skills").iterdir() if p.is_dir()) if (ROOT / "skills").exists() else []
    if skill_dirs != sorted(EXPECTED_SKILLS):
        errors.append(f"Skill set mismatch: found={skill_dirs}, expected={sorted(EXPECTED_SKILLS)}")

    for skill in EXPECTED_SKILLS:
        sdir = ROOT / "skills" / skill
        smd = sdir / "SKILL.md"
        if not smd.exists():
            errors.append(f"Missing SKILL.md for {skill}")
            continue
        check_frontmatter(smd, errors)
        if not (sdir / "references").is_dir() or not list((sdir / "references").glob("*")):
            errors.append(f"Missing non-empty references/ subfolder in skills/{skill}")

    total_bytes = 0
    link_count = 0
    for f in ROOT.rglob("*"):
        if ".git" in f.parts or not f.is_file():
            continue
        size = f.stat().st_size
        total_bytes += size
        if f.suffix.lower() in FORBIDDEN_EXTS:
            errors.append(f"Forbidden binary/media extension in repo: {f.relative_to(ROOT)}")
        if f.suffix.lower() in {".md", ".py", ".yml", ".yaml", ".json", ".csv", ".txt", ".svg"}:
            content = f.read_text(encoding="utf-8", errors="replace")
            if f.name != "validate.py":
                for pat in FORBIDDEN_STRINGS:
                    if re.search(pat, content, flags=re.I):
                        errors.append(f"Forbidden string /{pat}/ in {f.relative_to(ROOT)}")
            for pat in SECRET_PATTERNS:
                if re.search(pat, content):
                    errors.append(f"Potential secret /{pat}/ in {f.relative_to(ROOT)}")
            if f.suffix.lower() == ".md":
                link_count += check_links(f, errors)

    if total_bytes > MAX_REPO_BYTES:
        errors.append(f"Repo size {total_bytes} bytes exceeds {MAX_REPO_BYTES} bytes")

    print(f"Checked {len(EXPECTED_SKILLS)} skills, {link_count} relative links, total size {total_bytes} bytes")
    if errors:
        print("VALIDATION FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1
    print("VALIDATION PASSED: 0 errors")
    return 0


if __name__ == "__main__":
    sys.exit(main())
