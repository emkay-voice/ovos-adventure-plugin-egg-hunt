"""The Great Egg Hunt's pictures, drawn from code so they stay alike.

    python tools/draw.py            writes pictures/<name>.svg

Rooms are 800 x 500, things 100 x 100 (adventure.json "at" is the top left
corner and the size). Cloud's sugary advertising voice is a voice: ad_on
while it speaks, ad_off while it waits. The Voice Egg is the OpenVoiceOS egg
logo (CC0, from OpenVoiceOS/ovos_assets), redrawn in plain shapes and gold.
Plain SVG: no scripts, no animation, no images inside - so they show on
every screen.
"""
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "pictures"
random.seed(5)                      # the same pictures every time
EGG = "M50 4 C76 4 92 44 92 64 C92 86 74 98 50 98 C26 98 8 86 8 64 C8 44 24 4 50 4 Z"


def svg(w, h, *parts):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            + "".join(parts) + "</svg>\n")


def gradient(id_, top, bottom):
    return (f'<defs><linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
            f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs>')


def place(x, y, size, *parts):
    """Draw 100 x 100 parts at x, y in the given size."""
    return f'<g transform="translate({x} {y}) scale({size / 100})">' + "".join(parts) + "</g>"


def voice_egg(glow=False):
    """The Voice Egg: the OVOS egg in black and gold, a red sound wave and O V O S."""
    wave = " ".join(f"{x},{60 + (random.choice([-1, 1]) * random.uniform(2, 13) if 14 < x < 86 else 0):.0f}" for x in range(8, 94, 4))
    letters = "".join(f'<circle cx="{cx}" cy="{cy}" r="11" fill="#ffe082"/>'
                      f'<text x="{cx}" y="{cy + 5}" font-family="sans-serif" font-size="15" font-weight="bold" fill="#111" text-anchor="middle">{t}</text>'
                      for cx, cy, t in ((34, 62, "O"), (50, 52, "V"), (66, 62, "O"), (50, 74, "S")))
    halo = '<ellipse cx="50" cy="55" rx="60" ry="60" fill="#ffd54f" fill-opacity="0.35"/>' if glow else ""
    return (halo + f'<path d="{EGG}" fill="#111"/><path d="{EGG}" fill="none" stroke="#ffc107" stroke-width="5"/>'
            '<path d="M30 18 Q22 30 20 44" fill="none" stroke="#ffe082" stroke-opacity="0.6" stroke-width="4" stroke-linecap="round"/>'
            f'<polyline points="{wave}" fill="none" stroke="#ff4040" stroke-width="3"/>' + letters)


def bunting(y=40):
    flags = "".join(f'<path d="M{x} {y} L{x + 30} {y} L{x + 15} {y + 26} Z" fill="{random.choice(["#e53935", "#fdd835", "#43a047", "#1e88e5", "#8e24aa"])}"/>'
                    for x in range(0, 800, 34))
    return f'<path d="M0 {y} H800" stroke="#5d4037" stroke-width="2"/>' + flags


def houses():
    out = []
    for x in range(0, 800, 110):
        h = random.randint(140, 220)
        c = random.choice(["#ef9a9a", "#ffcc80", "#fff59d", "#a5d6a7", "#90caf9", "#ce93d8"])
        out.append(f'<rect x="{x}" y="{360 - h}" width="104" height="{h}" fill="{c}"/>'
                   f'<path d="M{x - 4} {360 - h} L{x + 52} {320 - h} L{x + 108} {360 - h} Z" fill="#8d6e63"/>'
                   + "".join(f'<rect x="{x + wx}" y="{360 - h + 30 + wy}" width="22" height="26" fill="#fffde7"/>'
                             for wx in (16, 64) for wy in (0, 60) if 30 + wy < h - 40))
    return "".join(out)


def square_base():
    cobbles = "".join(f'<rect x="{x}" y="{y}" width="38" height="18" rx="3" fill="#a1887f"/>'
                      for y in range(372, 500, 26) for x in range((y // 26 % 2) * 20, 800, 44))
    return (gradient("sky", "#81d4fa", "#e1f5fe"), '<rect width="800" height="500" fill="url(#sky)"/>', houses(),
            '<rect y="360" width="800" height="140" fill="#bcaaa4"/>', cobbles, bunting())


# ---- rooms ------------------------------------------------------------------

def square():
    return svg(800, 500, *square_base())


def market():
    awnings = "".join(f'<rect x="{x}" y="150" width="170" height="150" fill="#8d6e63"/>'
                      + "".join(f'<rect x="{x + i * 34}" y="120" width="34" height="40" fill="{c}"/>'
                                for i, c in enumerate(["#e53935", "#fff", "#e53935", "#fff", "#e53935"]))
                      for x in (20, 610))
    goods = "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{c}"/>'
                    for x, y, c in ((60, 200, "#4fc3f7"), (100, 230, "#ffb74d"), (150, 200, "#81c784"), (660, 210, "#f06292"), (720, 240, "#9575cd")))
    return svg(800, 500, gradient("sky", "#ffe0b2", "#fff3e0"), '<rect width="800" height="500" fill="url(#sky)"/>', bunting(30), awnings,
               '<rect y="380" width="800" height="120" fill="#a1887f"/>', goods)


def tower():
    tables = "".join(f'<rect x="{x}" y="360" width="200" height="16" fill="#6d4c41"/><rect x="{x + 10}" y="376" width="12" height="60" fill="#5d4037"/>'
                     f'<rect x="{x + 178}" y="376" width="12" height="60" fill="#5d4037"/>' for x in (20, 580))
    flags = "".join(f'<rect x="{x}" y="60" width="44" height="30" fill="{c}"/>' for x, c in zip(range(80, 740, 70),
                    ["#c62828", "#1565c0", "#fbc02d", "#2e7d32", "#6a1b9a", "#ef6c00", "#00838f", "#ad1457", "#4e342e", "#283593"]))
    hellos = "".join(f'<text x="{random.randint(60, 700)}" y="{random.randint(150, 330)}" font-family="serif" font-size="22" fill="#4e342e" fill-opacity="0.5">{w}</text>'
                     for w in ("hej", "hello", "hola", "ciao", "kaixo", "olá", "hallo", "salut", "hei", "bon dia"))
    return svg(800, 500, gradient("wall", "#d7ccc8", "#a1887f"), '<rect width="800" height="500" fill="url(#wall)"/>',
               '<path d="M0 0 H800 V30 Q400 60 0 30 Z" fill="#6d4c41"/>', flags,
               "".join(f'<path d="M{x} 120 h60 v120 h-60 Z M{x + 30} 120 v120" fill="#bbdefb" stroke="#5d4037" stroke-width="5"/>' for x in (120, 620)),
               hellos, '<rect y="430" width="800" height="70" fill="#795548"/>', tables)


def maze():
    hedges = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#2e7d32"/>'
                     for x, y, w, h in ((0, 60, 140, 380), (660, 60, 140, 380), (140, 60, 520, 80), (200, 180, 120, 200), (480, 180, 120, 200)))
    leaves = "".join(f'<circle cx="{random.randint(0, 800)}" cy="{random.randint(60, 420)}" r="{random.randint(4, 9)}" fill="#1b5e20"/>' for _ in range(60))
    eyes = "".join(f'<circle cx="{random.randint(150, 650)}" cy="{random.randint(80, 140)}" r="4" fill="#fff" fill-opacity="0.6"/>' for _ in range(10))
    return svg(800, 500, gradient("sky", "#263238", "#455a64"), '<rect width="800" height="500" fill="url(#sky)"/>', hedges, leaves,
               '<rect y="400" width="800" height="100" fill="#8d6e63"/>', eyes)


def gate():
    clouds = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx * 0.5}" fill="#fff"/>' for x, y, rx in ((120, 80, 90), (680, 60, 110), (400, 30, 120)))
    return svg(800, 500, gradient("sky", "#bbdefb", "#ffffff"), '<rect width="800" height="500" fill="url(#sky)"/>',
               '<rect x="300" y="0" width="200" height="200" fill="#eceff1"/><rect x="330" y="20" width="140" height="160" fill="#cfd8dc"/>', clouds,
               '<rect x="80" y="160" width="640" height="260" fill="#fafafa" stroke="#cfd8dc" stroke-width="6"/>',
               "".join(f'<rect x="{x}" y="180" width="18" height="240" fill="#e0e0e0"/>' for x in range(110, 700, 40)),
               '<path d="M330 210 Q350 170 390 185 Q410 150 450 175 Q490 170 480 210 Z" fill="#90caf9"/>',
               '<text x="405" y="250" font-family="sans-serif" font-size="30" font-weight="bold" fill="#64b5f6" text-anchor="middle">CLOUD™</text>',
               '<rect y="420" width="800" height="80" fill="#e0e0e0"/>')


def vault():
    racks = "".join(f'<rect x="{x}" y="70" width="110" height="330" rx="6" fill="#eceff1" stroke="#cfd8dc" stroke-width="4"/>'
                    + "".join(f'<rect x="{x + 10}" y="{y}" width="90" height="22" rx="3" fill="#b0bec5"/>'
                              f'<circle cx="{x + 88}" cy="{y + 11}" r="4" fill="{random.choice(["#66bb6a", "#42a5f5", "#ef5350"])}"/>'
                              for y in range(84, 390, 32)) for x in (30, 160, 530, 660))
    return svg(800, 500, gradient("wall", "#ffffff", "#eceff1"), '<rect width="800" height="500" fill="url(#wall)"/>', racks,
               '<rect x="330" y="300" width="140" height="110" fill="#cfd8dc"/><rect x="320" y="290" width="160" height="16" fill="#b0bec5"/>',
               '<rect x="335" y="150" width="130" height="145" rx="8" fill="#e1f5fe" fill-opacity="0.45" stroke="#90a4ae" stroke-width="4"/>',
               '<ellipse cx="400" cy="290" rx="60" ry="10" fill="#7e57c2"/>', '<rect y="410" width="800" height="90" fill="#cfd8dc"/>')


def festival():
    people = "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="{random.choice(["#ffcc99", "#d2a679", "#8d5524", "#f1c27d"])}"/>'
                     f'<rect x="{x - 16}" y="{y + 16}" width="32" height="44" rx="12" fill="{random.choice(["#e53935", "#1e88e5", "#43a047", "#fdd835", "#8e24aa"])}"/>'
                     for x, y in ((80, 380), (150, 400), (230, 375), (560, 380), (640, 400), (720, 375)))
    sparks = "".join(f'<circle cx="{random.randint(40, 760)}" cy="{random.randint(60, 260)}" r="{random.randint(3, 7)}" '
                     f'fill="{random.choice(["#ffd54f", "#ff8a65", "#81d4fa", "#ce93d8"])}"/>' for _ in range(50))
    return svg(800, 500, *square_base(), sparks,
               '<rect x="350" y="320" width="100" height="90" fill="#9e9e9e"/><rect x="340" y="310" width="120" height="14" fill="#bdbdbd"/>',
               place(345, 200, 110, voice_egg(glow=True)), people)


