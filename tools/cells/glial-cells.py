from math import cos, sin, pi


def star(cx, cy, s, col, ink, n=9, seed=0):
    o = ''
    for i in range(n):
        a = i / n * 2 * pi + seed
        ln = (40 + (i * 13) % 22) * s
        o += f'<path d="M{cx} {cy} Q{cx + cos(a + .4) * ln * .6:.0f} {cy + sin(a + .4) * ln * .6:.0f} {cx + cos(a) * ln:.0f} {cy + sin(a) * ln:.0f}" stroke="{ink}" stroke-width="{4 * s:.1f}" fill="none" stroke-linecap="round"/>'
    return o + f'<circle cx="{cx}" cy="{cy}" r="{12 * s:.0f}" fill="{col}" stroke="{ink}" stroke-width="3"/>'


# --- CNS scene (left 0..620), PNS box (right)
VENT = ('<rect x="0" y="0" width="620" height="70" fill="#dcefff"/>'
        + ''.join(f'<rect x="{x}" y="70" width="58" height="46" rx="7" fill="#9fc3e6" stroke="#4f7fae" stroke-width="3"/>'
                  + ''.join(f'<path d="M{x + 10 + j * 12} 70 q-3 -12 2 -22" stroke="#4f7fae" stroke-width="2.5" fill="none"/>' for j in range(4))
                  for x in range(6, 620, 62)))
NEURON = ('<path d="M300 300 l-60 -50 M300 300 l-70 10 M300 300 l-40 60 M300 300 l30 -70" stroke="#b9892b" stroke-width="7" stroke-linecap="round"/>'
          '<path d="M300 300 H640" stroke="#b9892b" stroke-width="9"/>'
          '<path d="M276 318 L300 270 L324 318 Z" fill="#f0c45a" stroke="#b9892b" stroke-width="4"/>')
OLIGO = (''.join(f'<rect x="{x}" y="285" width="80" height="30" rx="15" fill="#efe9fb" stroke="#6d58a3" stroke-width="3.5"/>' for x in (350, 445, 540))
         + '<path d="M470 200 Q430 240 390 285 M470 200 L485 285 M470 200 Q540 230 580 285 M470 200 Q520 170 600 190" stroke="#6d58a3" stroke-width="5" fill="none" stroke-linecap="round"/>'
         '<circle cx="470" cy="200" r="22" fill="#b9a6dc" stroke="#6d58a3" stroke-width="4"/>')
VESSEL = ('<rect x="20" y="150" width="60" height="390" rx="8" fill="#f3c9c6" stroke="#c9827f" stroke-width="3"/>'
          + ''.join(f'<ellipse cx="50" cy="{y}" rx="12" ry="9" fill="#d9434f"/>' for y in (190, 260, 330, 400, 470)))
ASTRO = (star(160, 400, 1.1, '#9ccbb3', '#4f8f74')
         + '<path d="M160 400 Q120 360 84 330 M160 400 Q120 440 84 470" stroke="#4f8f74" stroke-width="6" fill="none" stroke-linecap="round"/>'
         '<path d="M84 305 q12 25 0 50 M84 445 q12 25 0 50" stroke="#4f8f74" stroke-width="8" fill="none" stroke-linecap="round"/>'
         '<path d="M160 400 Q220 350 270 318" stroke="#4f8f74" stroke-width="5" fill="none" stroke-linecap="round"/>')
MICRO = ''.join(f'<path d="M420 450 q{cos(a) * 30:.0f} {sin(a) * 30:.0f} {cos(a + .3) * 62:.0f} {sin(a + .3) * 52:.0f}" stroke="#a3506a" stroke-width="3.5" fill="none" stroke-linecap="round"/>' for a in [i * .9 for i in range(7)]) + '<ellipse cx="420" cy="450" rx="18" ry="12" fill="#e6a3b4" stroke="#a3506a" stroke-width="3"/>'
PNS = ('<rect x="650" y="120" width="235" height="400" rx="14" fill="#fff7ef" stroke="#d9c3a6" stroke-width="2.5" stroke-dasharray="8 6"/>'
       '<path d="M660 230 H875" stroke="#b9892b" stroke-width="8"/>'
       + ''.join(f'<rect x="{x}" y="208" width="58" height="44" rx="22" fill="#fdf0e6" stroke="#b8683d" stroke-width="3.5"/><ellipse cx="{x + 29}" cy="206" rx="14" ry="7" fill="#f2b48c" stroke="#b8683d" stroke-width="2"/>' for x in (668, 738, 808))
       + '<circle cx="768" cy="410" r="38" fill="#f0c45a" stroke="#b9892b" stroke-width="4"/>'
       + ''.join(f'<circle cx="{768 + cos(a) * 52:.0f}" cy="{410 + sin(a) * 52:.0f}" r="13" fill="#d7c7a5" stroke="#8f7a52" stroke-width="2.5"/>' for a in [i * 2 * pi / 9 for i in range(9)]))

