O, OD = '#b9a6dc', '#6d58a3'      # oligodendrocyte
AX, AXD = '#f3d58a', '#b9892b'    # axon
MY = '#efe9fb'                    # myelin

AXY = [300, 370, 440, 505]


def axons():
    return ''.join(f'<rect x="-10" y="{y - 9}" width="920" height="18" rx="9" fill="{AX}" stroke="{AXD}" stroke-width="3"/>' for y in AXY)


def sheath(x, y, w=150, other=False):
    s = f'<rect x="{x}" y="{y - 20}" width="{w}" height="40" rx="20" fill="{'#f6f3fb' if other else MY}" stroke="{'#c9bfe0' if other else OD}" stroke-width="{3 if other else 4}"/>'
    for k in range(1, 4):
        s += f'<path d="M{x + 14} {y - 20 + k * 10} H{x + w - 14}" stroke="#d6cbee" stroke-width="2"/>'
    return s


OFF = [-40, 30, -100, -10]
SHEATHS = [(OFF[i] + k * 164, i) for i in range(4) for k in range(7)]
MINE = [(OFF[0] + 2 * 164, 0), (OFF[1] + 1 * 164, 1), (OFF[1] + 3 * 164, 1), (OFF[2] + 3 * 164, 2), (OFF[2] + 5 * 164, 2), (OFF[3] + 2 * 164, 3)]  # wrapped by this cell
CX, CY = 450, 120

MEET = f'''
<g class="part" data-p="axon"><g class="ink" filter="url(#rough)">{axons()}</g></g>
<g class="part" data-p="myelin"><g class="ink" filter="url(#rough)">{''.join(sheath(x, AXY[i], 150, (x, i) not in MINE) for x, i in SHEATHS)}</g></g>
<g class="part" data-p="process"><g class="ink" filter="url(#rough)">
  {''.join(f'<path d="M{CX} {CY} Q{(CX + x + 75) / 2 + (x - CX) * .1:.0f} {(CY + AXY[i]) / 2 - 30:.0f} {x + 75} {AXY[i] - 20}" stroke="{OD}" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M{CX} {CY} Q{(CX + x + 75) / 2 + (x - CX) * .1:.0f} {(CY + AXY[i]) / 2 - 30:.0f} {x + 75} {AXY[i] - 20}" stroke="{O}" stroke-width="5" fill="none" stroke-linecap="round"/>' for x, i in MINE)}
</g></g>
<g class="part" data-p="soma"><g class="ink" filter="url(#rough)">
  <circle cx="{CX}" cy="{CY}" r="40" fill="{O}" stroke="{OD}" stroke-width="5"/><ellipse cx="{CX + 3}" cy="{CY + 2}" rx="18" ry="15" fill="#9a85c9" stroke="{OD}" stroke-width="3"/>
</g></g>
<g class="part" data-p="node"><g class="ink">
  <circle cx="{OFF[1] + 2 * 164 - 7}" cy="{AXY[1]}" r="20" fill="none" stroke="#e4572e" stroke-width="3" stroke-dasharray="5 5"/>
</g></g>
<g class="part" data-p="soma"><path class="lead" d="M495 105 L560 70"/><text class="lbl" x="565" y="66">cell body</text></g>
<g class="part" data-p="process"><path class="lead" d="M330 200 L250 160"/><text class="lbl" x="150" y="155">processes</text></g>
<g class="part" data-p="myelin"><path class="lead" d="M{OFF[3] + 2 * 164 + 110} 486 L{OFF[3] + 2 * 164 + 150} 472"/><text class="lbl" x="{OFF[3] + 2 * 164 + 154}" y="477">myelin sheath</text></g>
<g class="part" data-p="node"><path class="lead" d="M{OFF[1] + 2 * 164 - 7} 352 L{150} 342"/><text class="lbl" x="20" y="343">node of Ranvier</text></g>
<g class="part" data-p="axon"><path class="lead" d="M880 505 L860 532"/><text class="lbl" x="800" y="535">axons</text></g>
'''

