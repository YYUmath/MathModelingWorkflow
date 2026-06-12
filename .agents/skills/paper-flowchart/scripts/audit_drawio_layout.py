#!/usr/bin/env python3
"""Audit draw.io geometry for obvious flowchart layout defects.

The check is intentionally conservative and geometric:
- edge segments crossing other edge segments;
- edge segments overlapping other edge segments;
- edge segments passing through unrelated non-container nodes.

It approximates draw.io orthogonal routes when explicit waypoints are absent.
"""

from __future__ import annotations

import argparse
import html
import math
import re
import sys
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


EPS = 1e-6


@dataclass(frozen=True)
class Point:
    x: float
    y: float


@dataclass(frozen=True)
class Rect:
    id: str
    label: str
    x: float
    y: float
    w: float
    h: float
    is_container: bool

    @property
    def center(self) -> Point:
        return Point(self.x + self.w / 2, self.y + self.h / 2)

    def inflated(self, margin: float) -> "Rect":
        return Rect(
            self.id,
            self.label,
            self.x - margin,
            self.y - margin,
            self.w + 2 * margin,
            self.h + 2 * margin,
            self.is_container,
        )


@dataclass(frozen=True)
class Edge:
    id: str
    label: str
    source: str | None
    target: str | None
    points: tuple[Point, ...]


@dataclass(frozen=True)
class Finding:
    kind: str
    detail: str


def clean_label(value: str | None, fallback: str) -> str:
    if not value:
        return fallback
    value = html.unescape(value)
    value = value.replace("&#xa;", " ")
    value = re.sub(r"<[^>]+>", "", value)
    value = re.sub(r"\s+", " ", value).strip()
    return value or fallback


def float_attr(node: ET.Element, name: str, default: float = 0.0) -> float:
    value = node.get(name)
    if value is None or value == "":
        return default
    return float(value)


def geometry(cell: ET.Element) -> ET.Element | None:
    for child in cell:
        if child.tag == "mxGeometry":
            return child
    return None


def absolute_offset(
    cell_id: str,
    cells: dict[str, ET.Element],
    memo: dict[str, Point],
) -> Point:
    if cell_id in memo:
        return memo[cell_id]
    cell = cells[cell_id]
    geo = geometry(cell)
    x = float_attr(geo, "x") if geo is not None else 0.0
    y = float_attr(geo, "y") if geo is not None else 0.0
    parent_id = cell.get("parent")
    if parent_id and parent_id in cells and cells[parent_id].get("vertex") == "1":
        parent = absolute_offset(parent_id, cells, memo)
        x += parent.x
        y += parent.y
    point = Point(x, y)
    memo[cell_id] = point
    return point


def parse_vertices(cells: dict[str, ET.Element]) -> dict[str, Rect]:
    memo: dict[str, Point] = {}
    rects: dict[str, Rect] = {}
    for cell_id, cell in cells.items():
        if cell.get("vertex") != "1":
            continue
        geo = geometry(cell)
        if geo is None:
            continue
        w = float_attr(geo, "width")
        h = float_attr(geo, "height")
        if w <= 0 or h <= 0:
            continue
        offset = absolute_offset(cell_id, cells, memo)
        style = cell.get("style", "")
        is_container = "swimlane" in style
        rects[cell_id] = Rect(
            id=cell_id,
            label=clean_label(cell.get("value"), cell_id),
            x=offset.x,
            y=offset.y,
            w=w,
            h=h,
            is_container=is_container,
        )
    return rects


def child_points(geo: ET.Element | None) -> list[Point]:
    points: list[Point] = []
    if geo is None:
        return points
    for child in geo.iter("mxPoint"):
        if child.tag != "mxPoint":
            continue
        if child.get("x") is None or child.get("y") is None:
            continue
        points.append(Point(float_attr(child, "x"), float_attr(child, "y")))
    return points


def side_points(source: Rect, target: Rect) -> tuple[Point, Point]:
    sc = source.center
    tc = target.center
    dx = tc.x - sc.x
    dy = tc.y - sc.y
    if abs(dx) >= abs(dy):
        if dx >= 0:
            return Point(source.x + source.w, sc.y), Point(target.x, tc.y)
        return Point(source.x, sc.y), Point(target.x + target.w, tc.y)
    if dy >= 0:
        return Point(sc.x, source.y + source.h), Point(tc.x, target.y)
    return Point(sc.x, source.y), Point(tc.x, target.y + target.h)


