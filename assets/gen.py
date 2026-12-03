"""Generates the profile README panels as static SVGs (banner palette)."""
from pathlib import Path
from html import escape as e

OUT = Path(__file__).parent
W = 840
BG, PANEL, LINE = "#0b0f14", "#0d1218", "#1f2a33"
TEAL, TXT, MUTED, DIM = "#2dd4bf", "#e6edf3", "#8b949e", "#4b5563"
MONO = "ui-monospace,SFMono-Regular,'Cascadia Code',Menlo,Consolas,monospace"
SANS = "'Segoe UI Variable Display','Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif"


def frame(h, body, title=None, idx=None):
    head = ""
    if title:
        head = f"""
  <text x="28" y="40" font-family="{MONO}" font-size="17" font-weight="700" fill="{TXT}"><tspan fill="{TEAL}">~/</tspan>{e(title)}</text>
  <text x="{W-28}" y="40" text-anchor="end" font-family="{MONO}" font-size="12" fill="{DIM}">// {idx:02d}</text>
  <rect x="28" y="52" width="{W-56}" height="1" fill="{LINE}"/>
  <rect x="28" y="51" width="64" height="2" fill="{TEAL}"/>"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}">
  <defs>
    <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#ffffff" opacity=".045"/></pattern>
    <radialGradient id="glow" cx="85%" cy="0%" r="60%"><stop offset="0" stop-color="{TEAL}" stop-opacity=".10"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/></radialGradient>
  </defs>
  <rect x=".5" y=".5" width="{W-1}" height="{h-1}" rx="10" fill="{PANEL}" stroke="{LINE}"/>
  <rect x=".5" y=".5" width="{W-1}" height="{h-1}" rx="10" fill="url(#dots)"/>
  <rect x=".5" y=".5" width="{W-1}" height="{h-1}" rx="10" fill="url(#glow)"/>{head}
{body}
</svg>
"""


def hero():
    lines = [
        "senior full-stack developer · paphos, cyprus",
        "web, ios and android, from the first commit to the app store",
        "secure by default and ready for an eu launch",
    ]
    rows = "\n".join(
        f'  <text x="32" y="{160 + i*26}" font-family="{MONO}" font-size="15" fill="{MUTED}"><tspan fill="{TEAL}">&gt;&gt; </tspan>{e(t)}</text>'
        for i, t in enumerate(lines))
    body = f"""
  <circle cx="26" cy="22" r="5" fill="#ff5f57" opacity=".8"/><circle cx="44" cy="22" r="5" fill="#febc2e" opacity=".8"/><circle cx="62" cy="22" r="5" fill="#28c840" opacity=".8"/>
  <text x="{W/2}" y="26" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{DIM}">npateras@paphos: ~</text>
  <rect x="1" y="42" width="{W-2}" height="1" fill="{LINE}"/>
  <text x="32" y="78" font-family="{MONO}" font-size="14" fill="{MUTED}"><tspan fill="{TEAL}">$</tspan> whoami</text>
  <text x="30" y="128" font-family="{SANS}" font-size="50" font-weight="700" letter-spacing="-.5" fill="{TXT}">Nikolas Pateras</text>
{rows}
  <text x="32" y="{160 + 3*26 + 8}" font-family="{MONO}" font-size="15" fill="{TEAL}">$ <tspan>▍<animate attributeName="opacity" values="1;1;0;0" dur="1.1s" repeatCount="indefinite"/></tspan></text>"""
    return frame(270, body)


def about():
    kv = [
        ("role", "Senior Full-Stack Developer"),
        ("base", "Paphos, Cyprus"),
        ("ships", "web, iOS and Android (App Store, Google Play)"),
        ("stack", "TypeScript · Next.js · React · Flutter · Firebase"),
        ("payments", "Stripe subscriptions, in-app purchases on both stores"),
        ("security", "hardening, automated backups, incident response"),
        ("compliance", "GDPR, consent, retention, licences, EU AI Act, DSA"),
        ("agents", "coding agents with custom skills and model routing"),
        ("i18n", "multi-language products, including RTL"),
    ]
    y0 = 108
    rows = "\n".join(
        f'  <text x="44" y="{y0 + i*27}" font-family="{MONO}" font-size="14" fill="{DIM}">{k} ›</text>'
        f'<text x="172" y="{y0 + i*27}" font-family="{MONO}" font-size="14" fill="{TXT}">{e(v)}</text>'
        for i, (k, v) in enumerate(kv))
    body = f"""
  <text x="28" y="80" font-family="{MONO}" font-size="13" fill="{MUTED}"><tspan fill="{TEAL}">$</tspan> cat about.yaml</text>
{rows}"""
    return frame(y0 + len(kv) * 27 + 16, body, "about", 1)


def stack():
    groups = [
        ("web", ["TypeScript", "Next.js", "React", "Node.js", "Tailwind CSS", "shadcn/ui"]),
        ("mobile", ["Flutter", "Dart", "Riverpod", "Kotlin", "iOS", "Android"]),
        ("cloud", ["Firebase", "Cloud Functions", "Cloudflare", "Google Cloud", "Stripe"]),
        ("quality", ["Playwright", "Storybook", "Sentry", "GitHub Actions", "Python"]),
    ]
    out, y = [], 100
    for name, items in groups:
        out.append(f'  <text x="44" y="{y + 19}" font-family="{MONO}" font-size="13" fill="{DIM}">{name} ›</text>')
        x = 172
        for it in items:
            w = 34 + len(it) * 7.6
            if x + w > W - 28:
                x, y = 172, y + 38
            out.append(f'  <rect x="{x}" y="{y}" width="{w:.0f}" height="28" rx="6" fill="{BG}" stroke="{LINE}"/>'
                       f'<circle cx="{x+12}" cy="{y+14}" r="2.5" fill="{TEAL}"/>'
                       f'<text x="{x+21}" y="{y+19}" font-family="{MONO}" font-size="13" fill="{TXT}">{e(it)}</text>')
            x += w + 10
        y += 42
    body = f"""
  <text x="28" y="80" font-family="{MONO}" font-size="13" fill="{MUTED}"><tspan fill="{TEAL}">$</tspan> ls ~/stack</text>
""" + "\n".join(out)
    return frame(y + 10, body, "stack", 2)


def card(label, handle, glyph):
    w, h = 408, 84
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="10" fill="{PANEL}" stroke="{LINE}"/>
  <rect x="20" y="20" width="44" height="44" rx="8" fill="{BG}" stroke="{TEAL}" stroke-opacity=".6"/>
  <text x="42" y="48" text-anchor="middle" font-family="{MONO}" font-size="16" font-weight="700" fill="{TEAL}">{glyph}</text>
  <text x="82" y="38" font-family="{MONO}" font-size="16" font-weight="700" fill="{TXT}">{e(label)}</text>
  <text x="82" y="60" font-family="{MONO}" font-size="13" fill="{MUTED}">{e(handle)}</text>
  <text x="{w-22}" y="48" text-anchor="end" font-family="{MONO}" font-size="16" fill="{DIM}">↗</text>
</svg>
"""


if __name__ == "__main__":
    (OUT / "hero.svg").write_text(hero(), encoding="utf8")
    (OUT / "about.svg").write_text(about(), encoding="utf8")
    (OUT / "stack.svg").write_text(stack(), encoding="utf8")
    (OUT / "linkedin.svg").write_text(card("LinkedIn", "in/nikolas-pateras", "in"), encoding="utf8")
    (OUT / "stackoverflow.svg").write_text(card("Stack Overflow", "users/9004679/npateras", "SO"), encoding="utf8")
    print("ok")
