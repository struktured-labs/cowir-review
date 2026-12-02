#!/usr/bin/env python3
"""Rebuild the cowir-review index and per-item pages from artifacts/*/item.md."""
from __future__ import annotations

import datetime as dt
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARTIFACTS = ROOT / "artifacts"
CSS_HREF_ROOT = "assets/review.css"
STATUS_ORDER = {"needs-decision": 0, "playtest": 1, "fyi": 2, "decided": 3}

IMAGE_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}
AUDIO_EXT = {".m4a", ".aac", ".mp3", ".wav", ".ogg"}
VIDEO_EXT = {".mp4", ".webm", ".mov"}
SKIP_NAMES = {"item.md", "index.html"}

FRONT_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n?(.*)\Z", re.S)


def die(msg: str, code: int = 1) -> None:
    print(f"generate: {msg}", file=sys.stderr)
    sys.exit(code)


def parse_front(text: str) -> tuple[dict, str]:
    m = FRONT_RE.match(text)
    if not m:
        die("item.md is missing YAML front matter (--- ... ---)")
    raw, body = m.group(1), m.group(2)
    data: dict[str, str] = {}
    key = None
    folded = False
    for line in raw.splitlines():
        if key and (line.startswith("  ") or line.startswith("\t")):
            chunk = line.strip()
            if folded:
                data[key] = (data[key] + " " + chunk).strip()
            else:
                data[key] = (data[key] + "\n" + line[2:]).strip("\n")
            continue
        if ":" not in line:
            continue
        key, val = line.split(":", 1)
        key = key.strip()
        val = val.strip()
        folded = val in (">", ">-")
        if val in (">", ">-", "|", "|-"):
            data[key] = ""
        else:
            if len(val) >= 2 and val[0] == "'" and val[-1] == "'":
                val = val[1:-1].replace("''", "'")
            elif len(val) >= 2 and val[0] == '"' and val[-1] == '"':
                val = val[1:-1].replace(r'\"', '"').replace(r"\\", "\\")
            data[key] = val
    return data, body.strip("\n")


def slug_ok(name: str) -> bool:
    return bool(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name))


def rel_css(page: Path) -> str:
    depth = len(page.parent.relative_to(ROOT).parts)
    return "../" * depth + "assets/review.css" if depth else "assets/review.css"


def rel_home(page: Path) -> str:
    depth = len(page.parent.relative_to(ROOT).parts)
    return "../" * depth + "index.html" if depth else "index.html"


def md_inline(text: str) -> str:
    def code(m):
        return f"<code>{html.escape(m.group(1))}</code>"

    text = re.sub(r"`([^`]+)`", code, text)
    text = re.sub(
        r"\[([^\]]+)\]\((https?://[^)\s]+|/[^)\s]+|[^)]+\.(?:html|md|png|jpg|jpeg|gif|webp|m4a|mp3|aac))\)",
        lambda m: f'<a href="{html.escape(m.group(2), quote=True)}">{html.escape(m.group(1))}</a>',
        text,
    )
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
    return text


