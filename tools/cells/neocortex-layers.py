import random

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
