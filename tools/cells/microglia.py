from math import cos, sin, pi

M, MD = '#e6a3b4', '#a3506a'


def ramified(cx, cy, s=1, seed=0):
    out = []
    for i in range(7):
        a = i / 7 * 2 * pi + seed
        ln = (70 + (i * 17) % 40) * s
        ex, ey = cx + cos(a) * ln, cy + sin(a) * ln
        mx, my = cx + cos(a + .35) * ln * .5, cy + sin(a + .35) * ln * .5
        out.append(f'<path d="M{cx} {cy} Q{mx:.0f} {my:.0f} {ex:.0f} {ey:.0f}" stroke="{MD}" stroke-width="{4 * s:.1f}" fill="none" stroke-linecap="round"/>')
        for f, d in ((.55, .7), (.8, -.6)):
            tx, ty = cx + cos(a + .2) * ln * f, cy + sin(a + .2) * ln * f
            out.append(f'<path d="M{tx:.0f} {ty:.0f} q{cos(a + d) * 14 * s:.0f} {sin(a + d) * 14 * s:.0f} {cos(a + d) * 28 * s:.0f} {sin(a + d) * 22 * s:.0f}" stroke="{MD}" stroke-width="{2.6 * s:.1f}" fill="none" stroke-linecap="round"/>')
    out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{20 * s:.0f}" ry="{14 * s:.0f}" fill="{M}" stroke="{MD}" stroke-width="3"/>')
    return ''.join(out)


def neuron(x, y, s=1, col='#f0c45a', ink='#b9892b', dying=False):
    o = ''
    for a in (-2.4, -1.6, -.8, .9, 2.2):
        o += f'<path d="M{x} {y} l{cos(a) * 60 * s:.0f} {sin(a) * 60 * s:.0f}" stroke="{ink}" stroke-width="{6 * s:.0f}" stroke-linecap="round" {"stroke-dasharray=\"6 7\"" if dying else ""}/>'
    o += f'<path d="M{x - 24 * s} {y + 18 * s} L{x} {y - 26 * s} L{x + 24 * s} {y + 18 * s} Z" fill="{col}" stroke="{ink}" stroke-width="4" stroke-linejoin="round"/>'
    return o


DEBRIS = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#c9b49a" stroke="#8a7458" stroke-width="2"/>' for x, y, r in ((690, 370, 12), (712, 392, 8), (672, 396, 9), (705, 352, 6), (730, 375, 7)))

MEET = f'''
<g class="part" data-p="neuron"><g class="ink" filter="url(#rough)">{neuron(170, 160)}{neuron(330, 430, .9)}{neuron(780, 150, .9)}</g></g>
<g class="part" data-p="debris"><g class="ink" filter="url(#rough)">{neuron(700, 380, .8, '#d8cdb9', '#9c8c72', True)}{DEBRIS}</g></g>
<g class="part" data-p="processes"><g class="ink" filter="url(#rough)">{ramified(450, 270, 1.6, .3)}</g></g>
<g class="part" data-p="soma"><g class="ink" filter="url(#rough)"><ellipse cx="450" cy="270" rx="34" ry="24" fill="{M}" stroke="{MD}" stroke-width="4"/><ellipse cx="452" cy="271" rx="20" ry="11" fill="#c97c92"/></g></g>
<g class="part" data-p="soma"><path class="lead" d="M470 296 L520 350"/><text class="lbl" x="520" y="370">cell body</text></g>
<g class="part" data-p="processes"><path class="lead" d="M560 150 L610 100"/><text class="lbl" x="612" y="94">surveying branches</text></g>
<g class="part" data-p="debris"><path class="lead" d="M730 410 L770 460"/><text class="lbl" x="700" y="484">dying neuron and debris</text></g>
<g class="part" data-p="neuron"><path class="lead" d="M200 190 L240 230"/><text class="lbl" x="200" y="252">healthy neurons</text></g>
'''

D = 12
def k(*tv):
    return ';'.join(f'{t / D:.4f}' for t, _ in tv), ';'.join(str(v) for _, v in tv)

