"""Draws the contribution graph from contributions.json, for light and dark GitHub themes."""
import datetime as D
import json

data = json.load(open("contributions.json"))
THEMES = {
    "dark": ("#e6edf3", "#9198a1", ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"]),
    "light": ("#1f2328", "#59636e", ["#ebedf0", "#9be9a8", "#40c463", "#30a14e", "#216e39"]),
}
START, LAST = D.date(2025, 12, 28), D.date.fromisoformat(data["read_on"])


def level(count):
    return 0 if not count else 1 if count <= 7 else 2 if count <= 14 else 3 if count <= 21 else 4


for name, (ink, soft, green) in THEMES.items():
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 830 160" role="img" '
        f'aria-label="{data["total"]} contributions at Aspora in 2026" '
        'font-family="-apple-system,Segoe UI,Helvetica,Arial,sans-serif">',
        f'<text x="0" y="17" fill="{ink}" font-size="16" font-weight="600">{data["total"]} contributions at Aspora in 2026</text>',
        f'<text x="826" y="17" fill="{soft}" font-size="12" text-anchor="end">on {len(data["days"])} days, in private repositories</text>',
    ]
    for week in range(53):
        first = START + D.timedelta(week * 7)
        if first.year == 2026 and first.day <= 7:
            out.append(f'<text x="{week * 15.6:.1f}" y="42" fill="{soft}" font-size="11">{first:%b}</text>')
        for day in range(7):
            date = first + D.timedelta(day)
            if date.year == 2026 and date <= LAST:
                fill = green[level(data["days"].get(date.isoformat(), 0))]
                out.append(f'<rect x="{week * 15.6:.1f}" y="{50 + day * 15.6:.1f}" width="12.6" height="12.6" rx="2.6" fill="{fill}"/>')
    open(f"graph-{name}.svg", "w").write("".join(out) + "</svg>\n")
