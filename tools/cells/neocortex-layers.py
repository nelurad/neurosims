import random, json

# layer name, top, bottom, band color, text color
L = [('I', 'Molecular', 30, 80), ('II', 'External granular', 80, 130), ('III', 'External pyramidal', 130, 225),
     ('IV', 'Internal granular', 225, 280), ('V', 'Internal pyramidal', 280, 385), ('VI', 'Multiform', 385, 455)]
COL = ['#fbf3e4', '#f6ead6', '#fbf3e4', '#eef3e3', '#fbeee4', '#f3ede6']
X0, X1 = 40, 560   # column extent
WM = (455, 540)
P, PD = '#f0a86a', '#b5622a'


def tri(x, y, s, col=P, ink=PD):
    return f'<path d="M{x - 7 * s:.0f} {y + 6 * s:.0f} L{x:.0f} {y - 9 * s:.0f} L{x + 7 * s:.0f} {y + 6 * s:.0f} Z" fill="{col}" stroke="{ink}" stroke-width="1.6"/>'


def cells_for(i, rnd, y0, y1):
    o = ''
    if i == 0:   # molecular: fibers, very few cells
        for k in range(10):
            y = rnd.uniform(y0 + 8, y1 - 8)
            o += f'<path d="M{X0} {y:.0f} Q{(X0 + X1) / 2} {y + rnd.uniform(-8, 8):.0f} {X1} {y + rnd.uniform(-5, 5):.0f}" stroke="#d9c4a2" stroke-width="1.6" fill="none"/>'
        for k in range(3):
            o += f'<circle cx="{rnd.uniform(X0 + 30, X1 - 30):.0f}" cy="{rnd.uniform(y0 + 10, y1 - 10):.0f}" r="4" fill="#c9a87a"/>'
    elif i in (1, 3):  # granular: dense small round cells
        n = 60 if i == 1 else 70
        for k in range(n):
            o += f'<circle cx="{rnd.uniform(X0 + 8, X1 - 8):.0f}" cy="{rnd.uniform(y0 + 6, y1 - 6):.0f}" r="{rnd.uniform(3, 4.5):.1f}" fill="{"#8fb37a" if i == 3 else "#d79a63"}" stroke="{"#5d8a4a" if i == 3 else "#a8692f"}" stroke-width="1"/>'
        if i == 1:
            for k in range(12):
                o += tri(rnd.uniform(X0 + 10, X1 - 10), rnd.uniform(y0 + 12, y1 - 10), .8)
    elif i == 2:  # medium pyramids
        for k in range(26):
            o += tri(rnd.uniform(X0 + 12, X1 - 12), rnd.uniform(y0 + 14, y1 - 10), rnd.uniform(1.1, 1.5))
    elif i == 4:  # big pyramids
        for k in range(12):
            o += tri(rnd.uniform(X0 + 15, X1 - 15), rnd.uniform(y0 + 18, y1 - 12), rnd.uniform(1.7, 2.2))
    else:  # multiform: spindles and mixed
        for k in range(30):
            x, y = rnd.uniform(X0 + 10, X1 - 10), rnd.uniform(y0 + 10, y1 - 10)
            if k % 3:
                o += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="3.5" ry="7" fill="#c9a0c9" stroke="#8a5f8a" stroke-width="1.2" transform="rotate({rnd.uniform(-30, 30):.0f} {x:.0f} {y:.0f})"/>'
            else:
                o += tri(x, y, 1, '#c9a0c9', '#8a5f8a')
    return o