# ---- things -----------------------------------------------------------------

def person(skin, shirt, hat=""):
    return (f'<rect x="18" y="64" width="64" height="36" rx="14" fill="{shirt}"/><circle cx="50" cy="42" r="22" fill="{skin}"/>'
            '<circle cx="42" cy="44" r="3" fill="#000"/><circle cx="58" cy="44" r="3" fill="#000"/>'
            '<path d="M42 54 Q50 60 58 54" fill="none" stroke="#000" stroke-width="2"/>' + hat)


def pedestal():
    return svg(100, 100, '<rect x="22" y="30" width="56" height="62" fill="#9e9e9e"/><rect x="14" y="22" width="72" height="12" fill="#bdbdbd"/>',
               '<rect x="14" y="90" width="72" height="10" fill="#757575"/><rect x="36" y="48" width="28" height="16" rx="2" fill="#fff"/>',
               '<path d="M40 54 h20 M40 59 h14" stroke="#90a4ae" stroke-width="2"/>')


def fountain():
    return svg(100, 100, '<ellipse cx="50" cy="86" rx="46" ry="12" fill="#90a4ae"/><ellipse cx="50" cy="82" rx="40" ry="8" fill="#4fc3f7"/>',
               '<rect x="44" y="40" width="12" height="44" fill="#b0bec5"/>',
               '<path d="M50 30 C30 10 18 30 30 46 C34 52 40 48 38 42 C36 34 44 30 50 38 Z" fill="#cfd8dc"/>',
               '<path d="M50 20 Q66 26 70 50 M50 20 Q34 26 30 50" fill="none" stroke="#4fc3f7" stroke-width="3"/>')


