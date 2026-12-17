"""Shipboard: a tiny release dashboard.

Domain logic and server-side rendering for the demo. One data file in,
one HTML page out. Standard library only.

Two defects are seeded here on purpose for the demo task; see TASK.md
and tests/test_dashboard.py (the spec, not to be edited during the fix).
"""
import html
import json
from pathlib import Path

STATUSES = ("done", "in_progress", "blocked")
STATUS_LABELS = {
    "done": "Done",
    "in_progress": "In progress",
    "blocked": "Blocked",
}

# Mirrors the --red custom property in web/style.css, inlined here so the
# blocked-state polish lives entirely in this module.
BLOCKED_RED = "#ff5f74"

_PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Shipboard | {release}</title>
<link rel="stylesheet" href="/static/style.css">
</head>
<body>
<header class="top">
  <div class="brand">Shipboard</div>
  <h1>{release}</h1>
  <nav class="chips">{chips}</nav>
</header>
<main>
  <ul class="grid">{cards}</ul>
</main>
<footer>Shipboard demo dashboard; data: data/items.json</footer>
</body>
</html>
"""


def load_items(path):
    """Read the release data file and return {'release': str, 'items': list}."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return {"release": data["release"], "items": list(data["items"])}


def summarize(items):
    """Count items per status.

    Each status is counted explicitly so that blocked items never fall
    into the done bucket, and so an unrecognized status is not silently
    reported as done. The total still counts every item.
    """
    summary = {"total": len(items), "done": 0, "in_progress": 0, "blocked": 0}
    for item in items:
        status = item["status"]
        if status in STATUSES:
            summary[status] += 1
    return summary


def filter_items(items, status=None):
    """Return the items matching a status filter.

    An empty filter (None, "" or "all") returns every item; any other
    status returns only the items carrying it, and an unknown status
    returns an empty list.
    """
    if status in (None, "", "all"):
        return list(items)
    return [item for item in items if item["status"] == status]


def _badge(status, label):
    cls = html.escape(status)
    text = html.escape(label)
    return '<span class="pill pill-' + cls + '">' + text + "</span>"


def _card(item):
    status = item["status"]
    label = STATUS_LABELS.get(status, status)
    title = html.escape(item["title"])
    owner = html.escape(item.get("owner", "unassigned"))
    cls = "card card-blocked" if status == "blocked" else "card"
    style = ""
    if status == "blocked":
        style = ' style="border-left: 4px solid ' + BLOCKED_RED + '"'
    return (
        '<li class="' + cls + '"' + style + ">"
        '<div class="card-head">' + _badge(status, label) + "</div>"
        "<h3>" + title + "</h3>"
        '<p class="owner">' + owner + "</p>"
        "</li>"
    )


def render_page(data, visible, summary, active_status="all"):
    """Render the dashboard HTML for the given visible items."""
    cards = "".join(_card(item) for item in visible)

    chip_specs = [
        ("all", "All"),
        ("done", "Done"),
        ("in_progress", "In progress"),
        ("blocked", "Blocked"),
    ]
    chips = []
    for key, label in chip_specs:
        count = summary["total"] if key == "all" else summary[key]
        cls = "chip active" if key == active_status else "chip"
        style = ""
        if key == "blocked" and summary["blocked"] > 0:
            cls += " chip-blocked"
            style = (
                ' style="border-color: ' + BLOCKED_RED + "; color: " + BLOCKED_RED
                + "; background: rgba(255, 95, 116, 0.12)" + '"'
            )
        chip = (
            '<a class="' + cls + '" href="/?status=' + key + '"' + style + ">"
            + label + " <b" + (' style="color: ' + BLOCKED_RED + '"' if style else "") + ">"
            + str(count) + "</b></a>"
        )
        chips.append(chip)

    return _PAGE.format(
        release=html.escape(data["release"]),
        chips="".join(chips),
        cards=cards,
    )
