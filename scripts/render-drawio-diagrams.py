#!/usr/bin/env python3
"""Render the book's Draw.io teaching diagrams to SVG and PNG.

This renderer reads the editable Draw.io mxGraph model (geometry, styles and
text) and produces an SVG vector export and a PNG preview directly from that
source. It is deliberately small and supports only the subset of Draw.io shapes
used by the book's Chapter 13 teaching diagrams: rectangles (optionally
rounded), ellipses, plain text cells and straight or orthogonal connectors with
optional arrowheads and labels.

The Draw.io file remains the single editable source of truth. The SVG and PNG
are generated from it, not hand drawn or screenshotted. This mirrors the
BPMN render-from-source approach recorded in DEC-012 and is recorded for
Draw.io in DEC-021 (Proposed: the previews are reproducible teaching exports,
not verified native Draw.io exports).

Dependency: Pillow. Install it reproducibly with
    python -m pip install -r requirements-diagrams.txt
Font selection is deterministic and cross-platform: Arial is preferred (so the
Windows-rendered reference exports stay byte-stable) with DejaVu Sans as an
explicit fallback. The selected family is reported on stdout, and the renderer
fails with a clear message if no supported font is available.
"""

from __future__ import annotations

import html
import math
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import NamedTuple

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
SVG_DIR = ROOT / "diagrams/exported/svg"
PNG_DIR = ROOT / "diagrams/exported/png"

MARGIN = 20
PNG_SCALE = 2  # supersample for a crisp preview
TEXT_PAD = 6
MIN_VERTEX_GAP = 12  # keep this much clear space when growing a box to fit its text
LABEL_PAD_X = 5
LABEL_PAD_Y = 2
# Candidate positions for an edge label, as a fraction along the connector and a
# multiple of the label height perpendicular to it. The first entry is the plain
# midpoint, so an uncrowded figure keeps the placement Draw.io itself would use.
LABEL_OFFSETS = (
    0.0, -0.9, 0.9, -1.2, 1.2, -1.5, 1.5, -1.8, 1.8,
    -2.2, 2.2, -2.6, 2.6, -3.0, 3.0, -3.5, 3.5,
)
LABEL_FRACTIONS = (0.5, 0.42, 0.58, 0.34, 0.66, 0.26, 0.74, 0.18, 0.82)

# Deterministic cross-platform font selection. Arial is preferred so that the
# reference exports rendered on Windows stay byte-stable; DejaVu Sans is the
# explicit fallback on Linux and other environments. The renderer reports which
# family it selected and fails loudly if none is available rather than silently
# switching to an unknown platform-dependent font.
FONT_FAMILIES: list[tuple[str, str, str, str]] = [
    (
        "Arial",
        "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/arialbd.ttf",
        "C:/Windows/Fonts/ariali.ttf",
    ),
    (
        "DejaVu Sans",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf",
    ),
    (
        "DejaVu Sans (Fedora/RHEL)",
        "/usr/share/fonts/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/dejavu/DejaVuSans-Oblique.ttf",
    ),
    (
        "DejaVu Sans (Arch)",
        "/usr/share/fonts/TTF/DejaVuSans.ttf",
        "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/TTF/DejaVuSans-Oblique.ttf",
    ),
    (
        "Arial (macOS)",
        "/Library/Fonts/Arial.ttf",
        "/Library/Fonts/Arial Bold.ttf",
        "/Library/Fonts/Arial Italic.ttf",
    ),
]

_FONT_CACHE: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}
_RESOLVED_FONTS: dict[str, str] | None = None


def _loadable(path: str) -> bool:
    try:
        ImageFont.truetype(path, 12)
        return True
    except OSError:
        return False


