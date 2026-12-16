"""Generate self-contained profile SVGs from public GitHub GraphQL data."""
from collections import Counter
from copy import deepcopy
from datetime import datetime, timedelta, timezone
from html import escape
import json
import os
from math import sin, tau
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

PROFILE = "adventurewave-labs/.github"
NAME = "Adventure Wave Labs"
ACCENT, SECONDARY = "#ff9281", "#e948a0"
PANELS = {
    "rig": ("Turbo Rig", [
        "adventurewave-labs/turbo-rig",
        "adventurewave-labs/gate-run",
    ]),
    "flow": ("Turbo Flow", [
        "marcuspat/turbo-flow",
        "adventurewave-labs/turbo-flow-wizard",
        "adventurewave-labs/loopgen-rs",
        "adventurewave-labs/gate-run",
    ]),
    "ops": ("DevOps", [
        "adventurewave-labs/ansible-heal-agent",
        "adventurewave-labs/noip-scanner",
    ]),
    "tools": ("Developer tooling", [
        "adventurewave-labs/codescope",
        "adventurewave-labs/secret-scan",
        "adventurewave-labs/loopgen-rs",
        "adventurewave-labs/preflight-integration-tester",
    ]),
    "lab": ("Lab projects", [
        "adventurewave-labs/agentic-powered-golden-path-demo",
        "adventurewave-labs/ai-kubernetes-api-generator-demo",
        "adventurewave-labs/agentic-devops-extravaganza",
        "adventurewave-labs/agentic-platform-engineering-extravaganza",
        "adventurewave-labs/aops-sre-pipeline",
        "adventurewave-labs/gitops-progressive-delivery-demo",
    ]),
}

METRICS = ("Public repos", "Stars", "Forks", "Commits · 90d")
COLUMNS = ("Project", "Release", "Stars", "Forks", "Commits · 90d")
LANGUAGE = "Primary language"
OTHER = "Other"
OWNER = PROFILE.split("/")[0]
QUERY = """
query ($owner: String!, $cursor: String) {
  repositoryOwner(login: $owner) {
    repositories(first: 40, after: $cursor, privacy: PUBLIC, isFork: false,
                 ownerAffiliations: [OWNER], orderBy: {field: NAME, direction: ASC}) {
      pageInfo { hasNextPage endCursor }
      nodes {
        databaseId nameWithOwner visibility isFork stargazerCount forkCount
        primaryLanguage { name }
        latestRelease { tagName isDraft }
      }
    }
  }
}
"""