def column(rnd_seed=4, labels=True):
    rnd = random.Random(rnd_seed)
    o = ''
    for i, (num, name, y0, y1) in enumerate(L):
        key = 'L' + num
        o += f'<g class="part" data-p="{key}"><g class="ink"><rect x="{X0}" y="{y0}" width="{X1 - X0}" height="{y1 - y0}" fill="{COL[i]}"/>{cells_for(i, rnd, y0, y1)}</g></g>'
    o += f'<g class="part" data-p="wm"><g class="ink"><rect x="{X0}" y="{WM[0]}" width="{X1 - X0}" height="{WM[1] - WM[0]}" fill="#eef0f3"/>'
    o += ''.join(f'<path d="M{x} {WM[0]} q{(k % 3 - 1) * 6} 40 {(k % 2) * 8 - 4} {WM[1] - WM[0]}" stroke="#c3cad4" stroke-width="2.5" fill="none"/>' for k, x in enumerate(range(X0 + 20, X1, 26)))
    o += '</g></g>'
    o += f'<rect x="{X0}" y="0" width="{X1 - X0}" height="30" fill="#e7eef7"/><text x="{X0 + 10}" y="21" font-family="Patrick Hand, cursive" font-size="18" fill="#7d8fa8">brain surface (with its thin covering, the pia)</text>'
    # one highlighted layer V pyramidal neuron spanning the column
    sx, sy = 300, 330
    o += f'<g filter="url(#rough)" pointer-events="none"><path d="M{sx} {sy - 14} V48" stroke="{PD}" stroke-width="4"/>'
    o += ''.join(f'<path d="M{sx} 50 q{dx * .4} -6 {dx} {dy}" stroke="{PD}" stroke-width="3" fill="none"/>' for dx, dy in ((-60, -8), (-25, -14), (30, -14), (65, -6)))
    o += ''.join(f'<path d="M{sx} {sy + 8} q{dx * .5} 4 {dx} {dy}" stroke="{PD}" stroke-width="3" fill="none"/>' for dx, dy in ((-55, 18), (-30, 40), (35, 40), (60, 16)))
    o += f'<path d="M{sx} {sy + 12} C{sx + 3} 420 {sx - 4} 480 {sx + 2} 540" stroke="#8a5a2a" stroke-width="3.5" fill="none"/>'
    o += tri(sx, sy, 2.6) + '</g>'
    if labels:
        for i, (num, name, y0, y1) in enumerate(L):
            o += f'<g class="part" data-p="L{num}"><text class="lbl" x="{X1 + 22}" y="{(y0 + y1) / 2 + 8}"><tspan font-size="27" font-weight="700">{num}</tspan>  {name}</text></g>'
        o += f'<g class="part" data-p="wm"><text class="lbl" x="{X1 + 22}" y="{(WM[0] + WM[1]) / 2 + 8}">white matter</text></g>'
        o += f'<path d="M{X1 + 8} 30 V455" stroke="#8a8579" stroke-width="2"/><path d="M{X1 + 2} 30 h12 M{X1 + 2} 455 h12" stroke="#8a8579" stroke-width="2"/>'
        o += f'<text x="{X1 + 170}" y="522" text-anchor="middle" font-family="Patrick Hand, cursive" font-size="19" fill="#8a8579">the whole stack is only 2 to 4 mm thick</text>'
    return o


MEET = column()

# ---------- flow animation (12 s) ----------
D = 12
def path_dot(path, t0, t1, col, r=9):
    a, b = t0 / D, t1 / D
    return (f'<circle r="{r}" fill="{col}" stroke="#fff" stroke-width="2" opacity="0">'
            f'<animate attributeName="opacity" dur="{D}s" repeatCount="indefinite" keyTimes="0;{a:.4f};{a + .005:.4f};{b:.4f};{b + .005:.4f};1" values="0;0;1;1;0;0"/>'
            f'<animateMotion dur="{D}s" repeatCount="indefinite" keyTimes="0;{a:.4f};{b:.4f};1" keyPoints="0;0;1;1" calcMode="linear" path="{path}"/></circle>')


def glow(y0, y1, t0, t1, col):
    a, b = t0 / D, t1 / D
    return (f'<rect x="{X0}" y="{y0}" width="{X1 - X0}" height="{y1 - y0}" fill="{col}" opacity="0">'
            f'<animate attributeName="opacity" dur="{D}s" repeatCount="indefinite" keyTimes="0;{a:.4f};{(a + b) / 2:.4f};{b:.4f};1" values="0;0;.35;0;0"/></rect>')


flow = ''
flow += glow(225, 280, .8, 3.4, '#7fc06a') + glow(80, 225, 3.2, 6.2, '#f0a86a') + glow(280, 385, 6, 9, '#e4572e') + glow(385, 455, 9.4, 11.8, '#b07ab0')
for k in range(3):
    dx = k * 60 - 60
    flow += path_dot(f'M{300 + dx} 540 L{300 + dx} 250', 0 + k * .2, 2.8 + k * .2, '#5d9a48')
    flow += path_dot(f'M{300 + dx} 250 L{300 + dx + 20} 160', 3.2 + k * .2, 5.6 + k * .2, '#d07a32')
    flow += path_dot(f'M{300 + dx + 20} 160 L{300 + dx} 330', 6 + k * .15, 7.8 + k * .15, '#e4572e')
flow += path_dot('M320 160 L600 160', 5.6, 7.4, '#d07a32', 8)
flow += path_dot('M300 340 L300 540', 7.8, 9.6, '#c23b22', 10)
flow += path_dot('M200 420 C200 470 150 500 120 540', 9.6, 11.6, '#8a5f8a', 9)

