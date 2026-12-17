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

    BUG (seeded): blocked items fall into the done bucket and the blocked
    counter always stays at zero. tests/test_dashboard.py defines the
    correct behavior.
    """
    summary = {"total": len(items), "done": 0, "in_progress": 0, "blocked": 0}
    for item in items:
        if item["status"] == "in_progress":
            summary["in_progress"] += 1
        else:
            summary["done"] += 1
    return summary


def filter_items(items, status=None):
    """Return the items matching a status filter.

    BUG (seeded): the status argument is ignored, so every filter returns
    the full list and the buttons appear to do nothing.
    """
    if status in (None, "", "all"):
        return list(items)
    return list(items)


def _badge(status, label):
    cls = html.escape(status)
    text = html.escape(label)
    return '<span class="pill pill-' + cls + '">' + text + "</span>"


def _card(item):
    status = item["status"]
    label = STATUS_LABELS.get(status, status)
    title = html.escape(item["title"])
    owner = html.escape(item.get("owner", "unassigned"))
    return (
        '<li class="card">'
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
        chip = (
            '<a class="' + cls + '" href="/?status=' + key + '">'
            + label + " <b>" + str(count) + "</b></a>"
        )
        chips.append(chip)

    return _PAGE.format(
        release=html.escape(data["release"]),
        chips="".join(chips),
        cards=cards,
    )