def md_to_html(src: str) -> str:
    if not src.strip():
        return ""
    lines = src.splitlines()
    out: list[str] = []
    buf: list[str] = []
    mode = None  # para, ul, ol, pre

    def flush():
        nonlocal mode, buf
        if not buf:
            mode = None
            return
        if mode == "pre":
            out.append("<pre><code>" + html.escape("\n".join(buf)) + "</code></pre>")
        elif mode == "ul":
            items = "".join(f"<li>{md_inline(html.escape(x))}</li>" for x in buf)
            out.append(f"<ul>{items}</ul>")
        elif mode == "ol":
            items = "".join(f"<li>{md_inline(html.escape(x))}</li>" for x in buf)
            out.append(f"<ol>{items}</ol>")
        else:
            text = md_inline(html.escape(" ".join(buf)))
            out.append(f"<p>{text}</p>")
        buf = []
        mode = None

    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            flush()
            i += 1
            chunk = []
            while i < len(lines) and not lines[i].startswith("```"):
                chunk.append(lines[i])
                i += 1
            out.append("<pre><code>" + html.escape("\n".join(chunk)) + "</code></pre>")
            i += 1
            continue
        heading = re.match(r"^(#{1,3})\s+(.*)$", line)
        if heading:
            flush()
            level = len(heading.group(1))
            out.append(
                f"<h{level}>{md_inline(html.escape(heading.group(2)))}</h{level}>"
            )
            i += 1
            continue
        ul = re.match(r"^[-*]\s+(.*)$", line)
        if ul:
            if mode != "ul":
                flush()
                mode = "ul"
            buf.append(ul.group(1))
            i += 1
            continue
        ol = re.match(r"^\d+\.\s+(.*)$", line)
        if ol:
            if mode != "ol":
                flush()
                mode = "ol"
            buf.append(ol.group(1))
            i += 1
            continue
        if not line.strip():
            flush()
            i += 1
            continue
        if mode not in (None, "para"):
            flush()
        mode = "para"
        buf.append(line.strip())
        i += 1
    flush()
    return "\n".join(out)


def parse_when(meta: dict) -> dt.datetime:
    date = (meta.get("date") or "").strip()
    time = (meta.get("time") or meta.get("time_et") or "").strip()
    # Accept "7:45 PM ET" or "19:45" or ISO
    time_clean = re.sub(r"\s*(ET|Eastern|America/New_York)\s*$", "", time, flags=re.I)
    candidates = []
    if date and time_clean:
        candidates += [
            f"{date} {time_clean}",
            f"{date} {time}",
        ]
    if meta.get("datetime"):
        candidates.insert(0, meta["datetime"])
    fmts = [
        "%Y-%m-%d %I:%M %p",
        "%Y-%m-%d %I:%M%p",
        "%Y-%m-%d %H:%M",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d",
    ]
    for raw in candidates:
        raw = re.sub(r"\s*(ET|Eastern|America/New_York)\s*$", "", raw.strip(), flags=re.I)
        for fmt in fmts:
            try:
                return dt.datetime.strptime(raw, fmt)
            except ValueError:
                continue
    # Fallback: folder date
    return dt.datetime.min


def status_norm(s: str) -> str:
    s = (s or "fyi").strip().lower().replace("_", "-").replace(" ", "-")
    aliases = {"need-decision": "needs-decision", "needs-decisions": "needs-decision", "info": "fyi"}
    return aliases.get(s, s)


def pill_class(status: str) -> str:
    return status if status in {"needs-decision", "fyi", "decided", "playtest"} else "other"


def collect_items() -> list[dict]:
    items = []
    if not ARTIFACTS.exists():
        return items
    for item_md in sorted(ARTIFACTS.glob("*/*/item.md")):
        folder = item_md.parent
        date_dir = folder.parent.name
        slug_dir = folder.name
        text = item_md.read_text(encoding="utf-8")
        meta, body = parse_front(text)
        for req in ("title", "lane", "status", "ask"):
            if not (meta.get(req) or "").strip():
                die(f"{item_md.relative_to(ROOT)} missing '{req}'")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date_dir):
            die(f"unexpected date folder: {date_dir}")
        status = status_norm(meta["status"])
        lane = meta["lane"].strip().lower()
        when = parse_when(meta)
        if when == dt.datetime.min and date_dir:
            try:
                when = dt.datetime.strptime(date_dir, "%Y-%m-%d")
            except ValueError:
                pass
        time_label = (meta.get("time") or "").strip()
        if time_label and "ET" not in time_label.upper():
            time_label = f"{time_label} ET"
        if not time_label and when != dt.datetime.min:
            time_label = when.strftime("%-I:%M %p ET")
        date_label = meta.get("date") or date_dir
        href = f"artifacts/{date_dir}/{slug_dir}/"
        media = []
        for p in sorted(folder.iterdir()):
            if p.name in SKIP_NAMES or p.name.startswith("."):
                continue
            if p.is_file():
                media.append(p)
        items.append(
            {
                "title": meta["title"].strip(),
                "lane": lane,
                "status": status,
                "ask": " ".join(meta["ask"].split()),
                "ref": (meta.get("ref") or "").strip(),
                "date": date_label,
                "time": time_label,
                "when": when,
                "body": body,
                "folder": folder,
                "href": href,
                "media": media,
                "meta": meta,
            }
        )
    items.sort(key=lambda it: (it["when"], it["href"]), reverse=True)
    return items


