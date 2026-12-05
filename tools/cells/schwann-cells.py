S, SD = '#f2b48c', '#b8683d'      # Schwann cell
AX, AXD = '#f3d58a', '#b9892b'
MY = '#fdf0e6'

XS = [40, 250, 460, 670]   # Schwann cell starts along one axon (each 190 long)
Y = 300


def schwann(x, y, w=190, cut=False):
    s = f'<rect x="{x}" y="{y - 46}" width="{w}" height="92" rx="46" fill="{MY}" stroke="{SD}" stroke-width="4"/>'
    for k in range(1, 6):
        s += f'<path d="M{x + 30} {y - 46 + k * 15} H{x + w - 30}" stroke="#f1d2bd" stroke-width="2"/>'
    s += f'<ellipse cx="{x + w / 2}" cy="{y - 50}" rx="34" ry="16" fill="{S}" stroke="{SD}" stroke-width="3"/>'
    return s


MEET = f'''
<g class="part" data-p="axon"><g class="ink" filter="url(#rough)"><rect x="-10" y="{Y - 12}" width="920" height="24" rx="12" fill="{AX}" stroke="{AXD}" stroke-width="3"/></g></g>
<g class="part" data-p="cell"><g class="ink" filter="url(#rough)">{''.join(schwann(x, Y) for x in XS)}</g></g>
<g class="part" data-p="nucleus"><g class="ink" filter="url(#rough)">{''.join(f'<ellipse cx="{x + 95}" cy="{Y - 50}" rx="20" ry="9" fill="#d98a5e"/>' for x in XS)}</g></g>
<g class="part" data-p="node"><g class="ink">{''.join(f'<circle cx="{x - 10}" cy="{Y}" r="20" fill="none" stroke="#e4572e" stroke-width="3" stroke-dasharray="5 5"/>' for x in XS[1:])}</g></g>
<g class="part" data-p="spiral"><g class="ink" filter="url(#rough)">
  <circle cx="720" cy="110" r="78" fill="#fff" stroke="{SD}" stroke-width="3"/>
  <path d="M720 110 m0 -12 a12 12 0 1 1 -1 0 m1 -6 a20 20 0 1 1 -2 0 m2 -8 a30 30 0 1 1 -3 0 m3 -8 a40 40 0 1 1 -4 0 m4 -8 a50 50 0 1 1 -5 0" fill="none" stroke="{SD}" stroke-width="3"/>
  <circle cx="720" cy="110" r="11" fill="{AX}" stroke="{AXD}" stroke-width="2"/>
  <ellipse cx="770" cy="64" rx="22" ry="12" fill="{S}" stroke="{SD}" stroke-width="2" transform="rotate(35 770 64)"/>
  <path d="M640 140 L470 {Y - 50}" stroke="#bbb" stroke-width="2" stroke-dasharray="6 6"/>
</g></g>
<g class="part" data-p="cell"><path class="lead" d="M150 352 L120 420"/><text class="lbl" x="40" y="440">one Schwann cell</text></g>
<g class="part" data-p="nucleus"><path class="lead" d="M345 236 L320 180"/><text class="lbl" x="230" y="170">nucleus</text></g>
<g class="part" data-p="node"><path class="lead" d="M450 322 L480 420"/><text class="lbl" x="430" y="442">node of Ranvier</text></g>
<g class="part" data-p="axon"><path class="lead" d="M880 312 L870 400"/><text class="lbl" x="830" y="420">axon</text></g>
<g class="part" data-p="spiral"><text class="lbl" x="720" y="220" text-anchor="middle">cut across: layers of wrap</text></g>
'''

# regeneration story, 14 s
D = 14
def k(*tv):
    return ';'.join(f'{t / D:.4f}' for t, _ in tv), ';'.join(str(v) for _, v in tv)