k_ram, v_ram = k((0, 1), (4.2, 1), (5, 0), (11.4, 0), (12, 1))
k_amo, v_amo = k((0, 0), (4.2, 0), (5, 1), (11.4, 1), (12, 0))
k_mv = ';'.join(f'{t / D:.4f}' for t in (0, 5, 7.5, 11.4, 12))
k_deb, v_deb = k((0, 1), (7.4, 1), (9.5, 0), (11.8, 0), (12, 1))
k_in, v_in = k((0, 0), (8, 0), (9, 1), (11.4, 1), (12, 0))
k_alarm, v_alarm = k((0, 0), (2.6, 0), (3, 1), (4.6, 1), (5, 0), (12, 0))
DOES = f'''
<g filter="url(#rough)">{neuron(150, 140)}{neuron(260, 430, .9)}{neuron(820, 120, .8)}
  <g><animate attributeName="opacity" dur="{D}s" repeatCount="indefinite" keyTimes="{k_deb}" values="{v_deb}"/>{neuron(720, 360, .8, '#d8cdb9', '#9c8c72', True)}{DEBRIS.replace('690', '710').replace('712', '732').replace('672', '692').replace('705', '725').replace('730', '750')}</g>
</g>
<g opacity="0"><animate attributeName="opacity" dur="{D}s" repeatCount="indefinite" keyTimes="{k_alarm}" values="{v_alarm}"/>
  <circle cx="720" cy="370" r="40" fill="none" stroke="#e4572e" stroke-width="4"><animate attributeName="r" dur="1s" repeatCount="indefinite" values="30;90"/><animate attributeName="opacity" dur="1s" repeatCount="indefinite" values="1;0"/></circle>
  <text class="lbl" x="720" y="300" text-anchor="middle" fill="#c4473a">help!</text></g>
<g filter="url(#rough)"><animate attributeName="opacity" dur="{D}s" repeatCount="indefinite" keyTimes="{k_ram}" values="{v_ram}"/>
  <g>{ramified(430, 260, 1.5, .3)}<animateTransform attributeName="transform" type="rotate" values="0 430 260;6 430 260;-5 430 260;0 430 260" dur="3s" repeatCount="indefinite"/></g></g>
<g opacity="0"><animate attributeName="opacity" dur="{D}s" repeatCount="indefinite" keyTimes="{k_amo}" values="{v_amo}"/>
  <g filter="url(#rough)"><animateTransform attributeName="transform" type="translate" dur="{D}s" repeatCount="indefinite" keyTimes="{k_mv}" values="0 0;0 0;270 108;270 108;0 0"/>
    <path d="M430 222 C470 220 486 250 480 268 C492 292 466 306 440 300 C410 310 382 292 386 266 C376 240 400 222 430 222 Z" fill="{M}" stroke="{MD}" stroke-width="4"/>
    <path d="M478 250 q22 -10 30 8 M384 276 q-20 6 -26 -8" stroke="{MD}" stroke-width="4" fill="none" stroke-linecap="round"/>
    <ellipse cx="420" cy="262" rx="16" ry="10" fill="#c97c92"/>
    <g opacity="0"><animate attributeName="opacity" dur="{D}s" repeatCount="indefinite" keyTimes="{k_in}" values="{v_in}"/>
      <circle cx="450" cy="278" r="8" fill="#c9b49a" stroke="#8a7458" stroke-width="2"/><circle cx="438" cy="286" r="6" fill="#c9b49a" stroke="#8a7458" stroke-width="2"/></g>
  </g></g>
<text class="lbl" x="40" y="500" font-size="21" fill="#6b6f76">microglia (pink) among neurons (yellow)</text>
'''