# race: myelinated (top) hops node to node; unmyelinated (bottom) crawls
D = 8
NODES = [60, 240, 420, 600, 780]
hop_x = ';'.join(str(x) for x in NODES + [NODES[-1]])
hop_t = ';'.join(f'{t:.3f}' for t in [0, .1, .2, .3, .4, 1])
DOES = f'''
<text class="lbl" x="40" y="40">myelinated axon (with oligodendrocyte myelin)</text>
<text class="lbl" x="40" y="320">unmyelinated axon</text>
<g filter="url(#rough)">
  <rect x="20" y="141" width="860" height="18" rx="9" fill="{AX}" stroke="{AXD}" stroke-width="3"/>
  {''.join(sheath(NODES[i] + 22, 150, 136) for i in range(4))}
  <rect x="20" y="401" width="860" height="18" rx="9" fill="{AX}" stroke="{AXD}" stroke-width="3"/>
</g>
{''.join(f'<circle cx="{x}" cy="150" r="7" fill="#e4572e" opacity=".5"/>' for x in NODES)}
<g>
  <circle cy="150" r="16" fill="#ffcf3f" stroke="#e4572e" stroke-width="3">
    <animate attributeName="cx" dur="{D}s" repeatCount="indefinite" calcMode="discrete" keyTimes="{hop_t}" values="{hop_x}"/></circle>
  <circle cy="150" r="16" fill="none" stroke="#ffcf3f" stroke-width="4">
    <animate attributeName="cx" dur="{D}s" repeatCount="indefinite" calcMode="discrete" keyTimes="{hop_t}" values="{hop_x}"/>
    <animate attributeName="r" dur=".8s" repeatCount="indefinite" values="16;34"/><animate attributeName="opacity" dur=".8s" repeatCount="indefinite" values="1;0"/></circle>
</g>
<path d="M60 118 Q150 88 240 118" stroke="#e4572e" stroke-width="3" fill="none" stroke-dasharray="6 6" marker-end="url(#arr)"/>
<text class="lbl" x="150" y="90" text-anchor="middle" font-size="20">jump!</text>
<g>
  <rect x="20" y="398" height="24" rx="12" fill="#ffcf3f" opacity=".75"><animate attributeName="width" dur="{D}s" repeatCount="indefinite" keyTimes="0;1" values="0;380"/></rect>
  <circle cy="410" r="14" fill="#ffcf3f" stroke="#e4572e" stroke-width="3"><animate attributeName="cx" dur="{D}s" repeatCount="indefinite" keyTimes="0;1" values="30;400"/></circle>
</g>
<text class="lbl" x="450" y="250" text-anchor="middle" font-size="22" fill="#6b6f76">fast: up to about 120 meters per second</text>
<text class="lbl" x="450" y="490" text-anchor="middle" font-size="22" fill="#6b6f76">slow: often 1 to 2 meters per second</text>
'''


def axon_pair(ms=False):
    s = f'<rect x="10" y="141" width="420" height="18" rx="9" fill="{AX}" stroke="{AXD}" stroke-width="3"/>'
    for i, x in enumerate((30, 175, 320)):
        if ms and i == 1:
            s += f'<rect x="{x}" y="130" width="100" height="40" rx="20" fill="#f5d6d0" stroke="#c4473a" stroke-width="3" stroke-dasharray="7 6"/>'
            s += '<text x="225" y="210" text-anchor="middle" font-family="Patrick Hand, cursive" font-size="22" fill="#a33a2e">myelin damaged</text>'
        else:
            s += sheath(x, 150, 100)
    s += '<circle cx="40" cy="150" r="12" fill="#ffcf3f" stroke="#e4572e" stroke-width="3"/>'
    if ms:
        s += '<path d="M150 90 l20 20 m0 -20 l-20 20" stroke="#c4473a" stroke-width="5" stroke-linecap="round"/><text x="160" y="80" text-anchor="middle" font-family="Patrick Hand, cursive" font-size="20" fill="#a33a2e">signal stalls</text>'
    else:
        s += '<path d="M60 105 Q160 70 265 105" stroke="#e4572e" stroke-width="3" fill="none" stroke-dasharray="6 6" marker-end="url(#arr)"/>'
    return f'<g filter="url(#rough)">{s}</g>'