DOES = f'''
{column(4, False)}
{flow}
<g font-family="Patrick Hand, cursive" font-size="20">
  <rect x="595" y="470" width="150" height="54" rx="12" fill="#e9f3e3" stroke="#5d9a48" stroke-width="2"/><text x="670" y="503" text-anchor="middle" fill="#3f6e2f">from thalamus</text>
  <path d="M595 497 C480 520 380 535 330 538" stroke="#5d9a48" stroke-width="2.5" fill="none" stroke-dasharray="6 6" marker-end="url(#arr)"/>
  <rect x="610" y="140" width="190" height="44" rx="12" fill="#fbeee0" stroke="#d07a32" stroke-width="2"/><text x="705" y="168" text-anchor="middle" fill="#9a5520">to other cortex</text>
  <rect x="610" y="320" width="230" height="64" rx="12" fill="#fbe5e0" stroke="#c23b22" stroke-width="2"/><text x="725" y="347" text-anchor="middle" fill="#8f2a18">to brainstem, spinal cord,</text><text x="725" y="370" text-anchor="middle" fill="#8f2a18">basal ganglia</text>
  <path d="M610 352 C470 360 330 420 305 520" stroke="#c23b22" stroke-width="2.5" fill="none" stroke-dasharray="6 6"/>
  <rect x="610" y="400" width="190" height="44" rx="12" fill="#f3e8f3" stroke="#8a5f8a" stroke-width="2"/><text x="705" y="428" text-anchor="middle" fill="#6b3f6b">back to thalamus</text>
</g>
{''.join(f'<text x="{X0 + 8}" y="{(y0 + y1) / 2 + 7}" font-family="Patrick Hand, cursive" font-size="22" font-weight="700" fill="#8a8579">{n}</text>' for n, _, y0, y1 in L)}
'''

# ---------- three stains ----------
def stain(kind, x0):
    rnd = random.Random(9)
    w = 230
    o = f'<rect x="{x0}" y="20" width="{w}" height="400" rx="8" fill="#fff" stroke="#d8d2c4" stroke-width="2"/>'
    ys = [(20 + (y0 - 30) * 400 / 425, 20 + (y1 - 30) * 400 / 425) for _, _, y0, y1 in L]
    if kind == 'nissl':
        dens = [5, 70, 50, 85, 32, 55]
        for (a, b), n, i in zip(ys, dens, range(6)):
            for k in range(n):
                r = [1.6, 2.2, 3, 2, 4.2, 2.6][i] * rnd.uniform(.8, 1.2)
                o += f'<circle cx="{rnd.uniform(x0 + 8, x0 + w - 8):.0f}" cy="{rnd.uniform(a + 4, b - 4):.0f}" r="{r:.1f}" fill="#6a4c9c"/>'
    elif kind == 'golgi':
        for cx, cy, s in ((x0 + 60, 205, 1), (x0 + 150, 330, 1.5), (x0 + 110, 105, .7), (x0 + 190, 230, .6)):
            o += f'<path d="M{cx} {cy} V{40}" stroke="#222" stroke-width="{2 * s:.1f}"/>'
            o += ''.join(f'<path d="M{cx} 42 l{dx} {dy}" stroke="#222" stroke-width="1.3"/>' for dx, dy in ((-24, -10), (22, -12), (-10, -16)))
            o += ''.join(f'<path d="M{cx} {cy + 6} l{dx * s:.0f} {dy * s:.0f}" stroke="#222" stroke-width="1.5"/>' for dx, dy in ((-30, 14), (28, 16), (-14, 30), (16, 32)))
            o += f'<path d="M{cx} {cy + 8} V{min(415, cy + 90)}" stroke="#222" stroke-width="1.2"/>' + tri(cx, cy, 1.6 * s, '#222', '#222')
    else:  # myelin
        for (a, b), n in zip(ys, (3, 2, 3, 7, 4, 5)):
            for k in range(n):
                y = rnd.uniform(a + 3, b - 3)
                o += f'<path d="M{x0 + 6} {y:.0f} H{x0 + w - 6}" stroke="#2f4a7a" stroke-width="{1.6 if n < 6 else 2.4}"/>'
        for k in range(14):
            x = x0 + 12 + k * 15
            o += f'<path d="M{x} 420 L{x + rnd.uniform(-3, 3):.0f} {rnd.uniform(150, 260):.0f}" stroke="#2f4a7a" stroke-width="1.8"/>'
    for (a, b), (n, *_ ) in zip(ys, L):
        o += f'<path d="M{x0} {b:.0f} h{w}" stroke="#e7e1d4" stroke-width="1" stroke-dasharray="3 4"/>'
    return o