def plaque_scene(ad=False):
    o = neuron(120, 160) + neuron(320, 150, .9)
    if ad:
        o += '<circle cx="220" cy="190" r="46" fill="#cfc3a8" stroke="#8a7458" stroke-width="3" stroke-dasharray="4 5"/><text x="220" y="196" text-anchor="middle" font-family="Patrick Hand, cursive" font-size="19" fill="#5f513d">plaque</text>'
        for a in range(5):
            ang = a / 5 * 2 * pi + .4
            x, y = 220 + cos(ang) * 82, 190 + sin(ang) * 70
            o += f'<path d="M{x - 24} {y - 16} C{x} {y - 26} {x + 22} {y - 10} {x + 18} {y + 6} C{x + 10} {y + 22} {x - 22} {y + 20} {x - 24} {y - 16} Z" fill="{M}" stroke="{MD}" stroke-width="3"/>'
        o += '<path d="M60 80 l14 -18 l6 14 l14 -18" stroke="#e4572e" stroke-width="4" fill="none" stroke-linecap="round"/><text x="100" y="56" font-family="Patrick Hand, cursive" font-size="19" fill="#c4473a">inflammation</text>'
    else:
        o += ramified(220, 230, .9, .1) + ramified(380, 70, .7, 1.1)
    return f'<g filter="url(#rough)">{o}</g>'


CELL = dict(
    slug='microglia', title='Microglia', acc='#a3506a',
    desc='The brain’s own immune cells: they patrol with moving branches, then round up and swallow debris. Explore microglia and watch one respond to damage.',
    intro='Microglia are the <b>immune cells of the brain and spinal cord</b>. They make up roughly 10% of brain cells. Unlike the other glia, they do not come from neural tissue: they are related to the white blood cells called macrophages and move into the brain before birth.',
    meet=MEET,
    parts=[
        dict(k='soma', name='Cell body', text='A small, elongated cell body. A resting microglia stays put while its branches do the work.'),
        dict(k='processes', name='Surveying branches', text='Thin branches constantly stretch out and pull back, sweeping their patch of brain every few hours. "Resting" microglia are actually very busy.'),
        dict(k='debris', name='Dying neuron and debris', text='When a cell dies or tissue is damaged, it releases distress signals. Microglia pick these up and head toward the trouble.'),
        dict(k='neuron', name='Healthy neurons', text='Microglia also check on healthy neurons. During development they prune away extra synapses, helping wire the brain.'),
    ],
    does=DOES, dur=D, does_title='From patrol to cleanup',
    steps=[
        dict(t=0, text='<b>Patrol.</b> The microglia’s branches sway and sample the space around them.'),
        dict(t=2.8, text='A nearby neuron is dying and sends out <b>distress signals</b>.'),
        dict(t=4.5, text='The microglia pulls in its branches and turns <b>round and blob-like</b> (amoeboid), then crawls toward the damage.'),
        dict(t=7.6, text='It <b>swallows the debris</b> (phagocytosis) and digests it, clearing space for healing.'),
    ],
    wrong=dict(name='Alzheimer’s disease', a=plaque_scene(), a_cap='Healthy: branched microglia on patrol', b=plaque_scene(True), b_cap='Alzheimer’s: microglia crowd a plaque',
               text='In <b>Alzheimer’s disease</b>, sticky clumps of a protein called amyloid build up into <b>plaques</b>. Microglia swarm around them and try to clear them. But when they stay switched on for years, they release inflammatory signals that may harm nearby neurons and synapses. Researchers are studying how to tip microglia back toward helpful cleanup.'),
    quiz=[
        dict(q='What is the main job of microglia?', opts=['Making myelin', 'Acting as the brain’s immune cells and cleaning up debris', 'Making cerebrospinal fluid', 'Sending signals down long axons'], a=1,
             why='Microglia are the brain’s resident immune cells: they patrol, detect damage, and swallow debris.'),
        dict(q='What does a microglia look like when it switches into cleanup mode?', opts=['It grows longer branches', 'It becomes round and blob-like (amoeboid) and moves', 'It wraps around an axon', 'It splits into neurons'], a=1,
             why='Activated microglia pull in their branches, round up, and crawl to the damage to engulf it.'),
    ],
    related=[('glial-cells', 'All glial cells'), ('astrocytes', 'Astrocytes'), ('synaptic-pruning', 'Synaptic pruning sim')],
)
