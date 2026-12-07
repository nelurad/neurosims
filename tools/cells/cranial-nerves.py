import json, re
from math import cos, sin, pi

S, M, B = '#5fb4ff', '#ff6f59', '#c08cff'          # sensory, motor, both
KIND = {S: 'SENSORY', M: 'MOTOR', B: 'BOTH'}
BR, BRD = '#f6e3d3', '#c9a48a'                       # brain fill / outline
SKIN, SKIND = '#fde3cf', '#d29a78'
INK = '#3a3a3a'


def mirror(s):
    return f'<g transform="translate(900 0) scale(-1 1)">{s}</g>'


def face(x, y, s=1, eye='#2b2b2b'):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="-14" cy="0" rx="6" ry="7.5" fill="{eye}"/><ellipse cx="14" cy="0" rx="6" ry="7.5" fill="{eye}"/>'
            '<circle cx="-12" cy="-3" r="2.2" fill="#fff"/><circle cx="16" cy="-3" r="2.2" fill="#fff"/>'
            '<ellipse cx="-25" cy="10" rx="6" ry="3.5" fill="#ff8a9a" opacity=".75"/><ellipse cx="25" cy="10" rx="6" ry="3.5" fill="#ff8a9a" opacity=".75"/>'
            f'<path d="M-6 10 Q0 16 6 10" stroke="{eye}" stroke-width="2.6" fill="none" stroke-linecap="round"/></g>')


# ---------------- the brain seen from below ----------------
FRONTAL = 'M445 30 C360 20 270 50 255 140 C250 180 270 205 330 210 C380 212 420 205 445 200 Z'
FL = f'<path d="{FRONTAL}" fill="#ffd3e0" stroke="#e07a9a" stroke-width="4"/>'
OUTLINE = (FL + mirror(FL)
           + ''.join(f'<path d="M{x} {y} q{dx} {dy} {dx * 2} {dy * .4:.0f}" stroke="#f3a5bd" stroke-width="4" fill="none" stroke-linecap="round"/>' for x, y, dx, dy in ((300, 70, 30, 14), (290, 120, 40, -10), (330, 165, 30, 12), (560, 75, 30, -12), (540, 125, 40, 10), (520, 168, 34, -10)))
           + '<ellipse cx="300" cy="290" rx="70" ry="85" fill="#ffe2bf" stroke="#e8a060" stroke-width="4"/><ellipse cx="600" cy="290" rx="70" ry="85" fill="#ffe2bf" stroke="#e8a060" stroke-width="4"/>'
           + ''.join(f'<path d="M{x} {y} q18 -12 36 0" stroke="#f2bd88" stroke-width="3.5" fill="none" stroke-linecap="round"/>' for x, y in ((270, 260), (285, 310), (580, 260), (595, 310)))
           + '<ellipse cx="360" cy="430" rx="95" ry="60" fill="#e6dcff" stroke="#9c84dc" stroke-width="4"/><ellipse cx="540" cy="430" rx="95" ry="60" fill="#e6dcff" stroke="#9c84dc" stroke-width="4"/>'
           + ''.join(f'<path d="M{290 + k * 22} {395 + abs(k - 3) * 6} q16 30 6 64" stroke="#c4b4f0" stroke-width="3" fill="none"/>' for k in range(7))
           + ''.join(f'<path d="M{610 - k * 22} {395 + abs(k - 3) * 6} q-16 30 -6 64" stroke="#c4b4f0" stroke-width="3" fill="none"/>' for k in range(7))
           + '<rect x="425" y="460" width="50" height="90" rx="10" fill="#fff0b3" stroke="#d9b13f" stroke-width="4"/>'
           + '<path d="M410 352 L490 352 L478 470 L422 470 Z" fill="#fff0b3" stroke="#d9b13f" stroke-width="4" stroke-linejoin="round"/>'
           + '<ellipse cx="424" cy="400" rx="9" ry="22" fill="#ffe28a" stroke="#d9b13f" stroke-width="2.5"/><ellipse cx="476" cy="400" rx="9" ry="22" fill="#ffe28a" stroke="#d9b13f" stroke-width="2.5"/>'
           + '<path d="M450 352 V545" stroke="#e8cb6a" stroke-width="2.5"/>'
           + '<path d="M405 235 Q450 225 495 235 L502 282 L398 282 Z" fill="#c9f0dc" stroke="#5fb98c" stroke-width="4" stroke-linejoin="round"/>'
           + '<rect x="392" y="274" width="116" height="82" rx="34" fill="#c9eefa" stroke="#4fa8c8" stroke-width="4"/>'
           + ''.join(f'<path d="M{404 + k * 2} {290 + k * 15} Q450 {296 + k * 15} {496 - k * 2} {290 + k * 15}" stroke="#9fd8ec" stroke-width="2.5" fill="none"/>' for k in range(4))
           + '<circle cx="450" cy="223" r="9" fill="#ffb3c7" stroke="#e07a9a" stroke-width="2.5"/><circle cx="441" cy="242" r="5" fill="#ffd3e0" stroke="#e07a9a" stroke-width="2"/><circle cx="459" cy="242" r="5" fill="#ffd3e0" stroke="#e07a9a" stroke-width="2"/>')
GLOWMAP = {'fill="#ffd3e0"': 'fill="#ff9ec01f"', 'stroke="#e07a9a"': 'stroke="#ff9ec0"', 'stroke="#f3a5bd"': 'stroke="#ff9ec055"',
           'fill="#ffe2bf"': 'fill="#ffc98f1a"', 'stroke="#e8a060"': 'stroke="#ffc98f"', 'stroke="#f2bd88"': 'stroke="#ffc98f55"',
           'fill="#e6dcff"': 'fill="#b79cff1a"', 'stroke="#9c84dc"': 'stroke="#b79cff"', 'stroke="#c4b4f0"': 'stroke="#b79cff44"',
           'fill="#fff0b3"': 'fill="#ffe08a1f"', 'stroke="#d9b13f"': 'stroke="#ffe08a"', 'fill="#ffe28a"': 'fill="#ffe08a33"', 'stroke="#e8cb6a"': 'stroke="#ffe08a44"',
           'fill="#c9f0dc"': 'fill="#8ff0c01f"', 'stroke="#5fb98c"': 'stroke="#8ff0c0"', 'fill="#c9eefa"': 'fill="#7fd6ff1f"', 'stroke="#4fa8c8"': 'stroke="#7fd6ff"',
           'stroke="#9fd8ec"': 'stroke="#7fd6ff44"', 'fill="#ffb3c7"': 'fill="#ff9ec055"', 'fill="#ffd3e0" stroke': 'fill="#ff9ec033" stroke'}
GLOW_OUTLINE = OUTLINE
for _a, _b in GLOWMAP.items():
    GLOW_OUTLINE = GLOW_OUTLINE.replace(_a, _b)
PONS_FACE = face(450, 318, .85, '#f3ede3')

# key, numeral, name, color, left-side drawing, end point (on labelled side), label side, zoom centre
def ln(d, w=5):
    return f'<path class="nv" d="{d}" stroke="currentColor" stroke-width="{w * 1.35:.1f}" fill="none" stroke-linecap="round"/>'