CELL = dict(
    slug='oligodendrocytes', title='Oligodendrocytes', acc='#6d58a3',
    desc='Glial cells that wrap myelin around axons in the brain and spinal cord. See how one cell insulates many axons and why myelin makes signals jump.',
    intro='Oligodendrocytes are the <b>glial cells that make myelin</b> in the brain and spinal cord (the central nervous system). Each one reaches out several arms and wraps a fatty sheath around pieces of <b>many different axons</b>, which lets signals travel much faster.',
    meet=MEET,
    parts=[
        dict(k='soma', name='Cell body', text='Small and round, with only a few branches. <i>Oligo</i> means few, and <i>dendro</i> means tree: a "few-branched" cell.'),
        dict(k='process', name='Processes', text='Each arm travels to a different axon. (The paler sheaths in the drawing belong to other oligodendrocytes.) One oligodendrocyte can wrap segments of dozens of axons at once (up to about 50).'),
        dict(k='myelin', name='Myelin sheath', text='The end of each arm flattens and wraps around the axon many times, like tape around a pencil. These fatty layers insulate the axon. Myelin is what makes <b>white matter</b> look white.'),
        dict(k='node', name='Node of Ranvier', text='Small bare gaps between sheaths. Sodium channels cluster here, so the action potential is regenerated at each node and seems to jump from gap to gap.'),
        dict(k='axon', name='Axons', text='The long output wires of neurons. In the brain and spinal cord, oligodendrocytes insulate them. In the rest of the body, <a href="../schwann-cells/">Schwann cells</a> do the same job.'),
    ],
    does=DOES, dur=D, does_title='Myelin makes signals jump',
    steps=[
        dict(t=0, text='Both axons fire an action potential at the same moment.'),
        dict(t=1.6, text='On the myelinated axon, the signal is regenerated only at the <b>nodes of Ranvier</b>, so it <b>jumps</b> from node to node. This is called <b>saltatory conduction</b>.'),
        dict(t=3.4, text='The myelinated signal reaches the end while the unmyelinated one has crawled less than halfway. Myelin can make signals up to about 100 times faster.'),
    ],
    wrong=dict(name='multiple sclerosis', a=axon_pair(), a_cap='Healthy myelin', b=axon_pair(True), b_cap='Multiple sclerosis',
               text='In <b>multiple sclerosis (MS)</b>, the immune system attacks myelin in the brain and spinal cord and damages the oligodendrocytes that make it. Signals slow down or stall where myelin is lost. Depending on which axons are hit, people can have vision problems, numbness, weakness, or trouble with balance. MS affects only central myelin, so the nerves in the arms and legs (wrapped by Schwann cells) are spared.'),
    quiz=[
        dict(q='How many axons can a single oligodendrocyte wrap with myelin?', opts=['Only one', 'Many, up to about 50', 'None, it only feeds axons', 'Exactly two'], a=1,
             why='Each of its arms wraps a segment of a different axon. (A Schwann cell, by contrast, wraps just one.)'),
        dict(q='Why does a signal travel faster on a myelinated axon?', opts=['Myelin adds more sodium', 'The signal jumps between nodes of Ranvier', 'Myelin makes the axon shorter', 'Myelin releases neurotransmitter'], a=1,
             why='Myelin insulates the axon, so the action potential only needs to be regenerated at the nodes (saltatory conduction).'),
    ],
    related=[('glial-cells', 'All glial cells'), ('schwann-cells', 'Schwann cells'), ('astrocytes', 'Astrocytes'), ('saltatory-conduction', 'Saltatory conduction sim')],
)
