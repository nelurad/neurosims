from math import cos, sin, pi

A, AD = '#9ccbb3', '#4f8f74'   # astrocyte fill / ink


def rbc(x, y, r=13):
    return f'<g transform="translate({x} {y})"><ellipse rx="{r}" ry="{r*.75:.1f}" fill="#d9434f"/><ellipse rx="{r*.45:.1f}" ry="{r*.32:.1f}" fill="#b5303c"/></g>'


def branches(cx, cy, specs, w=7):
    out = []
    for ang, ln, bend in specs:
        a = ang * pi / 180
        ex, ey = cx + cos(a) * ln, cy + sin(a) * ln
        mx, my = cx + cos(a + bend) * ln * .55, cy + sin(a + bend) * ln * .55
        out.append(f'<path d="M{cx} {cy} Q{mx:.0f} {my:.0f} {ex:.0f} {ey:.0f}" stroke="{AD}" stroke-width="{w + 4}" fill="none" stroke-linecap="round"/>'
                   f'<path d="M{cx} {cy} Q{mx:.0f} {my:.0f} {ex:.0f} {ey:.0f}" stroke="{A}" stroke-width="{w}" fill="none" stroke-linecap="round"/>')
        # little twigs
        for f, side in ((.7, .5), (.85, -.6)):
            tx, ty = cx + cos(a + bend * .3) * ln * f, cy + sin(a + bend * .3) * ln * f
            out.append(f'<path d="M{tx:.0f} {ty:.0f} l{cos(a + side) * 26:.0f} {sin(a + side) * 26:.0f}" stroke="{AD}" stroke-width="4" stroke-linecap="round"/>')
    return ''.join(out)


def star(cx, cy, s=1, n=9, seed=0, col=A, ink=AD):
    out = []
    for i in range(n):
        a = (i / n) * 2 * pi + seed
        ln = (34 + (i * 13 + seed * 7) % 22) * s
        ex, ey = cx + cos(a) * ln, cy + sin(a) * ln
        out.append(f'<path d="M{cx} {cy} Q{cx + cos(a + .4) * ln * .6:.0f} {cy + sin(a + .4) * ln * .6:.0f} {ex:.0f} {ey:.0f}" stroke="{ink}" stroke-width="{3.2 * s:.1f}" fill="none" stroke-linecap="round"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{9 * s:.0f}" fill="{col}" stroke="{ink}" stroke-width="2.5"/>')
    return ''.join(out)


VESSEL = ('<rect x="705" y="-20" width="110" height="580" rx="10" fill="#f3c9c6" stroke="#c9827f" stroke-width="4"/>'
          '<rect x="725" y="-20" width="70" height="580" fill="#fbe3e1"/>' + ''.join(rbc(760 + (i % 2) * 14 - 7, 30 + i * 70) for i in range(8)))