def page_shell(title: str, page: Path, body: str, extra_head: str = "") -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(title)}</title>
<link rel="stylesheet" href="{html.escape(rel_css(page))}">
{extra_head}
</head>
<body>
<div class="wrap">
{body}
<footer>Cowardly Irregular review board. Public pages — no ROMs, secrets, or game source.</footer>
</div>
</body>
</html>
"""


def media_block(item: dict, item_page: Path) -> str:
    if not item["media"]:
        return ""
    parts = ['<section class="media"><h2>Media</h2>']
    for p in item["media"]:
        name = p.name
        ext = p.suffix.lower()
        url = html.escape(name, quote=True)
        label = html.escape(name)
        if ext in IMAGE_EXT:
            parts.append(
                f'<figure><img src="{url}" alt="{label}" loading="lazy"><figcaption>{label} · <a href="{url}" download>download</a></figcaption></figure>'
            )
        elif ext in AUDIO_EXT:
            typ = {".m4a": "audio/mp4", ".aac": "audio/aac", ".mp3": "audio/mpeg", ".wav": "audio/wav", ".ogg": "audio/ogg"}.get(ext, "")
            typ_attr = f' type="{typ}"' if typ else ""
            parts.append(
                f'<figure><audio controls preload="metadata" src="{url}"{typ_attr}></audio>'
                f'<div class="dl">{label} · <a href="{url}" download>download</a></div></figure>'
            )
        elif ext in VIDEO_EXT:
            typ = {".mp4": "video/mp4", ".webm": "video/webm"}.get(ext, "")
            typ_attr = f' type="{typ}"' if typ else ""
            parts.append(
                f'<figure><video controls preload="metadata" src="{url}"{typ_attr}></video>'
                f'<div class="dl">{label} · <a href="{url}" download>download</a></div></figure>'
            )
        else:
            parts.append(f'<p><a href="{url}" download>{label}</a></p>')
    parts.append("</section>")
    return "\n".join(parts)


def write_item_page(item: dict) -> None:
    page = item["folder"] / "index.html"
    home = rel_home(page)
    meta_bits = [
        f'<span class="pill {pill_class(item["status"])}">{html.escape(item["status"])}</span>',
        f'<span>{html.escape(item["lane"])}</span>',
        f'<span>{html.escape(item["date"])}{(" · " + html.escape(item["time"])) if item["time"] else ""}</span>',
    ]
    if item["ref"]:
        meta_bits.append(f'<span class="ref">{html.escape(item["ref"])}</span>')
    ask_html = f'<p class="ask"><strong>Ask.</strong> {md_inline(html.escape(item["ask"]))}</p>'
    body_html = f'<div class="prose">{md_to_html(item["body"])}</div>' if item["body"] else ""
    body = f"""<p class="crumb"><a href="{html.escape(home)}">← All review items</a></p>