NERVES = [
    ('I', 'Olfactory', S, '<ellipse cx="425" cy="58" rx="11" ry="20" fill="currentColor"/>' + ln('M436 186 L425 76', 6), (414, 58), 'L', (425, 110)),
    ('II', 'Optic', S, ln('M432 190 L392 140', 9) + ln('M404 246 L430 210', 7), (392, 140), 'R', (420, 180)),
    ('III', 'Oculomotor', M, ln('M440 252 Q418 246 388 232', 6), (388, 232), 'L', (412, 242)),
    ('IV', 'Trochlear', M, ln('M403 272 Q378 262 362 244', 3), (362, 244), 'R', (385, 258)),
    ('V', 'Trigeminal', B, ln('M398 312 L348 304', 12) + '<ellipse cx="338" cy="303" rx="13" ry="18" fill="currentColor"/>' + ln('M330 294 l-22 -16 M326 303 l-26 0 M330 312 l-22 16', 5), (300, 304), 'L', (360, 305)),
    ('VI', 'Abducens', M, ln('M440 357 Q410 346 352 338', 4), (352, 338), 'R', (398, 348)),
    ('VII', 'Facial', B, ln('M418 361 L352 367', 6), (352, 367), 'L', (386, 364)),
    ('VIII', 'Vestibulocochlear', S, ln('M410 367 Q380 379 350 393', 7), (350, 393), 'R', (380, 380)),
    ('IX', 'Glossopharyngeal', B, ln('M414 388 Q380 405 352 419', 5), (352, 419), 'L', (382, 404)),
    ('X', 'Vagus', B, ln('M416 398 L396 411 M416 408 L396 414 M417 418 L396 418', 3) + ln('M396 414 Q372 430 350 446', 7), (350, 446), 'R', (384, 424)),
    ('XI', 'Accessory', M, ln('M425 492 L410 488 M425 512 L410 506 M425 532 L410 524', 3) + ln('M410 526 Q404 490 395 468 Q378 470 350 477', 6), (350, 477), 'L', (398, 492)),
    ('XII', 'Hypoglossal', M, ln('M437 422 L412 432 M437 434 L412 440 M437 446 L412 446', 3) + ln('M412 440 Q386 460 360 474', 6), (360, 474), 'R', (400, 450)),
]
ORDER = [n[0] for n in NERVES]


EMO = {'I': '👃', 'II': '👁️', 'III': '👀', 'IV': '👇', 'V': '🪶', 'VI': '👉', 'VII': '😄', 'VIII': '👂', 'IX': '👅', 'X': '❤️', 'XI': '🤷', 'XII': '😛'}


def sparkles(n, seed, box=(0, 0, 900, 540), cols=('#ffd84a', '#ff9ac0', '#8fd3ff', '#b79cff', '#9be59b'), size=1.0):
    import random
    r = random.Random(seed); o = ''
    for i in range(n):
        x, y = r.uniform(box[0], box[2]), r.uniform(box[1], box[3]); c = cols[i % len(cols)]; s_ = r.uniform(.5, 1.1) * size; d = r.uniform(1.6, 3.2)
        if i % 3:
            o += f'<path transform="translate({x:.0f} {y:.0f}) scale({s_:.2f})" d="M0 -12 L3 -3 L12 0 L3 3 L0 12 L-3 3 L-12 0 L-3 -3Z" fill="{c}"><animate attributeName="opacity" values=".15;1;.15" dur="{d:.1f}s" begin="-{r.uniform(0, d):.1f}s" repeatCount="indefinite"/></path>'
        else:
            o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{4 * s_:.1f}" fill="{c}" opacity=".6"><animate attributeName="r" values="{3 * s_:.1f};{6 * s_:.1f};{3 * s_:.1f}" dur="{d:.1f}s" repeatCount="indefinite"/></circle>'
    return o


def flows(draw, col):
    o = ''
    for d in re.findall(r'class="nv" d="([^"]+)"', draw):
        dirs = {S: ['-17;0'], M: ['0;-17'], B: ['-17;0', '0;-17']}[col]
        for i, v in enumerate(dirs):
            o += (f'<path d="{d}" stroke="#fff" stroke-width="{4 if len(dirs) == 1 else 3}" stroke-dasharray="0.1 17" stroke-dashoffset="{i * 8}" stroke-linecap="round" fill="none" pointer-events="none">'
                  f'<animate attributeName="stroke-dashoffset" values="{v}" dur=".9s" repeatCount="indefinite" additive="sum"/></path>')
    return o


def meet():
    o = ('<defs><radialGradient id="mbg" cx="50%" cy="48%" r="65%"><stop offset="0" stop-color="#2b2340"/><stop offset=".55" stop-color="#1b1726"/><stop offset="1" stop-color="#14111b"/></radialGradient>'
         '<pattern id="mdots" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="9" cy="9" r="1" fill="#ffffff14"/></pattern>'
         '<filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>'
         '<rect width="900" height="540" fill="url(#mbg)"/><rect width="900" height="540" fill="url(#mdots)"/>'
         + sparkles(30, 3, cols=('#ffffff', '#ffc98f', '#9fd3ff'), size=.45)
         + f'<g filter="url(#rough)">{GLOW_OUTLINE}</g>' + PONS_FACE)
    for num, name, col, draw, (ex, ey), side, _ in NERVES:
        body = f'<g class="ink" style="color:{col}" filter="url(#glow)">{draw}</g>{flows(draw, col)}<g class="hit">{draw}</g>'
        exs = ex if side == 'L' else 900 - ex
        w = len(name) * 9.6 + 56
        x0 = 218 - w if side == 'L' else 682
        x1 = x0 + w
        lead = f'<path d="M{exs + (-6 if side == "L" else 6)} {ey} H{x1 if side == "L" else x0}" stroke="{col}" stroke-width="1.6" stroke-dasharray="3 5" fill="none" opacity=".7"/>'
        pill = (f'<g class="pill" data-side="{side}"><rect x="{x0:.0f}" y="{ey - 17}" width="{w:.0f}" height="34" rx="17" fill="#201c2a" stroke="{col}" stroke-width="1.8"/>'
                f'<circle cx="{x0 + 18:.0f}" cy="{ey}" r="13" fill="{col}"/><text x="{x0 + 18:.0f}" y="{ey + 5}" text-anchor="middle" font-family="Patrick Hand, cursive" font-size="{15 if len(num) < 3 else 12}" font-weight="700" fill="#16131d">{num}</text>'
                f'<text class="lbl" x="{x0 + 38:.0f}" y="{ey + 7}" font-size="{18 if len(name) > 12 else 20}" style="stroke-width:0;fill:#f3ede3">{name}</text></g>')
        o += f'<g class="part" data-p="{num}">{body}{mirror(body)}{lead}{pill}</g>'
    o += ('<g font-family="Patrick Hand, cursive" font-size="19" fill="#c4bccd">'
          + ''.join(f'<path d="M{x} 512 h28" stroke="{c}" stroke-width="6" stroke-linecap="round"/><text x="{x + 36}" y="518">{t}</text>' for x, c, t in ((30, S, 'sensory'), (136, M, 'motor'), (230, B, 'both')))
          + '<text x="880" y="518" text-anchor="end" fill="#8c8499">the brain seen from underneath</text>'
          + '<text x="450" y="16" text-anchor="middle" font-size="17" fill="#8c8499">front ↑</text></g>')
    return o


MEET = meet()

# ---------------- close-ups ----------------
def mover(path, dur, begin, col='#ffcf3f', r=9, ink='#e4572e'):
    return (f'<circle r="{r}" fill="{col}" stroke="{ink}" stroke-width="2.5"><animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" path="{path}"/>'
            f'<animate attributeName="opacity" dur="{dur}s" begin="{begin}s" repeatCount="indefinite" values="0;1;1;0" keyTimes="0;.1;.85;1"/></circle>')


def nerve(path, col, n=3, dur=2.4, w=10):
    return (f'<path d="{path}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" opacity=".9"/>'
            + ''.join(mover(path, dur, -i * dur / n, '#fff7c2', 8, col) for i in range(n)))


def tag(t, x, y, col='#555', a='middle', fs=None, light=False):
    f = f' font-size="{fs}"' if fs else ''
    return f'<text class="lbl{' on-light' if light else ''}" x="{x}" y="{y}" text-anchor="{a}" fill="{col}"{f} style="cursor:default">{t}</text>'