MEET = f'''
<g class="part" data-p="vessel"><g class="ink" filter="url(#rough)">{VESSEL}</g></g>
<g class="part" data-p="neuron"><g class="ink" filter="url(#rough)">
  <path d="M150 470 L130 520 M170 470 L200 525 M135 450 L70 470 M190 440 L260 470" stroke="#b9892b" stroke-width="7" stroke-linecap="round"/>
  <path d="M160 420 Q175 300 215 215" stroke="#b9892b" stroke-width="8" fill="none" stroke-linecap="round"/>
  <path d="M130 455 L162 395 L195 455 Z" fill="#f0c45a" stroke="#b9892b" stroke-width="4" stroke-linejoin="round"/>
</g></g>
<g class="part" data-p="synapse"><g class="ink" filter="url(#rough)">
  <path d="M150 40 Q170 90 190 118" stroke="#8a7bb5" stroke-width="7" fill="none" stroke-linecap="round"/>
  <ellipse cx="200" cy="140" rx="38" ry="28" fill="#cbbfe8" stroke="#8a7bb5" stroke-width="4"/>
  <circle cx="190" cy="138" r="5" fill="#8a7bb5"/><circle cx="206" cy="132" r="5" fill="#8a7bb5"/><circle cx="212" cy="148" r="5" fill="#8a7bb5"/>
  <path d="M180 186 Q215 172 240 192 Q228 218 205 222 Q185 214 180 186 Z" fill="#f6dc95" stroke="#b9892b" stroke-width="4"/>
</g></g>
<g class="part" data-p="processes"><g class="ink" filter="url(#rough)">
  {branches(430, 270, [(-140, 150, .25), (-95, 170, -.2), (-50, 160, .2), (-10, 130, -.25), (40, 150, .15), (95, 170, -.2), (140, 150, .2), (175, 120, -.2)])}
  <path d="M430 270 Q330 230 250 175" stroke="{AD}" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M430 270 Q330 230 250 175" stroke="{A}" stroke-width="8" fill="none" stroke-linecap="round"/>
  <path d="M248 150 Q268 180 246 214" stroke="{AD}" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M248 150 Q268 180 246 214" stroke="{A}" stroke-width="9" fill="none" stroke-linecap="round"/>
</g></g>
<g class="part" data-p="endfeet"><g class="ink" filter="url(#rough)">
  <path d="M430 270 Q560 200 690 175" stroke="{AD}" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M430 270 Q560 200 690 175" stroke="{A}" stroke-width="9" fill="none" stroke-linecap="round"/>
  <path d="M430 270 Q560 330 690 370" stroke="{AD}" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M430 270 Q560 330 690 370" stroke="{A}" stroke-width="9" fill="none" stroke-linecap="round"/>
  <path d="M688 130 Q712 175 688 222 Q676 175 688 130 Z" fill="{A}" stroke="{AD}" stroke-width="4"/>
  <path d="M688 325 Q712 370 688 418 Q676 370 688 325 Z" fill="{A}" stroke="{AD}" stroke-width="4"/>
</g></g>
<g class="part" data-p="soma"><g class="ink" filter="url(#rough)">
  <circle cx="430" cy="270" r="40" fill="{A}" stroke="{AD}" stroke-width="5"/>
  <ellipse cx="434" cy="272" rx="17" ry="14" fill="#6fae94" stroke="{AD}" stroke-width="3"/>
</g></g>
<g class="part" data-p="soma"><path class="lead" d="M455 318 L490 360"/><text class="lbl" x="496" y="378">cell body</text></g>
<g class="part" data-p="processes"><path class="lead" d="M505 135 L545 95"/><text class="lbl" x="548" y="88">processes</text></g>
<g class="part" data-p="endfeet"><path class="lead" d="M680 410 L610 470"/><text class="lbl" x="530" y="494">end-feet</text></g>
<g class="part" data-p="vessel"><text class="lbl" x="705" y="532">blood vessel</text></g>
<g class="part" data-p="synapse"><path class="lead" d="M240 120 L290 70"/><text class="lbl" x="294" y="64">synapse</text></g>
<g class="part" data-p="neuron"><path class="lead" d="M200 450 L260 420"/><text class="lbl" x="264" y="420">neuron</text></g>
'''

# ---------- what it does (12 s loop) ----------
D = 12
def kt(*pairs):  # keyTimes / values helper: pairs of (time_s, value)
    return ';'.join(f'{t / D:.4f}' for t, _ in pairs), ';'.join(str(v) for _, v in pairs)

glu = []
for i in range(7):
    x0, y0 = 196 + (i % 3) * 12 - 12, 196 + (i % 2) * 6
    k, v = kt((0, 0), (.4 + i * .12, 1), (2.6 + i * .1, 1), (3.6, 0), (12, 0))
    glu.append(f'<circle r="6" fill="#f2b705" stroke="#b9892b" stroke-width="1.5" cx="0" cy="0" opacity="0">'
               f'<animate attributeName="opacity" dur="{D}s" repeatCount="indefinite" keyTimes="{k}" values="{v}"/>'
               f'<animateMotion dur="{D}s" repeatCount="indefinite" calcMode="linear" keyPoints="0;0;1;1" keyTimes="0;{(1.2 + i * .1) / D:.4f};{3.4 / D:.4f};1" path="M{x0} {y0} Q{270} {200 + i * 4} {330} {210 + (i % 3) * 8}"/></circle>')
lac = []
for i in range(4):
    k, v = kt((0, 0), (4.2 + i * .5, 0), (4.4 + i * .5, 1), (7.4 + i * .2, 1), (7.8 + i * .2, 0), (12, 0))
    lac.append(f'<g opacity="0"><animate attributeName="opacity" dur="{D}s" repeatCount="indefinite" keyTimes="{k}" values="{v}"/>'
               f'<animateMotion dur="{D}s" repeatCount="indefinite" keyPoints="0;0;1;1" keyTimes="0;{(4.4 + i * .5) / D:.4f};{(7.4 + i * .2) / D:.4f};1" path="M450 300 Q330 380 210 420"/>'
               f'<rect x="-14" y="-11" width="28" height="22" rx="6" fill="#7cc576" stroke="#3f7f3a" stroke-width="2"/><text x="0" y="6" text-anchor="middle" font-family="system-ui" font-weight="700" font-size="14" fill="#fff">L</text></g>')

