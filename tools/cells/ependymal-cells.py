E, ED = '#9fc3e6', '#4f7fae'
CSF = '#dcefff'
N = 9
CW = 90
X0 = 45
TOP = 300


def cells(cilia_anim=False, d=0):
    o = ''
    for i in range(N):
        x = X0 + i * CW
        o += f'<rect x="{x}" y="{TOP}" width="{CW - 4}" height="110" rx="10" fill="{E}" stroke="{ED}" stroke-width="3.5"/>'
        o += f'<ellipse cx="{x + CW / 2 - 2}" cy="{TOP + 66}" rx="16" ry="12" fill="#6f9fcf" stroke="{ED}" stroke-width="2"/>'
        for j in range(5):
            cx = x + 12 + j * 16
            if cilia_anim:
                ph = (i * .12 + j * .03) % 1
                o += (f'<path d="M{cx} {TOP} q-4 -20 2 -40" stroke="{ED}" stroke-width="3" fill="none" stroke-linecap="round">'
                      f'<animateTransform attributeName="transform" type="rotate" values="-25 {cx} {TOP};30 {cx} {TOP};-25 {cx} {TOP}" keyTimes="0;.3;1" dur="1.1s" begin="-{ph * 1.1:.2f}s" repeatCount="indefinite"/></path>')
            else:
                o += f'<path d="M{cx} {TOP} q{-6 + (j % 2) * 8} -20 {4 - j % 3 * 3} -40" stroke="{ED}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    return o


TISSUE = ''.join(f'<path d="M{x} 430 l{(i % 3 - 1) * 20} 60" stroke="#d6c6a8" stroke-width="3" stroke-linecap="round"/>' for i, x in enumerate(range(60, 860, 45)))
TISSUE = f'<rect x="0" y="300" width="900" height="242" fill="#f5eee2"/>' + TISSUE

PLEXUS = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f2b8b3" stroke="#c46f66" stroke-width="3"/>' for x, y, r in ((780, 120, 30), (820, 150, 26), (760, 165, 24), (805, 95, 20), (835, 112, 18)))

MEET = f'''
<g class="part" data-p="csf"><g class="ink"><rect x="0" y="0" width="900" height="{TOP}" fill="{CSF}"/>
  {''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="#8cc0ec"/>' for x, y in ((100, 80), (210, 150), (330, 60), (420, 210), (560, 110), (640, 230), (250, 250), (500, 40)))}</g></g>
<g class="part" data-p="plexus"><g class="ink" filter="url(#rough)">{PLEXUS}</g></g>
<g class="part" data-p="tissue"><g class="ink" filter="url(#rough)">{TISSUE}</g></g>
<g class="part" data-p="cell"><g class="ink" filter="url(#rough)">{cells()}</g></g>
<g class="part" data-p="cilia"><g class="ink"><rect x="{X0}" y="{TOP - 46}" width="{N * CW}" height="46" fill="transparent"/></g></g>
<g class="part" data-p="csf"><text class="lbl" x="60" y="40">ventricle, filled with cerebrospinal fluid (CSF)</text></g>
<g class="part" data-p="plexus"><path class="lead" d="M760 190 L700 236"/><text class="lbl" x="600" y="256">choroid plexus</text></g>
<g class="part" data-p="cilia"><path class="lead" d="M420 260 L360 200"/><text class="lbl" x="300" y="190">cilia</text></g>
<g class="part" data-p="cell"><path class="lead" d="M{X0 + 6 * CW + 40} 400 L{X0 + 6 * CW + 70} 450"/><text class="lbl" x="{X0 + 6 * CW + 30}" y="472">one ependymal cell</text></g>
<g class="part" data-p="tissue"><text class="lbl" x="60" y="500">brain tissue</text></g>
'''

D = 9
def k(*tv):
    return ';'.join(f'{t / D:.4f}' for t, _ in tv), ';'.join(str(v) for _, v in tv)

drops = ''
for i in range(10):
    b = -i * .9
    drops += (f'<circle r="6" fill="#7db8ea" opacity=".85"><animateMotion dur="{D}s" begin="{b:.1f}s" repeatCount="indefinite" '
              f'path="M{-20 + (i % 3) * 10} {120 + (i * 37) % 140} C300 {100 + (i * 53) % 160} 600 {90 + (i * 29) % 160} 920 {110 + (i * 41) % 150}"/></circle>')
plex = ''
for i in range(4):
    plex += (f'<circle r="7" fill="#7db8ea"><animateMotion dur="3s" begin="-{i * .75}s" repeatCount="indefinite" path="M800 140 q-40 30 -110 50"/>'
             f'<animate attributeName="opacity" dur="3s" begin="-{i * .75}s" repeatCount="indefinite" values="0;1;0"/></circle>')