def resolve_fonts() -> dict[str, str]:
    """Pick the first available font family and report the selection.

    Returns a mapping with 'regular', 'bold' and 'italic' TrueType paths. A
    missing bold or italic variant falls back to the family's regular file.
    Raises SystemExit with a clear message when no supported font is found.
    """
    for name, regular, bold, italic in FONT_FAMILIES:
        if regular and _loadable(regular):
            resolved = {
                "family": name,
                "regular": regular,
                "bold": bold if bold and _loadable(bold) else regular,
                "italic": italic if italic and _loadable(italic) else regular,
            }
            print(
                f"render-drawio-diagrams: using font family '{name}' "
                f"(regular={resolved['regular']})"
            )
            return resolved
    tried = ", ".join(family[0] for family in FONT_FAMILIES)
    raise SystemExit(
        "render-drawio-diagrams: no supported font was found. "
        f"Tried: {tried}. Install Arial or DejaVu Sans "
        "(for example the 'fonts-dejavu' package) and retry."
    )


def _fonts() -> dict[str, str]:
    global _RESOLVED_FONTS
    if _RESOLVED_FONTS is None:
        _RESOLVED_FONTS = resolve_fonts()
    return _RESOLVED_FONTS


def get_font(bold: bool, italic: bool, size: int) -> ImageFont.FreeTypeFont:
    fonts = _fonts()
    if bold:
        path = fonts["bold"]
    elif italic:
        path = fonts["italic"]
    else:
        path = fonts["regular"]
    key = (path, size)
    if key not in _FONT_CACHE:
        _FONT_CACHE[key] = ImageFont.truetype(path, size)
    return _FONT_CACHE[key]


def parse_style(style: str | None) -> dict[str, str]:
    result: dict[str, str] = {}
    if not style:
        return result
    for part in style.split(";"):
        part = part.strip()
        if not part:
            continue
        if "=" in part:
            key, value = part.split("=", 1)
            result[key.strip()] = value.strip()
        else:
            result[part] = "1"  # flag such as "rounded" or "ellipse" or "text"
    return result


def clean_text(value: str | None) -> list[str]:
    """Turn an mxGraph label into a list of hard lines."""
    if not value:
        return []
    text = value
    text = re.sub(r"<br\s*/?>", "\n", text, flags=re.I)
    text = re.sub(r"</div>", "\n", text, flags=re.I)
    text = re.sub(r"<[^>]+>", "", text)  # strip any remaining tags
    text = html.unescape(text)
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = text.split("\n")
    # drop a single trailing empty line created by a trailing break
    while len(lines) > 1 and lines[-1] == "":
        lines.pop()
    return lines


def wrap_lines(hard_lines: list[str], font: ImageFont.FreeTypeFont, max_width: float, wrap: bool) -> list[str]:
    if not wrap:
        return hard_lines
    wrapped: list[str] = []
    for line in hard_lines:
        if line == "":
            wrapped.append("")
            continue
        words = line.split(" ")
        current = ""
        for word in words:
            candidate = word if current == "" else current + " " + word
            if font.getlength(candidate) <= max_width or current == "":
                current = candidate
            else:
                wrapped.append(current)
                current = word
        wrapped.append(current)
    return wrapped


class Cell:
    def __init__(self, element: ET.Element):
        self.id = element.attrib.get("id", "")
        self.value = element.attrib.get("value", "")
        self.style = parse_style(element.attrib.get("style"))
        self.is_vertex = element.attrib.get("vertex") == "1"
        self.is_edge = element.attrib.get("edge") == "1"
        self.source = element.attrib.get("source")
        self.target = element.attrib.get("target")
        self.x = self.y = self.w = self.h = 0.0
        self.waypoints: list[tuple[float, float]] = []
        geometry = element.find("mxGeometry")
        if geometry is not None:
            self.x = float(geometry.attrib.get("x", 0) or 0)
            self.y = float(geometry.attrib.get("y", 0) or 0)
            self.w = float(geometry.attrib.get("width", 0) or 0)
            self.h = float(geometry.attrib.get("height", 0) or 0)
            for array in geometry.findall("Array"):
                if array.attrib.get("as") == "points":
                    for point in array.findall("mxPoint"):
                        self.waypoints.append(
                            (float(point.attrib.get("x", 0) or 0), float(point.attrib.get("y", 0) or 0))
                        )

    @property
    def cx(self) -> float:
        return self.x + self.w / 2

    @property
    def cy(self) -> float:
        return self.y + self.h / 2