STAINS = (f'<svg class="fig" viewBox="0 0 900 470" role="img" aria-label="The same patch of cortex shown with a Golgi stain, a Nissl stain and a myelin stain">'
          f'<defs><filter id="rough2"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="2.5"/></filter></defs>'
          f'<g filter="url(#rough2)">{stain("golgi", 40)}{stain("nissl", 335)}{stain("myelin", 630)}</g>'
          + ''.join(f'<text x="{x}" y="452" text-anchor="middle" font-family="Patrick Hand, cursive" font-size="22">{t}</text>' for x, t in ((155, 'Golgi: a few whole neurons'), (450, 'Nissl: every cell body'), (745, 'Myelin: the fibers')))
          + ''.join(f'<text x="{18}" y="{20 + ((y0 + y1) / 2 - 30) * 400 / 425 + 7:.0f}" font-family="Patrick Hand, cursive" font-size="18" fill="#8a8579" text-anchor="middle">{n}</text>' for n, _, y0, y1 in L)
          + '</svg>')


def region(kind):
    rnd = random.Random(3)
    th = {'motor': [25, 25, 55, 6, 100, 55], 'visual': [25, 25, 45, 90, 40, 40]}[kind]
    o, y = '', 20
    for i, h in enumerate(th):
        o += f'<rect x="40" y="{y}" width="300" height="{h}" fill="{COL[i]}" stroke="#e5ddcc"/>'
        o += f'<text x="360" y="{y + h / 2 + 7}" font-family="Patrick Hand, cursive" font-size="{18 if h > 14 else 14}" fill="#8a8579">{L[i][0]}</text>'
        if i == 3:
            for k in range(int(h * 1.6)):
                o += f'<circle cx="{rnd.uniform(46, 334):.0f}" cy="{rnd.uniform(y + 3, y + h - 3):.0f}" r="3" fill="#8fb37a"/>'
        if i == 4:
            for k in range(int(h / 9)):
                o += tri(rnd.uniform(60, 320), rnd.uniform(y + 14, y + h - 10), 1.8)
            if kind == 'motor':
                o += tri(190, y + h * .55, 3.6)
        y += h
    note = 'giant Betz cells in layer V' if kind == 'motor' else 'layer IV is extra thick'
    o += f'<text x="190" y="{y + 32}" text-anchor="middle" font-family="Patrick Hand, cursive" font-size="20" fill="#b5622a">{note}</text>'
    return f'<g filter="url(#rough)">{o}</g>'


EXTRA = f'''<p class="sub">Neuroanatomists first saw the layers by staining thin slices of brain. Each stain reveals something different about the same patch of cortex.</p>
{STAINS}
<h2 style="margin-top:30px;font-size:28px">Not all cortex looks the same</h2>
<p class="sub">The layers swell or shrink depending on what each area does.</p>
<div class="pair">
  <figure><svg class="fig" viewBox="0 0 440 340" role="img" aria-label="Motor cortex layers: thin layer IV, thick layer V with a giant Betz cell">{region('motor')}</svg><figcaption>Primary motor cortex: big output, little input</figcaption></figure>
  <figure><svg class="fig" viewBox="0 0 440 340" role="img" aria-label="Visual cortex layers: thick layer IV">{region('visual')}</svg><figcaption>Primary visual cortex: lots of input from the thalamus</figcaption></figure>
</div>
<p class="wrongtxt">Motor cortex sends commands down to the spinal cord, so its output layer V is thick and home to giant pyramidal neurons (Betz cells), while input layer IV is nearly missing. Visual cortex receives a flood of input from the eyes by way of the thalamus, so its input layer IV is extra thick. Korbinian Brodmann used differences like these to divide the cortex into about 50 numbered areas in 1909.</p>'''

