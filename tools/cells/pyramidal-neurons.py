P, PD = '#f0a86a', '#b5622a'
LAYERS = [('I', 30, 80), ('II', 80, 130), ('III', 130, 230), ('IV', 230, 290), ('V', 290, 400), ('VI', 400, 470)]
SX, SY = 450, 340   # soma (layer V)


def layers():
    o = ''
    for i, (nm, a, b) in enumerate(LAYERS):
        o += f'<rect x="0" y="{a}" width="900" height="{b - a}" fill="{"#fbf6ee" if i % 2 else "#f6efe2"}"/>'
        o += f'<text x="868" y="{(a + b) / 2 + 7}" text-anchor="middle" font-family="Patrick Hand, cursive" font-size="22" fill="#a89a80">{nm}</text>'
    o += '<rect x="0" y="470" width="900" height="80" fill="#eef0f3"/><text x="868" y="512" text-anchor="middle" font-family="Patrick Hand, cursive" font-size="18" fill="#8d96a3">white</text>'
    o += '<rect x="0" y="0" width="900" height="30" fill="#e7eef7"/><text x="20" y="22" font-family="Patrick Hand, cursive" font-size="18" fill="#7d8fa8">brain surface</text>'
    return o


def spines(pts, n=10):
    o = ''
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        for k in range(n):
            t = (k + .5) / n
            x, y = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
            d = 1 if k % 2 else -1
            o += f'<path d="M{x:.0f} {y:.0f} l{d * 9} -3" stroke="{PD}" stroke-width="2.5"/><circle cx="{x + d * 11:.0f}" cy="{y - 4:.0f}" r="3.2" fill="{PD}"/>'
    return o


APICAL = [(SX, SY - 28), (SX + 6, 220), (SX - 4, 120), (SX + 2, 60)]
TUFT = ''.join(f'<path d="M{SX + 2} 60 q{dx * .4} -10 {dx} {dy}" stroke="{PD}" stroke-width="5" fill="none" stroke-linecap="round"/>' for dx, dy in ((-90, -14), (-40, -26), (50, -24), (100, -10), (-130, 10), (140, 12)))
BASAL = ''.join(f'<path d="M{SX + bx} {SY + 14} q{dx * .5} {dy * .2} {dx} {dy}" stroke="{PD}" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M{SX + bx + dx * .7:.0f} {SY + 14 + dy * .6:.0f} l{dx * .3:.0f} {abs(dy) * .4 + 12:.0f}" stroke="{PD}" stroke-width="3.5" stroke-linecap="round"/>'
                for bx, dx, dy in ((-18, -150, 30), (-14, -110, 70), (18, 150, 30), (14, 110, 75), (-6, -60, 95)))
SOMA = f'<path d="M{SX - 30} {SY + 20} L{SX} {SY - 34} L{SX + 30} {SY + 20} Q{SX} {SY + 30} {SX - 30} {SY + 20} Z" fill="{P}" stroke="{PD}" stroke-width="4.5" stroke-linejoin="round"/><circle cx="{SX}" cy="{SY + 2}" r="10" fill="#d98a4f"/>'
AXON = f'<path d="M{SX} {SY + 26} C{SX + 4} 420 {SX - 6} 470 {SX + 4} 550" stroke="#8a5a2a" stroke-width="5" fill="none"/><path d="M{SX + 1} 420 q40 10 70 40" stroke="#8a5a2a" stroke-width="3" fill="none"/>'
APATH = 'M' + ' L'.join(f'{x} {y}' for x, y in APICAL)

MEET = f'''
{layers()}
<g class="part" data-p="apical"><g class="ink" filter="url(#rough)"><path d="{APATH}" stroke="{PD}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g></g>
<g class="part" data-p="tuft"><g class="ink" filter="url(#rough)">{TUFT}</g></g>
<g class="part" data-p="basal"><g class="ink" filter="url(#rough)">{BASAL}</g></g>
<g class="part" data-p="spines"><g class="ink">{spines(APICAL[:3], 7)}</g></g>
<g class="part" data-p="axon"><g class="ink" filter="url(#rough)">{AXON}</g></g>
<g class="part" data-p="soma"><g class="ink" filter="url(#rough)">{SOMA}</g></g>
<g class="part" data-p="soma"><path class="lead" d="M{SX + 32} {SY} L{SX + 120} {SY - 30}"/><text class="lbl" x="{SX + 124}" y="{SY - 32}">triangle-shaped cell body</text></g>
<g class="part" data-p="apical"><path class="lead" d="M{SX + 10} 180 L{SX + 90} 170"/><text class="lbl" x="{SX + 94}" y="176">apical dendrite</text></g>
<g class="part" data-p="tuft"><path class="lead" d="M{SX + 120} 50 L{SX + 170} 64"/><text class="lbl" x="{SX + 174}" y="72">tuft</text></g>
<g class="part" data-p="spines"><path class="lead" d="M{SX - 14} 250 L{SX - 120} 240"/><text class="lbl" x="{SX - 240}" y="246">dendritic spines</text></g>
<g class="part" data-p="basal"><path class="lead" d="M{SX - 150} {SY + 48} L{SX - 230} {SY + 80}"/><text class="lbl" x="{SX - 380}" y="{SY + 100}">basal dendrites</text></g>
<g class="part" data-p="axon"><path class="lead" d="M{SX + 8} 500 L{SX + 90} 515"/><text class="lbl" x="{SX + 94}" y="522">axon (to far-away targets)</text></g>
'''

