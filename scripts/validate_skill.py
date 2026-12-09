#!/usr/bin/env python3
"""Validate the public skill package without third-party dependencies."""

from __future__ import annotations

import csv
import io
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "evidence-based-scientific-writing-editor"
SKILL_DIR = ROOT / "skills" / SKILL_NAME
ERRORS: list[str] = []


def require(condition: bool, message: str) -> None:
    if not condition:
        ERRORS.append(message)


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError as error:
        ERRORS.append(f"Cannot read {path.relative_to(ROOT)}: {error}")
        return ""


def validate_skill_file() -> None:
    skill_path = SKILL_DIR / "SKILL.md"
    text = read(skill_path)
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    require(match is not None, "SKILL.md must start with YAML frontmatter.")
    if not match:
        return

    fields = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    require(set(fields) == {"name", "description"}, "SKILL.md frontmatter must contain only name and description.")
    require(fields.get("name") == SKILL_NAME, "SKILL.md name must match the skill directory name.")
    require(len(fields.get("description", "")) >= 80, "SKILL.md description should include concrete trigger context.")
    require("figure-led" in fields.get("description", "").lower(), "SKILL.md description must name figure-led manuscript work.")
    for resource in ("assets/evidence-ledger.md", "assets/figure-route.md", "assets/revision-report.md"):
        require(resource in text, f"SKILL.md must reference {resource}.")


def validate_agent_metadata() -> None:
    text = read(SKILL_DIR / "agents" / "openai.yaml")
    require('display_name: "Evidence-Based Scientific Writing Editor"' in text, "openai.yaml display name is missing or stale.")
    prompt = re.search(r'default_prompt:\s*"([^"]*)"', text)
    require(prompt is not None and f"${SKILL_NAME}" in prompt.group(1), "openai.yaml default prompt must invoke the skill explicitly.")


def validate_templates() -> None:
    requirements = {
        "assets/evidence-ledger.md": ("Claim", "Conditions and comparison", "Editorial action"),
        "assets/figure-route.md": ("Reader question", "Claim enabled", "Main-text job"),
        "assets/revision-report.md": ("Central diagnosis", "Unresolved evidence gaps", "Verification"),
    }
    for relative, markers in requirements.items():
        text = read(SKILL_DIR / relative)
        for marker in markers:
            require(marker in text, f"{relative} is missing the '{marker}' field.")


def validate_examples() -> None:
    expected = ("01-results-mechanism-mix", "02-discussion-claim-strength", "03-figure-route")
    for name in expected:
        directory = ROOT / "examples" / name
        require((directory / "source.md").is_file(), f"Example {name} is missing source.md.")
        require((directory / "audit.md").is_file(), f"Example {name} is missing audit.md.")
    require((ROOT / "examples" / "README.md").is_file(), "Examples directory is missing README.md.")


def validate_evaluation_suite() -> None:
    suite_path = ROOT / "evaluation" / "cases.json"
    try:
        suite = json.loads(read(suite_path))
    except json.JSONDecodeError as error:
        ERRORS.append(f"evaluation/cases.json is not valid JSON: {error}")
        return

    require(suite.get("suite") == SKILL_NAME, "Evaluation suite name does not match the skill name.")
    require(isinstance(suite.get("version"), str) and suite["version"], "Evaluation suite needs a version string.")
    cases = suite.get("cases")
    require(isinstance(cases, list) and len(cases) >= 12, "Evaluation suite must contain at least 12 cases.")
    if not isinstance(cases, list):
        return

    identifiers = set()
    valid_modes = {"audit", "plan", "revise", "draft"}
    required_fields = ("id", "title", "mode", "prompt", "source", "must_detect", "must_preserve", "must_not_do")
    for case in cases:
        label = case.get("id", "<missing id>") if isinstance(case, dict) else "<invalid case>"
        require(isinstance(case, dict), f"{label}: case must be an object.")
        if not isinstance(case, dict):
            continue
        for field in required_fields:
            require(field in case, f"{label}: missing '{field}'.")
        identifier = case.get("id")
        require(isinstance(identifier, str) and re.fullmatch(r"E\d{2}", identifier) is not None, f"{label}: id must use E## format.")
        require(identifier not in identifiers, f"{label}: duplicate evaluation id.")
        identifiers.add(identifier)
        require(case.get("mode") in valid_modes, f"{label}: unsupported mode.")
        require(isinstance(case.get("source"), str) and len(case["source"]) >= 50, f"{label}: source is too short.")
        for field in ("must_detect", "must_preserve", "must_not_do"):
            value = case.get(field)
            require(isinstance(value, list) and value and all(isinstance(item, str) and item for item in value), f"{label}: '{field}' must be a non-empty string list.")


def validate_public_docs() -> None:
    english_pages = (
        "README.md",
        "docs/rules.md",
        "examples/README.md",
        "examples/04-water-uptake/README.md",
        "examples/05-light-sensor/README.md",
    )
    for relative in english_pages:
        english = ROOT / relative
        chinese = english.with_suffix(".zh-CN.md")
        for page, alternate in ((english, chinese), (chinese, english)):
            text = read(page)
            links = re.findall(r"\]\(([^)\s]+)\)", text)
            label = page.relative_to(ROOT)
            require(alternate.name in links, f"{label}: missing link to the other language.")
            for link in links:
                url = urlsplit(link)
                if not url.scheme and not url.netloc and url.path:
                    require((page.parent / unquote(url.path)).exists(), f"{label}: broken relative link {link}.")

    catalog = read(SKILL_DIR / "references" / "rule-catalog.csv")
    expected = [(row["rule_id"], row["confidence"]) for row in csv.DictReader(io.StringIO(catalog))]
    require(len(expected) == 14, "The frozen rule catalog must contain 14 rules.")
    for relative in ("docs/rules.md", "docs/rules.zh-CN.md"):
        text = read(ROOT / relative)
        actual = re.findall(r"^\| (R\d{2}) \| (STRONG|PROBABLE|TENTATIVE)\b", text, re.MULTILINE)
        require(actual == expected, f"{relative}: rule IDs or confidence labels differ from the catalog.")


def main() -> int:
    required_paths = (
        ROOT / "README.md",
        SKILL_DIR / "references" / "editorial-method.md",
        SKILL_DIR / "references" / "rule-catalog.csv",
        ROOT / "evaluation" / "README.md",
        ROOT / "evaluation" / "rubric.md",
    )
    for path in required_paths:
        require(path.is_file(), f"Missing required file: {path.relative_to(ROOT)}")

    validate_skill_file()
    validate_agent_metadata()
    validate_templates()
    validate_examples()
    validate_evaluation_suite()
    validate_public_docs()

    if ERRORS:
        print("Skill package validation failed:")
        for error in ERRORS:
            print(f"- {error}")
        return 1

    count = len(json.loads((ROOT / "evaluation" / "cases.json").read_text(encoding="utf-8"))["cases"])
    print(
        "Skill package validation passed: 3 example fixtures, 2 bilingual walkthroughs, "
        f"{count} evaluation cases, and reusable report templates."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
