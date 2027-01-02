"""Draws recent GitHub contributions as a voice waveform: one bar per day, taller on busier days.

Uses only the Python standard library. Reads GITHUB_TOKEN, asks the GitHub API for the
public contribution calendar, and writes a wide picture and a phone picture.

    python activity.py <user> <output folder>
"""
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path

QUERY = "query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{weeks{contributionDays{contributionCount date}}}}}}"
GLYPHS = json.loads((Path(__file__).parent / "glyphs.json").read_text())  # Archivo, outlined
INK, SLATE, LINE, BLUE, VIOLET = "#0A1130", "#515C7A", "#DBE2F1", (29, 77, 255), (122, 53, 255)


def fetch(user):
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": QUERY, "variables": {"u": user}}).encode(),
                                 {"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if data.get("errors"):
        sys.exit(f"GitHub API error: {data['errors']}")
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return [(dt.date.fromisoformat(d["date"]), d["contributionCount"]) for w in weeks for d in w["contributionDays"]]


def text(x, y, s, size, fill, face="r"):
    """Returns (svg, width)."""
    k, pen, out = size / 100, 0.0, ""
    for ch in s:
        adv, d = GLYPHS[face][ch]
        if d:
            out += f'<path transform="translate({x + pen * k:.1f} {y}) scale({k:.3f})" d="{d}"/>'
        pen += adv
    return f'<g fill="{fill}">{out}</g>', pen * k


def draw(days, W, H, pad, mid, tall, big, small, span):
    total, top = sum(n for _, n in days), max(n for _, n in days) or 1
    step = (W - 2 * pad) / len(days)
    bars, months = "", ""
    for i, (day, n) in enumerate(days):
        t, x = i / (len(days) - 1), pad + (i + .5) * step
        w = step * .56
        h = max(w, tall * (n / top) ** .6) if n else w
        c = "#" + "".join(f"{round(a + (b - a) * t):02X}" for a, b in zip(BLUE, VIOLET))
        motion = f' class="say" style="animation-delay:{-(i * 7 % 26) / 10}s"' if n else ' opacity=".3"'
        bars += f'<rect x="{x - w / 2:.1f}" y="{mid - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{w / 2:.1f}" fill="{c}"{motion}/>'
        if day.day == 1 and x < W - pad - small * 2:
            months += f'<path d="M{x:.1f} {H - small * 2.5:.0f}v{small * .5:.0f}" stroke="#AEB9DA" stroke-width="2"/>' + text(x, round(H - small * 1.05), day.strftime("%b"), small * .95, SLATE)[0]
    head, hw = text(pad, round(big * 1.35), f"{total:,}", big, INK, "b")
    cap = text(pad + hw + big * .3, round(big * 1.35), f"contributions in the last {span}", small * 1.15, SLATE)[0]
    return (f'<svg id="still" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d"><title id="t">{total:,} contributions in the last {span}</title>'
            f"<desc id=\"d\">One bar for each day, taller on busier days. From {days[0][0]:%d %B %Y} to {days[-1][0]:%d %B %Y}.</desc>"
            "<style>@keyframes say{0%,100%{transform:scaleY(.82)}50%{transform:scaleY(1)}}.say{transform-box:fill-box;transform-origin:center;animation:say 3s ease-in-out infinite}@media (prefers-reduced-motion:reduce){*{animation:none!important}}#still:target *{animation:none!important}</style>"
            '<defs><linearGradient id="s" x2=".6" y2="1"><stop stop-color="#FFF"/><stop offset="1" stop-color="#F4F7FF"/></linearGradient></defs>'
            f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="28" fill="url(#s)" stroke="{LINE}" stroke-width="2"/>{head}{cap}{bars}{months}</svg>\n')


if __name__ == "__main__":
    user, out = sys.argv[1], Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    days = fetch(user)
    (out / "contributions.svg").write_text(draw(days[-182:], 1280, 330, 52, 178, 168, 46, 20, "six months"), encoding="utf-8")
    (out / "contributions-mobile.svg").write_text(draw(days[-91:], 720, 420, 40, 222, 210, 58, 27, "three months"), encoding="utf-8")
    print(f"wrote 2 pictures to {out}")