D = 10
def k(*tv):
    return ';'.join(f'{t / D:.4f}' for t, _ in tv), ';'.join(str(v) for _, v in tv)

inputs = ''
for i, (x, y, t0) in enumerate(((SX - 8, 120, .3), (SX + 10, 190, .8), (SX - 120, SY + 40, 1.2), (SX + 120, SY + 40, 1.6), (SX - 70, 60, 2.0), (SX + 4, 250, 2.3))):
    kk, vv = k((0, 0), (t0, 0), (t0 + .15, 1), (t0 + .9, 0), (D, 0))
    inputs += (f'<circle cx="{x}" cy="{y}" r="16" fill="#ffd34d" opacity="0" stroke="#e4572e" stroke-width="2"><animate attributeName="opacity" dur="{D}s" repeatCount="indefinite" keyTimes="{kk}" values="{vv}"/></circle>')
    km = ';'.join(f'{t / D:.4f}' for t in (0, t0 + .2, 4.2, D))
    kv, vv2 = k((0, 0), (t0 + .2, 0), (t0 + .3, 1), (4.1, 1), (4.3, 0), (D, 0))
    inputs += (f'<circle r="7" fill="#f2b705" opacity="0"><animate attributeName="opacity" dur="{D}s" repeatCount="indefinite" keyTimes="{kv}" values="{vv2}"/>'
               f'<animateMotion dur="{D}s" repeatCount="indefinite" keyTimes="{km}" keyPoints="0;0;1;1" path="M{x} {y} L{SX} {SY}"/></circle>')
k_fire, v_fire = k((0, 0), (4.4, 0), (4.6, 1), (5.4, 0), (D, 0))
k_ap, v_ap = k((0, 0), (4.6, 0), (4.7, 1), (8, 1), (8.3, 0), (D, 0))
DOES = f'''
{layers()}
<g filter="url(#rough)"><path d="{APATH}" stroke="{PD}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>{TUFT}{BASAL}{AXON}{SOMA}</g>
{inputs}
<circle cx="{SX}" cy="{SY}" r="40" fill="none" stroke="#e4572e" stroke-width="6" opacity="0"><animate attributeName="opacity" dur="{D}s" repeatCount="indefinite" keyTimes="{k_fire}" values="{v_fire}"/><animate attributeName="r" dur="{D}s" repeatCount="indefinite" keyTimes="{k_fire}" values="30;30;40;80;30"/></circle>
<circle r="12" fill="#e4572e" opacity="0"><animate attributeName="opacity" dur="{D}s" repeatCount="indefinite" keyTimes="{k_ap}" values="{v_ap}"/>
  <animateMotion dur="{D}s" repeatCount="indefinite" keyTimes="0;{4.7 / D:.4f};{8 / D:.4f};1" keyPoints="0;0;1;1" path="M{SX} {SY + 26} C{SX + 4} 420 {SX - 6} 470 {SX + 4} 550"/></circle>
<g font-family="Patrick Hand, cursive" font-size="19" fill="#555"><circle cx="40" cy="60" r="8" fill="#ffd34d" stroke="#e4572e" stroke-width="2"/><text x="56" y="66">input at a synapse</text>
  <circle cx="40" cy="90" r="8" fill="#e4572e"/><text x="56" y="96">action potential</text></g>
'''