def route_edge(cell: ET.Element, rects: dict[str, Rect]) -> Edge:
    source_id = cell.get("source")
    target_id = cell.get("target")
    geo = geometry(cell)
    explicit = child_points(geo)
    points: list[Point] = []
    source = rects.get(source_id or "")
    target = rects.get(target_id or "")

    if source and target:
        start, end = side_points(source, target)
        points.append(start)
        points.extend(explicit)
        if explicit:
            points.append(end)
        else:
            dx = end.x - start.x
            dy = end.y - start.y
            if abs(dx) >= abs(dy):
                mid = (start.x + end.x) / 2
                points.extend([Point(mid, start.y), Point(mid, end.y)])
            else:
                mid = (start.y + end.y) / 2
                points.extend([Point(start.x, mid), Point(end.x, mid)])
            points.append(end)
    elif explicit:
        points = explicit

    compact = [points[0]] if points else []
    for point in points[1:]:
        last = compact[-1]
        if abs(point.x - last.x) > EPS or abs(point.y - last.y) > EPS:
            compact.append(point)

    return Edge(
        id=cell.get("id", "edge"),
        label=clean_label(cell.get("value"), cell.get("id", "edge")),
        source=source_id,
        target=target_id,
        points=tuple(compact),
    )


def parse_edges(cells: dict[str, ET.Element], rects: dict[str, Rect]) -> list[Edge]:
    edges: list[Edge] = []
    for cell in cells.values():
        if cell.get("edge") != "1":
            continue
        edge = route_edge(cell, rects)
        if len(edge.points) >= 2:
            edges.append(edge)
    return edges


def segments(edge: Edge) -> Iterable[tuple[Point, Point]]:
    for a, b in zip(edge.points, edge.points[1:]):
        if abs(a.x - b.x) > EPS or abs(a.y - b.y) > EPS:
            yield a, b


def orient(a: Point, b: Point, c: Point) -> float:
    return (b.x - a.x) * (c.y - a.y) - (b.y - a.y) * (c.x - a.x)


def between(a: float, b: float, c: float) -> bool:
    return min(a, c) - EPS <= b <= max(a, c) + EPS


def points_close(a: Point, b: Point, tol: float) -> bool:
    return math.hypot(a.x - b.x, a.y - b.y) <= tol


def segment_intersection(a: Point, b: Point, c: Point, d: Point) -> Point | None:
    o1 = orient(a, b, c)
    o2 = orient(a, b, d)
    o3 = orient(c, d, a)
    o4 = orient(c, d, b)

    if abs(o1) < EPS and between(a.x, c.x, b.x) and between(a.y, c.y, b.y):
        return c
    if abs(o2) < EPS and between(a.x, d.x, b.x) and between(a.y, d.y, b.y):
        return d
    if abs(o3) < EPS and between(c.x, a.x, d.x) and between(c.y, a.y, d.y):
        return a
    if abs(o4) < EPS and between(c.x, b.x, d.x) and between(c.y, b.y, d.y):
        return b
    if o1 * o2 > 0 or o3 * o4 > 0:
        return None

    denom = (a.x - b.x) * (c.y - d.y) - (a.y - b.y) * (c.x - d.x)
    if abs(denom) < EPS:
        return None
    px = (
        (a.x * b.y - a.y * b.x) * (c.x - d.x)
        - (a.x - b.x) * (c.x * d.y - c.y * d.x)
    ) / denom
    py = (
        (a.x * b.y - a.y * b.x) * (c.y - d.y)
        - (a.y - b.y) * (c.x * d.y - c.y * d.x)
    ) / denom
    return Point(px, py)


def axis_overlap(a: Point, b: Point, c: Point, d: Point, min_len: float) -> float:
    if abs(a.y - b.y) < EPS and abs(c.y - d.y) < EPS and abs(a.y - c.y) < EPS:
        left = max(min(a.x, b.x), min(c.x, d.x))
        right = min(max(a.x, b.x), max(c.x, d.x))
        return max(0.0, right - left) if right - left >= min_len else 0.0
    if abs(a.x - b.x) < EPS and abs(c.x - d.x) < EPS and abs(a.x - c.x) < EPS:
        top = max(min(a.y, b.y), min(c.y, d.y))
        bottom = min(max(a.y, b.y), max(c.y, d.y))
        return max(0.0, bottom - top) if bottom - top >= min_len else 0.0
    return 0.0


def point_in_rect(point: Point, rect: Rect) -> bool:
    return rect.x <= point.x <= rect.x + rect.w and rect.y <= point.y <= rect.y + rect.h