<article class="item">
<h1>{html.escape(item["title"])}</h1>
<div class="meta">{"".join(meta_bits)}</div>
{ask_html}
{body_html}
{media_block(item, page)}
</article>
"""
    page.write_text(page_shell(item["title"] + " · cowir-review", page, body), encoding="utf-8")


def card_html(item: dict) -> str:
    meta = [
        f'<span class="pill {pill_class(item["status"])}">{html.escape(item["status"])}</span>',
        f'<span>{html.escape(item["lane"])}</span>',
        f'<span>{html.escape(item["date"])}{(" · " + html.escape(item["time"])) if item["time"] else ""}</span>',
    ]
    if item["ref"]:
        meta.append(f'<span class="ref">{html.escape(item["ref"])}</span>')
    return (
        f'<a class="card" href="{html.escape(item["href"])}" data-lane="{html.escape(item["lane"], quote=True)}" data-status="{html.escape(item["status"], quote=True)}">'
        f'<h3>{html.escape(item["title"])}</h3>'
        f'<div class="meta">{"".join(meta)}</div>'
        f'<p class="ask">{html.escape(item["ask"])}</p>'
        f"</a>"
    )


INDEX_JS = """
(function () {
  var lane = document.getElementById("filter-lane");
  var status = document.getElementById("filter-status");
  var reset = document.getElementById("filter-reset");
  if (!lane || !status) return;
  function apply() {
    var l = lane.value;
    var s = status.value;
    var cards = document.querySelectorAll(".card");
    var shownNeed = 0, shownRest = 0;
    cards.forEach(function (c) {
      var ok = (l === "all" || c.getAttribute("data-lane") === l)
        && (s === "all" || c.getAttribute("data-status") === s);
      c.classList.toggle("hidden", !ok);
      if (ok) {
        if (c.parentElement && c.parentElement.id === "needs-list") shownNeed++;
        else shownRest++;
      }
    });
    var emptyNeed = document.getElementById("needs-empty");
    var emptyRest = document.getElementById("rest-empty");
    if (emptyNeed) emptyNeed.classList.toggle("hidden", shownNeed > 0);
    if (emptyRest) emptyRest.classList.toggle("hidden", shownRest > 0);
  }
  lane.addEventListener("change", apply);
  status.addEventListener("change", apply);
  if (reset) reset.addEventListener("click", function () {
    lane.value = "all";
    status.value = "all";
    apply();
  });
})();
"""


def write_index(items: list[dict]) -> None:
    page = ROOT / "index.html"
    lanes = sorted({it["lane"] for it in items})
    statuses = sorted({it["status"] for it in items}, key=lambda s: STATUS_ORDER.get(s, 9))
    needs = [it for it in items if it["status"] == "needs-decision"]
    rest = [it for it in items if it["status"] != "needs-decision"]

    def opts(values, all_label):
        bits = [f'<option value="all">{html.escape(all_label)}</option>']
        bits += [f'<option value="{html.escape(v, quote=True)}">{html.escape(v)}</option>' for v in values]
        return "".join(bits)

    filters = f"""<div class="filters">
  <label>Lane <select id="filter-lane">{opts(lanes, "All lanes")}</select></label>
  <label>Status <select id="filter-status">{opts(statuses, "All statuses")}</select></label>
  <button type="button" id="filter-reset">Clear</button>
</div>"""

    if not items:
        lists = '<p class="empty">No review items yet. Lanes post with <code>cowir-review-post</code>.</p>'
    else:
        need_cards = "".join(card_html(it) for it in needs) or ""
        rest_cards = "".join(card_html(it) for it in rest) or ""
        lists = f"""<h2>Needs a decision</h2>
<div class="list" id="needs-list">{need_cards}<p class="empty{" hidden" if needs else ""}" id="needs-empty">Nothing in this filter.</p></div>
<h2>Everything else</h2>
<div class="list" id="rest-list">{rest_cards}<p class="empty{" hidden" if rest else ""}" id="rest-empty">Nothing in this filter.</p></div>
"""

    body = f"""<header>
<h1>Cowir review</h1>
<p class="lede">One place for anything cowir-main or a lane bot wants Carmelo to see. He reviews this when he has time, not live. Newest first. Open items that need a decision sit at the top.</p>
</header>
{filters}
{lists}
<script>{INDEX_JS}</script>
"""
    page.write_text(page_shell("Cowir review", page, body), encoding="utf-8")
    manifest = [
        {
            "title": it["title"],
            "lane": it["lane"],
            "status": it["status"],
            "date": it["date"],
            "time": it["time"],
            "ref": it["ref"],
            "href": it["href"],
            "ask": it["ask"],
        }
        for it in items
    ]
    (ROOT / "items.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    items = collect_items()
    for it in items:
        write_item_page(it)
    write_index(items)
    print(f"generate: {len(items)} item(s)")


if __name__ == "__main__":
    main()