class LabelBox(NamedTuple):
    x: float
    y: float
    w: float
    h: float
    lines: list[str]
    size: int
    line_height: float

    @property
    def cx(self) -> float:
        return self.x + self.w / 2

    @property
    def cy(self) -> float:
        return self.y + self.h / 2


def overlap_area(a: tuple[float, float, float, float], b: tuple[float, float, float, float]) -> float:
    ix = min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0])
    iy = min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1])
    return ix * iy if ix > 0 and iy > 0 else 0.0


def point_along(path: list[tuple[float, float]], fraction: float) -> tuple[float, float, float, float]:
    """Point at ``fraction`` of the polyline length, plus its unit normal."""
    lengths = [math.hypot(path[i + 1][0] - path[i][0], path[i + 1][1] - path[i][1])
               for i in range(len(path) - 1)]
    total = sum(lengths)
    if total == 0:
        return path[0][0], path[0][1], 0.0, -1.0
    target = total * fraction
    for i, seg in enumerate(lengths):
        if target <= seg or i == len(lengths) - 1:
            t = target / seg if seg else 0.0
            (x0, y0), (x1, y1) = path[i], path[i + 1]
            dx, dy = (x1 - x0) / (seg or 1), (y1 - y0) / (seg or 1)
            return x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, -dy, dx
        target -= seg
    return path[-1][0], path[-1][1], 0.0, -1.0


def border_point(cell: Cell, toward: tuple[float, float]) -> tuple[float, float]:
    """Point on the rectangle border of ``cell`` in the direction of ``toward``."""
    cx, cy = cell.cx, cell.cy
    tx, ty = toward
    dx, dy = tx - cx, ty - cy
    if dx == 0 and dy == 0:
        return cx, cy
    half_w, half_h = cell.w / 2, cell.h / 2
    scale_x = half_w / abs(dx) if dx != 0 else float("inf")
    scale_y = half_h / abs(dy) if dy != 0 else float("inf")
    scale = min(scale_x, scale_y)
    return cx + dx * scale, cy + dy * scale