def coin():
    return svg(100, 100, '<circle cx="50" cy="50" r="40" fill="#ffc107"/><circle cx="50" cy="50" r="30" fill="none" stroke="#ffa000" stroke-width="5"/>',
               '<text x="50" y="62" font-family="sans-serif" font-size="32" font-weight="bold" fill="#ff8f00" text-anchor="middle">O</text>')


def trader():
    patches = "".join(f'<rect x="{x}" y="{y}" width="12" height="12" fill="{c}"/>' for x, y, c in ((24, 70, "#ffb300"), (60, 76, "#43a047"), (40, 86, "#1e88e5")))
    hat = '<path d="M24 30 Q50 6 76 30 Z" fill="#5d4037"/><rect x="18" y="28" width="64" height="6" fill="#5d4037"/>'
    return svg(100, 100, person("#d2a679", "#8e24aa", hat), patches)


def stall():
    return svg(100, 100, '<rect x="4" y="40" width="92" height="12" fill="#8d6e63"/><rect x="8" y="52" width="84" height="46" fill="#a1887f"/>',
               '<rect x="10" y="20" width="16" height="20" rx="3" fill="#80deea" fill-opacity="0.7"/><circle cx="40" cy="32" r="8" fill="#ffab91"/>',
               '<rect x="54" y="26" width="10" height="14" fill="#b39ddb"/><path d="M70 40 L80 20 L90 40 Z" fill="#c5e1a5"/>')