def eye(uid, iris_vals, dur, extra_iris='', lid=''):
    al = 'M250 280 Q450 120 650 280 Q450 410 250 280 Z'
    return (f'<defs><clipPath id="ec{uid}"><path d="{al}"/></clipPath></defs>'
            f'<path d="{al}" fill="#fff" stroke="{INK}" stroke-width="5"/>'
            f'<g clip-path="url(#ec{uid})"><g><animateTransform attributeName="transform" type="translate" values="{iris_vals}" dur="{dur}s" repeatCount="indefinite"/>'
            f'<circle cx="450" cy="275" r="78" fill="#6aa5d8" stroke="#3d6f9e" stroke-width="5"/>'
            + ''.join(f'<path d="M450 275 l{cos(a) * 74:.0f} {sin(a) * 74:.0f}" stroke="#4f8cc4" stroke-width="2"/>' for a in [k * pi / 9 for k in range(18)])
            + f'<circle cx="450" cy="275" r="32" fill="#1d1d1d">{extra_iris}</circle><circle cx="472" cy="252" r="12" fill="#fff"/></g></g>'
            f'<path d="M250 280 Q450 120 650 280" stroke="{INK}" stroke-width="7" fill="none"/>{lid}'
            + ''.join(f'<path d="M{450 + (k - 3) * 62} {170 + abs(k - 3) ** 2 * 6} l{(k - 3) * 6} -26" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>' for k in range(7))
            + '<path d="M240 120 Q450 40 660 110" stroke="#8a5a3a" stroke-width="16" fill="none" stroke-linecap="round"/>'
            '<path d="M850 160 C810 260 800 330 840 380 Q860 400 900 395" stroke="#d29a78" stroke-width="6" fill="none" stroke-linecap="round"/>'
            + tag('nose this side →', 885, 415, '#8a6a52', 'end', 19))


Z = {}
# I olfactory
wisp = 'M190 330 C240 300 280 360 330 330 S420 300 470 330'
Z['I'] = (f'<rect width="900" height="540" fill="#f4f8ee"/>'
          '<path d="M0 0 H900 V120 C700 150 300 150 0 120 Z" fill="#f6e3d3" stroke="#c9a48a" stroke-width="4"/>'
          '<rect x="0" y="210" width="900" height="26" fill="#ece5d8" stroke="#c4b8a2" stroke-width="3"/>'
          + ''.join(f'<ellipse cx="{x}" cy="223" rx="8" ry="6" fill="#fff" stroke="#c4b8a2" stroke-width="2"/>' for x in range(420, 700, 34))
          + '<ellipse cx="560" cy="160" rx="120" ry="34" fill="#ffd95e" stroke="#c9a12a" stroke-width="5"/>'
          + ''.join(nerve(f'M{x} 330 C{x} 280 {x + (560 - x) * .3:.0f} 230 {x + (560 - x) * .6:.0f} 180', S, 2, 2.2 + i * .2, 5) for i, x in enumerate((440, 490, 540, 590, 640)))
          + '<path d="M390 520 C400 420 440 330 560 300 C680 330 720 420 730 520 Z" fill="#fde3cf" stroke="#d29a78" stroke-width="6" stroke-linejoin="round"/>'
          '<ellipse cx="500" cy="500" rx="30" ry="16" fill="#b5735a"/><ellipse cx="620" cy="500" rx="30" ry="16" fill="#b5735a"/>'
          + face(560, 420, 1.3)
          + '<g transform="translate(130 370)"><path d="M0 0 V160" stroke="#5d9a48" stroke-width="8"/><path d="M0 90 q-40 -10 -50 -40 q40 0 50 40" fill="#8fcf72" stroke="#5d9a48" stroke-width="3"/>'
          + ''.join(f'<ellipse cx="{cos(a) * 30:.0f}" cy="{sin(a) * 30:.0f}" rx="22" ry="14" fill="#ff9fc0" stroke="#d45a86" stroke-width="3" transform="rotate({a * 180 / pi:.0f} {cos(a) * 30:.0f} {sin(a) * 30:.0f})"/>' for a in [k * 2 * pi / 6 for k in range(6)])
          + '<circle r="16" fill="#ffd95e" stroke="#c9a12a" stroke-width="3"/></g>'
          + ''.join(f'<path d="{wisp}" transform="translate(0 {dy})" stroke="#c98fd6" stroke-width="5" fill="none" stroke-linecap="round" stroke-dasharray="40 30"><animate attributeName="stroke-dashoffset" values="70;0" dur="1.2s" repeatCount="indefinite"/></path>' for dy in (-30, 20))
          + tag('smell molecules drift into the nose', 260, 290, '#8a4f9a') + tag('olfactory bulb', 700, 168, '#8a6a10', 'start')
          + tag('nerve fibers pass through tiny holes in the skull', 20, 196, '#2d5f8f', 'start', 21) + tag('brain', 760, 70, '#9a7a62', light=True))
# II optic
Z['II'] = (f'<rect width="900" height="540" fill="#f2f6fb"/>'
           '<g transform="translate(70 270)">' + ''.join(f'<path d="M0 0 l{cos(a) * 46:.0f} {sin(a) * 46:.0f}" stroke="#e6a817" stroke-width="6" stroke-linecap="round"/>' for a in [k * pi / 4 for k in range(8)]) + '<circle r="30" fill="#ffd95e" stroke="#e6a817" stroke-width="4"/></g>'
           + ''.join(f'<path d="M110 {270 + d} L250 {270 + d * .7:.0f} L430 270" stroke="#ffcf3f" stroke-width="5" fill="none" stroke-dasharray="14 10"><animate attributeName="stroke-dashoffset" values="48;0" dur=".8s" repeatCount="indefinite"/></path>' for d in (-60, 60))
           + '<circle cx="330" cy="270" r="120" fill="#fff" stroke="#3a3a3a" stroke-width="6"/>'
           '<path d="M330 150 A120 120 0 0 1 330 390" stroke="#e57f7f" stroke-width="12" fill="none"/>'
           '<ellipse cx="228" cy="270" rx="18" ry="48" fill="#cde7fb" stroke="#3d6f9e" stroke-width="4"/>'
           '<path d="M214 205 Q200 270 214 335" stroke="#6aa5d8" stroke-width="10" fill="none"/>'
           '<path d="M432 258 l-14 -24 l-14 24 Z" fill="#ffcf3f" stroke="#c9a12a" stroke-width="2" transform="rotate(180 418 250)"/>'
           + nerve('M450 270 C560 270 600 230 700 240 S820 280 900 270', S, 3, 2, 22)
           + '<path d="M780 0 C900 40 900 200 860 230" fill="#f6e3d3" stroke="#c9a48a" stroke-width="4"/>'
           + face(330, 330, 1.1)
           + tag('light enters the eye', 160, 170, '#a07a10') + tag('the retina turns light into signals', 450, 440, '#a64545')
           + tag('optic nerve carries them to the brain →', 640, 330, '#2d5f8f'))
# III oculomotor
flash = '<animate attributeName="r" dur="8s" repeatCount="indefinite" values="32;32;16;16;32" keyTimes="0;.62;.66;.86;1"/>'
Z['III'] = (f'<rect width="900" height="540" fill="#fbf1e8"/>'
            + eye('3', '0 0;0 -48;0 0;0 44;0 0;72 0;0 0;0 0', 8, flash)
            + '<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;.61;.62;.86;.87;1"/>'
            '<path d="M40 400 L130 360 L130 440 Z" fill="#7b7f86"/><path d="M130 360 L330 300 L330 340 L130 440 Z" fill="#ffe680" opacity=".6"/>'
            + '</g>'
            + nerve('M900 30 C760 30 700 80 640 160', M, 3, 2)
            + tag('moves the eye up, down and in', 610, 450, '#a33b2a') + tag('and lifts the eyelid', 610, 484, '#a33b2a', fs=20)
            + tag('shrinks the pupil in bright light', 40, 462, '#a33b2a', 'start', 20))
