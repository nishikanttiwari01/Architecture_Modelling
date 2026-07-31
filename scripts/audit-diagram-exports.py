#!/usr/bin/env python3
"""Measure the published SVG exports so diagram review rests on evidence.

A figure review that records "looks fine" is not evidence. This script reads
each exported SVG and reports what a reviewer would otherwise have to judge by
eye and could not reproduce later:

- canvas size, and the placed point size of the smallest text at the declared
  page target;
- text that falls outside the canvas (clipping);
- element labels wider than the element that contains them;
- connector labels that cover other text;
- overlapping element rectangles;
- connector crossings.

The geometry is read from the SVG itself, so the result reflects the artefact
that goes to the publisher rather than the source that produced it. Text width
is measured with the same Arial metrics the Draw.io renderer uses, so the
numbers agree with the exports.

This does not replace looking at the figures. It bounds the visual review: a
figure with no findings still needs a reader's judgement on whether it answers
its question, and a finding here is a defect regardless of anyone's judgement.

Usage:
    python scripts/audit-diagram-exports.py                # every export
    python scripts/audit-diagram-exports.py --part-v       # chapters 31 to 56
    python scripts/audit-diagram-exports.py FIG-41-01      # one figure
    python scripts/audit-diagram-exports.py --markdown     # ledger table rows

Exit status is 0 when every audited figure is free of findings and 1 otherwise,
so the check can gate a diagram change the same way the register check does.
"""

from __future__ import annotations

import argparse
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import ImageFont

ROOT = Path(__file__).resolve().parents[1]
SVG_DIR = ROOT / "diagrams/exported/svg"
SVG_NS = "{http://www.w3.org/2000/svg}"

# Publication targets from diagrams/styles/part-v-palette.md.
SINGLE_PAGE_IN = (4.5, 7.0)
TWO_PAGE_IN = (10.0, 7.0)
MIN_LABEL_PT = 12.0

# A connector label chip drawn by the Draw.io renderer, or a BPMN label badge.
CHIP_STROKE = "#B0B7C3"
CHIP_CLASS = "labelBadge"
# Glyphs at or below this size are notation markers, not elements.
MARKER_SIZE = 24.0


def load_fonts() -> dict[int, ImageFont.FreeTypeFont]:
    fonts: dict[int, ImageFont.FreeTypeFont] = {}
    for candidate in ("arial.ttf", "DejaVuSans.ttf"):
        try:
            fonts = {size: ImageFont.truetype(candidate, size) for size in range(6, 41)}
            break
        except OSError:
            continue
    return fonts


FONTS = load_fonts()


def text_width(text: str, size: float) -> float:
    font = FONTS.get(max(6, min(40, int(round(size)))))
    if font is None:  # no usable font: fall back to a conservative estimate
        return len(text) * size * 0.55
    return font.getlength(text)


def number(value: object, default: float = 0.0) -> float:
    try:
        return float(str(value).replace("px", ""))
    except (TypeError, ValueError):
        return default


def style_value(element: ET.Element, key: str) -> str | None:
    direct = element.attrib.get(key)
    if direct:
        return direct
    match = re.search(rf"(?:^|[;\s]){re.escape(key)}\s*:\s*([^;]+)", element.attrib.get("style", ""))
    return match.group(1).strip() if match else None


def class_font_sizes(root: ET.Element) -> dict[str, float]:
    """Font sizes declared in an embedded stylesheet, by class name."""
    sizes: dict[str, float] = {}
    for style in root.iter(SVG_NS + "style"):
        css = "".join(style.itertext())
        for selector, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
            match = re.search(r"font(?:-size)?\s*:\s*(?:bold\s+|italic\s+)*(\d+(?:\.\d+)?)px", body)
            if not match:
                continue
            for name in re.findall(r"\.([\w-]+)", selector):
                sizes[name] = float(match.group(1))
    return sizes


def rectangles_overlap(a: tuple[float, float, float, float],
                       b: tuple[float, float, float, float],
                       slack: float = 2.0) -> float:
    width = min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0])
    height = min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1])
    return width * height if width > slack and height > slack else 0.0


