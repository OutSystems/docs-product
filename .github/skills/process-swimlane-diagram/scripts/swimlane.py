#!/usr/bin/env python3
"""Generate a swimlane process diagram as SVG from a JSON spec.

Usage: python3 swimlane.py SPEC.json OUTPUT.svg [--border]

The spec places every element with explicit coordinates, so the layout
is deterministic and each edge follows the route you define. See
examples/semantic-search-process.json for a complete spec.

Colors, the font, and the lane-label style come from a theme in the themes
folder. The spec picks one with its "theme" key and can override single
tokens. Every theme color must be in the approved palette of the
validate-svgs skill, so the SVG passes that skill.

The SVG imports into Figma without fixes: each element sits in a group whose
id becomes the Figma layer name, arrowheads are plain paths, and text uses
explicit baselines. The SVG has no drop shadow, because the designer applies
the team's shadow effect style to the frame in Figma. Pass --border to draw
a light frame around the canvas for a standalone preview.
"""
import json
import re
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
THEMES_DIR = HERE.parent / "themes"
VALIDATE_SVGS_SCRIPTS = HERE.parents[1] / "validate-svgs" / "scripts"
DEFAULT_THEME = "classic"

LANE_X = 30
SIDES = ("top", "bottom", "left", "right")
TOP_LEVEL_KEYS = ("width", "height", "phases", "lanes", "cards", "edges")
RIGHT_MARGIN = 24  # space to leave on the right of the last card
CHAR_WIDTH = 8.2  # average width in px of one character of 15 px Inter
FIT_SLACK = 8  # px a line can come within of the card edge before it is flagged
MAX_CARD_LINES = 2
BASELINE_SHIFT = 0.35  # baseline offset below the visual center of a line, in em
HEAD_LENGTH, HEAD_HALF_WIDTH = 10, 5  # arrowhead size in px
LANE_STYLES = ("block", "text")
COLOR_TOKENS = ("ink", "muted", "badge", "badge_text", "card_fill", "card_stroke", "edge",
                "rule", "divider", "lane_fill", "lane_text", "lane_tool_text")
NUMBER_TOKENS = ("badge_weight", "heading_weight", "card_stroke_width")
THEME_TOKENS = ("description", "font", "lane_style") + COLOR_TOKENS + NUMBER_TOKENS