# IV trochlear
Z['IV'] = (f'<rect width="900" height="540" fill="#fbf1e8"/>'
           + eye('4', '0 0;0 0;56 42;56 42;0 0', 4)
           + '<path d="M760 40 L640 150 Q600 190 520 205" stroke="#d9543f" stroke-width="16" fill="none" stroke-linecap="round" opacity=".85"/>'
           '<circle cx="640" cy="150" r="22" fill="none" stroke="#7b5a3a" stroke-width="8"/>'
           + nerve('M900 120 C860 80 820 60 770 50', M, 2, 1.8, 6)
           + tag('its muscle runs through a little pulley (trochlea)', 885, 450, '#a33b2a', 'end', 21)
           + tag('turns the eye down and in, like looking down stairs', 885, 482, '#a33b2a', 'end', 19)
           + tag('the thinnest cranial nerve', 30, 390, '#7b5a3a', 'start', 19))
# VI abducens
Z['VI'] = (f'<rect width="900" height="540" fill="#fbf1e8"/>'
           + '<path d="M60 250 Q160 240 262 262 L262 298 Q160 320 60 310 Z" fill="#e47a64" stroke="#a33b2a" stroke-width="4"><animateTransform attributeName="transform" type="translate" values="0 0;0 0;-10 0;-10 0;0 0" dur="4s" repeatCount="indefinite"/></path>'
           + eye('6', '0 0;0 0;-100 0;-100 0;0 0', 4)
           + nerve('M0 120 C40 160 50 220 80 252', M, 2, 1.8, 6)
           + tag('one job: pulls the eye out to the side', 610, 450, '#a33b2a')
           + tag('lateral rectus muscle', 60, 360, '#a33b2a', 'start', 20) + tag('ab-duct = lead away (from the nose)', 610, 484, '#7b5a3a', fs=19))
# V trigeminal
mouth_v = ('<ellipse cx="450" cy="410" rx="44" fill="#8a3a3a" stroke="#3a3a3a" stroke-width="4">'
           '<animate attributeName="ry" values="6;24;6" dur="1s" repeatCount="indefinite"/></ellipse>')
Z['V'] = (f'<rect width="900" height="540" fill="#f6f1fa"/>'
          '<defs><clipPath id="fV"><circle cx="450" cy="290" r="210"/></clipPath></defs>'
          '<circle cx="450" cy="290" r="210" fill="#fde3cf" stroke="#d29a78" stroke-width="6"/>'
          '<g clip-path="url(#fV)" opacity=".55"><rect x="0" y="60" width="900" height="232" fill="#9cc4ec"/><rect x="0" y="292" width="900" height="76" fill="#a9dba0"/><rect x="0" y="368" width="900" height="200" fill="#f6c08a"/></g>'
          '<ellipse cx="380" cy="270" rx="16" ry="20" fill="#2b2b2b"/><ellipse cx="520" cy="270" rx="16" ry="20" fill="#2b2b2b"/><circle cx="385" cy="263" r="5" fill="#fff"/><circle cx="525" cy="263" r="5" fill="#fff"/>'
          '<path d="M450 290 q-14 34 6 40" stroke="#c48a6a" stroke-width="5" fill="none" stroke-linecap="round"/>' + mouth_v
          + '<g><animateTransform attributeName="transform" type="rotate" values="-10 760 240;12 760 240;-10 760 240" dur="1.4s" repeatCount="indefinite"/>'
          '<path d="M760 240 C720 200 700 160 720 120 C760 150 780 200 760 240 Z" fill="#fff" stroke="#9a8fa8" stroke-width="3"/><path d="M760 240 L722 124" stroke="#9a8fa8" stroke-width="2"/></g>'
          + tag('V1 · ophthalmic: forehead and eye', 450, 140, '#2d5f8f', light=True) + tag('V2 · maxillary: cheeks, upper teeth', 450, 350, '#3f7a35', fs=20, light=True)
          + tag('V3 · mandibular: jaw, lower teeth', 450, 470, '#9a5a20', light=True) + tag('feels touch and pain', 130, 200, '#6b4f8a')
          + tag('also powers chewing', 120, 400, '#9a5a20', 'middle'))
# VII facial
mouth7 = ('<path d="M380 360 Q450 370 520 360" stroke="#3a3a3a" stroke-width="7" fill="none" stroke-linecap="round">'
          '<animate attributeName="d" dur="6s" repeatCount="indefinite" values="M380 360 Q450 370 520 360;M370 345 Q450 430 530 345;M370 345 Q450 430 530 345;M380 360 Q450 370 520 360;M380 360 Q450 370 520 360" keyTimes="0;.12;.3;.4;1"/></path>')
brow = ('<g><animateTransform attributeName="transform" type="translate" dur="6s" repeatCount="indefinite" values="0 0;0 0;0 -22;0 -22;0 0;0 0" keyTimes="0;.35;.42;.6;.66;1"/>'
        '<path d="M330 205 Q370 185 410 200 M490 200 Q530 185 570 205" stroke="#8a5a3a" stroke-width="10" fill="none" stroke-linecap="round"/></g>')
eyes7 = ''.join(f'<ellipse cx="{x}" cy="260" rx="18" ry="20" fill="#2b2b2b"><animate attributeName="ry" dur="6s" repeatCount="indefinite" values="20;20;3;3;20" keyTimes="0;.7;.74;.92;.96"/></ellipse>' for x in (370, 530))
Z['VII'] = (f'<rect width="900" height="540" fill="#f6f1fa"/>'
            '<g transform="translate(-110 0)"><circle cx="450" cy="290" r="210" fill="#fde3cf" stroke="#d29a78" stroke-width="6"/>' + brow + eyes7 + mouth7
            + '<ellipse cx="335" cy="320" rx="26" ry="13" fill="#ff8a9a" opacity=".6"/><ellipse cx="565" cy="320" rx="26" ry="13" fill="#ff8a9a" opacity=".6"/>'
            '<path d="M560 285 q8 14 0 22 q-8 -8 0 -22z" fill="#8cc8f0"><animateTransform attributeName="transform" type="translate" values="0 0;0 60" dur="2.2s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;1;0" dur="2.2s" repeatCount="indefinite"/></path></g>'
            + tag('smile, raise your eyebrows,', 600, 420, '#6b3f8a', 'start', 20) + tag('shut your eyes: all facial nerve', 600, 448, '#6b3f8a', 'start', 20)
            + tag('makes tears and saliva', 600, 260, '#2d6f9f', 'start', 20) + tag('tastes the front of the tongue', 600, 330, '#a33b2a', 'start', 20)
            + tag('moves the muscles of expression', 600, 190, '#6b3f8a', 'start', 20))
# VIII vestibulocochlear
sp = 'M470 330 ' + ' '.join(f'L{470 + (8 + t * 11) * cos(t * 2.1):.0f} {330 + (8 + t * 11) * sin(t * 2.1):.0f}' for t in [k * .25 for k in range(1, 40)])
canals = ('M420 210 C340 160 360 70 430 90 C480 105 470 180 450 215'
          ' M450 215 C520 140 600 160 590 220 C580 260 520 250 470 240'
          ' M440 225 C380 260 330 230 340 190')