DOES = f'''
<rect x="0" y="0" width="900" height="{TOP}" fill="{CSF}"/>
<g filter="url(#rough)">{TISSUE}{PLEXUS}</g>
<g filter="url(#rough)">{cells(True)}</g>
{drops}{plex}
<path d="M120 60 H760" stroke="#4f7fae" stroke-width="4" stroke-dasharray="10 10" marker-end="url(#arr)"><animate attributeName="stroke-dashoffset" values="40;0" dur="1s" repeatCount="indefinite"/></path>
<text class="lbl" x="440" y="44" text-anchor="middle">CSF flows through the ventricles</text>
<text class="lbl" x="760" y="232" text-anchor="middle" font-size="21">choroid plexus makes CSF</text>
<text class="lbl" x="60" y="500">cilia beat in waves, like a stadium crowd</text>
'''


def slice_(big=False):
    v = ('<path d="M190 120 C150 140 150 190 200 200 C215 175 214 150 205 125 Z M250 120 C290 140 290 190 240 200 C225 175 226 150 235 125 Z" fill="#9fd0f2" stroke="#4f7fae" stroke-width="3"/>'
         if not big else
         '<path d="M200 80 C110 100 110 230 205 240 C222 190 222 130 212 85 Z M240 80 C330 100 330 230 235 240 C218 190 218 130 228 85 Z" fill="#9fd0f2" stroke="#4f7fae" stroke-width="3"/>')
    return (f'<g filter="url(#rough)"><ellipse cx="220" cy="160" rx="170" ry="125" fill="#f4dcd6" stroke="#c98c80" stroke-width="4"/>'
            '<path d="M70 120 q30 -10 40 20 M360 120 q-30 -10 -40 20 M90 220 q30 0 40 -25 M350 220 q-30 0 -40 -25" stroke="#d9a79c" stroke-width="3" fill="none"/>'
            f'{v}</g>')


CELL = dict(
    slug='ependymal-cells', title='Ependymal Cells', acc='#4f7fae',
    desc='The glial cells that line the brain’s fluid-filled ventricles and use tiny beating cilia to keep cerebrospinal fluid moving.',
    intro='Ependymal cells are glial cells that <b>line the ventricles</b> (the fluid-filled spaces inside the brain) and the central canal of the spinal cord. They form a smooth wall, and the tiny hairs on top, called <b>cilia</b>, beat to keep <b>cerebrospinal fluid (CSF)</b> flowing.',
    meet=MEET,
    parts=[
        dict(k='cell', name='Ependymal cell', text='Cube- or column-shaped cells packed side by side into a single layer, like tiles lining a pool.'),
        dict(k='cilia', name='Cilia', text='Each cell has a tuft of hair-like cilia on top. They beat together in waves, pushing CSF along through the ventricles.'),
        dict(k='csf', name='Cerebrospinal fluid', text='A clear fluid that cushions the brain, keeps its chemical environment stable, and carries away waste. The brain literally floats in it, which makes it feel much lighter.'),
        dict(k='plexus', name='Choroid plexus', text='A cauliflower-like cluster of blood vessels covered by specialized ependymal cells. This is where CSF is made: about half a liter a day, so the whole supply is replaced several times daily.'),
        dict(k='tissue', name='Brain tissue', text='The ependymal layer separates the CSF in the ventricle from the brain tissue around it.'),
    ],
    does=DOES, dur=D, does_title='Keeping the fluid moving',
    steps=[
        dict(t=0, text='Specialized ependymal cells in the <b>choroid plexus</b> make fresh CSF from blood.'),
        dict(t=3, text='The <b>cilia</b> on the ependymal cells beat in coordinated waves.'),
        dict(t=6, text='Together they keep <b>CSF flowing</b> through the ventricles, around the brain and spinal cord, and back into the blood.'),
    ],
    wrong=dict(name='hydrocephalus', a=slice_(), a_cap='Normal ventricles', b=slice_(True), b_cap='Hydrocephalus',
               text='If CSF cannot flow or drain properly, it builds up and the ventricles swell. This is <b>hydrocephalus</b> ("water on the brain"). The pressure squeezes the surrounding brain tissue. It is most often caused by a blockage, and problems with ependymal cells and their cilia can contribute. Doctors often treat it with a <b>shunt</b>, a thin tube that drains the extra fluid.'),
    quiz=[
        dict(q='Where are ependymal cells found?', opts=['Wrapped around axons', 'Lining the ventricles and central canal', 'Inside muscle', 'Only in the skin'], a=1,
             why='They line the fluid-filled ventricles of the brain and the central canal of the spinal cord.'),
        dict(q='What do the cilia on ependymal cells do?', opts=['Fight infections', 'Beat to keep cerebrospinal fluid moving', 'Send action potentials', 'Make myelin'], a=1,
             why='Their coordinated beating helps circulate CSF.'),
    ],
    related=[('glial-cells', 'All glial cells'), ('astrocytes', 'Astrocytes'), ('clearance', 'Brain clearance sim')],
)