def snapshot(now):
    """The public workflow has no access to private history."""
    data = json.loads(os.environ["PROFILE_COMMITS_90D"])
    stamp = datetime.strptime(data["as_of"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    if (set(data) != {"owner", "as_of", "total", "public"} or data["owner"] != OWNER
            or not timedelta(0) <= now - stamp <= timedelta(hours=48)
            or type(data["total"]) is not int or data["total"] < 0
            or not isinstance(data["public"], dict) or not data["public"]
            or any(not key.isdecimal() or type(n) is not int or n < 0
                   for key, n in data["public"].items())):
        raise ValueError("Invalid or stale commit snapshot")
    return stamp.date(), data["total"], data["public"]


def repositories(owner, counts):
    args = ["gh", "api", "graphql", "-f", "query=" + QUERY,
            "-f", "owner=" + owner]
    cursor = None
    while True:
        page = ["-f", "cursor=" + cursor] if cursor else []
        result = json.loads(subprocess.check_output(args + page, timeout=60))
        if result.get("errors"):
            raise RuntimeError("Incomplete GitHub response")
        data = result["data"]["repositoryOwner"]["repositories"]
        for repo in data["nodes"]:
            key = repo["nameWithOwner"].lower()
            if (repo["visibility"] != "PUBLIC" or repo["isFork"]
                    or key.split("/")[0] != owner):
                raise ValueError("Unexpected repository scope")
            repo["commits"] = counts[str(repo["databaseId"])]
            yield key, repo
        if not data["pageInfo"]["hasNextPage"]:
            return
        cursor = data["pageInfo"]["endCursor"]
        if not cursor:
            raise ValueError("Missing pagination cursor")


def label(x, y, value, size=20, color="#f6f8ff", weight=500, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{escape(str(value))}</text>')


def rect(x, y, width, height, fill, radius=0):
    return (f'<rect x="{x}" y="{y}" width="{width:.2f}" height="{height}" '
            f'rx="{radius}" fill="{fill}"/>')


def svg(title, height, elements):
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{height}" '
        f'viewBox="0 0 960 {height}" role="img" font-family="Arial, sans-serif">',
        f'<title>{escape(title)}</title>',
        '<defs><linearGradient id="ink">'
        f'<stop stop-color="{SECONDARY}"/><stop offset="1" stop-color="{ACCENT}"/>'
        '</linearGradient></defs>',
        rect(0, 0, 960, height, "#0b1121", 18), *elements,
        f'<rect x="1" y="1" width="958" height="{height-2}" rx="17" '
        'fill="none" stroke="#475975" stroke-width="2"/>', "</svg>", ""
    ])


def brief(value, limit):
    return value if len(value) <= limit else value[:limit-1] + "…"


ART_DIR = Path(__file__).resolve().parents[1] / "profile"
DIAGRAMS = {
    "rig": "turbo-rig-stack.svg",
    "flow": "turbo-flow-stack.svg",
}
SVG = "{http://www.w3.org/2000/svg}"
ET.register_namespace("", SVG[1:-1])


def diagram(filename):
    """Fit one of our local illustrations above its live data table."""
    root = ET.parse(ART_DIR / filename).getroot()
    width, height = int(root.get("width")), int(root.get("height"))
    h = round(height * 936 / width)
    root.attrib.update(x="12", y="12", width="936", height=str(h))
    palette = {"#22d3ee": ACCENT, "#6e7681": "#a9b7ce", "#8b949e": "#b4bfd3"}
    for node in root.iter():
        if node.tag == SVG + "text" and node.get("letter-spacing") == "3":
            node.set("letter-spacing", "1.5")
        for attr in ("fill", "stroke", "stop-color"):
            if node.get(attr) in palette:
                node.set(attr, palette[node.get(attr)])
    # SMIL animations cannot be paused with CSS animation-play-state. Share the
    # definitions and select a still copy of the drawing for reduced motion.
    if any(e.tag.startswith(SVG + "animate") for e in root.iter()):
        moving = ET.Element("g", {"class": "moving"})
        for child in list(root):
            if child.tag not in (SVG + "defs", SVG + "title", SVG + "desc"):
                root.remove(child)
                moving.append(child)
        still = deepcopy(moving)
        still.set("class", "still")
        for parent in still.iter():
            parent.attrib.pop("id", None)
            for child in list(parent):
                if child.tag.startswith(SVG + "animate"):
                    if child.tag == SVG + "animateMotion":
                        parent.set("visibility", "hidden")
                    parent.remove(child)
        style = ET.SubElement(root, "style")
        style.text = (".still{display:none} @media (prefers-reduced-motion:reduce){"
                      ".moving{display:none} .still{display:inline}}")
        root.extend([moving, still])
    return ET.tostring(root, encoding="unicode"), h + 12


def wave():
    # Two identical periods scroll through a one-period viewport.
    lines = [
        '<svg x="600" y="12" width="360" height="136" overflow="hidden">',
        '<defs><linearGradient id="fade"><stop stop-color="#0b1121"/>'
        '<stop offset="1" stop-color="#0b1121" stop-opacity="0"/></linearGradient></defs>',
        '<style>@media (prefers-reduced-motion:no-preference){'
        '.wave{animation:tide 9s linear infinite}}'
        '@keyframes tide{to{transform:translateX(-360px)}}</style>',
        '<g class="wave" fill="none" stroke="url(#ink)">'
    ]
    for i in range(21):
        points = " ".join(f"{x},{52 + sin(tau * (x % 360) / 360 + i/14)*32 + i*1.45:.1f}"
                          for x in range(0, 721, 8))
        lines.append(f'<polyline points="{points}"/>')
    return "\n".join([*lines, "</g>", rect(0, 0, 52, 136, "url(#fade)"), "</svg>"])


def project_nodes(count):
    """One node per featured repository, independent of commit bar lengths."""
    start = 922 - 46*(count - 1)
    parts = [
        '<style>@media (prefers-reduced-motion:no-preference){'
        '.halo{animation:ripple 3.6s ease-out infinite}}'
        '@keyframes ripple{0%{opacity:.8;r:5px} 55%,100%{opacity:0;r:16px}}</style>',
        f'<path d="M{start} 34H922" stroke="{SECONDARY}" stroke-width="2"/>'
    ]
    for i in range(count):
        x = start + i*46
        parts.extend([
            f'<circle cx="{x}" cy="34" r="5" fill="{ACCENT}"/>',
            f'<circle class="halo" cx="{x}" cy="34" r="8" fill="none" stroke="{ACCENT}" '
            f'opacity=".3" style="animation-delay:{i*.42:.2f}s"/>'
        ])
    return "\n".join(parts)


def overview(repos, day, total):
    art = [label(38, 43, f"@{OWNER}    /    {day} UTC", 18, ACCENT, 600),
           label(36, 105, "GitHub activity", 46, weight=700)]
    art.append(wave())
    art.append(rect(38, 150, 884, 1, "#303950"))
    counts = [len(repos)] + [sum(r[field] for r in repos)
                            for field in ("stargazerCount", "forkCount")] + [total]
    for i, (name, count) in enumerate(zip(METRICS, counts)):
        x = 38 + 228*i
        art.extend([label(x, 192, name, 21, "#c1cbe0"),
                    label(x, 244, f"{count:,}", 43, ACCENT, 700)])
    languages = Counter(r["primaryLanguage"]["name"] if r["primaryLanguage"] else OTHER
                        for r in repos)
    top = sorted((k for k in languages if k != OTHER), key=lambda k: (-languages[k], k))[:3]
    groups = [(k, languages[k]) for k in top]
    rest = len(repos) - sum(n for _, n in groups)
    if rest:
        groups.append((OTHER, rest))
    x = 38
    art.append(label(x, 294, LANGUAGE, 18, "#c1cbe0"))
    for i, (lang, n) in enumerate(groups):
        color = (ACCENT, SECONDARY, "#f6c85a", "#9ba8c8")[i]
        width = 884*n/len(repos)
        art.extend([rect(round(x, 2), 311, width, 9, color),
                    rect(38+222*i, 346, 12, 12, color, 3),
                    label(59+222*i, 358, f"{brief(lang, 12)}  {n}", 18)])
        x += width
    banner, offset = diagram("banner.svg")
    return svg(NAME, offset + 388, [
        banner, f'<g transform="translate(0 {offset})">', *art, "</g>"
    ])


def panel(title, rows, slug=None):
    art = [label(34, 44, title, 28, weight=700),
           label(926, 86, COLUMNS[-1], 18, ACCENT, 600, "end")]
    for i, (x, name) in enumerate(zip((34, 402, 637, 718), COLUMNS)):
        art.append(label(x, 86, name, 18, "#c1cbe0", 500, "end" if i >= 2 else "start"))
    maximum = max(1, *(r["commits"] for r in rows))
    for i, repo in enumerate(rows):
        y = 136 + i*54
        release = repo["latestRelease"]
        tag = release["tagName"] if release and not release["isDraft"] else "—"
        name = repo["nameWithOwner"].split("/")[1]
        n = repo["commits"]
        art.extend([rect(34, y-35, 892, 1, "#293349"),
                    label(34, y, brief(name, 32), 20, weight=600),
                    label(402, y, brief(tag, 12), 19, ACCENT),
                    label(637, y, repo["stargazerCount"], anchor="end"),
                    label(718, y, repo["forkCount"], anchor="end"),
                    rect(752, y-13, 111, 10, "#273248", 5),
                    rect(752, y-13, 111*n/maximum, 10, "url(#ink)", 5),
                    label(926, y, n, anchor="end")])
    height = 117 + 54*len(rows)
    if slug in DIAGRAMS:
        scene, offset = diagram(DIAGRAMS[slug])
        art = [scene, f'<g transform="translate(0 {offset})">', *art, "</g>"]
        height += offset
    else:
        art.append(project_nodes(len(rows)))
    return svg(title, height, art)


def generate(now):
    day, total, counts = snapshot(now)
    owners = {key.split("/")[0] for _, keys in PANELS.values() for key in keys}
    data = {k: r for owner in sorted(owners | {OWNER}) for k, r in repositories(owner, counts)}
    own = [r for k, r in data.items() if k.startswith(OWNER + "/")]
    if not own or total < sum(r["commits"] for r in own):
        raise ValueError("Incomplete or inconsistent profile")
    images = {"overview": overview(own, day, total)}
    for slug, (title, keys) in PANELS.items():
        images[slug] = panel(title, [data[k] for k in keys], slug)
    for image in images.values():
        ET.fromstring(image)
    return images


if __name__ == "__main__":
    output = Path("generated")
    images = generate(datetime.now(timezone.utc))
    output.mkdir(exist_ok=True)
    for slug, image in images.items():
        (output / f"{slug}.svg").write_text(image, encoding="utf-8")