Z['VIII'] = (f'<rect width="900" height="540" fill="#eef6f8"/>'
             + ''.join(f'<path d="M{150 + k * 40} 230 q30 70 0 140" stroke="#5aa0c8" stroke-width="6" fill="none" stroke-linecap="round"><animate attributeName="opacity" values="0;1;0" dur="1.5s" begin="-{k * .5}s" repeatCount="indefinite"/></path>' for k in range(3))
             + '<text x="60" y="300" font-size="58" fill="#3a3a3a">♪</text><text x="95" y="250" font-size="42" fill="#3a3a3a">♫</text>'
             + f'<path d="{canals}" stroke="#7ab37a" stroke-width="22" fill="none" stroke-linecap="round" opacity=".9"/><path d="{canals}" stroke="#d6f0d0" stroke-width="10" fill="none" stroke-linecap="round"/>'
             + '<circle r="9" fill="#3f7a35"><animateMotion dur="3s" repeatCount="indefinite" path="M420 210 C340 160 360 70 430 90 C480 105 470 180 450 215"/></circle>'
             + '<ellipse cx="460" cy="250" rx="46" ry="34" fill="#cfe8c8" stroke="#5f9a5a" stroke-width="5"/>'
             + f'<path d="{sp}" stroke="#e8a94a" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="{sp}" stroke="#fde3b0" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
             + nerve('M560 320 C660 320 700 300 900 290', S, 3, 2, 16) + nerve('M540 240 C640 240 700 270 900 280', S, 2, 2.4, 10)
             + tag('cochlea: hearing', 610, 470, '#a06a10', 'start') + tag('semicircular canals:', 640, 110, '#3f7a35', 'start') + tag('balance', 640, 140, '#3f7a35', 'start')
             + tag('both send signals to the brainstem →', 880, 380, '#2d5f8f', 'end', 20))
# IX glossopharyngeal
tongue = 'M450 510 C330 510 300 420 300 320 C300 230 350 175 450 175 C550 175 600 230 600 320 C600 420 570 510 450 510 Z'
Z['IX'] = (f'<rect width="900" height="540" fill="#fbf0f2"/>'
           '<path d="M250 175 Q250 30 450 30 Q650 30 650 175" fill="#7a2e3e" stroke="#5a1e2a" stroke-width="5"/>'
           '<path d="M435 30 Q425 100 450 115 Q475 100 465 30 Z" fill="#e58a9a" stroke="#b55a6a" stroke-width="3"/>'
           f'<defs><clipPath id="tIX"><path d="{tongue}"/></clipPath></defs><path d="{tongue}" fill="#f4a3b0" stroke="#c46a7a" stroke-width="6"/>'
           '<g clip-path="url(#tIX)"><rect x="280" y="160" width="340" height="120" fill="#b07ad0" opacity=".45"/></g>'
           '<path d="M450 200 V470" stroke="#d47a8a" stroke-width="4"/>'
           + ''.join(f'<circle cx="{450 + d * 34}" cy="{274 - abs(d) * 14}" r="11" fill="#fbd0d8" stroke="#c46a7a" stroke-width="3"/>' for d in (-3, -2, -1, 0, 1, 2, 3))
           + nerve('M520 230 C620 200 700 160 900 120', B, 3, 2.2, 10)
           + '<path d="M180 150 v60 m-14 -18 l14 18 l14 -18" stroke="#6b3f8a" stroke-width="5" fill="none" stroke-linecap="round"/>'
           + tag('taste and touch: back third of the tongue', 450, 310, '#5a2e7a', fs=21, light=True)
           + tag('throat: starts the gag reflex', 180, 120, '#5a2e7a') + tag('helps you swallow', 180, 245, '#5a2e7a', fs=20)
           + tag('→ brainstem', 880, 160, '#5a2e7a', 'end', 20) + tag('← tip of the tongue', 540, 512, '#9a5a6a', 'start', 18))
# X vagus
vag = 'M440 -10 C430 40 450 70 435 110 C420 160 400 190 430 230 C460 270 480 300 470 340 C460 380 520 390 530 410 C540 440 470 450 450 480'
heart = '<path d="M0 18 C-40 -10 -30 -42 0 -26 C30 -42 40 -10 0 18 Z" fill="#e2485a" stroke="#a32a3a" stroke-width="4"/>'
Z['X'] = (f'<rect width="900" height="540" fill="#f3f1fa"/>'
          '<path d="M400 0 V70 C300 80 230 120 230 200 V540 H670 V200 C670 120 600 80 500 70 V0 Z" fill="#fde3cf" stroke="#d29a78" stroke-width="6"/>'
          '<ellipse cx="450" cy="58" rx="22" ry="14" fill="#e8b49a" stroke="#b5735a" stroke-width="3"/>'
          '<ellipse cx="350" cy="230" rx="62" ry="90" fill="#f7b6c2" stroke="#c46a7a" stroke-width="4"/><ellipse cx="560" cy="230" rx="62" ry="90" fill="#f7b6c2" stroke="#c46a7a" stroke-width="4"/>'
          f'<g transform="translate(460 262)"><g><animateTransform attributeName="transform" type="scale" values="1.6;1.9;1.6;1.6" keyTimes="0;.15;.35;1" dur="1.6s" repeatCount="indefinite"/>{heart}</g></g>'
          '<path d="M490 360 C560 340 610 380 590 420 C570 450 510 440 490 410 Z" fill="#f4c98a" stroke="#c4914a" stroke-width="4"/>'
          '<path d="M360 460 q30 -30 60 0 t60 0 t60 0 M370 500 q30 -30 60 0 t60 0 t60 0" stroke="#e0a07a" stroke-width="14" fill="none" stroke-linecap="round"/>'
          + nerve(vag, B, 4, 3.2, 8) + nerve('M435 150 C400 160 380 180 360 200', B, 1, 1.6, 4) + nerve('M440 180 C500 170 530 180 550 200', B, 1, 1.6, 4)
          + tag('vagus means wandering', 885, 150, '#5a2e7a', 'end') + tag('voice box and swallowing', 520, 64, '#5a2e7a', 'start', 20)
          + tag('slows the heart', 885, 270, '#a32a3a', 'end', 21) + tag('calms breathing', 120, 200, '#a64555', 'middle', 21)
          + tag('keeps digestion going', 885, 420, '#9a5a20', 'end', 21) + tag('and reports back how the organs feel', 885, 505, '#5a2e7a', 'end', 19)
          + '<path d="M725 262 H560 M670 412 H600" class="lead"/>')
# XI accessory
Z['XI'] = (f'<rect width="900" height="540" fill="#f1f6f0"/>'
           '<g><animateTransform attributeName="transform" type="translate" values="0 0;0 0;0 -28;0 -28;0 0;0 0" keyTimes="0;.1;.2;.4;.5;1" dur="6s" repeatCount="indefinite"/>'
           '<path d="M120 540 C120 420 170 360 300 340 L390 300 L510 300 L600 340 C730 360 780 420 780 540 Z" fill="#8fc0e8" stroke="#4f7fae" stroke-width="6"/>'
           '<path d="M390 300 L250 345 Q300 330 380 360 Z M510 300 L650 345 Q600 330 520 360 Z" fill="#e47a64" opacity=".85"/></g>'
           '<rect x="395" y="230" width="110" height="100" fill="#fde3cf" stroke="#d29a78" stroke-width="5"/>'
           '<path d="M410 232 L445 320" stroke="#e47a64" stroke-width="14" stroke-linecap="round" opacity=".9"/>'
           '<g><animateTransform attributeName="transform" type="rotate" values="0 450 300;0 450 300;0 450 300;-14 450 300;14 450 300;0 450 300" keyTimes="0;.5;.55;.7;.88;1" dur="6s" repeatCount="indefinite"/>'
           '<circle cx="450" cy="150" r="110" fill="#fde3cf" stroke="#d29a78" stroke-width="6"/>' + face(450, 165, 2) + '<path d="M350 110 Q450 20 550 110 Q520 60 450 55 Q380 60 350 110 Z" fill="#6b4a30"/></g>'
           + tag('trapezius: shrugs your shoulders', 140, 300, '#a33b2a', 'middle', 21)
           + tag('sternocleidomastoid: turns your head', 885, 300, '#a33b2a', 'end', 20)
           + '<path class="lead" d="M560 292 L436 285"/>'
           + tag('its roots start in the spinal cord', 885, 110, '#4f7fae', 'end', 19) + tag('and climb up into the skull', 885, 136, '#4f7fae', 'end', 19))