CELL = dict(
    slug='neocortex-layers', title='The Six Layers of the Neocortex', acc='#b5622a', meet_title='Meet the layers',
    desc='Click through the six layers of the neocortex, watch information flow from the thalamus up and out, and compare Golgi, Nissl and myelin stains.',
    intro='The <b>neocortex</b>, the wrinkled outer sheet of the brain, is built in <b>six layers</b> stacked like a layer cake, numbered I to VI from the surface down. Each layer has its own mix of neurons and its own job: some layers take in information, some pass it around, and some send commands out.',
    meet=MEET,
    parts=[
        dict(k='LI', name='Layer I: Molecular', text='Almost no cell bodies. It is a dense mat of dendrites (the tufts of pyramidal neurons from deeper layers) and axons running sideways. A meeting place for connections.'),
        dict(k='LII', name='Layer II: External granular', text='Packed with small neurons: small pyramidal cells and round <b>granule</b> (stellate) cells. They mostly talk to other parts of the cortex.'),
        dict(k='LIII', name='Layer III: External pyramidal', text='Medium-sized <b>pyramidal neurons</b>. Their axons travel to other cortical areas, including across the corpus callosum to the other hemisphere.'),
        dict(k='LIV', name='Layer IV: Internal granular', text='The main <b>input layer</b>. Densely packed stellate cells receive signals from the <b>thalamus</b>. It is very thick in sensory areas like visual cortex.'),
        dict(k='LV', name='Layer V: Internal pyramidal', text='The main <b>output layer</b>. Large pyramidal neurons send axons down to the brainstem, spinal cord and basal ganglia. The biggest, Betz cells, live here in motor cortex. See <a href="../pyramidal-neurons/">Pyramidal Neurons</a>.'),
        dict(k='LVI', name='Layer VI: Multiform', text='Neurons of many shapes ("multiform"). Many send feedback back to the <b>thalamus</b>, adjusting the input the cortex will receive.'),
        dict(k='wm', name='White matter', text='Below the six layers lies white matter: bundles of myelinated axons entering and leaving the cortex. Myelin, made by <a href="../oligodendrocytes/">oligodendrocytes</a>, gives it its pale color.'),
    ],
    does=DOES, dur=D, does_title='How information flows through the layers',
    does_sub='A simplified loop. Real cortex has many more connections, but this is the classic pathway.',
    steps=[
        dict(t=0, text='Sensory input arrives from the <b>thalamus</b> and lands mostly in <b>layer IV</b>.'),
        dict(t=3.2, text='Layer IV passes it up to <b>layers II and III</b>, which also share it with <b>other cortical areas</b>.'),
        dict(t=6, text='Layers II and III send it down to <b>layer V</b>, which sends commands <b>out</b> to the brainstem, spinal cord and basal ganglia.'),
        dict(t=9.4, text='<b>Layer VI</b> sends feedback <b>back to the thalamus</b>, closing the loop.'),
    ],
    extra_title='Three ways to see the layers', extra=EXTRA,
    quiz=[
        dict(q='Which layer receives most of the input from the thalamus?', opts=['Layer I', 'Layer IV', 'Layer V', 'Layer VI'], a=1,
             why='Layer IV is the main input layer, which is why it is so thick in sensory areas.'),
        dict(q='Which layer sends commands down to the spinal cord?', opts=['Layer II', 'Layer IV', 'Layer V', 'Layer I'], a=2,
             why='Large pyramidal neurons in layer V send their axons down to the brainstem and spinal cord.'),
        dict(q='Which layer has almost no cell bodies?', opts=['Layer I', 'Layer III', 'Layer IV', 'Layer VI'], a=0,
             why='Layer I (molecular) is mostly dendrites and axons.'),
    ],
    related=[('pyramidal-neurons', 'Pyramidal neurons'), ('glial-cells', 'Glial cells'), ('imaging', 'Seeing the Brain (stains)')],
)


# ================= zoom-in close-ups =================
BANDS = {('L' + n): (y0, y1) for n, _, y0, y1 in L}
BANDS['wm'] = WM


def mover(path, dur, begin, col='#ffcf3f', r=9, ink='#e4572e'):
    return (f'<circle r="{r}" fill="{col}" stroke="{ink}" stroke-width="2"><animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" path="{path}"/>'
            f'<animate attributeName="opacity" dur="{dur}s" begin="{begin}s" repeatCount="indefinite" values="0;1;1;0" keyTimes="0;.1;.85;1"/></circle>')


def pulse(x, y, r, dur, begin, col='#ffcf3f'):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{col}" stroke-width="5" opacity="0">'
            f'<animate attributeName="r" dur="{dur}s" begin="{begin}s" repeatCount="indefinite" values="{r};{r * 2.4:.0f}" keyTimes="0;1"/>'
            f'<animate attributeName="opacity" dur="{dur}s" begin="{begin}s" repeatCount="indefinite" values="0;1;0;0" keyTimes="0;.05;.5;1"/></circle>')


def bigpyr(x, y, s, col=P, ink=PD, apical_to=-40, axon_to=None):
    o = f'<path d="M{x} {y - 30 * s:.0f} V{apical_to}" stroke="{ink}" stroke-width="{7 * s:.1f}" stroke-linecap="round"/>'
    o += ''.join(f'<path d="M{x} {y + 10 * s:.0f} q{dx * s * .5:.0f} {dy * s * .2:.0f} {dx * s:.0f} {dy * s:.0f}" stroke="{ink}" stroke-width="{5 * s:.1f}" fill="none" stroke-linecap="round"/>' for dx, dy in ((-80, 30), (-50, 70), (50, 70), (80, 30)))
    if axon_to:
        o += f'<path d="M{x} {y + 30 * s:.0f} V{axon_to}" stroke="#8a5a2a" stroke-width="{4 * s:.1f}"/>'
    o += f'<path d="M{x - 30 * s:.0f} {y + 22 * s:.0f} L{x} {y - 34 * s:.0f} L{x + 30 * s:.0f} {y + 22 * s:.0f} Q{x} {y + 30 * s:.0f} {x - 30 * s:.0f} {y + 22 * s:.0f} Z" fill="{col}" stroke="{ink}" stroke-width="{3 + s:.1f}" stroke-linejoin="round"/>'
    return o


