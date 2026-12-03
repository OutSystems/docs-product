#!/usr/bin/env python3
"""Checks that the icons in the suggest-visuals skill can't render as a blue "?".

Run directly: python3 test_icons.py

Mermaid draws a blue question mark, with no error, for an icon whose pack or
name doesn't exist. These tests read the skill's own Markdown files and fail
when:

* an icon index (icon-names/<pack>.txt) is empty, unsorted, duplicated or has
  a malformed name;
* an icon written in a recipe or example (`icon: "pack:name"`, or
  `service x(pack:name)`) uses a pack the renderer doesn't register, or a name
  that isn't in that pack's index;
* a name in the "confirmed to render" lists isn't in its index;
* a Mermaid example breaks an icon rule from brand-guidelines.md (`form`,
  `h`/`w`, an empty label, a node declared twice, a Font Awesome label, a
  single quote inside `themeCSS`, an `architecture-beta` diagram without
  `iconSize: 48` and, for `mdi` icons, a grey `themeCSS`).

The indexes are generated from the Iconify packs `@iconify-json/mdi`,
`@iconify-json/fa6-solid` and `@iconify-json/logos` (the sorted keys of each
`icons.json` `icons` object, one per line). Names in the confirmed lists were
also checked in the docs sandbox by hand; this suite can't render anything.
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = SKILL_DIR.parent.parent
INDEX_DIR = SKILL_DIR / "icon-names"
PACKS = ("mdi", "fa6-solid", "logos")

# Files that carry icon examples. Files missing in a consumer repo are skipped.
MARKDOWN_FILES = [
    SKILL_DIR / "SKILL.md",
    SKILL_DIR / "brand-guidelines.md",
    SKILL_DIR / "visual-rules.md",
    REPO_ROOT / "ai-skills" / "create-diagram.md",
    REPO_ROOT / ".github" / "doc-styles" / "visual-assets.md",
]

NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
# `icon: "mdi:server"` inside a flowchart node, `service x(mdi:server)[Label]`
# and `group x(mdi:cloud-outline)[Label]` in architecture-beta.
FLOWCHART_ICON_RE = re.compile(r"""icon:\s*["']([^"']+)["']""")
ARCH_ICON_RE = re.compile(r"^\s*(?:service|group)\s+\w+\(([^)]+)\)", re.M)
# Placeholders used in prose such as `icon: "mdi:name"`.
PLACEHOLDER_NAMES = {"name"}
# Mermaid's own icons in architecture-beta (no pack prefix); allowed there.
ARCH_BUILTIN = {"cloud", "database", "disk", "internet", "server"}


def load_index(pack: str) -> list[str]:
    path = INDEX_DIR / f"{pack}.txt"
    return path.read_text(encoding="utf-8").splitlines()


INDEX = {pack: set(load_index(pack)) for pack in PACKS}


def mermaid_blocks(text: str) -> list[str]:
    return re.findall(r"```mermaid\n(.*?)```", text, re.S)


def icon_refs(text: str) -> list[str]:
    refs = FLOWCHART_ICON_RE.findall(text)
    refs += [r for r in ARCH_ICON_RE.findall(text) if ":" in r or r in ARCH_BUILTIN]
    return refs


def existing_files() -> list[Path]:
    return [p for p in MARKDOWN_FILES if p.exists()]


class IndexFiles(unittest.TestCase):
    def test_indexes_are_present_and_not_empty(self):
        for pack in PACKS:
            with self.subTest(pack=pack):
                self.assertTrue((INDEX_DIR / f"{pack}.txt").exists(), f"icon-names/{pack}.txt is missing")
                self.assertGreater(len(INDEX[pack]), 100, f"icon-names/{pack}.txt looks truncated")

    def test_indexes_are_sorted_unique_and_well_formed(self):
        for pack in PACKS:
            lines = load_index(pack)
            with self.subTest(pack=pack):
                self.assertEqual(lines, sorted(lines), f"{pack}.txt is not sorted")
                self.assertEqual(len(lines), len(set(lines)), f"{pack}.txt has duplicate names")
                bad = [n for n in lines if not NAME_RE.match(n)]
                self.assertEqual(bad, [], f"{pack}.txt has malformed names: {bad[:5]}")

    def test_index_files_have_unix_line_endings(self):
        for pack in PACKS:
            with self.subTest(pack=pack):
                raw = (INDEX_DIR / f"{pack}.txt").read_bytes()
                self.assertNotIn(b"\r", raw, f"{pack}.txt has CRLF line endings; a whole-line search would miss every name")


class ReferencedIcons(unittest.TestCase):
    def test_every_icon_in_the_docs_exists_in_its_pack(self):
        problems = []
        for path in existing_files():
            for ref in icon_refs(path.read_text(encoding="utf-8")):
                if ":" not in ref:
                    if ref not in ARCH_BUILTIN:
                        problems.append(f"{path.name}: '{ref}' has no pack prefix")
                    continue
                pack, name = ref.split(":", 1)
                if name in PLACEHOLDER_NAMES:
                    continue
                if pack not in PACKS:
                    problems.append(f"{path.name}: '{ref}' uses a pack the renderer doesn't register")
                elif name not in INDEX[pack]:
                    problems.append(f"{path.name}: '{ref}' is not in icon-names/{pack}.txt")
        self.assertEqual(problems, [], "\n".join(problems))

    def test_confirmed_lists_exist_in_the_indexes(self):
        text = (SKILL_DIR / "brand-guidelines.md").read_text(encoding="utf-8")
        marker = "These names are already verified"
        self.assertTrue(
            marker in text,
            f"brand-guidelines.md no longer contains '{marker}'; update the marker in this test to the new wording",
        )
        # The confirmed lists are the run of "* `pack`: ..." bullets right after
        # the marker (blank lines allowed); the run ends at the first other line.
        # Nothing depends on which pack comes last or on their order.
        bullets = []
        for line in text[text.index(marker):].splitlines()[1:]:
            if not line.strip():
                if bullets:
                    break
                continue
            if not line.startswith("* `"):
                break
            bullets.append(line)
        found = 0
        packs_seen = set()
        problems = []
        for line in bullets:
            m = re.match(r"\* `([^`]+)`[^:]*:\s*(.*)", line)
            if not m:
                continue
            pack = m.group(1)
            if pack not in PACKS:
                problems.append(f"'{pack}' is listed as confirmed but is not a registered pack")
                continue
            packs_seen.add(pack)
            for name in re.findall(r"`([^`]+)`", m.group(2)):
                found += 1
                if name not in INDEX[pack]:
                    problems.append(f"{pack}:{name} is not in icon-names/{pack}.txt")
        self.assertEqual(
            packs_seen, set(PACKS),
            f"the confirmed lists should cover every pack; found {sorted(packs_seen)}",
        )
        self.assertGreaterEqual(found, 30, "the confirmed lists were cut short")
        self.assertEqual(problems, [], "\n".join(problems))


class MermaidExamples(unittest.TestCase):
    def blocks_with_icons(self):
        for path in existing_files():
            for block in mermaid_blocks(path.read_text(encoding="utf-8")):
                if "icon:" in block or re.search(r"^\s*(service|group)\s", block, re.M):
                    yield path.name, block

    def test_there_are_icon_examples_to_check(self):
        self.assertGreaterEqual(len(list(self.blocks_with_icons())), 2)

    def test_icon_nodes_follow_the_node_rules(self):
        problems = []
        for name, block in self.blocks_with_icons():
            declared = []
            for m in re.finditer(r"(\w+)@\{([^}]*)\}", block):
                node, body = m.group(1), m.group(2)
                declared.append(node)
                if re.search(r"\bform\s*:", body):
                    problems.append(f"{name}: node {node} sets form")
                if re.search(r"\b[hw]\s*:", body):
                    problems.append(f"{name}: node {node} sets a size (h or w)")
                label = re.search(r"label:\s*[\"']([^\"']*)[\"']", body)
                if not label or not label.group(1).strip():
                    problems.append(f"{name}: node {node} has no label")
            dupes = {n for n in declared if declared.count(n) > 1}
            if dupes:
                problems.append(f"{name}: node(s) declared twice: {sorted(dupes)}")
            if "fa:fa-" in block:
                problems.append(f"{name}: uses a Font Awesome label")
        self.assertEqual(problems, [], "\n".join(problems))

    def test_no_single_quote_inside_themecss(self):
        problems = []
        for name, block in self.blocks_with_icons():
            for m in re.finditer(r'"themeCSS"\s*:\s*"((?:[^"\\]|\\.)*)"', block):
                if "'" in m.group(1):
                    problems.append(f"{name}: themeCSS contains a single quote")
        self.assertEqual(problems, [], "\n".join(problems))

    def test_architecture_diagrams_use_the_standard_icon_size_and_color(self):
        problems = []
        for name, block in self.blocks_with_icons():
            if "architecture-beta" not in block:
                continue
            if not re.search(r'"iconSize"\s*:\s*48\b', block):
                problems.append(f"{name}: an architecture-beta example has no iconSize 48")
            if re.search(r"\(mdi:", block) and "fill: #686E76" not in block:
                problems.append(f"{name}: an architecture-beta example with mdi icons has no grey themeCSS (icons render black)")
        self.assertEqual(problems, [], "\n".join(problems))

    def test_icons_are_never_used_in_sequence_mindmap_or_er_examples(self):
        problems = []
        for path in existing_files():
            for block in mermaid_blocks(path.read_text(encoding="utf-8")):
                kind = re.search(r"^(sequenceDiagram|mindmap|erDiagram)\b", block, re.M)
                if kind and ("icon:" in block or "fa:fa-" in block):
                    problems.append(f"{path.name}: {kind.group(1)} example contains an icon")
        self.assertEqual(problems, [], "\n".join(problems))


if __name__ == "__main__":
    unittest.main(verbosity=2)