kt_cut, v_cut = k((0, 0), (2, 0), (2.3, 1), (13.6, 1), (14, 0))
kt_deg, v_deg = k((0, 1), (3, 1), (6, .15), (13.6, .15), (14, 1))
kt_line, v_line = k((0, 0), (5.5, 0), (7, 1), (13.6, 1), (14, 0))
kt_grow, v_grow = k((0, 0), (8, 0), (13, 470), (13.6, 470), (14, 0))
YY = 280
DOES = f'''
<g filter="url(#rough)">
  <ellipse cx="80" cy="{YY}" rx="60" ry="50" fill="#f0c45a" stroke="{AXD}" stroke-width="4"/>
  <rect x="130" y="{YY - 12}" width="290" height="24" rx="12" fill="{AX}" stroke="{AXD}" stroke-width="3"/>
  {''.join(schwann(x, YY, 120) for x in (160, 300))}
  <g><animate attributeName="opacity" dur="{D}s" repeatCount="indefinite" keyTimes="{kt_deg}" values="{v_deg}"/>
    <rect x="440" y="{YY - 12}" width="440" height="24" rx="12" fill="{AX}" stroke="{AXD}" stroke-width="3"/>
    {''.join(schwann(x, YY, 120) for x in (460, 600, 740))}
  </g>
  <g opacity="0"><animate attributeName="opacity" dur="{D}s" repeatCount="indefinite" keyTimes="{kt_line}" values="{v_line}"/>
    {''.join(f'<rect x="{x}" y="{YY - 30}" width="120" height="60" rx="30" fill="{S}" stroke="{SD}" stroke-width="4"/><ellipse cx="{x + 60}" cy="{YY}" rx="18" ry="9" fill="#d98a5e"/>' for x in (460, 600, 740))}
    <path d="M440 {YY - 34} H880 M440 {YY + 34} H880" stroke="{SD}" stroke-width="3" stroke-dasharray="10 8"/>
  </g>
  <rect x="420" y="{YY - 9}" height="18" rx="9" fill="#e9b949" stroke="{AXD}" stroke-width="3" width="0">
    <animate attributeName="width" dur="{D}s" repeatCount="indefinite" keyTimes="{kt_grow}" values="{v_grow}"/></rect>
</g>
<g opacity="0"><animate attributeName="opacity" dur="{D}s" repeatCount="indefinite" keyTimes="{kt_cut}" values="{v_cut}"/>
  <path d="M420 {YY - 70} L445 {YY + 70}" stroke="#c4473a" stroke-width="6" stroke-linecap="round"/>
  <text class="lbl" x="430" y="{YY - 82}" text-anchor="middle" fill="#a33a2e">cut</text></g>
<text class="lbl" x="80" y="{YY + 85}" text-anchor="middle">cell body</text>
<text class="lbl" x="660" y="{YY + 100}" text-anchor="middle" font-size="21" fill="#6b6f76">Schwann cells line up into a guide tube</text>
<text class="lbl" x="450" y="80" text-anchor="middle" font-size="24">A nerve in your arm or leg</text>
'''


def nerve(gbs=False):
    s = f'<rect x="10" y="141" width="420" height="18" rx="9" fill="{AX}" stroke="{AXD}" stroke-width="3"/>'
    for i, x in enumerate((25, 165, 305)):
        if gbs and i != 2:
            s += f'<rect x="{x}" y="118" width="110" height="64" rx="32" fill="#fbe9e2" stroke="#c4473a" stroke-width="3" stroke-dasharray="7 6"/>'
        else:
            s += schwann(x, 150, 110)
    if gbs:
        s += ''.join(f'<g transform="translate({x} {y})"><circle r="11" fill="#9fb7d8" stroke="#4f6e98" stroke-width="2"/><path d="M-6 -16 l-5 -8 M6 -16 l5 -8 M0 -17 v-9" stroke="#4f6e98" stroke-width="2.5" stroke-linecap="round"/></g>' for x, y in ((80, 220), (210, 225), (140, 75)))
        s += '<text x="220" y="275" text-anchor="middle" font-family="Patrick Hand, cursive" font-size="21" fill="#a33a2e">immune cells strip the myelin</text>'
    return f'<g filter="url(#rough)">{s}</g>'


