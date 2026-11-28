"""Generates assets/decoded-greeting.svg: phrases are typed as shifting cipher
glyphs, decoded a moment later and held on screen, in a loop. Pure SMIL, so it
animates inside a GitHub README."""
import random

random.seed(7)
PHRASES = [
    ("👋", "Hi, I'm Eduardo Kevin"),
    ("💼", "CRM Solutions Developer"),
    ("🤖", "AI agents & business automation"),
    ("🚀", "Founder of FestCore CRM"),
    ("🌎", "aka oeduardokvn · Brazil · remote"),
]
W, H = 900, 84
FONT = 24
CH = FONT * 0.6 + 0.6          # monospace advance incl. letter-spacing
EMOJI_W = 40
SEG = 8.0                       # seconds per phrase
TYPE = 3.0                      # typing duration
LAG = 0.45                      # decode trails typing by this much
D = SEG * len(PHRASES)
GLYPHS = "!<>-_/[]{}=+*^?#$%&@0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ACCENT, ACCENT2 = "#2dd4bf", "#818cf8"


def kt(*secs):
    return ";".join(f"{min(max(s / D, 0), 1):.5f}" for s in secs)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def cipher(n):
    return esc("".join(random.choice(GLYPHS) for _ in range(n)))


defs, layers = [], []
for i, (emoji, text) in enumerate(PHRASES):
    tw = EMOJI_W + len(text) * CH
    x0 = round((W - tw) / 2)
    tx = x0 + EMOJI_W
    w = round(len(text) * CH) + 4
    s = i * SEG
    end = s + SEG - 0.05
    # typing clip (cipher visible), decode clip (real text visible)
    defs.append(f'''
    <clipPath id="type{i}"><rect x="{tx}" y="12" height="52" width="0">
      <animate attributeName="width" values="0;0;{w};{w};0;0" keyTimes="0;{kt(s)};{kt(s + TYPE)};{kt(end)};{kt(end + .01)};1" dur="{D}s" repeatCount="indefinite"/></rect></clipPath>
    <clipPath id="dec{i}"><rect x="{tx}" y="12" height="52" width="0">
      <animate attributeName="width" values="0;0;{w};{w};0;0" keyTimes="0;{kt(s + LAG)};{kt(s + LAG + TYPE)};{kt(end)};{kt(end + .01)};1" dur="{D}s" repeatCount="indefinite"/></rect></clipPath>
    <mask id="mask{i}" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">
      <rect width="{W}" height="{H}" fill="white"/>
      <rect x="{tx}" y="12" height="52" width="0" fill="black">
        <animate attributeName="width" values="0;0;{w};{w};0;0" keyTimes="0;{kt(s + LAG)};{kt(s + LAG + TYPE)};{kt(end)};{kt(end + .01)};1" dur="{D}s" repeatCount="indefinite"/></rect></mask>''')
    vis = f'<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;{kt(s)};{kt(s + .001)};{kt(end)};{kt(end + .001)};1" calcMode="discrete" dur="{D}s" repeatCount="indefinite"/>'
    frames = "".join(
        f'<text x="{tx}" y="47" opacity="{1 if k == 0 else 0}">{cipher(len(text))}'
        f'<animate attributeName="opacity" values="{";".join("1" if j == k else "0" for j in range(3))}" keyTimes="0;0.333;0.666" calcMode="discrete" dur="0.48s" repeatCount="indefinite"/></text>'
        for k in range(3))
    cursor_x = f'{tx};{tx};{tx + w};{tx + w}'
    layers.append(f'''
  <g opacity="0">{vis}
    <g clip-path="url(#type{i})" mask="url(#mask{i})" fill="#52525b">{frames}</g>
    <g clip-path="url(#dec{i})"><text x="{tx}" y="47" fill="#f4f4f5">{esc(text)}</text></g>
    <text x="{x0}" y="47" font-family="Segoe UI Emoji, Apple Color Emoji, Noto Color Emoji, sans-serif">{emoji}
      <animate attributeName="y" values="47;42;47" dur="2.4s" repeatCount="indefinite" calcMode="spline" keySplines="0.42 0 0.58 1;0.42 0 0.58 1"/></text>
    <rect x="{tx}" y="22" width="3" height="30" rx="1.5" fill="{ACCENT}">
      <animate attributeName="x" values="{cursor_x}" keyTimes="0;{kt(s)};{kt(s + TYPE)};1" dur="{D}s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="1;.2;1" dur="0.9s" repeatCount="indefinite"/></rect>
  </g>''')

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
  <title id="t">Hi, I'm Eduardo Kevin (oeduardokvn)</title>
  <desc id="d">Animated introduction: CRM Solutions Developer, AI agents and business automation, founder of FestCore CRM, based in Brazil and open to remote work.</desc>
  <defs>
    <linearGradient id="edge" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{ACCENT}"/><stop offset="1" stop-color="{ACCENT2}"/>
    </linearGradient>
    <filter id="glow" x="-5%" y="-30%" width="110%" height="160%">
      <feGaussianBlur stdDeviation="0.6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>{"".join(defs)}
  </defs>
  <rect x="10" y="8" width="{W - 20}" height="{H - 16}" rx="14" fill="#0d1117" stroke="#30363d"/>
  <rect x="10" y="{H - 10}" width="{W - 20}" height="2" rx="1" fill="url(#edge)" opacity=".85"/>
  <circle cx="34" cy="{H // 2}" r="4" fill="{ACCENT}"><animate attributeName="opacity" values="1;.25;1" dur="1.6s" repeatCount="indefinite"/></circle>
  <text x="{W - 30}" y="{H // 2 + 5}" text-anchor="end" font-family="JetBrains Mono, Consolas, monospace" font-size="12" fill="#6e7681">~/oeduardokvn</text>
  <g font-family="JetBrains Mono, Consolas, Menlo, monospace" font-size="{FONT}" font-weight="600" letter-spacing="0.6" filter="url(#glow)">{"".join(layers)}
  </g>
</svg>
'''
open("assets/decoded-greeting.svg", "w").write(svg)
print("ok", len(svg))