# XII hypoglossal
Z['XII'] = (f'<rect width="900" height="540" fill="#fbf0f2"/>'
            '<circle cx="450" cy="250" r="210" fill="#fde3cf" stroke="#d29a78" stroke-width="6"/>'
            '<ellipse cx="370" cy="210" rx="18" ry="22" fill="#2b2b2b"/><ellipse cx="530" cy="210" rx="18" ry="22" fill="#2b2b2b"/><circle cx="376" cy="202" r="6" fill="#fff"/><circle cx="536" cy="202" r="6" fill="#fff"/>'
            '<ellipse cx="335" cy="275" rx="26" ry="13" fill="#ff8a9a" opacity=".6"/><ellipse cx="565" cy="275" rx="26" ry="13" fill="#ff8a9a" opacity=".6"/>'
            '<g><animateTransform attributeName="transform" type="rotate" values="-16 450 330;16 450 330;-16 450 330" dur="1.6s" repeatCount="indefinite"/>'
            '<path d="M410 330 C405 400 425 440 450 440 C475 440 495 400 490 330 Z" fill="#f4a3b0" stroke="#c46a7a" stroke-width="5"/><path d="M450 345 V420" stroke="#d47a8a" stroke-width="3"/></g>'
            '<path d="M380 320 Q450 350 520 320 Q450 345 380 320 Z" fill="#8a3a3a" stroke="#3a3a3a" stroke-width="5" stroke-linejoin="round"/>'
            + nerve('M900 500 C760 520 600 500 480 420', M, 3, 2, 8)
            + tag('moves the tongue', 150, 120, '#a33b2a', 'middle') + tag('for talking, chewing and swallowing', 150, 160, '#a33b2a', 'middle', 19)
            + tag('hypo-glossal = under the tongue', 885, 120, '#7b5a3a', 'end', 19))

INFO = {
    'I': 'Carries <b>smell</b>. Nerve fibers in the roof of the nose pass up through tiny holes in the skull to the <b>olfactory bulb</b>. It is the only sense that does not stop at the thalamus first. <i>Test it:</i> sniff coffee with one nostril closed.',
    'II': 'Carries <b>vision</b> from the retina. The two optic nerves meet at the <b>optic chiasm</b>, where fibers from the inner half of each retina cross to the other side. <i>Test it:</i> read an eye chart, check side vision.',
    'III': 'Moves the eye <b>up, down and in</b>, <b>lifts the eyelid</b>, and <b>shrinks the pupil</b> in bright light. Damage can leave the eye looking "down and out" with a droopy lid and a wide pupil. <i>Test it:</i> follow a finger, shine a penlight.',
    'IV': 'Controls one eye muscle, the superior oblique, which runs through a little pulley (<b>trochlea</b>) and turns the eye <b>down and in</b>. The thinnest cranial nerve, and the only one that leaves the <b>back</b> of the brainstem. <i>Test it:</i> look down toward the nose.',
    'V': 'The biggest cranial nerve. Its three branches (V1, V2, V3) carry <b>touch, pain and temperature from the face</b>, and V3 powers the <b>chewing muscles</b>. <i>Test it:</i> light touch on forehead, cheek and jaw; clench the teeth.',
    'VI': 'Controls one eye muscle, the lateral rectus, which pulls the eye <b>out to the side</b> (abducts it). Damage makes the eye cross inward and causes double vision. <i>Test it:</i> look to the side.',
    'VII': 'Controls the <b>muscles of facial expression</b>, carries <b>taste from the front two-thirds of the tongue</b>, and triggers <b>tears and saliva</b>. <i>Test it:</i> smile, raise the eyebrows, squeeze the eyes shut.',
    'VIII': 'Two nerves in one: the <b>cochlear</b> part carries <b>hearing</b> and the <b>vestibular</b> part carries <b>balance</b> from the inner ear. <i>Test it:</i> rub fingers near each ear; walk heel to toe.',
    'IX': 'Carries <b>taste and touch from the back third of the tongue</b> and the throat (it starts the <b>gag reflex</b>), helps you <b>swallow</b>, and makes the parotid gland release saliva. <i>Test it:</i> the gag reflex (with X).',
    'X': '"Vagus" means wandering: it travels down to the <b>heart, lungs and gut</b>. It <b>slows the heart</b>, keeps <b>digestion</b> going, controls the <b>voice box</b> and swallowing, and reports back how the organs feel. <i>Test it:</i> say "ahh" and watch the uvula rise.',
    'XI': 'Moves two neck and shoulder muscles: the <b>trapezius</b> (shrug) and the <b>sternocleidomastoid</b> (turn the head). Its roots start in the upper spinal cord and climb up into the skull. <i>Test it:</i> shrug against resistance.',
    'XII': 'Moves the <b>tongue</b>, for talking, chewing and swallowing. If one side is damaged, the tongue points <b>toward the weak side</b> when stuck out. <i>Test it:</i> stick out the tongue.',
}
COLOR = {n[0]: n[2] for n in NERVES}
NAME = {n[0]: n[1] for n in NERVES}


def droop(sick):
    o = '<circle cx="220" cy="150" r="118" fill="#fde3cf" stroke="#d29a78" stroke-width="5"/>'
    if not sick:
        o += ('<path d="M150 98 Q180 84 205 95 M235 95 Q260 84 290 98" stroke="#8a5a3a" stroke-width="7" fill="none" stroke-linecap="round"/>'
              '<ellipse cx="180" cy="130" rx="11" ry="13" fill="#2b2b2b"/><ellipse cx="260" cy="130" rx="11" ry="13" fill="#2b2b2b"/>'
              '<path d="M165 200 Q220 240 275 200" stroke="#3a3a3a" stroke-width="6" fill="none" stroke-linecap="round"/>')
    else:
        o += ('<path d="M150 108 Q180 102 205 108 M235 95 Q260 84 290 98" stroke="#8a5a3a" stroke-width="7" fill="none" stroke-linecap="round"/>'
              '<ellipse cx="180" cy="138" rx="12" ry="12" fill="#2b2b2b"/><path d="M164 132 Q180 150 196 132" stroke="#3a3a3a" stroke-width="3" fill="none"/>'
              '<ellipse cx="260" cy="130" rx="11" ry="13" fill="#2b2b2b"/>'
              '<path d="M165 218 Q200 222 222 212 Q250 196 275 200" stroke="#3a3a3a" stroke-width="6" fill="none" stroke-linecap="round"/>')
    o += '<path d="M220 150 q-10 22 4 28" stroke="#c48a6a" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return f'<g filter="url(#rough)">{o}</g>'


TABLE = ('<table class="cmp"><tr><th>#</th><th>Nerve</th><th>Type</th><th>Main job</th></tr>'
         + ''.join(f'<tr><td><b style="color:{c}">{n}</b></td><td><a href="#{n}" class="jump" data-k="{n}">{nm}</a></td><td>{KIND[c].title()}</td><td>{j}</td></tr>' for (n, nm, c, *_), j in zip(NERVES, (
             'Smell', 'Vision', 'Eye movements, eyelid, pupil', 'Eye down and in', 'Face sensation, chewing', 'Eye out to the side', 'Facial expression, taste (front), tears, saliva',
             'Hearing and balance', 'Taste (back), throat, swallowing', 'Heart, lungs, gut, voice', 'Shrug, turn head', 'Tongue movement')))
         + '</table>')