def load_spec(spec_path):
    """Read the spec, or exit with a plain message that says what to fix."""
    try:
        with open(spec_path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        sys.exit(f"❌ The spec file {spec_path} doesn't exist. Check the path, "
                 "or copy examples/semantic-search-process.json and edit it.")
    except UnicodeDecodeError:
        sys.exit(f"❌ The spec file {spec_path} isn't UTF-8 text. Save it as UTF-8 and run again.")
    except json.JSONDecodeError as e:
        sys.exit(f"❌ The spec file {spec_path} isn't valid JSON: {e.msg} at line {e.lineno}, "
                 f"column {e.colno}. Fix the syntax and run again.")


def theme_names():
    return sorted(p.stem for p in THEMES_DIR.glob("*.json"))


def approved_colors():
    """Return the validate-svgs palette as a set of lowercase hex codes, or None if it isn't installed."""
    if not (VALIDATE_SVGS_SCRIPTS / "check_svg.py").is_file():
        return None
    sys.path.insert(0, str(VALIDATE_SVGS_SCRIPTS))
    try:
        from check_svg import APPROVED_COLORS
        return set(APPROVED_COLORS)
    except ImportError:
        return None
    finally:
        sys.path.remove(str(VALIDATE_SVGS_SCRIPTS))


def resolve_theme(spec, errors, warnings):
    """Return the theme tokens the spec asks for, adding plain messages to errors and warnings."""
    value = spec.get("theme", DEFAULT_THEME)
    overrides = {}
    if isinstance(value, dict):
        overrides = {k: v for k, v in value.items() if k != "base"}
        value = value.get("base", DEFAULT_THEME)
    if not isinstance(value, str):
        errors.append('"theme" must be a theme name, or an object with a "base" theme name and '
                      "the tokens to override.")
        return None
    path = THEMES_DIR / f"{value}.json"
    if not path.is_file():
        errors.append(f"The theme '{value}' doesn't exist. Use one of: {', '.join(theme_names())}.")
        return None
    with open(path, encoding="utf-8") as f:
        theme = json.load(f)
    unknown = sorted(set(overrides) - set(THEME_TOKENS))
    errors.extend(f"The theme token \"{k}\" doesn't exist. Use one of: {', '.join(THEME_TOKENS[1:])}."
                  for k in unknown)
    theme.update({k: v for k, v in overrides.items() if k in THEME_TOKENS})
    if "font" in spec:
        theme["font"] = spec["font"]

    if theme.get("lane_style") not in LANE_STYLES:
        errors.append(f"The theme \"lane_style\" is '{theme.get('lane_style')}'. Use one of: "
                      f"{', '.join(LANE_STYLES)}.")
    for k in NUMBER_TOKENS:
        if not isinstance(theme.get(k), (int, float)) or isinstance(theme.get(k), bool):
            errors.append(f'The theme token "{k}" must be a number.')
    palette = approved_colors()
    if palette is None:
        warnings.append("The validate-svgs skill isn't installed next to this skill, so the theme colors "
                        "weren't checked against the approved palette.")
    for k in COLOR_TOKENS:
        color = theme.get(k)
        if not (isinstance(color, str) and re.fullmatch(r"#[0-9A-Fa-f]{6}", color)):
            errors.append(f'The theme token "{k}" must be a 6-digit hex color, such as "#1783EF".')
        elif palette is not None and color.lower() not in palette:
            errors.append(f'The theme token "{k}" is {color}, which isn\'t in the approved palette of the '
                          "validate-svgs skill. Pick a color from that palette.")
    return theme


def is_point(value):
    return (isinstance(value, list) and len(value) == 2
            and all(isinstance(n, (int, float)) and not isinstance(n, bool) for n in value))


def label_lines(value):
    """Return a lane label as a list of lines. A label is a string or a list of strings."""
    return [value] if isinstance(value, str) else value


def validate_spec(spec):
    """Return (errors, warnings, theme). errors and warnings are lists of plain sentences.

    An error means the diagram can't be drawn, or would be drawn wrong. A warning
    means it is drawn but probably needs a change, such as text that is too wide.
    """
    errors, warnings = [], []
    if not isinstance(spec, dict):
        return ["The spec must be a JSON object. Start from examples/semantic-search-process.json."], warnings, None

    missing = [k for k in TOP_LEVEL_KEYS if k not in spec]
    errors += [f'The spec has no "{k}" key. Add it, as in examples/semantic-search-process.json.'
               for k in missing]
    for key in ("phases", "lanes", "cards", "edges"):
        if key in spec and not isinstance(spec[key], list):
            errors.append(f'"{key}" must be a list.')
    for key in ("width", "height"):
        if key in spec and (not isinstance(spec[key], (int, float)) or isinstance(spec[key], bool)):
            errors.append(f'"{key}" must be a number of pixels.')
    theme = resolve_theme(spec, errors, warnings)
    if errors:
        return errors, warnings, theme

    def items_with_keys(kind, items, keys):
        valid = []
        for i, item in enumerate(items, 1):
            gone = [k for k in keys if not isinstance(item, dict) or k not in item]
            errors.extend(f'{kind} {i} has no "{k}" key. Add it, as in the example spec.' for k in gone)
            if not gone:
                valid.append(item)
        return valid

    items_with_keys("Phase", spec["phases"], ("title", "x"))
    lanes = items_with_keys("Lane", spec["lanes"], ("label", "top", "bottom"))
    for i, lane in enumerate(lanes, 1):
        lines = label_lines(lane["label"])
        if not (isinstance(lines, list) and lines and all(isinstance(l, str) for l in lines)):
            errors.append(f'Lane {i}: "label" must be a string, or a list of lines of text.')
    items_with_keys("Caption", spec.get("captions", []), ("x", "y", "text"))
    cards = items_with_keys("Card", spec["cards"], ("id", "x", "y", "lines"))
    for x in spec.get("dividers", []):
        if not isinstance(x, (int, float)) or isinstance(x, bool):
            errors.append(f'"dividers" must hold x positions as numbers, but it holds {x!r}.')

    width, height = spec["width"], spec["height"]
    card_w, card_h = spec.get("card_width", 150), spec.get("card_height", 60)
    labels_end = LANE_X + spec.get("lane_label_width", 150)

    seen = set()
    for c in cards:
        name = c["id"]
        if name in seen:
            errors.append(f"The card id '{name}' is used by more than one card. Give each card its own id.")
        seen.add(name)
        lines = c["lines"]
        if not (isinstance(lines, list) and lines and all(isinstance(l, str) for l in lines)):
            errors.append(f'Card \'{name}\': "lines" must be a list of one or two lines of text.')
        else:
            if len(lines) > MAX_CARD_LINES:
                warnings.append(f"Card '{name}' has {len(lines)} lines, and a card holds {MAX_CARD_LINES}. "
                                "Shorten the label, for example to a verb and an object.")
            for line in lines:
                est = len(line) * CHAR_WIDTH
                if est > card_w - FIT_SLACK:
                    warnings.append(f"Card '{name}': the line \"{line}\" is about {est:.0f} px wide and may "
                                    f"not fit the {card_w} px card. Shorten it or split it into two lines.")
        if c["x"] < labels_end:
            errors.append(f"Card '{name}' at x={c['x']} overlaps the lane labels, which end at x={labels_end}. "
                          "Move the card to the right, or reduce lane_label_width.")
        if c["x"] + card_w > width - RIGHT_MARGIN:
            errors.append(f"Card '{name}' ends at x={c['x'] + card_w}, which leaves less than {RIGHT_MARGIN} px "
                          f"before the canvas edge at x={width}. Move the card to the left, or increase width.")
        if c["y"] < 0 or c["y"] + card_h > height:
            errors.append(f"Card '{name}' at y={c['y']} falls outside the canvas height of {height}. "
                          "Move the card, or increase height.")
    for i, a in enumerate(cards):
        for b in cards[i + 1:]:
            if a["id"] != b["id"] and a["x"] < b["x"] + card_w and b["x"] < a["x"] + card_w \
                    and a["y"] < b["y"] + card_h and b["y"] < a["y"] + card_h:
                errors.append(f"Cards '{a['id']}' and '{b['id']}' overlap. Move one of them to its own "
                              "column or sub-row.")

    ids = sorted(seen)
    known = f" The card ids are: {', '.join(ids)}." if 0 < len(ids) <= 12 else ""
    for i, e in enumerate(spec["edges"], 1):
        label = f"Edge {i}"
        if not isinstance(e, dict):
            errors.append(f"{label} must be a JSON object.")
            continue
        if "points" in e:
            if not (isinstance(e["points"], list) and len(e["points"]) >= 2
                    and all(is_point(p) for p in e["points"])):
                errors.append(f'{label}: "points" must be a list of at least two [x, y] pairs.')
            continue
        errors.extend(f'{label} has no "{k}" key. Add it, or give the whole route with "points".'
                      for k in ("from", "from_side", "to", "to_side") if k not in e)
        for end, side in (("from", "from_side"), ("to", "to_side")):
            if end in e and e[end] not in seen:
                errors.append(f"{label}: \"{end}\" is '{e[end]}', but no card has that id. "
                              f"Check the spelling.{known}")
            if side in e and e[side] not in SIDES:
                errors.append(f"{label}: \"{side}\" is '{e[side]}', which isn't a card side. "
                              f"Use one of: {', '.join(SIDES)}.")
        if "via" in e and not (isinstance(e["via"], list) and all(is_point(p) for p in e["via"])):
            errors.append(f'{label}: "via" must be a list of [x, y] pairs.')
    return errors, warnings, theme


def warn(message):
    line = f"⚠️ {message}"
    try:
        print(line, file=sys.stderr)
    except UnicodeEncodeError:  # a console code page that can't print the marker
        print(line.encode("ascii", "replace").decode("ascii"), file=sys.stderr)


def num(value):
    """Format a coordinate without a trailing .0, so the SVG stays short and stable."""
    value = round(float(value), 2)
    return str(int(value)) if value == int(value) else f"{value:g}"


def layer_id(*parts):
    """Build an SVG id that Figma shows as the layer name."""
    return "-".join(re.sub(r"[^A-Za-z0-9_-]+", "-", str(p)).strip("-") for p in parts if str(p) != "")


def arrow(points, head=HEAD_LENGTH, half=HEAD_HALF_WIDTH):
    """Return (line points, head triangle) for a route, shortening the line so it ends at the head's base."""
    (x1, y1), (x2, y2) = points[-2], points[-1]
    dx, dy = x2 - x1, y2 - y1
    length = (dx * dx + dy * dy) ** 0.5 or 1
    ux, uy = dx / length, dy / length
    bx, by = x2 - ux * head, y2 - uy * head
    line = points[:-1] + [(bx, by)]
    triangle = [(x2, y2), (bx - uy * half, by + ux * half), (bx + uy * half, by - ux * half)]
    return line, triangle


def main(spec_path, out_path, border=False):
    spec = load_spec(spec_path)
    errors, warnings, t = validate_spec(spec)
    for message in warnings:
        warn(message)
    if errors:
        sys.exit("\n".join(
            [f"❌ {len(errors)} problem{'s' if len(errors) > 1 else ''} in {spec_path}:"]
            + [f"* {e}" for e in errors] + ["Fix the spec and run again."]))

    width, height = spec["width"], spec["height"]
    card_w = spec.get("card_width", 150)
    card_h = spec.get("card_height", 60)
    lane_x, lane_w = LANE_X, spec.get("lane_label_width", 150)
    out = []

    def text(x, y, lines, size=15, weight=400, fill=t["ink"], anchor="middle", lh=19):
        """Center the block of lines on y, with an explicit baseline for each line."""
        y0 = y - (len(lines) - 1) * lh / 2 + BASELINE_SHIFT * size
        spans = "".join(
            f'<tspan x="{num(x)}" y="{num(y0 + i * lh)}">{escape(l)}</tspan>'
            for i, l in enumerate(lines))
        out.append(
            f'<text font-family="{escape(t["font"])}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}">{spans}</text>')

    cards = {c["id"]: c for c in spec["cards"]}

    def anchor(card_id, side):
        c = cards[card_id]
        x, y = c["x"], c["y"]
        return {
            "top": (x + card_w / 2, y),
            "bottom": (x + card_w / 2, y + card_h),
            "left": (x, y + card_h / 2),
            "right": (x + card_w, y + card_h / 2),
        }[side]

    out.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
               f'viewBox="0 0 {width} {height}">')
    if border:
        out.append(f'<rect id="border" x="12" y="12" width="{width - 24}" height="{height - 24}" rx="10" '
                   f'fill="none" stroke="{t["rule"]}"/>')

    lanes = spec["lanes"]
    first_top, last_bottom = lanes[0]["top"], lanes[-1]["bottom"]

    # Grid: rules between lanes, then dashed dividers between phases
    out.append('<g id="grid">')
    for upper, lower in zip(lanes, lanes[1:]):
        y = (upper["bottom"] + lower["top"]) / 2
        out.append(f'<line x1="{lane_x}" y1="{num(y)}" x2="{width - 30}" y2="{num(y)}" stroke="{t["rule"]}" '
                   'stroke-width="1.5"/>')
    for x in spec.get("dividers", []):
        out.append(f'<line x1="{num(x)}" y1="{first_top - 8}" x2="{num(x)}" y2="{last_bottom - 4}" '
                   f'stroke="{t["divider"]}" stroke-width="1.5" stroke-dasharray="6 6"/>')
    out.append("</g>")

    # Lane labels: a dark block, or left-aligned text beside a thin rule
    out.append('<g id="lanes">')
    for i, lane in enumerate(lanes, 1):
        top, bottom = lane["top"], lane["bottom"]
        mid = (top + bottom) / 2
        lines, tool = label_lines(lane["label"]), lane.get("tool")
        out.append(f'<g id="{layer_id("lane", i, " ".join(lines))}">')
        label_h = len(lines) * 21
        block_h = label_h + (22 if tool else 0)
        label_mid = mid - block_h / 2 + label_h / 2
        if t["lane_style"] == "block":
            out.append(f'<rect x="{lane_x}" y="{top + 4}" width="{lane_w}" height="{bottom - top - 8}" '
                       f'rx="6" fill="{t["lane_fill"]}"/>')
            cx = lane_x + lane_w / 2
            text(cx, label_mid, lines, size=16, weight=t["heading_weight"], fill=t["lane_text"], lh=21)
            if tool:
                text(cx, label_mid + label_h / 2 + 12, [tool], size=14, fill=t["lane_tool_text"])
        else:
            rule_x = lane_x + lane_w - 6
            out.append(f'<line x1="{rule_x}" y1="{top + 18}" x2="{rule_x}" y2="{bottom - 18}" '
                       f'stroke="{t["rule"]}" stroke-width="2"/>')
            tx = lane_x + 18
            text(tx, label_mid, lines, size=16, weight=t["heading_weight"], fill=t["lane_text"],
                 anchor="start", lh=21)
            if tool:
                text(tx, label_mid + label_h / 2 + 12, [tool], size=14, fill=t["lane_tool_text"], anchor="start")
        out.append("</g>")
    out.append("</g>")

    # Phase headers: an optional numbered badge, then the phase title
    out.append('<g id="phases">')
    for i, p in enumerate(spec["phases"], 1):
        number = p.get("number")
        out.append(f'<g id="{layer_id("phase", number if number is not None else i, p["title"])}">')
        title_x = p["x"]
        if number is not None:
            cx = p["x"] + 14
            out.append(f'<circle cx="{num(cx)}" cy="56" r="14" fill="{t["badge"]}"/>')
            text(cx, 56, [str(number)], size=15, weight=t["badge_weight"], fill=t["badge_text"])
            title_x = p["x"] + 38
        text(title_x, 56, [p["title"]], size=17, weight=t["heading_weight"], anchor="start")
        out.append("</g>")
    out.append("</g>")

    # Edges before cards, so cards sit on top of line ends
    out.append('<g id="edges">')
    for i, e in enumerate(spec["edges"], 1):
        if "points" in e:
            pts = [tuple(p) for p in e["points"]]
            name = layer_id("edge", i)
        else:
            pts = ([anchor(e["from"], e["from_side"])] + [tuple(p) for p in e.get("via", [])]
                   + [anchor(e["to"], e["to_side"])])
            name = layer_id("edge", i, e["from"], "to", e["to"])
        line, head = arrow(pts)
        d = " ".join(f"{'M' if j == 0 else 'L'}{num(x)},{num(y)}" for j, (x, y) in enumerate(line))
        dash = ' stroke-dasharray="5 5"' if e.get("dashed") else ""
        tip = " ".join(f"{'M' if j == 0 else 'L'}{num(x)},{num(y)}" for j, (x, y) in enumerate(head)) + " Z"
        out.append(f'<g id="{name}"><path d="{d}" fill="none" stroke="{t["edge"]}" stroke-width="1.6" '
                   f'stroke-linejoin="round"{dash}/><path d="{tip}" fill="{t["edge"]}"/></g>')
    out.append("</g>")

    # Task cards
    out.append('<g id="cards">')
    for c in spec["cards"]:
        out.append(f'<g id="{layer_id("card", c["id"])}">')
        out.append(f'<rect x="{c["x"]}" y="{c["y"]}" width="{card_w}" height="{card_h}" rx="8" '
                   f'fill="{t["card_fill"]}" stroke="{t["card_stroke"]}" stroke-width="{t["card_stroke_width"]}"/>')
        text(c["x"] + card_w / 2, c["y"] + card_h / 2, c["lines"])
        out.append("</g>")
    out.append("</g>")

    # Small grey captions, for example to name a path or a condition
    out.append('<g id="captions">')
    for c in spec.get("captions", []):
        text(c["x"], c["y"], [c["text"]], size=13, fill=t["muted"], anchor=c.get("anchor", "start"))
    out.append("</g>")

    out.append("</svg>")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out))


if __name__ == "__main__":
    # A Windows console or pipe can default to a code page that can't print the ❌ marker.
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    args = [a for a in sys.argv[1:] if a != "--border"]
    if len(args) != 2:
        sys.exit("Usage: python3 swimlane.py SPEC.json OUTPUT.svg [--border]")
    main(args[0], args[1], border="--border" in sys.argv[1:])