def pyr(sick=False):
    c, d = ('#e9c9a8', '#a07a5a') if sick else (P, PD)
    o = f'<path d="M220 200 L220 40" stroke="{d}" stroke-width="7" {"stroke-dasharray=\"10 9\"" if sick else ""} stroke-linecap="round"/>'
    o += ''.join(f'<path d="M220 50 l{dx} {dy}" stroke="{d}" stroke-width="4" stroke-linecap="round"/>' for dx, dy in ((-50, -16), (50, -16), (-30, -30), (30, -30)))
    o += ''.join(f'<path d="M220 222 l{dx} {dy}" stroke="{d}" stroke-width="5" stroke-linecap="round"/>' for dx, dy in ((-80, 20), (80, 20), (-50, 45), (50, 45)))
    s = .7 if sick else 1
    o += f'<path d="M{220 - 26 * s} {222 + 4} L220 {222 - 46 * s} L{220 + 26 * s} {222 + 4} Z" fill="{c}" stroke="{d}" stroke-width="4"/>'
    if sick:
        o += f'<path d="M220 232 v20 m0 12 v14 m0 12 v10" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
        o += '<text x="330" y="120" font-family="Patrick Hand, cursive" font-size="20" fill="#a33a2e" text-anchor="middle">shrinking,</text><text x="330" y="144" font-family="Patrick Hand, cursive" font-size="20" fill="#a33a2e" text-anchor="middle">losing its axon</text>'
    else:
        o += f'<path d="M220 232 V300" stroke="#8a5a2a" stroke-width="5"/><text x="300" y="290" font-family="Patrick Hand, cursive" font-size="20" fill="#555">to spinal cord</text>'
    return f'<g filter="url(#rough)">{o}</g>'


CELL = dict(
    slug='pyramidal-neurons', title='Pyramidal Neurons', acc='#b5622a',
    desc='The main excitatory neurons of the cerebral cortex and hippocampus: a triangle-shaped cell body, a long apical dendrite, and an axon that reaches far away.',
    intro='Pyramidal neurons are the <b>main excitatory neurons of the cerebral cortex</b> and hippocampus. They are named for their <b>pyramid-shaped cell body</b>. Their long axons carry the cortex’s output to other brain areas and down the spinal cord, and they use the neurotransmitter <b>glutamate</b>.',
    meet=MEET,
    parts=[
        dict(k='soma', name='Cell body', text='Shaped like a triangle or pyramid, with the point facing the brain surface. The biggest ones, called Betz cells, live in layer V of the motor cortex.'),
        dict(k='apical', name='Apical dendrite', text='One thick dendrite climbs straight up toward the brain surface, crossing several cortical layers and collecting input along the way.'),
        dict(k='tuft', name='Tuft', text='At the top, the apical dendrite branches into a tuft in layer I, where it gets input from other cortical areas.'),
        dict(k='basal', name='Basal dendrites', text='Several shorter dendrites spread sideways from the base of the cell body, gathering input from nearby neurons.'),
        dict(k='spines', name='Dendritic spines', text='Thousands of tiny bumps cover the dendrites. Each spine usually hosts one excitatory synapse. Spines grow and shrink with learning (see the <a href="../ltp/">LTP sim</a>).'),
        dict(k='axon', name='Axon', text='Leaves from the base of the cell and heads down into the white matter. It can travel to the other hemisphere, deep brain areas, or all the way down the spinal cord.'),
    ],
    does=DOES, dur=D, does_title='Adding up inputs, then firing',
    steps=[
        dict(t=0, text='Inputs arrive at <b>synapses on the spines</b>, on both the apical and basal dendrites.'),
        dict(t=2.4, text='Each input makes a small electrical change that flows toward the <b>cell body</b>, where they add up.'),
        dict(t=4.5, text='If the total reaches threshold, the neuron <b>fires an action potential</b>.'),
        dict(t=5.4, text='The action potential races down the <b>axon</b> to targets far away, releasing glutamate.'),
    ],
    wrong=dict(name='ALS', a=pyr(), a_cap='Healthy motor cortex neuron', b=pyr(True), b_cap='ALS',
               text='In <b>amyotrophic lateral sclerosis (ALS)</b>, motor neurons die. That includes the large pyramidal neurons in the motor cortex (upper motor neurons) whose axons run down the spinal cord, as well as the motor neurons in the spinal cord that connect to muscles. As these cells are lost, the brain’s commands can no longer reach the muscles, leading to weakness and paralysis.'),
    quiz=[
        dict(q='Which part of a pyramidal neuron climbs up toward the surface of the brain?', opts=['The axon', 'The apical dendrite', 'The myelin', 'The basal dendrites'], a=1,
             why='The apical dendrite rises toward the surface and ends in a tuft in layer I.'),
        dict(q='Which neurotransmitter do pyramidal neurons release?', opts=['GABA', 'Glutamate', 'Dopamine', 'Acetylcholine'], a=1,
             why='Pyramidal neurons are excitatory and release glutamate.'),
    ],
    related=[('neuron-types', 'Types of neurons'), ('glial-cells', 'All glial cells'), ('ltp', 'LTP sim')],
)