MEET = f'''
<g class="part" data-p="ependymal"><g class="ink" filter="url(#rough)">{VENT}</g></g>
<g class="part" data-p="neuron"><g class="ink" filter="url(#rough)">{VESSEL}{NEURON}</g></g>
<g class="part" data-p="oligo"><g class="ink" filter="url(#rough)">{OLIGO}</g></g>
<g class="part" data-p="astro"><g class="ink" filter="url(#rough)">{ASTRO}</g></g>
<g class="part" data-p="micro"><g class="ink" filter="url(#rough)">{MICRO}</g></g>
<g class="part" data-p="schwann"><g class="ink" filter="url(#rough)">{PNS}</g></g>
<text x="310" y="150" text-anchor="middle" font-family="Patrick Hand, cursive" font-size="22" fill="#8a8579">Brain and spinal cord (CNS)</text>
<text x="767" y="150" text-anchor="middle" font-family="Patrick Hand, cursive" font-size="21" fill="#8a8579">Body (PNS)</text>
<g class="part" data-p="ependymal"><text class="lbl" x="440" y="40">ependymal cells</text></g>
<g class="part" data-p="oligo"><path class="lead" d="M495 190 L540 165"/><text class="lbl" x="544" y="165">oligodendrocyte</text></g>
<g class="part" data-p="astro"><path class="lead" d="M190 440 L210 500"/><text class="lbl" x="160" y="522">astrocyte</text></g>
<g class="part" data-p="micro"><path class="lead" d="M450 470 L500 505"/><text class="lbl" x="504" y="515">microglia</text></g>
<g class="part" data-p="neuron"><path class="lead" d="M300 268 L300 225"/><text class="lbl" x="268" y="215">neuron</text></g>
<g class="part" data-p="schwann"><text class="lbl" x="700" y="290">Schwann cells</text><text class="lbl" x="700" y="495">satellite cells</text></g>
'''

LINK = lambda slug, t: f' <a href="../{slug}/">Open the {t} card →</a>'

CELL = dict(
    slug='glial-cells', title='Glial Cells', acc='#3d6f8e',
    desc='Meet the glia: astrocytes, oligodendrocytes, microglia, ependymal cells, Schwann cells and satellite cells. What each one does and where it lives.',
    intro='Neurons get most of the attention, but they could not work without <b>glial cells</b>. The name comes from the Greek word for glue, because scientists once thought glia simply held the brain together. Today we know they insulate axons, feed and protect neurons, clean up damage, and even help shape synapses.',
    meet=MEET,
    parts=[
        dict(k='astro', name='Astrocyte', text='Star-shaped. Wraps synapses, cleans up leftover glutamate, feeds neurons, and touches blood vessels to control blood flow.' + LINK('astrocytes', 'astrocyte')),
        dict(k='oligo', name='Oligodendrocyte', text='Wraps myelin around segments of <b>many</b> axons in the brain and spinal cord, so signals jump and travel fast.' + LINK('oligodendrocytes', 'oligodendrocyte')),
        dict(k='micro', name='Microglia', text='The brain’s immune cells. They patrol with moving branches, then round up and swallow debris.' + LINK('microglia', 'microglia')),
        dict(k='ependymal', name='Ependymal cells', text='Line the fluid-filled ventricles. Their beating cilia keep cerebrospinal fluid moving.' + LINK('ependymal-cells', 'ependymal cell')),
        dict(k='schwann', name='Schwann and satellite cells', text='Glia of the body’s nerves (PNS). <b>Schwann cells</b> wrap myelin around one segment of one axon and help cut nerves regrow. <b>Satellite cells</b> surround neuron cell bodies in ganglia and support them.' + LINK('schwann-cells', 'Schwann cell')),
        dict(k='neuron', name='Neuron (for comparison)', text='The cell that sends electrical signals. Every glial cell in this picture is there to support it. For neuron shapes, see <a href="../neuron-types/">Types of Neurons</a> and <a href="../pyramidal-neurons/">Pyramidal Neurons</a>.'),
    ],
    extra_title='Who does what?',
    extra='''<table class="cmp"><tr><th>Glial cell</th><th>Where</th><th>Main job</th></tr>
      <tr><td><a href="../astrocytes/">Astrocyte</a></td><td>CNS</td><td>Supports synapses, feeds neurons, controls blood flow, forms scars</td></tr>
      <tr><td><a href="../oligodendrocytes/">Oligodendrocyte</a></td><td>CNS</td><td>Myelin on many axons</td></tr>
      <tr><td><a href="../microglia/">Microglia</a></td><td>CNS</td><td>Immune defense and cleanup</td></tr>
      <tr><td><a href="../ependymal-cells/">Ependymal cell</a></td><td>CNS</td><td>Lines ventricles, moves CSF</td></tr>
      <tr><td><a href="../schwann-cells/">Schwann cell</a></td><td>PNS</td><td>Myelin on one axon segment, helps nerves regrow</td></tr>
      <tr><td>Satellite cell</td><td>PNS</td><td>Surrounds and supports neuron cell bodies in ganglia</td></tr></table>
      <p class="wrongtxt" style="margin-top:16px"><b>A myth to drop:</b> you may have heard that glia outnumber neurons ten to one. Careful counts show the human brain has roughly as many glial cells as neurons, about 1 to 1 overall, with the ratio varying from region to region.</p>''',
    quiz=[
        dict(q='Which glial cell makes myelin in the brain and spinal cord?', opts=['Schwann cell', 'Oligodendrocyte', 'Microglia', 'Ependymal cell'], a=1,
             why='Oligodendrocytes make central myelin. Schwann cells make myelin in the body’s nerves.'),
        dict(q='Which glial cells act as the brain’s immune system?', opts=['Astrocytes', 'Microglia', 'Satellite cells', 'Ependymal cells'], a=1,
             why='Microglia patrol the brain and swallow debris and invaders.'),
        dict(q='Roughly how many glial cells does the human brain have compared with neurons?', opts=['Ten times as many', 'About the same number', 'Half as many', 'None'], a=1,
             why='Modern counts put the overall ratio near 1 to 1. The ten-to-one figure is a myth.'),
    ],
    related=[('astrocytes', 'Astrocytes'), ('oligodendrocytes', 'Oligodendrocytes'), ('microglia', 'Microglia'), ('ependymal-cells', 'Ependymal cells'), ('schwann-cells', 'Schwann cells'), ('pyramidal-neurons', 'Pyramidal neurons')],
)