k_ca, v_ca = kt((0, 0), (8, 0), (8.3, .9), (11.6, .9), (12, 0))
k_w, v_w = kt((0, 0), (8.8, 0), (9.6, 1), (11.5, 1), (12, 0))
DOES = f'''
<g filter="url(#rough)">
  <rect x="690" y="-20" width="130" height="580" rx="10" fill="#f3c9c6" stroke="#c9827f" stroke-width="4">
    <animate attributeName="x" dur="{D}s" repeatCount="indefinite" keyTimes="{k_w}" values="690;690;670;670;690"/>
    <animate attributeName="width" dur="{D}s" repeatCount="indefinite" keyTimes="{k_w}" values="130;130;170;170;130"/></rect>
  <rect x="712" y="-20" width="86" height="580" fill="#fbe3e1">
    <animate attributeName="x" dur="{D}s" repeatCount="indefinite" keyTimes="{k_w}" values="712;712;692;692;712"/>
    <animate attributeName="width" dur="{D}s" repeatCount="indefinite" keyTimes="{k_w}" values="86;86;126;126;86"/></rect>
  <path d="M175 470 L150 520 M200 470 L235 520 M160 450 L90 470" stroke="#b9892b" stroke-width="7" stroke-linecap="round"/>
  <path d="M185 425 Q190 330 200 262" stroke="#b9892b" stroke-width="9" fill="none" stroke-linecap="round"/>
  <path d="M152 458 L185 398 L220 458 Z" fill="#f0c45a" stroke="#b9892b" stroke-width="4"/>
  <path d="M150 20 Q175 80 195 120" stroke="#8a7bb5" stroke-width="7" fill="none" stroke-linecap="round"/>
  <ellipse cx="200" cy="150" rx="44" ry="32" fill="#cbbfe8" stroke="#8a7bb5" stroke-width="4"/>
  <path d="M165 238 Q200 220 240 240 Q228 268 202 272 Q178 264 165 238 Z" fill="#f6dc95" stroke="#b9892b" stroke-width="4"/>
  <path d="M450 300 Q370 240 300 210" stroke="{AD}" stroke-width="15" fill="none" stroke-linecap="round"/><path d="M450 300 Q370 240 300 210" stroke="{A}" stroke-width="11" fill="none" stroke-linecap="round"/>
  <path d="M300 150 Q340 200 300 265" stroke="{AD}" stroke-width="17" fill="none" stroke-linecap="round"/><path d="M300 150 Q340 200 300 265" stroke="{A}" stroke-width="13" fill="none" stroke-linecap="round"/>
  <path d="M450 300 Q570 240 680 230" stroke="{AD}" stroke-width="15" fill="none" stroke-linecap="round"/><path d="M450 300 Q570 240 680 230" stroke="{A}" stroke-width="11" fill="none" stroke-linecap="round"/>
  <path d="M676 180 Q700 230 676 282 Q664 230 676 180 Z" fill="{A}" stroke="{AD}" stroke-width="4"/>
  {branches(450, 300, [(60, 140, .2), (110, 150, -.2), (-80, 130, .2), (20, 120, -.2)])}
  <circle cx="450" cy="300" r="44" fill="{A}" stroke="{AD}" stroke-width="5"/>
  <ellipse cx="454" cy="302" rx="19" ry="15" fill="#6fae94" stroke="{AD}" stroke-width="3"/>
</g>
<g opacity="0"><animate attributeName="opacity" dur="{D}s" repeatCount="indefinite" keyTimes="{k_ca}" values="{v_ca}"/>
  <circle r="16" fill="#ffd34d" opacity=".85"><animateMotion dur="{D}s" repeatCount="indefinite" keyPoints="0;0;1;1" keyTimes="0;{8.2 / D:.4f};{9.4 / D:.4f};1" path="M450 300 Q570 240 676 230"/></circle>
  <circle cx="450" cy="300" r="60" fill="none" stroke="#ffd34d" stroke-width="6"><animate attributeName="r" dur="1.2s" repeatCount="indefinite" values="44;90"/><animate attributeName="opacity" dur="1.2s" repeatCount="indefinite" values="1;0"/></circle>
</g>
{''.join(glu)}{''.join(lac)}
<text class="lbl" x="250" y="110" font-size="21">synapse</text>
<text class="lbl" x="440" y="380" text-anchor="middle">astrocyte</text>
<text class="lbl" x="60" y="505">neuron</text>
<text class="lbl" x="755" y="510" text-anchor="middle">blood vessel</text>
<g font-family="Patrick Hand, cursive" font-size="19" fill="#555">
  <circle cx="40" cy="30" r="7" fill="#f2b705"/><text x="54" y="36">glutamate</text>
  <rect x="32" y="52" width="18" height="15" rx="4" fill="#7cc576"/><text x="54" y="65">lactate (fuel)</text>
  <circle cx="40" cy="88" r="7" fill="#ffd34d"/><text x="54" y="94">calcium wave</text></g>
'''