class Renderer:
    def __init__(self, cells: list[Cell]):
        self.cells = cells
        self.by_id = {c.id: c for c in cells if c.id}
        self.vertices = [c for c in cells if c.is_vertex and c.w > 0 and c.h > 0]
        self.edges = [c for c in cells if c.is_edge]
        self._fit_vertex_heights()
        max_x = max((c.x + c.w for c in self.vertices), default=100.0)
        max_y = max((c.y + c.h for c in self.vertices), default=100.0)
        for edge in self.edges:
            for wx, wy in edge.waypoints:
                max_x = max(max_x, wx)
                max_y = max(max_y, wy)
        self.width = int(max_x + MARGIN)
        self.height = int(max_y + MARGIN)
        # Place every edge label once, so SVG and PNG agree and the canvas can
        # be grown to hold whatever the placement produced.
        self.labels = self._plan_labels()
        for box in self.labels.values():
            max_x = max(max_x, box.x + box.w)
            max_y = max(max_y, box.y + box.h)
        self.width = int(max_x + MARGIN)
        self.height = int(max_y + MARGIN)

    # ---- text fitting -----------------------------------------------------
    def vertex_lines(self, cell: Cell) -> tuple[list[str], int, float]:
        """Wrapped label lines, font size and line height for a vertex."""
        hard = clean_text(cell.value)
        if not hard:
            return [], 0, 0.0
        s = cell.style
        size = int(s.get("fontSize", "12"))
        bold = (int(s.get("fontStyle", "0")) & 1) == 1
        italic = (int(s.get("fontStyle", "0")) & 2) == 2
        font = get_font(bold, italic, size)
        wrap = s.get("whiteSpace") == "wrap"
        lines = wrap_lines(hard, font, max(cell.w - 2 * TEXT_PAD, 10), wrap)
        return lines, size, size * 1.3

    def _fit_vertex_heights(self) -> None:
        """Grow any vertex that is too short for its wrapped label.

        Draw.io sizes boxes interactively; a hand-authored source can declare a
        height that the wrapped text overruns, which reads as clipped text. The
        box grows downwards only as far as the next vertex below allows, so a
        laid-out row keeps its spacing.
        """
        for cell in self.vertices:
            lines, _size, line_height = self.vertex_lines(cell)
            if not lines:
                continue
            needed = line_height * len(lines) + 2 * TEXT_PAD
            if needed <= cell.h:
                continue
            headroom = float("inf")
            for other in self.vertices:
                if other is cell or other.w <= 0:
                    continue
                horizontal_overlap = min(cell.x + cell.w, other.x + other.w) - max(cell.x, other.x)
                if horizontal_overlap <= 2 or other.y < cell.y + cell.h:
                    continue
                headroom = min(headroom, other.y - (cell.y + cell.h) - MIN_VERTEX_GAP)
            cell.h += min(needed - cell.h, max(headroom, 0.0))

    # ---- edge label placement ---------------------------------------------
    def edge_label_lines(self, edge: Cell) -> tuple[list[str], int, float]:
        hard = clean_text(edge.value)
        if not hard:
            return [], 0, 0.0
        size = int(edge.style.get("fontSize", "11"))
        font = get_font(False, False, size)
        # A connector label is free-floating, so it has no box to wrap into.
        # Cap it near a dozen characters per em so long governed names break
        # into a compact block instead of one very wide strip.
        lines = wrap_lines(hard, font, max(150.0, size * 11.0), wrap=True)
        return lines, size, size * 1.3

    def _plan_labels(self) -> dict[str, LabelBox]:
        """Choose a position for every edge label that avoids known obstacles.

        Placing each label at the midpoint of its connector is what Draw.io
        does when the author has not dragged the label, but the midpoint often
        lands on a node or on another label. Each label is offered a series of
        positions along and beside its own connector and takes the first clear
        one, so no label hides a node name or another label.
        """
        placed: list[LabelBox] = []
        result: dict[str, LabelBox] = {}
        obstacles = self._obstacles()
        # Longest labels first: they are the hardest to place, so they get the
        # widest choice of positions rather than the leftovers.
        def label_area(edge: Cell) -> float:
            lines, size, line_height = self.edge_label_lines(edge)
            if not lines:
                return 0.0
            font = get_font(False, False, size)
            return max(font.getlength(line) for line in lines) * line_height * len(lines)

        for edge in sorted(self.edges, key=label_area, reverse=True):
            lines, size, line_height = self.edge_label_lines(edge)
            if not lines:
                continue
            path = self.edge_path(edge)
            if len(path) < 2:
                continue
            font = get_font(False, False, size)
            box_w = max(font.getlength(line) for line in lines) + 2 * LABEL_PAD_X
            box_h = line_height * len(lines) + 2 * LABEL_PAD_Y
            best: tuple[float, LabelBox] | None = None
            if "lx" in edge.style and "ly" in edge.style:
                # An author-pinned position wins unless it hides something. The
                # pin was set against a different label size, so it can no
                # longer be trusted blindly.
                cx, cy = float(edge.style["lx"]), float(edge.style["ly"])
                pinned = LabelBox(cx - box_w / 2, cy - box_h / 2, box_w, box_h, lines, size, line_height)
                pin_cost = self._label_cost(pinned, obstacles, placed)
                if pin_cost < 1.0:
                    placed.append(pinned)
                    result[edge.id] = pinned
                    continue
                best = (pin_cost * 0.6, pinned)
            for fraction in LABEL_FRACTIONS:
                px, py, nx, ny = point_along(path, fraction)
                for offset in LABEL_OFFSETS:
                    cx = px + nx * offset * box_h
                    cy = py + ny * offset * box_h
                    box = LabelBox(cx - box_w / 2, cy - box_h / 2, box_w, box_h, lines, size, line_height)
                    cost = self._label_cost(box, obstacles, placed)
                    # Prefer the midpoint and no displacement when several
                    # positions are equally clear, and prefer staying inside
                    # the drawing rather than growing the canvas.
                    cost += abs(fraction - 0.5) * 40 + abs(offset) * 12
                    if box.x < MARGIN or box.y < MARGIN:
                        cost += 60
                    if best is None or cost < best[0]:
                        best = (cost, box)
            assert best is not None
            placed.append(best[1])
            result[edge.id] = best[1]
        return result

    def _obstacles(self) -> list[tuple[float, float, float, float]]:
        """Regions an edge label must not cover.

        A grouping band is drawn behind its members, so a label crossing its
        empty interior costs the reader nothing; only its heading must stay
        clear. An ordinary element, by contrast, is opaque all over.
        """
        out: list[tuple[float, float, float, float]] = []
        for cell in self.vertices:
            lines, size, line_height = self.vertex_lines(cell)
            block_h = line_height * len(lines) + 2 * TEXT_PAD if lines else 0.0
            is_band = any(
                other is not cell
                and cell.x <= other.x and cell.y <= other.y
                and cell.x + cell.w >= other.x + other.w
                and cell.y + cell.h >= other.y + other.h
                for other in self.vertices
            )
            if is_band and lines:
                valign = cell.style.get("verticalAlign", "middle")
                if valign == "top":
                    top = cell.y
                elif valign == "bottom":
                    top = cell.y + cell.h - block_h
                else:
                    top = cell.cy - block_h / 2
                out.append((cell.x, top, cell.w, block_h))
            elif not is_band:
                out.append((cell.x, cell.y, cell.w, max(cell.h, block_h)))
        return out

    @staticmethod
    def _label_cost(box: LabelBox, obstacles: list[tuple[float, float, float, float]],
                    placed: list[LabelBox]) -> float:
        """Overlap area of ``box`` against nodes and already-placed labels."""
        cost = 0.0
        for ox, oy, ow, oh in obstacles:
            cost += overlap_area((box.x, box.y, box.w, box.h), (ox, oy, ow, oh))
        for other in placed:
            cost += overlap_area((box.x, box.y, box.w, box.h), (other.x, other.y, other.w, other.h))
        # Areas are large numbers; scale so the tie-breakers above stay meaningful.
        return cost / 40.0

    # ---- geometry helpers -------------------------------------------------
    def edge_path(self, edge: Cell) -> list[tuple[float, float]]:
        src = self.by_id.get(edge.source) if edge.source else None
        tgt = self.by_id.get(edge.target) if edge.target else None
        points: list[tuple[float, float]] = list(edge.waypoints)
        if src is not None:
            first_ref = points[0] if points else (tgt.cx, tgt.cy) if tgt else (src.cx, src.cy)
            start = border_point(src, first_ref)
        else:
            start = points[0] if points else (0, 0)
            if points:
                points = points[1:]
        if tgt is not None:
            last_ref = points[-1] if points else start
            end = border_point(tgt, last_ref)
        else:
            end = points[-1] if points else start
            if points:
                points = points[:-1]
        return [start, *points, end]

    # ---- SVG --------------------------------------------------------------
    def to_svg(self, title: str, desc: str) -> str:
        out: list[str] = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" height="{self.height}" '
            f'viewBox="0 0 {self.width} {self.height}" role="img" aria-labelledby="ttl dsc">',
            f'  <title id="ttl">{html.escape(title)}</title>',
            f'  <desc id="dsc">{html.escape(desc)}</desc>',
            f'  <rect x="0" y="0" width="{self.width}" height="{self.height}" fill="#FFFFFF"/>',
        ]
        for cell in self.vertices:
            out.extend(self._svg_vertex(cell))
        for edge in self.edges:
            out.extend(self._svg_edge(edge))
        out.append("</svg>")
        return "\n".join(out) + "\n"

    def _svg_vertex(self, cell: Cell) -> list[str]:
        s = cell.style
        if "text" in s and "fillColor" not in s and "rounded" not in s and "ellipse" not in s:
            fill = None
            stroke = None
        else:
            fill = s.get("fillColor", "#FFFFFF")
            stroke = s.get("strokeColor", "#333333")
        lines: list[str] = []
        stroke_width = s.get("strokeWidth", "1")
        dash = ' stroke-dasharray="6 4"' if s.get("dashed") == "1" else ""
        if "ellipse" in s:
            if fill is not None:
                lines.append(
                    f'  <ellipse cx="{cell.cx:.1f}" cy="{cell.cy:.1f}" rx="{cell.w/2:.1f}" ry="{cell.h/2:.1f}" '
                    f'fill="{fill}" stroke="{stroke}" stroke-width="{stroke_width}"{dash}/>'
                )
        elif fill is not None:
            rx = 8 if s.get("rounded") == "1" else 0
            lines.append(
                f'  <rect x="{cell.x:.1f}" y="{cell.y:.1f}" width="{cell.w:.1f}" height="{cell.h:.1f}" '
                f'rx="{rx}" ry="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{stroke_width}"{dash}/>'
            )
        lines.extend(self._svg_text(cell))
        return lines

    def _svg_text(self, cell: Cell) -> list[str]:
        s = cell.style
        hard = clean_text(cell.value)
        if not hard:
            return []
        size = int(s.get("fontSize", "12"))
        bold = (int(s.get("fontStyle", "0")) & 1) == 1
        italic = (int(s.get("fontStyle", "0")) & 2) == 2
        font = get_font(bold, italic, size)
        wrap = s.get("whiteSpace") == "wrap"
        pad = 6
        lines = wrap_lines(hard, font, max(cell.w - 2 * pad, 10), wrap)
        line_height = size * 1.3
        block_h = line_height * len(lines)
        valign = s.get("verticalAlign", "middle")
        if valign == "top":
            y0 = cell.y + pad + size
        elif valign == "bottom":
            y0 = cell.y + cell.h - block_h + size
        else:
            y0 = cell.cy - block_h / 2 + size
        align = s.get("align", "center")
        color = s.get("fontColor", "#111827")
        weight = ' font-weight="bold"' if bold else ""
        style_attr = ' font-style="italic"' if italic else ""
        if align == "left":
            anchor = "start"
            tx = cell.x + pad
        elif align == "right":
            anchor = "end"
            tx = cell.x + cell.w - pad
        else:
            anchor = "middle"
            tx = cell.cx
        result: list[str] = []
        for i, line in enumerate(lines):
            if line == "":
                continue
            y = y0 + i * line_height
            result.append(
                f'  <text x="{tx:.1f}" y="{y:.1f}" text-anchor="{anchor}" '
                f'font-family="Arial, sans-serif" font-size="{size}"{weight}{style_attr} '
                f'fill="{color}">{html.escape(line)}</text>'
            )
        return result

    def _svg_edge(self, edge: Cell) -> list[str]:
        s = edge.style
        path = self.edge_path(edge)
        if len(path) < 2:
            return []
        stroke = s.get("strokeColor", "#333333")
        stroke_width = s.get("strokeWidth", "1.5")
        dash = ' stroke-dasharray="6 4"' if s.get("dashed") == "1" else ""
        d = f'M{path[0][0]:.1f} {path[0][1]:.1f} ' + " ".join(f'L{x:.1f} {y:.1f}' for x, y in path[1:])
        lines = [f'  <path d="{d}" fill="none" stroke="{stroke}" stroke-width="{stroke_width}"{dash}/>']
        if s.get("endArrow", "classic") != "none":
            lines.extend(self._svg_arrow(path[-2], path[-1], stroke))
        if s.get("startArrow", "none") != "none":
            lines.extend(self._svg_arrow(path[1], path[0], stroke))
        box = self.labels.get(edge.id)
        if box is not None:
            lines.extend(self._svg_edge_label(box))
        return lines

    def _svg_arrow(self, frm: tuple[float, float], to: tuple[float, float], color: str) -> list[str]:
        import math

        angle = math.atan2(to[1] - frm[1], to[0] - frm[0])
        size = 10
        p1 = (to[0] - size * math.cos(angle - math.pi / 7), to[1] - size * math.sin(angle - math.pi / 7))
        p2 = (to[0] - size * math.cos(angle + math.pi / 7), to[1] - size * math.sin(angle + math.pi / 7))
        return [
            f'  <polygon points="{to[0]:.1f},{to[1]:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" '
            f'fill="{color}"/>'
        ]

    def _svg_edge_label(self, box: LabelBox) -> list[str]:
        out = [
            f'  <rect x="{box.x:.1f}" y="{box.y:.1f}" width="{box.w:.1f}" height="{box.h:.1f}" '
            f'rx="3" ry="3" fill="#FFFFFF" stroke="#B0B7C3" stroke-width="0.8"/>'
        ]
        y0 = box.y + LABEL_PAD_Y + box.size
        for i, line in enumerate(box.lines):
            out.append(
                f'  <text x="{box.cx:.1f}" y="{y0 + i*box.line_height:.1f}" text-anchor="middle" '
                f'font-family="Arial, sans-serif" font-size="{box.size}" fill="#1D2939">{html.escape(line)}</text>'
            )
        return out

    # ---- PNG --------------------------------------------------------------
    def to_png(self) -> Image.Image:
        scale = PNG_SCALE
        img = Image.new("RGB", (self.width * scale, self.height * scale), "#FFFFFF")
        draw = ImageDraw.Draw(img)
        for cell in self.vertices:
            self._png_vertex(draw, cell, scale)
        for edge in self.edges:
            self._png_edge(draw, edge, scale)
        return img

    def _png_vertex(self, draw: ImageDraw.ImageDraw, cell: Cell, scale: int) -> None:
        s = cell.style
        box = [cell.x * scale, cell.y * scale, (cell.x + cell.w) * scale, (cell.y + cell.h) * scale]
        is_plain_text = "text" in s and "fillColor" not in s and "rounded" not in s and "ellipse" not in s
        if not is_plain_text:
            fill = s.get("fillColor", "#FFFFFF")
            stroke = s.get("strokeColor", "#333333")
            sw = max(1, int(round(float(s.get("strokeWidth", "1")) * scale)))
            if "ellipse" in s:
                draw.ellipse(box, fill=fill, outline=stroke, width=sw)
            elif s.get("rounded") == "1":
                draw.rounded_rectangle(box, radius=8 * scale, fill=fill, outline=stroke, width=sw)
            else:
                draw.rectangle(box, fill=fill, outline=stroke, width=sw)
        self._png_text(draw, cell, scale)

    def _png_text(self, draw: ImageDraw.ImageDraw, cell: Cell, scale: int) -> None:
        s = cell.style
        hard = clean_text(cell.value)
        if not hard:
            return
        size = int(s.get("fontSize", "12"))
        bold = (int(s.get("fontStyle", "0")) & 1) == 1
        italic = (int(s.get("fontStyle", "0")) & 2) == 2
        font = get_font(bold, italic, size)
        font_scaled = get_font(bold, italic, size * scale)
        wrap = s.get("whiteSpace") == "wrap"
        pad = 6
        lines = wrap_lines(hard, font, max(cell.w - 2 * pad, 10), wrap)
        line_height = size * 1.3 * scale
        block_h = line_height * len(lines)
        valign = s.get("verticalAlign", "middle")
        if valign == "top":
            y = cell.y * scale + pad * scale
        elif valign == "bottom":
            y = (cell.y + cell.h) * scale - block_h
        else:
            y = cell.cy * scale - block_h / 2
        align = s.get("align", "center")
        color = s.get("fontColor", "#111827")
        for line in lines:
            if line == "":
                y += line_height
                continue
            if align == "left":
                x = cell.x * scale + pad * scale
                anchor = "la"
            elif align == "right":
                x = (cell.x + cell.w) * scale - pad * scale
                anchor = "ra"
            else:
                x = cell.cx * scale
                anchor = "ma"
            draw.text((x, y), line, font=font_scaled, fill=color, anchor=anchor)
            y += line_height

    def _png_edge(self, draw: ImageDraw.ImageDraw, edge: Cell, scale: int) -> None:
        s = edge.style
        path = self.edge_path(edge)
        if len(path) < 2:
            return
        stroke = s.get("strokeColor", "#333333")
        sw = max(1, int(round(float(s.get("strokeWidth", "1.5")) * scale)))
        pts = [(x * scale, y * scale) for x, y in path]
        if s.get("dashed") == "1":
            for i in range(len(pts) - 1):
                self._dashed_line(draw, pts[i], pts[i + 1], stroke, sw)
        else:
            draw.line(pts, fill=stroke, width=sw, joint="curve")
        if s.get("endArrow", "classic") != "none":
            self._png_arrow(draw, pts[-2], pts[-1], stroke, scale)
        if s.get("startArrow", "none") != "none":
            self._png_arrow(draw, pts[1], pts[0], stroke, scale)
        box = self.labels.get(edge.id)
        if box is not None:
            self._png_edge_label(draw, box, scale)

    def _dashed_line(self, draw, p0, p1, color, width) -> None:
        import math

        length = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
        if length == 0:
            return
        dash, gap = 6 * PNG_SCALE, 4 * PNG_SCALE
        dx, dy = (p1[0] - p0[0]) / length, (p1[1] - p0[1]) / length
        pos = 0.0
        while pos < length:
            a = (p0[0] + dx * pos, p0[1] + dy * pos)
            end = min(pos + dash, length)
            b = (p0[0] + dx * end, p0[1] + dy * end)
            draw.line([a, b], fill=color, width=width)
            pos += dash + gap

    def _png_arrow(self, draw, frm, to, color, scale) -> None:
        import math

        angle = math.atan2(to[1] - frm[1], to[0] - frm[0])
        size = 10 * scale
        p1 = (to[0] - size * math.cos(angle - math.pi / 7), to[1] - size * math.sin(angle - math.pi / 7))
        p2 = (to[0] - size * math.cos(angle + math.pi / 7), to[1] - size * math.sin(angle + math.pi / 7))
        draw.polygon([to, p1, p2], fill=color)

    def _png_edge_label(self, draw, box: LabelBox, scale) -> None:
        font = get_font(False, False, box.size * scale)
        draw.rounded_rectangle(
            [box.x * scale, box.y * scale, (box.x + box.w) * scale, (box.y + box.h) * scale],
            radius=3 * scale,
            fill="#FFFFFF",
            outline="#B0B7C3",
            width=max(1, scale),
        )
        y = (box.y + LABEL_PAD_Y) * scale
        for line in box.lines:
            draw.text((box.cx * scale, y), line, font=font, fill="#1D2939", anchor="ma")
            y += box.line_height * scale