def stellate(x, y, s=1, col='#8fb37a', ink='#5d8a4a'):
    from math import cos, sin, pi
    o = ''.join(f'<path d="M{x} {y} l{cos(a) * 46 * s:.0f} {sin(a) * 46 * s:.0f}" stroke="{ink}" stroke-width="{4 * s:.1f}" stroke-linecap="round"/>' for a in [k * pi / 4 + .3 for k in range(8)])
    return o + f'<circle cx="{x}" cy="{y}" r="{18 * s:.0f}" fill="{col}" stroke="{ink}" stroke-width="3"/>'


def tag(t, x, y, col='#555', a='middle'):
    return f'<text class="lbl" x="{x}" y="{y}" text-anchor="{a}" fill="{col}" style="cursor:default">{t}</text>'


Z = {}
# I molecular: wires + tufts
axs = [f'M-20 {y} C250 {y - 25} 600 {y + 25} 920 {y - 5}' for y in (90, 170, 250, 330)]
Z['LI'] = (f'<rect width="900" height="540" fill="{COL[0]}"/>'
           + ''.join(f'<path d="{d}" stroke="#d2b484" stroke-width="7" fill="none"/>' for d in axs)
           + ''.join(mover(d, 3 + i * .6, -i * .7, '#ffe08a', 8, '#c9973a') for i, d in enumerate(axs))
           + ''.join(f'<path d="M{x} 560 V420" stroke="{PD}" stroke-width="12"/>' + ''.join(f'<path d="M{x} 420 q{dx * .4} -40 {dx} {dy}" stroke="{PD}" stroke-width="7" fill="none" stroke-linecap="round"/>' for dx, dy in ((-120, -230), (-60, -300), (10, -320), (80, -280), (130, -200))) for x in (220, 620))
           + ''.join(pulse(x, y, 12, 2.4, b) for x, y, b in ((140, 175, 0), (300, 168, .8), (560, 255, 1.4), (700, 92, .4), (650, 330, 1.9)))
           + '<circle cx="430" cy="210" r="16" fill="#c9a87a" stroke="#8f7650" stroke-width="3"/><circle cx="790" cy="400" r="13" fill="#c9a87a" stroke="#8f7650" stroke-width="3"/>'
           + tag('axons running sideways', 450, 105) + tag('tufts of apical dendrites from deeper pyramidal cells', 880, 470, '#8f4a1c', 'end') + tag('a rare cell body', 455, 215, '#6b5536', 'start'))
