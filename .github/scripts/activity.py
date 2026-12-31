"""Draws the last year of real GitHub contributions as a small 3D skyline.

Uses only the Python standard library. Reads GITHUB_TOKEN, asks the GitHub API for the
public contribution calendar and writes one SVG.

    python activity.py <user> <output.svg>
"""
import json
import os
import sys
import urllib.request
from pathlib import Path

QUERY = "query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount weekday}}}}}}"
# top, left and right face for each level
FACES = [("#F1F4FA", "#E3E8F2", "#D8DFEC"), ("#A5F3FC", "#67E3F4", "#3CCBE0"), ("#93B8FF", "#5C8DF8", "#3F73EC"), ("#5B8CFF", "#2563EB", "#1D4FC4"), ("#A78BFA", "#7C3AED", "#5F28C4")]


def fetch(user):
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": QUERY, "variables": {"u": user}}).encode(),
                                 {"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if data.get("errors"):
        sys.exit(f"GitHub API error: {data['errors']}")
    return data["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def draw(cal):
    weeks = cal["weeks"]
    days = [d["contributionCount"] for w in weeks for d in w["contributionDays"]]
    top = max(days + [1])
    dx, dy, ex, ey = 20.2, 2.6, -9.5, 8.6          # one step along the weeks, one step along the weekdays
    ox, oy = 112, 196
    out = []
    for i, w in enumerate(weeks):
        col = []
        for d in w["contributionDays"]:
            n, j = d["contributionCount"], d["weekday"]
            lvl = 0 if n == 0 else 1 + min(3, int(3.999 * (n / top) ** .55))
            h = 4 if n == 0 else 9 + 104 * (n / top) ** .6
            x, y = ox + i * dx + j * ex, oy + i * dy + j * ey
            a, b, s = 17.0, 2.2, (-8.0, 7.2)
            p = lambda *q: " ".join(f"{u:.1f},{v:.1f}" for u, v in q)
            A, B, C, D = (x, y - h), (x + a, y + b - h), (x + a + s[0], y + b + s[1] - h), (x + s[0], y + s[1] - h)
            t, l, r = FACES[lvl]
            col.append(f'<polygon points="{p(D, C, (C[0], C[1]+h), (D[0], D[1]+h))}" fill="{l}"/><polygon points="{p(C, B, (B[0], B[1]+h), (C[0], C[1]+h))}" fill="{r}"/><polygon points="{p(A, B, C, D)}" fill="{t}"/>')
        wave = f'<animateTransform attributeName="transform" type="translate" values="0 0;0 0;0 -6;0 0;0 0" keyTimes="0;.42;.5;.58;1" dur="8s" begin="{i * .09 - 8:.2f}s" repeatCount="indefinite"/>'
        out.append(f"<g>{wave}{''.join(col)}</g>")
    total = cal["totalContributions"]
    font = "font-family=\"-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif\""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 440" width="1280" height="440" role="img" aria-labelledby="t"><title id="t">{total} contributions in the last year</title>'
            '<defs><radialGradient id="v"><stop offset="0" stop-color="#7C3AED" stop-opacity=".15"/><stop offset="1" stop-color="#7C3AED" stop-opacity="0"/></radialGradient>'
            '<radialGradient id="c"><stop offset="0" stop-color="#06B6D4" stop-opacity=".17"/><stop offset="1" stop-color="#06B6D4" stop-opacity="0"/></radialGradient><clipPath id="k"><rect x="1" y="1" width="1278" height="438" rx="30"/></clipPath></defs>'
            '<rect x="1" y="1" width="1278" height="438" rx="30" fill="#fff"/><g clip-path="url(#k)"><circle cx="1160" cy="400" r="380" fill="url(#v)"/><circle cx="120" cy="80" r="360" fill="url(#c)"/></g>'
            '<rect x="1" y="1" width="1278" height="438" rx="30" fill="none" stroke="#E5E7EB" stroke-width="2"/>'
            f'<text x="52" y="84" {font} font-size="46" font-weight="700" letter-spacing="-1.4" fill="#111827">{total:,}</text><text x="52" y="116" {font} font-size="22" fill="#667085">contributions in the last year</text>'
            f'{"".join(out)}</svg>\n')


if __name__ == "__main__":
    user, target = sys.argv[1], Path(sys.argv[2])
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(draw(fetch(user)), encoding="utf-8")
    print(f"wrote {target}")