def load_cells(path: Path) -> list[Cell]:
    tree = ET.parse(path)
    root = tree.getroot()
    model = root.find(".//mxGraphModel")
    if model is None:
        raise ValueError(f"{path}: no mxGraphModel found")
    graph_root = model.find("root")
    if graph_root is None:
        raise ValueError(f"{path}: no <root> found")
    cells = [Cell(el) for el in graph_root.findall("mxCell")]
    return cells


def get_title_desc(path: Path, cells: list[Cell]) -> tuple[str, str]:
    for cell in cells:
        if "figtitle" in cell.style:
            title_lines = clean_text(cell.value)
            return (" ".join(title_lines), " ".join(title_lines))
    return (path.stem, path.stem)


def render(path: Path) -> tuple[Path, Path]:
    cells = load_cells(path)
    renderer = Renderer(cells)
    title, desc = get_title_desc(path, cells)
    svg_path = SVG_DIR / f"{path.stem}.svg"
    png_path = PNG_DIR / f"{path.stem}.png"
    svg_path.write_text(renderer.to_svg(title, desc), encoding="utf-8")
    renderer.to_png().save(png_path)
    return svg_path, png_path


def main() -> int:
    args = [Path(a) for a in sys.argv[1:]]
    if not args:
        args = sorted((ROOT / "diagrams/source/drawio").glob("FIG-*.drawio"))
    for arg in args:
        source = arg if arg.is_absolute() else ROOT / arg
        svg_path, png_path = render(source)
        print(f"Rendered {svg_path.relative_to(ROOT)} and {png_path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