# II external granular: dense small cells, local chatter
import random as _r
rr = _r.Random(2)
cells2 = ''
for k in range(26):
    x, y = rr.uniform(40, 860), rr.uniform(70, 470)
    cells2 += (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="15" fill="#d79a63" stroke="#a8692f" stroke-width="3"/>' if k % 3 else bigpyr(int(x), int(y), .55, apical_to=int(y) - 70)) + pulse(int(x), int(y), 15, 3, -rr.uniform(0, 3), '#ffcf3f')
Z['LII'] = (f'<rect width="900" height="540" fill="{COL[1]}"/>' + cells2
            + '<path d="M300 280 C450 250 600 300 880 260" stroke="#a8692f" stroke-width="5" fill="none" stroke-dasharray="10 8" marker-end="url(#arr)"/>' + mover('M300 280 C450 250 600 300 880 260', 2.4, 0)
            + tag('small pyramids and round granule cells, packed tight', 450, 105) + tag('chatting with nearby cortex →', 640, 330, '#8f4a1c'))
# III external pyramidal: medium pyramids, long horizontal axon
Z['LIII'] = (f'<rect width="900" height="540" fill="{COL[2]}"/>'
             + ''.join(bigpyr(x, y, 1, apical_to=-20, axon_to=600) for x, y in ((150, 300), (330, 230), (520, 330), (720, 250)))
             + '<path d="M330 300 Q340 420 500 440 T930 450" stroke="#8a5a2a" stroke-width="5" fill="none"/>' + mover('M330 300 Q340 420 500 440 T930 450', 2.6, 0, '#ffcf3f', 11)
             + pulse(330, 230, 30, 2.6, 0, '#ff9a3c')
             + tag('medium-sized pyramidal neurons', 450, 105) + tag('axon to other areas of cortex, even the other hemisphere →', 880, 470, '#8f4a1c', 'end'))
# IV: thalamic input to stellate cells
thal = 'M450 600 V420 C450 380 250 360 200 300 M450 420 C450 380 650 360 720 300 M450 420 V250'
st_pos = ((200, 280), (330, 200), (450, 240), (580, 190), (720, 280), (140, 140), (780, 130))
Z['LIV'] = (f'<rect width="900" height="540" fill="{COL[3]}"/>'
            + f'<path d="{thal}" stroke="#4f8a3a" stroke-width="9" fill="none" stroke-linecap="round"/>'
            + ''.join(stellate(x, y, 1.1) for x, y in st_pos)
            + ''.join(mover(p, 1.8, -i * .6, '#e8ffd0', 10, '#4f8a3a') for i, p in enumerate(('M450 600 V420 C450 380 250 360 200 300', 'M450 600 V420 C450 380 650 360 720 300', 'M450 600 V250')))
            + ''.join(pulse(x, y, 20, 1.8, -(i % 3) * .6 + 1.2, '#b6f08a') for i, (x, y) in enumerate(st_pos))
            + tag('input arriving from the thalamus', 880, 470, '#3f6e2f', 'end') + tag('star-shaped (stellate) cells light up first', 450, 105))
# V: giant pyramid firing down
Z['LV'] = (f'<rect width="900" height="540" fill="{COL[4]}"/>'
           + ''.join(bigpyr(x, y, .8, apical_to=-20, axon_to=600) for x, y in ((140, 220), (760, 240)))
           + bigpyr(450, 250, 2.2, apical_to=-40, axon_to=600)
           + pulse(450, 250, 70, 2.2, 0, '#ff7a3c') + mover('M450 320 V600', 2.2, .1, '#ffcf3f', 14)
           + tag('the main output layer', 450, 105) + tag('↓ to the brainstem and spinal cord', 880, 470, '#8f2a18', 'end')
           + tag('a giant pyramidal neuron (a Betz cell in motor cortex)', 450, 150, '#8f4a1c'))
# VI: mixed cells, feedback to thalamus
rr = _r.Random(5)
cells6 = ''
for k in range(14):
    x, y = rr.uniform(60, 840), rr.uniform(80, 430)
    cells6 += (f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="14" ry="30" fill="#c9a0c9" stroke="#8a5f8a" stroke-width="3" transform="rotate({rr.uniform(-25, 25):.0f} {x:.0f} {y:.0f})"/>' if k % 2 else bigpyr(int(x), int(y), .55, '#c9a0c9', '#8a5f8a', int(y) - 60))
Z['LVI'] = (f'<rect width="900" height="540" fill="{COL[5]}"/>' + cells6
            + '<path d="M450 250 C440 380 400 450 380 600" stroke="#6b3f6b" stroke-width="6" fill="none"/>' + mover('M450 250 C440 380 400 450 380 600', 2.4, 0, '#f0d0f0', 11, '#6b3f6b')
            + bigpyr(450, 250, 1, '#c9a0c9', '#8a5f8a')
            + tag('many shapes: spindles, small pyramids and more', 450, 105) + tag('feedback back to the thalamus ↓', 880, 470, '#6b3f6b', 'end'))
# white matter: myelinated axons, saltatory dots
wm = '<rect width="900" height="540" fill="#eef0f3"/>'
for i, x in enumerate(range(90, 860, 110)):
    wm += f'<path d="M{x} -20 V560" stroke="#e0c27a" stroke-width="12"/>'
    for k in range(5):
        y0 = -10 + k * 112 + (i % 2) * 50
        wm += f'<rect x="{x - 15}" y="{y0}" width="30" height="96" rx="15" fill="#efe9fb" stroke="#9a88c6" stroke-width="3"/>'
    nodes = ';'.join(str(-10 + k * 112 + (i % 2) * 50 - 8) for k in range(1, 6))
    wm += (f'<circle cx="{x}" r="10" fill="#ffcf3f" stroke="#e4572e" stroke-width="2"><animate attributeName="cy" dur="1.6s" begin="-{i * .2:.1f}s" repeatCount="indefinite" calcMode="discrete" values="{nodes}"/></circle>')
Z['wm'] = wm + '<rect x="230" y="80" width="440" height="44" rx="22" fill="#fff" opacity=".92"/>' + tag('myelinated axons: signals jump node to node', 450, 110)

LAYER_ORDER = ['LI', 'LII', 'LIII', 'LIV', 'LV', 'LVI', 'wm']
NAMES = {('L' + n): f'Layer {n} · {nm}' for n, nm, *_ in L}
NAMES['wm'] = 'White matter'

def minimap(k):
    o = '<g transform="translate(796 70)"><rect x="-6" y="-6" width="84" height="190" rx="10" fill="#fff" opacity=".92" stroke="#cfc9bd"/>'
    for i, key in enumerate(LAYER_ORDER):
        a, b = BANDS[key]; y0, h = (a - 30) * 170 / 510, (b - a) * 170 / 510
        o += f'<rect x="0" y="{y0:.1f}" width="72" height="{h:.1f}" fill="{(COL + ["#eef0f3"])[i]}" stroke="{"#e4572e" if key == k else "#e2dccd"}" stroke-width="{3 if key == k else 1}"/>'
    return o + '<text x="36" y="-14" text-anchor="middle" font-family="Patrick Hand, cursive" font-size="16" fill="#8a8579">you are here</text></g>'

MEET_AFTER = ('<div class="zoom" id="zoom" aria-live="polite">'
              + ''.join(f'<svg class="zs" data-k="{k}" viewBox="0 0 900 540" role="img" aria-label="Close-up of {NAMES[k]}">{Z[k]}{minimap(k)}</svg>' for k in LAYER_ORDER)
              + '<div class="zbar"><span class="zname" id="zname"></span><span class="zmag" id="zmag"></span></div>'
              + '<div class="zctl"><button type="button" class="zb" id="zOut">‹ zoom out</button><button type="button" class="zb" id="zUp">↑ layer above</button><button type="button" class="zb go" id="zDown">deeper ↓</button></div>'
              + '</div>')

ZCSS = """
  .zoom{position:absolute;inset:0;border-radius:14px;overflow:hidden;opacity:0;pointer-events:none;transition:opacity .45s ease;border:1.5px solid var(--line)}
  .zoom.on{opacity:1;pointer-events:auto}
  .zoom .zs{position:absolute;inset:0;width:100%;height:100%;display:none}
  .zoom .zs.on{display:block}
  .zbar{position:absolute;left:12px;top:10px;display:flex;gap:8px;align-items:center}
  .zname{font-family:var(--hand);font-size:clamp(20px,2.2vw,28px);background:rgba(255,255,255,.92);border-radius:999px;padding:2px 14px;color:var(--acc)}
  .zmag{font:700 12px/1 var(--sans);letter-spacing:.08em;background:var(--ink);color:#fff;border-radius:999px;padding:6px 9px}
  .zctl{position:absolute;left:12px;bottom:10px;display:flex;gap:6px;flex-wrap:wrap}
  .zb{font:600 13.5px/1 var(--sans);background:rgba(255,255,255,.95);border:1.5px solid #bdb7aa;border-radius:999px;padding:8px 13px;cursor:pointer;color:var(--ink)}
  .zb:hover{border-color:var(--ink)}
  .zb.go{background:var(--acc);border-color:var(--acc);color:#fff}
  .zb:disabled{opacity:.35;cursor:default}
  #meetSvg .part{transition:opacity .3s}
"""

ZJS = """
const ORDER = %s, BANDS = %s;
const zoomEl = $('zoom'), svgs = [...zoomEl.querySelectorAll('.zs')];
let zk = null, raf = 0;
const VB0 = [0, 0, 900, 540];
const setVB = v => meet.setAttribute('viewBox', v.map(n => n.toFixed(1)).join(' '));
function vbFor(k){ const [a, b] = BANDS[k]; const h = Math.max(70, b - a) * 1.25, w = h * 900 / 540, cy = (a + b) / 2; return [300 - w / 2, cy - h / 2, w, h]; }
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
    $('zname').textContent = PARTS.find(p => p.k === k).name; $('zmag').textContent = 'CLOSE-UP';
    zoomEl.classList.add('on'); const i = ORDER.indexOf(k); $('zUp').disabled = i === 0; $('zDown').disabled = i === ORDER.length - 1; };
  if (fromZoom){ zoomEl.classList.remove('on'); setVB(vbFor(k)); setTimeout(show, 220); }
  else { setVB(VB0); tween(vbFor(k), 750, show); }
}
function zoomOut(){ zoomEl.classList.remove('on'); const k = zk; zk = null; if (k) { setVB(vbFor(k)); tween(VB0, 650); } }
const basePick = pick;
pick = function(k){ basePick(k); if (k in BANDS) zoomIn(k); };
$('zOut').onclick = zoomOut;
$('zUp').onclick = () => { const i = ORDER.indexOf(zk); if (i > 0) pick(ORDER[i - 1]); };
$('zDown').onclick = () => { const i = ORDER.indexOf(zk); if (i < ORDER.length - 1) pick(ORDER[i + 1]); };
document.addEventListener('keydown', e => {
  if (zk === null || e.target.closest('input,textarea')) return;
  if (e.key === 'ArrowDown' || e.key === 'ArrowRight'){ e.preventDefault(); $('zDown').click(); }
  if (e.key === 'ArrowUp' || e.key === 'ArrowLeft'){ e.preventDefault(); $('zUp').click(); }
  if (e.key === 'Escape') zoomOut();
});
$('pHint').textContent = 'Click a layer to zoom in. Use the arrow keys to move up and down.';
const hk = location.hash.slice(1); if (hk in BANDS) setTimeout(() => pick(hk), 300);
""" % (json.dumps(LAYER_ORDER), json.dumps(BANDS))

CELL.update(meet_after=MEET_AFTER, extra_css=ZCSS, extra_js=ZJS)