def segment_hits_rect(a: Point, b: Point, rect: Rect) -> bool:
    if point_in_rect(a, rect) or point_in_rect(b, rect):
        return True
    corners = [
        Point(rect.x, rect.y),
        Point(rect.x + rect.w, rect.y),
        Point(rect.x + rect.w, rect.y + rect.h),
        Point(rect.x, rect.y + rect.h),
    ]
    for c, d in zip(corners, corners[1:] + corners[:1]):
        if segment_intersection(a, b, c, d) is not None:
            return True
    return False


def audit(
    rects: dict[str, Rect],
    edges: list[Edge],
    node_margin: float,
    endpoint_tolerance: float,
    min_overlap: float,
    max_findings: int,
) -> list[Finding]:
    findings: list[Finding] = []
    seen: set[tuple[str, str]] = set()

    def add(kind: str, detail: str) -> None:
        key = (kind, detail)
        if key in seen:
            return
        seen.add(key)
        if len(findings) < max_findings:
            findings.append(Finding(kind, detail))

    node_rects = [r for r in rects.values() if not r.is_container]

    for edge in edges:
        attached = {edge.source, edge.target}
        for a, b in segments(edge):
            if abs(a.x - b.x) > EPS and abs(a.y - b.y) > EPS:
                add(
                    "NON_ORTHOGONAL_SEGMENT",
                    f"{edge.id}({edge.label}) has diagonal segment ({a.x:.1f},{a.y:.1f})->({b.x:.1f},{b.y:.1f})",
                )
            for rect in node_rects:
                if rect.id in attached:
                    continue
                if segment_hits_rect(a, b, rect.inflated(node_margin)):
                    add(
                        "EDGE_THROUGH_NODE",
                        f"{edge.id}({edge.label}) crosses node {rect.id}({rect.label})",
                    )

    for i, e1 in enumerate(edges):
        for e2 in edges[i + 1 :]:
            if {e1.source, e1.target} & {e2.source, e2.target}:
                continue
            for a, b in segments(e1):
                for c, d in segments(e2):
                    overlap = axis_overlap(a, b, c, d, min_overlap)
                    if overlap:
                        add(
                            "EDGE_OVERLAP",
                            f"{e1.id}({e1.label}) overlaps {e2.id}({e2.label}) by {overlap:.1f}px",
                        )
                        continue
                    point = segment_intersection(a, b, c, d)
                    if point is None:
                        continue
                    if any(
                        points_close(point, endpoint, endpoint_tolerance)
                        for endpoint in (a, b, c, d)
                    ):
                        continue
                    add(
                        "EDGE_CROSSING",
                        f"{e1.id}({e1.label}) crosses {e2.id}({e2.label}) at ({point.x:.1f},{point.y:.1f})",
                    )

    for edge in edges:
        segs = list(segments(edge))
        if len(segs) >= 6:
            add(
                "TOO_MANY_BENDS",
                f"{edge.id}({edge.label}) uses {len(segs)} segments; simplify routing or add an interface hub",
            )
        if len(edge.points) >= 2:
            start = edge.points[0]
            end = edge.points[-1]
            direct = abs(end.x - start.x) + abs(end.y - start.y)
            route = sum(abs(b.x - a.x) + abs(b.y - a.y) for a, b in segs)
            if direct > 0 and route / direct >= 2.4 and route >= 700:
                add(
                    "EXCESSIVE_DETOUR",
                    f"{edge.id}({edge.label}) route length {route:.1f}px is {route / direct:.1f}x direct Manhattan distance",
                )

    return findings


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("drawio", type=Path)
    parser.add_argument("--node-margin", type=float, default=4.0)
    parser.add_argument("--endpoint-tolerance", type=float, default=8.0)
    parser.add_argument("--min-overlap", type=float, default=16.0)
    parser.add_argument("--max-findings", type=int, default=80)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = ET.fromstring(args.drawio.read_text(encoding="utf-8"))
    cells = {cell.get("id"): cell for cell in root.iter("mxCell") if cell.get("id")}
    rects = parse_vertices(cells)
    edges = parse_edges(cells, rects)
    findings = audit(
        rects,
        edges,
        node_margin=args.node_margin,
        endpoint_tolerance=args.endpoint_tolerance,
        min_overlap=args.min_overlap,
        max_findings=args.max_findings,
    )

    print(f"nodes={len(rects)} edges={len(edges)} findings={len(findings)}")
    for finding in findings:
        print(f"{finding.kind}: {finding.detail}")

    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