EXTRA = f'''<p class="sub">Twelve pairs, numbered I to XII from front to back in the order they leave the brain. Click a name to zoom in on it.</p>
{TABLE}
<h2 style="margin-top:30px;font-size:28px">Two mnemonics</h2>
<p class="wrongtxt"><b>The names, in order:</b> "<u>O</u>h, <u>O</u>h, <u>O</u>h, <u>T</u>o <u>T</u>ouch <u>A</u>nd <u>F</u>eel <u>V</u>ery <u>G</u>ood <u>V</u>elvet, <u>A</u>h <u>H</u>eaven" (Olfactory, Optic, Oculomotor, Trochlear, Trigeminal, Abducens, Facial, Vestibulocochlear, Glossopharyngeal, Vagus, Accessory, Hypoglossal).</p>
<p class="wrongtxt"><b>Sensory, motor or both:</b> "<u>S</u>ome <u>S</u>ay <u>M</u>arry <u>M</u>oney, <u>B</u>ut <u>M</u>y <u>B</u>rother <u>S</u>ays <u>B</u>ig <u>B</u>rains <u>M</u>atter <u>M</u>ore."</p>'''

CELL = dict(
    slug='cranial-nerves', title='The Cranial Nerves', acc='#6b4fa0', meet_title='Meet the twelve nerves',
    kicker='Nervous System Anatomy',
    desc='Click each of the twelve cranial nerves to zoom in and see what it does: smell, sight, eye movements, face, hearing, taste, heart and tongue.',
    intro='The <b>cranial nerves</b> are twelve pairs of nerves that come straight out of the brain instead of the spinal cord. Some carry <b>senses</b> in (smell, sight, hearing, taste), some send <b>movement commands</b> out (eyes, face, tongue), and some do <b>both</b>.',
    meet=MEET,
    parts=[dict(k=n, name=f'{n} · {NAME[n]} nerve', text=INFO[n]) for n in ORDER],
    wrong=dict(name="Bell's palsy", a=droop(False), a_cap='Healthy facial nerve', b=droop(True), b_cap="Bell's palsy (right side of the face)",
               text="In <b>Bell's palsy</b> the <b>facial nerve (VII)</b> on one side suddenly stops working, often after it swells from a viral infection. Half of the face droops: the person can't smile, raise the eyebrow or fully close the eye on that side. Because the whole half of the face is affected, including the forehead, doctors can tell it apart from a stroke, which usually spares the forehead. Most people recover within weeks to months."),
    extra_title='All twelve at a glance', extra=EXTRA,
    quiz=[
        dict(q='Which cranial nerve wanders down to the heart, lungs and gut?', opts=['Trigeminal (V)', 'Vagus (X)', 'Facial (VII)', 'Accessory (XI)'], a=1,
             why='The vagus nerve ("wandering") slows the heart and keeps digestion going.'),
        dict(q='A patient cannot move one eye out to the side. Which nerve is most likely damaged?', opts=['Oculomotor (III)', 'Trochlear (IV)', 'Abducens (VI)', 'Optic (II)'], a=2,
             why='The abducens nerve controls the lateral rectus, which pulls the eye outward.'),
        dict(q='Which nerve carries both hearing and balance?', opts=['Vestibulocochlear (VIII)', 'Glossopharyngeal (IX)', 'Facial (VII)', 'Hypoglossal (XII)'], a=0,
             why='Its cochlear part carries hearing and its vestibular part carries balance.'),
        dict(q='Which nerve lets you feel a mosquito landing on your cheek?', opts=['Facial (VII)', 'Trigeminal (V)', 'Hypoglossal (XII)', 'Oculomotor (III)'], a=1,
             why='The trigeminal nerve carries touch from the face. The facial nerve moves the face, but does not feel it.'),
    ],
    related_label='Explore more:', related=[('neocortex-layers', 'The six layers of the neocortex'), ('neuron-types', 'Types of neurons'), ('sensation-in-the-brain', 'Sensation in the brain'), ('vision', 'Vision')],
)

# ---------------- zoom mechanics ----------------
ZC = {n[0]: n[6] for n in NERVES}
for n in NERVES:
    if n[5] == 'R':
        ZC[n[0]] = (900 - n[6][0], n[6][1])


def minimap(k):
    num, name, col, draw, _, _, _ = next(n for n in NERVES if n[0] == k)
    return ('<g transform="translate(770 40)"><rect x="-8" y="-8" width="122" height="128" rx="10" fill="#fff" opacity=".93" stroke="#cfc9bd"/>'
            f'<g transform="scale(.2) translate(-20 -10)">{OUTLINE}<g style="color:{col}" class="mini">{draw}{mirror(draw)}</g></g>'
            '<text x="53" y="135" text-anchor="middle" font-family="Patrick Hand, cursive" font-size="16" fill="#8a8579">you are here</text></g>')


BG = {'I': ('#fff2fa', '#e3fbdc'), 'II': ('#fff6cc', '#dfeeff'), 'III': ('#fff0dc', '#ffe0ee'), 'IV': ('#f1e6ff', '#ffe6f0'),
      'V': ('#eee4ff', '#ddf4ff'), 'VI': ('#dffcef', '#fff0db'), 'VII': ('#ffeef6', '#ece4ff'), 'VIII': ('#ddf6ff', '#e6ffe9'),
      'IX': ('#fff1df', '#ffe3ec'), 'X': ('#ffecf1', '#ece6ff'), 'XI': ('#e6fbe4', '#e0efff'), 'XII': ('#ffe6ef', '#fff5d6')}
FLOAT = {'I': ['🌸', '✨', '🌷'], 'II': ['☀️', '✨', '🌈'], 'III': ['✨', '💡', '🔦'], 'IV': ['✨', '👟', '🪜'], 'V': ['🪶', '✨', '🦷'], 'VI': ['👉', '✨', '👀'],
         'VII': ['😄', '💧', '😆'], 'VIII': ['🎵', '🎶', '🥁'], 'IX': ['🍋', '🍫', '🍓'], 'X': ['❤️', '💜', '🫁'], 'XI': ['🤷', '✨', '🎉'], 'XII': ['👅', '✨', '😛']}


def floaters(k):
    import random
    r = random.Random(len(k) * 7 + ord(k[0])); o = ''
    em = FLOAT[k]
    for i in range(9):
        x = r.choice((r.uniform(20, 170), r.uniform(730, 880), r.uniform(200, 700)))
        y0 = r.uniform(380, 560); d = r.uniform(5, 9)
        o += (f'<text x="{x:.0f}" y="{y0:.0f}" font-size="{r.uniform(26, 40):.0f}" opacity="0">{em[i % len(em)]}'
              f'<animateTransform attributeName="transform" type="translate" values="0 0;{r.uniform(-30, 30):.0f} -360" dur="{d:.1f}s" begin="-{r.uniform(0, d):.1f}s" repeatCount="indefinite"/>'
              f'<animate attributeName="opacity" values="0;.75;.75;0" keyTimes="0;.15;.7;1" dur="{d:.1f}s" begin="-{r.uniform(0, d):.1f}s" repeatCount="indefinite"/></text>')
    return o