def jar():
    return svg(100, 100, '<rect x="26" y="26" width="48" height="66" rx="10" fill="#e1f5fe" fill-opacity="0.7" stroke="#81d4fa" stroke-width="4"/>',
               '<rect x="22" y="14" width="56" height="14" rx="4" fill="#ef5350"/><rect x="34" y="48" width="32" height="18" rx="2" fill="#fff"/>')


def lamp():
    return svg(100, 100, '<circle cx="50" cy="52" r="44" fill="#fff59d" fill-opacity="0.35"/>',
               '<rect x="36" y="8" width="28" height="10" rx="3" fill="#5d4037"/>',
               '<rect x="30" y="18" width="40" height="60" rx="8" fill="#fff59d" stroke="#5d4037" stroke-width="5"/><rect x="28" y="76" width="44" height="12" rx="3" fill="#5d4037"/>')


def translators():
    hair = '<path d="M26 34 Q30 12 50 14 Q70 12 74 34 Q64 24 50 24 Q36 24 26 34 Z" fill="#212121"/>'
    return svg(100, 100, place(0, 10, 55, person("#f1c27d", "#1e88e5")), place(45, 6, 55, person("#8d5524", "#43a047")),
               place(22, 34, 60, person("#ffcc99", "#e53935", hair)))