def relative_luminance(colour: str) -> float | None:
    value = colour.strip().lstrip("#")
    if len(value) == 3:
        value = "".join(c * 2 for c in value)
    if len(value) != 6:
        return None
    try:
        channels = [int(value[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    except ValueError:
        return None
    linear = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast_ratio(foreground: str, background: str) -> float | None:
    a, b = relative_luminance(foreground), relative_luminance(background)
    if a is None or b is None:
        return None
    lighter, darker = max(a, b), min(a, b)
    return (lighter + 0.05) / (darker + 0.05)


def segments_cross(p: tuple[float, float], q: tuple[float, float],
                   r: tuple[float, float], s: tuple[float, float]) -> bool:
    def orientation(a, b, c) -> int:
        value = (b[1] - a[1]) * (c[0] - b[0]) - (b[0] - a[0]) * (c[1] - b[1])
        if abs(value) < 1e-9:
            return 0
        return 1 if value > 0 else 2

    return (orientation(p, q, r) != orientation(p, q, s)
            and orientation(r, s, p) != orientation(r, s, q))


class Figure:
    def __init__(self, path: Path):
        self.path = path
        self.name = path.stem
        root = ET.parse(path).getroot()
        self.width = number(root.attrib.get("width"))
        self.height = number(root.attrib.get("height"))
        self.texts: list[dict] = []
        self.nodes: list[dict] = []
        self.chips: list[dict] = []
        self.segments: list[tuple[tuple[float, float], tuple[float, float]]] = []
        self._collect(root, [], class_font_sizes(root))

    def _collect(self, element: ET.Element, ancestors: list[ET.Element],
                 css_sizes: dict[str, float]) -> None:
        tag = element.tag.replace(SVG_NS, "")
        group_id = next((a.attrib.get("id", "") for a in reversed(ancestors) if a.attrib.get("id")), "")
        if tag == "text":
            self._collect_text(element, ancestors, css_sizes, group_id)
        elif tag == "rect":
            box = dict(x=number(element.attrib.get("x")), y=number(element.attrib.get("y")),
                       w=number(element.attrib.get("width")), h=number(element.attrib.get("height")),
                       gid=group_id, fill=style_value(element, "fill"))
            classes = element.attrib.get("class") or ""
            if style_value(element, "stroke") == CHIP_STROKE or CHIP_CLASS in classes:
                self.chips.append(box)
            elif box["w"] > 0 and box["h"] > 0:
                self.nodes.append(box)
        elif tag == "path" and style_value(element, "fill") in (None, "none"):
            points = [(float(x), float(y)) for x, y in
                      re.findall(r"[ML]\s*(-?[\d.]+)[ ,]+(-?[\d.]+)", element.attrib.get("d", ""))]
            self.segments.extend((points[i], points[i + 1]) for i in range(len(points) - 1)
                                 if points[i] != points[i + 1])
        elif tag == "line":
            self.segments.append(((number(element.attrib.get("x1")), number(element.attrib.get("y1"))),
                                  (number(element.attrib.get("x2")), number(element.attrib.get("y2")))))
        for child in element:
            self._collect(child, ancestors + [element], css_sizes)

    def _collect_text(self, element: ET.Element, ancestors: list[ET.Element],
                      css_sizes: dict[str, float], group_id: str) -> None:
        content = "".join(element.itertext()).strip()
        if not content:
            return
        size = number(style_value(element, "font-size"), 0.0)
        if not size:
            for source in [element, *reversed(ancestors)]:
                for name in (source.attrib.get("class") or "").split():
                    if name in css_sizes:
                        size = css_sizes[name]
                        break
                if size:
                    break
        size = size or 14.0
        x, y = number(element.attrib.get("x")), number(element.attrib.get("y"))
        declared = element.attrib.get("textLength")
        width = number(declared) if declared else text_width(content, size)
        anchor = element.attrib.get("text-anchor") or style_value(element, "text-anchor") or "start"
        if anchor == "middle":
            left = x - width / 2
        elif anchor == "end":
            left = x - width
        else:
            left = x
        self.texts.append(dict(x0=left, x1=left + width, y=y, size=size, text=content,
                               gid=group_id, fill=style_value(element, "fill")))

    # ---- individual checks -------------------------------------------------
    def clipped(self) -> list[str]:
        return [t["text"] for t in self.texts
                if t["x0"] < -1 or t["x1"] > self.width + 1 or t["y"] < 0 or t["y"] > self.height + 1]

    def overflowing_labels(self) -> list[str]:
        """Element labels drawn wider than the element that holds them."""
        area = self.width * self.height
        holders = [n for n in self.nodes if n["w"] * n["h"] < area * 0.12]
        found = []
        for text in self.texts:
            centre = (text["x0"] + text["x1"]) / 2
            candidates = [n for n in holders
                          if n["gid"] and n["gid"] == text["gid"]
                          and n["x"] <= centre <= n["x"] + n["w"]
                          and n["y"] <= text["y"] <= n["y"] + n["h"]]
            if not candidates:
                continue
            holder = min(candidates, key=lambda n: n["w"] * n["h"])
            if text["x0"] < holder["x"] - 2 or text["x1"] > holder["x"] + holder["w"] + 2:
                found.append(text["text"])
        return found

    def small_text(self) -> list[tuple[float, str]]:
        return sorted({(round(t["size"], 1), t["text"][:40]) for t in self.texts if t["size"] < 11})

    def covered_text(self) -> list[str]:
        """Connector labels that hide other text, or each other."""
        found = []
        for chip in self.chips:
            for text in self.texts:
                box = dict(x=text["x0"], y=text["y"] - text["size"],
                           w=text["x1"] - text["x0"], h=text["size"] * 1.25)
                # The chip's own text sits on it by design. Both renderers
                # centre a chip's text horizontally and size the chip around
                # it, so its own lines are narrower than the chip and share its
                # centre line. Foreign text passing underneath does neither.
                own = (box["w"] <= chip["w"] - 4
                       and abs((box["x"] + box["w"] / 2) - (chip["x"] + chip["w"] / 2)) <= 2
                       and chip["y"] - 4 <= box["y"] + box["h"] / 2 <= chip["y"] + chip["h"] + 4)
                if own:
                    continue
                if rectangles_overlap((chip["x"], chip["y"], chip["w"], chip["h"]),
                                      (box["x"], box["y"], box["w"], box["h"])) > 0.3 * box["w"] * box["h"]:
                    found.append(text["text"])
                    break
        for i, first in enumerate(self.chips):
            for second in self.chips[i + 1:]:
                smaller = min(first["w"] * first["h"], second["w"] * second["h"])
                if rectangles_overlap((first["x"], first["y"], first["w"], first["h"]),
                                      (second["x"], second["y"], second["w"], second["h"])) > 0.3 * smaller:
                    found.append("connector label over connector label")
        return found

    def overlapping_nodes(self) -> int:
        """Elements drawn on top of each other.

        Small glyphs are excluded: a BPMN message or timer marker, and a
        boundary event, sit on the border of the activity they qualify, which
        is the notation working correctly rather than a layout defect.
        """
        area = self.width * self.height
        elements = [n for n in self.nodes
                    if n["w"] * n["h"] < area * 0.12 and (n["w"] > MARKER_SIZE or n["h"] > MARKER_SIZE)]
        leaves = [n for n in elements
                  if not any(o is not n and o["x"] <= n["x"] and o["y"] <= n["y"]
                             and o["x"] + o["w"] >= n["x"] + n["w"]
                             and o["y"] + o["h"] >= n["y"] + n["h"] for o in elements)]
        count = 0
        for i, first in enumerate(leaves):
            for second in leaves[i + 1:]:
                if rectangles_overlap((first["x"], first["y"], first["w"], first["h"]),
                                      (second["x"], second["y"], second["w"], second["h"])):
                    count += 1
        return count

    def crossings(self) -> int:
        return sum(1 for i, first in enumerate(self.segments)
                   for second in self.segments[i + 1:]
                   if segments_cross(first[0], first[1], second[0], second[1]))

    def smallest_size(self) -> float:
        return min((t["size"] for t in self.texts), default=0.0)

    def placed_point_size(self, target: tuple[float, float]) -> float:
        """Point size of the smallest text once scaled into the page target."""
        if not self.width or not self.height:
            return 0.0
        inches_per_unit = min(target[0] / self.width, target[1] / self.height)
        return self.smallest_size() * inches_per_unit * 72

    def worst_contrast(self) -> tuple[float, str]:
        """Lowest text-on-fill contrast ratio in the figure.

        Colour is only ever a redundant cue in this palette, but text still has
        to be legible on the fill behind it, including in a greyscale print.
        """
        worst = (21.0, "")
        for text in self.texts:
            centre = (text["x0"] + text["x1"]) / 2
            holders = [n for n in self.nodes
                       if n["x"] <= centre <= n["x"] + n["w"] and n["y"] <= text["y"] <= n["y"] + n["h"]
                       and n.get("fill")]
            fill = min(holders, key=lambda n: n["w"] * n["h"])["fill"] if holders else "#FFFFFF"
            ratio = contrast_ratio(text.get("fill") or "#000000", fill)
            if ratio is not None and ratio < worst[0]:
                worst = (ratio, text["text"][:40])
        return worst

    def identifiers(self) -> set[str]:
        """Governed Horizon Bank identifiers named anywhere in the figure."""
        found: set[str] = set()
        for text in self.texts:
            found.update(re.findall(r"HB-[A-Z]+-\d+", text["text"]))
        return found

    def title_text(self) -> str:
        for text in self.texts:
            if text["text"].startswith(self.name[:9]):
                return text["text"]
        return ""

    def findings(self) -> list[str]:
        found = []
        clipped = self.clipped()
        if clipped:
            found.append(f"{len(clipped)} text runs fall outside the canvas, first {clipped[0]!r}")
        overflow = self.overflowing_labels()
        if overflow:
            found.append(f"{len(overflow)} element labels are wider than their element, first {overflow[0]!r}")
        small = self.small_text()
        if small:
            found.append(f"{len(small)} text runs below 11 units, smallest {small[0][0]}")
        covered = self.covered_text()
        if covered:
            found.append(f"{len(covered)} connector labels cover other text, first {covered[0]!r}")
        overlaps = self.overlapping_nodes()
        if overlaps:
            found.append(f"{overlaps} overlapping element rectangles")
        return found


def part_v(path: Path) -> bool:
    match = re.match(r"FIG-(\d+)", path.stem)
    return bool(match) and 31 <= int(match.group(1)) <= 56


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("figures", nargs="*", help="figure identifier or name fragment")
    parser.add_argument("--part-v", action="store_true", help="restrict to chapters 31 to 56")
    parser.add_argument("--markdown", action="store_true", help="emit review ledger table rows")
    args = parser.parse_args()

    paths = sorted(SVG_DIR.glob("FIG-*.svg"))
    if args.part_v:
        paths = [p for p in paths if part_v(p)]
    if args.figures:
        paths = [p for p in paths if any(f in p.stem for f in args.figures)]
    if not paths:
        print("No matching exports found.", file=sys.stderr)
        return 1

    failures = 0
    if args.markdown:
        print("| Figure ID | Canvas | Smallest text | Two-page placed pt | Crossings | Findings |")
        print("|---|---|---|---|---|---|")
    for path in paths:
        figure = Figure(path)
        findings = figure.findings()
        failures += bool(findings)
        if args.markdown:
            identifier = figure.name[:9]
            placed = figure.placed_point_size(TWO_PAGE_IN)
            summary = "; ".join(findings) if findings else "None"
            print(f"| {identifier} | {figure.width:.0f} x {figure.height:.0f} | "
                  f"{figure.smallest_size():.0f} | {placed:.1f} | {figure.crossings()} | {summary} |")
        else:
            head = (f"{figure.name:<62}{figure.width:>6.0f}{figure.height:>6.0f}"
                    f"{figure.smallest_size():>6.0f}{figure.crossings():>6}")
            print(f"{head}  {'; '.join(findings) if findings else 'no findings'}")

    if not args.markdown:
        print(f"\n{len(paths)} exports audited, {failures} with findings.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