CELL = dict(
    slug='schwann-cells', title='Schwann Cells', acc='#b8683d',
    desc='The glial cells that wrap myelin around nerves in the body, one axon segment at a time, and help cut nerves grow back.',
    intro='Schwann cells are the <b>myelin-making glial cells of the peripheral nervous system</b>: the nerves in your arms, legs, and organs. Unlike <a href="../oligodendrocytes/">oligodendrocytes</a>, each Schwann cell wraps <b>just one segment of one axon</b>. They have another superpower: they help cut nerves grow back.',
    meet=MEET,
    parts=[
        dict(k='cell', name='Schwann cell', text='Each Schwann cell rolls itself around one short stretch of a single axon. It takes a whole line of Schwann cells to cover one long axon.'),
        dict(k='nucleus', name='Nucleus', text='The Schwann cell’s nucleus sits on the outside of the wrap, squeezed to the edge. Its outer layer, with the nucleus, is called the <b>neurilemma</b>.'),
        dict(k='spiral', name='Layers of wrap', text='Cut across, the myelin looks like a rolled-up jelly roll. The cell’s membrane spirals around the axon dozens of times.'),
        dict(k='node', name='Node of Ranvier', text='The bare gap between two Schwann cells. The action potential jumps from node to node, just like in the brain.'),
        dict(k='axon', name='Axon', text='A peripheral axon can be very long: some run from your spinal cord all the way to your toes, about a meter.'),
    ],
    does=DOES, dur=D, does_title='Helping a cut nerve grow back',
    steps=[
        dict(t=0, text='A healthy nerve fiber, wrapped by Schwann cells.'),
        dict(t=2.2, text='The nerve is <b>cut</b>. The part of the axon cut off from its cell body breaks down.'),
        dict(t=5.6, text='The Schwann cells stay behind, clear the debris, and <b>line up into a tube</b>, sending out growth signals.'),
        dict(t=8, text='The axon <b>regrows through the tube</b>, about 1 mm a day. Central axons in the brain and spinal cord rarely get this help.'),
    ],
    wrong=dict(name='Guillain–Barré syndrome', a=nerve(), a_cap='Healthy nerve', b=nerve(True), b_cap='Guillain–Barré syndrome',
               text='In <b>Guillain–Barré syndrome</b>, the immune system attacks the myelin made by Schwann cells, often after an infection. Signals in the nerves slow down, causing tingling and weakness that usually starts in the feet and legs and climbs upward. Because Schwann cells can rebuild myelin, most people recover over weeks to months.'),
    extra_title='Schwann cells vs. oligodendrocytes',
    extra='''<table class="cmp"><tr><th></th><th>Schwann cell</th><th>Oligodendrocyte</th></tr>
      <tr><td><b>Where</b></td><td>Peripheral nervous system (body)</td><td>Central nervous system (brain and spinal cord)</td></tr>
      <tr><td><b>Axons wrapped</b></td><td>One segment of one axon</td><td>Segments of many axons</td></tr>
      <tr><td><b>Helps regrowth?</b></td><td>Yes, forms a guide tube</td><td>Not much</td></tr>
      <tr><td><b>Attacked in</b></td><td>Guillain–Barré syndrome</td><td>Multiple sclerosis</td></tr></table>''',
    quiz=[
        dict(q='How many axons does one Schwann cell wrap?', opts=['One segment of one axon', 'About 50 axons', 'Every axon in a nerve', 'None'], a=0,
             why='One Schwann cell, one segment of one axon. Oligodendrocytes are the ones that wrap many.'),
        dict(q='Why can a cut nerve in your finger grow back better than a cut axon in your spinal cord?', opts=['Finger axons are shorter', 'Schwann cells form a tube that guides the regrowing axon', 'The spinal cord has no axons', 'Oligodendrocytes make axons grow faster'], a=1,
             why='Schwann cells clear debris and line up into a guide tube. In the central nervous system, the environment (including the glial scar) blocks regrowth.'),
    ],
    related=[('glial-cells', 'All glial cells'), ('oligodendrocytes', 'Oligodendrocytes'), ('saltatory-conduction', 'Saltatory conduction sim')],
)