def phrasebook():
    return svg(100, 100, '<rect x="20" y="14" width="60" height="76" rx="4" fill="#00897b"/><rect x="26" y="14" width="6" height="76" fill="#00695c"/>',
               '<text x="56" y="46" font-family="serif" font-size="14" fill="#fff" text-anchor="middle">§ →</text>',
               '<text x="56" y="66" font-family="serif" font-size="14" fill="#fff" text-anchor="middle">abc</text>')


def cookies():
    def one(x, y, s):
        chips = "".join(f'<circle cx="{x + dx * s:.1f}" cy="{y + dy * s:.1f}" r="{2 * s:.1f}" fill="#4e342e"/>' for dx, dy in ((-5, -4), (5, -2), (-2, 5), (4, 6)))
        return (f'<circle cx="{x}" cy="{y}" r="{12 * s:.1f}" fill="#d7a35b"/>' + chips +
                f'<circle cx="{x - 4 * s:.1f}" cy="{y - 2 * s:.1f}" r="{1.6 * s:.1f}" fill="#fff"/><circle cx="{x + 4 * s:.1f}" cy="{y - 2 * s:.1f}" r="{1.6 * s:.1f}" fill="#fff"/>')
    return svg(100, 100, *(one(x, y, s) for x, y, s in ((24, 70, 1.2), (52, 80, 1.3), (78, 66, 1.1), (36, 40, 1.0), (66, 38, 1.0), (50, 16, 0.8))))


def guard():
    return svg(100, 100, '<rect x="20" y="40" width="60" height="56" rx="10" fill="#eceff1" stroke="#90a4ae" stroke-width="4"/>',
               '<rect x="28" y="6" width="44" height="34" rx="8" fill="#eceff1" stroke="#90a4ae" stroke-width="4"/>',
               '<rect x="34" y="16" width="32" height="10" rx="5" fill="#263238"/><circle cx="42" cy="21" r="3" fill="#64b5f6"/><circle cx="58" cy="21" r="3" fill="#64b5f6"/>',
               "".join(f'<path d="M30 {y} H70" stroke="#b0bec5" stroke-width="2"/>' for y in range(52, 90, 6)))


def egg():
    return svg(100, 100, voice_egg(glow=True))


def ad(on):
    """Cloud's advertising screen: a big pink smile while the sugary voice sings."""
    if on:
        face = ('<circle cx="50" cy="44" r="48" fill="#f48fb1" fill-opacity="0.25"/><rect x="10" y="14" width="80" height="58" rx="6" fill="#f8bbd0"/>'
                '<circle cx="36" cy="36" r="5" fill="#880e4f"/><circle cx="64" cy="36" r="5" fill="#880e4f"/>'
                '<path d="M30 50 Q50 68 70 50" fill="none" stroke="#880e4f" stroke-width="5" stroke-linecap="round"/>')
    else:
        face = '<rect x="10" y="14" width="80" height="58" rx="6" fill="#37474f"/><path d="M28 40 Q34 28 44 34 Q50 24 60 32 Q70 30 68 40 Z" fill="#90a4ae"/>'
    return svg(100, 100, '<rect x="44" y="76" width="12" height="20" fill="#b0bec5"/><rect x="6" y="10" width="88" height="66" rx="8" fill="#eceff1"/>', face)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    drawings = {"square": square, "market": market, "tower": tower, "maze": maze, "gate": gate, "vault": vault, "festival": festival,
                "pedestal": pedestal, "fountain": fountain, "coin": coin, "trader": trader, "stall": stall, "jar": jar, "lamp": lamp,
                "translators": translators, "phrasebook": phrasebook, "cookies": cookies, "guard": guard, "egg": egg,
                "ad_on": lambda: ad(True), "ad_off": lambda: ad(False)}
    for name, draw in drawings.items():
        (OUT / f"{name}.svg").write_text(draw(), encoding="utf-8")
        print(name, end=" ")