def scatter_axons(scar=False):
    out = []
    for i, y in enumerate((60, 120, 180, 240)):
        if scar:
            end = 150 + (i % 2) * 20
            out.append(f'<path d="M0 {y} Q{end / 2} {y - 10} {end} {y + 4}" stroke="#b9892b" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="{end + 4}" cy="{y + 4}" r="8" fill="#f0c45a" stroke="#b9892b" stroke-width="3"/>')
        else:
            out.append(f'<path d="M0 {y} Q220 {y - 18} 440 {y + 6}" stroke="#b9892b" stroke-width="5" fill="none" stroke-linecap="round"/>')
    return ''.join(out)

HEALTHY = f'<g filter="url(#rough)">{scatter_axons()}' + ''.join(star(x, y, .9, 8, s) for x, y, s in ((90, 90, 0), (230, 200, 1.3), (350, 80, 2.1), (330, 250, .7), (120, 245, 2.8))) + '</g>'
SCAR = (f'<g filter="url(#rough)">{scatter_axons(True)}<circle cx="300" cy="150" r="70" fill="#e9b3a8" stroke="#b5655a" stroke-width="4" stroke-dasharray="6 6"/>'
        + ''.join(star(300 + cos(a) * 95, 150 + sin(a) * 95, 1.1, 11, a, '#7fb89e', '#3e7a62') for a in [k * pi / 5 for k in range(10)])
        + '<text x="300" y="158" text-anchor="middle" font-family="Patrick Hand, cursive" font-size="22" fill="#7a2f26">injury</text></g>')

CELL = dict(
    slug='astrocytes', title='Astrocytes', acc='#3f8a6c',
    desc='Star-shaped glial cells that wrap synapses, feed neurons, and talk to blood vessels. Explore the parts of an astrocyte and watch it work.',
    intro='Astrocytes are star-shaped <b>glial cells</b> and the most common glia in the brain. They do not fire action potentials. Instead, they keep the neighborhood running: cleaning up after synapses, feeding neurons, and controlling local blood flow.',
    meet=MEET,
    parts=[
        dict(k='soma', name='Cell body', text='The center of the star, with the nucleus inside. <i>Astro</i> means star, which is how these cells got their name.'),
        dict(k='processes', name='Processes', text='Dozens of fine branches reach out in every direction. A single astrocyte can touch hundreds of thousands of synapses, and neighboring astrocytes mostly stay in their own territory.'),
        dict(k='endfeet', name='End-feet', text='Flattened tips that press against blood vessels. They help maintain the <b>blood–brain barrier</b> and can signal vessels to widen when nearby neurons are busy.'),
        dict(k='vessel', name='Blood vessel', text='Brings oxygen and glucose. Astrocytes sit between the blood and the neurons, like a go-between.'),
        dict(k='synapse', name='Synapse', text='Astrocyte branches wrap around synapses. Scientists call this the <b>tripartite synapse</b>: the sending neuron, the receiving neuron, and the astrocyte. The astrocyte mops up leftover glutamate and potassium.'),
        dict(k='neuron', name='Neuron', text='Neurons rely on astrocytes for fuel and for a clean, balanced environment around them.'),
    ],
    does=DOES, dur=D,
    steps=[
        dict(t=0, text='A busy synapse releases <b>glutamate</b>. The astrocyte’s branch soaks up the extra, so the signal stays crisp and the neuron isn’t overexcited.'),
        dict(t=4, text='The astrocyte turns glucose from the blood into <b>lactate</b> and passes it to the neuron as fuel.'),
        dict(t=8, text='A <b>calcium wave</b> runs through the astrocyte to its end-foot, and the blood vessel <b>widens</b> to bring in more blood. This is part of the <a href="../bold-signal/">BOLD signal</a> story.'),
    ],
    wrong=dict(name='a glial scar', a=HEALTHY, a_cap='Healthy tissue', b=SCAR, b_cap='After an injury',
               text='After a brain or spinal cord injury, astrocytes become <b>reactive</b>: they multiply, swell, and pack around the damaged spot to form a <b>glial scar</b>. The scar seals off the injury and protects healthy tissue, but it also blocks cut axons from growing back through it. That is one reason injuries to the brain and spinal cord heal so poorly.'),
    quiz=[
        dict(q='What do astrocyte end-feet press up against?', opts=['Blood vessels', 'Myelin', 'The ventricles', 'Muscle fibers'], a=0,
             why='End-feet wrap blood vessels. They help maintain the blood–brain barrier and adjust blood flow.'),
        dict(q='Why does an astrocyte soak up glutamate at a synapse?', opts=['To make myelin', 'To keep the signal crisp and stop neurons from being overexcited', 'To fight infections', 'To make cerebrospinal fluid'], a=1,
             why='Clearing leftover glutamate ends the signal cleanly and protects neurons from too much excitation.'),
    ],
    related=[('glial-cells', 'All glial cells'), ('oligodendrocytes', 'Oligodendrocytes'), ('microglia', 'Microglia'), ('ependymal-cells', 'Ependymal cells')],
)