def scene(k):
    body = re.sub(r'^<rect width="900" height="540" fill="#[0-9a-f]+"/>', '', Z[k])
    c = COLOR[k]
    return (f'<defs><radialGradient id="g{k}" cx="50%" cy="50%" r="60%"><stop offset="0" stop-color="{c}" stop-opacity=".28"/><stop offset=".7" stop-color="{c}" stop-opacity=".05"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient></defs>'
            f'<rect width="900" height="540" fill="#17141f"/><rect width="900" height="540" fill="url(#mdots)"/><rect width="900" height="540" fill="url(#g{k})"/>'
            + sparkles(22, len(k) + 11, cols=('#ffffff', '#ffc98f', c), size=.45) + f'<g filter="url(#rough)">{body}</g>')


MEET_AFTER = ('<div class="zoom" id="zoom" aria-live="polite">'
              + ''.join(f'<svg class="zs" data-k="{k}" viewBox="0 0 900 540" role="img" aria-label="Close-up of the {NAME[k]} nerve">{scene(k)}</svg>' for k in ORDER)
              + '<div class="zbar"><span class="zname" id="zname"></span><span class="zmag" id="zmag"></span></div>'
              + '<div class="zctl"><button type="button" class="zb" id="zOut">‹ zoom out</button><button type="button" class="zb" id="zUp">← previous</button><button type="button" class="zb go" id="zDown">next nerve →</button></div>'
              + '</div>')

ZCSS = """
  .zoom{position:absolute;inset:0;border-radius:14px;overflow:hidden;opacity:0;pointer-events:none;transition:opacity .45s ease;border:1.5px solid var(--line)}
  .zoom.on{opacity:1;pointer-events:auto}
  .zoom .zs{position:absolute;inset:0;width:100%;height:100%;display:none;background:#fff}
  .zoom .zs.on{display:block}
  .zbar{position:absolute;left:12px;top:10px;display:flex;gap:8px;align-items:center}
  .zname{font-family:var(--hand);font-size:clamp(20px,2.2vw,28px);background:rgba(255,255,255,.92);border-radius:999px;padding:2px 14px;color:var(--acc)}
  .zmag{font:700 12px/1 var(--sans);letter-spacing:.08em;color:#fff;border-radius:999px;padding:6px 9px}
  .zctl{position:absolute;left:12px;bottom:10px;display:flex;gap:6px;flex-wrap:wrap}
  .zb{font:600 13.5px/1 var(--sans);background:rgba(255,255,255,.95);border:1.5px solid #bdb7aa;border-radius:999px;padding:8px 13px;cursor:pointer;color:var(--ink)}
  .zb:hover{border-color:var(--ink)}
  .zb.go{background:var(--acc);border-color:var(--acc);color:#fff}
  .mini *{stroke-width:14px}
  .zb:disabled{opacity:.35;cursor:default}
  #meetSvg .pill{transition:transform .2s ease;transform-box:fill-box;transform-origin:center}
  #meetSvg .part:hover .pill,#meetSvg .part.on .pill{transform:scale(1.08)}
  #meetSvg .part.on .pill rect{fill:#2f2840;stroke-width:3}
  #meetSvg{background:#16131d;border-color:#2a2536}
  .zoom{border-color:#2a2536}
  .zoom .zs{background:#17141f}
  .zs .lbl{fill:#f3ede3!important;stroke:#17141f;stroke-width:5px}
  .zs .lbl.on-light{fill:#2a2a2a!important;stroke:#ffffffcc;stroke-width:4px}
  .zs .lead{stroke:#8c8499}
  .zname{background:#201c2ae8!important;color:#f3ede3!important;border:1px solid #ffffff1c}
  .zb{background:#201c2ae8!important;color:#f3ede3!important;border-color:#ffffff2e!important}
  .zb.go{background:var(--acc)!important;border-color:var(--acc)!important}
  .hit *{stroke:#000!important;fill:#000!important;stroke-width:24px!important;stroke-opacity:0!important;fill-opacity:0!important;pointer-events:all}
"""

ZJS = """
const ORDER = %s, ZC = %s, KIND = %s;
const zoomEl = $('zoom'), svgs = [...zoomEl.querySelectorAll('.zs')];
let zk = null, raf = 0;
const VB0 = [0, 0, 900, 540];
const setVB = v => meet.setAttribute('viewBox', v.map(n => n.toFixed(1)).join(' '));
function vbFor(k){ const [x, y] = ZC[k], w = 300, h = 180; return [x - w / 2, y - h / 2, w, h]; }
function tween(to, ms, done){
  cancelAnimationFrame(raf); const from = (meet.getAttribute('viewBox') || '0 0 900 540').split(/\\s+/).map(Number), t0 = performance.now();
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const step = () => { const t = reduce ? 1 : Math.min(1, (performance.now() - t0) / ms), e = t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
    setVB(from.map((f, i) => f + (to[i] - f) * e)); if (t < 1) raf = requestAnimationFrame(step); else done && done(); };
  raf = requestAnimationFrame(step);
}
function zoomIn(k){
  const fromZoom = zk !== null; zk = k;
  const show = () => { svgs.forEach(s => s.classList.toggle('on', s.dataset.k === k)); const s = svgs.find(s => s.dataset.k === k); s && s.setCurrentTime && s.setCurrentTime(0);
    $('zname').textContent = PARTS.find(p => p.k === k).name; $('zmag').textContent = KIND[k][0]; $('zmag').style.background = KIND[k][1];
    zoomEl.classList.add('on'); const i = ORDER.indexOf(k); $('zUp').disabled = i === 0; $('zDown').disabled = i === ORDER.length - 1; };
  if (fromZoom){ zoomEl.classList.remove('on'); setVB(vbFor(k)); setTimeout(show, 220); }
  else { setVB(VB0); tween(vbFor(k), 750, show); }
}
function zoomOut(){ zoomEl.classList.remove('on'); const k = zk; zk = null; if (k) { setVB(vbFor(k)); tween(VB0, 650); } }
const basePick = pick;
pick = function(k){ basePick(k); if (k in ZC) zoomIn(k); };
$('zOut').onclick = zoomOut;
$('zUp').onclick = () => { const i = ORDER.indexOf(zk); if (i > 0) pick(ORDER[i - 1]); };
$('zDown').onclick = () => { const i = ORDER.indexOf(zk); if (i < ORDER.length - 1) pick(ORDER[i + 1]); };
document.addEventListener('keydown', e => {
  if (zk === null || e.target.closest('input,textarea')) return;
  if (e.key === 'ArrowDown' || e.key === 'ArrowRight'){ e.preventDefault(); $('zDown').click(); }
  if (e.key === 'ArrowUp' || e.key === 'ArrowLeft'){ e.preventDefault(); $('zUp').click(); }
  if (e.key === 'Escape') zoomOut();
});
document.querySelectorAll('a.jump').forEach(a => a.addEventListener('click', e => { e.preventDefault(); $('meet').scrollIntoView({behavior: 'smooth'}); setTimeout(() => pick(a.dataset.k), 400); }));
const fitPills = () => document.querySelectorAll('#meetSvg .pill').forEach(g => {
  const [r, c, n, t] = g.children, w = t.getComputedTextLength() + 56, x0 = g.dataset.side === 'L' ? Math.max(4, 218 - w) : Math.min(682, 896 - w);
  r.setAttribute('x', x0); r.setAttribute('width', w); c.setAttribute('cx', x0 + 18); n.setAttribute('x', x0 + 18); t.setAttribute('x', x0 + 38);
});
fitPills(); document.fonts && document.fonts.ready.then(fitPills);
$('pHint').textContent = 'Click a nerve to zoom in. Use the arrow keys to go from one nerve to the next.';
const hk = decodeURIComponent(location.hash.slice(1)); if (hk in ZC) setTimeout(() => pick(hk), 300);
""" % (json.dumps(ORDER), json.dumps(ZC), json.dumps({k: [KIND[c], c] for k, c in COLOR.items()}))

CELL.update(meet_after=MEET_AFTER, extra_css=ZCSS, extra_js=ZJS)
