"""Builds the Cells of the Nervous System pages (one folder per cell).

Run from the repo root:  python3 tools/build_cells.py
Each cell's content lives in tools/cells/<slug>.py as a dict named CELL.
"""
import html, importlib.util, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CELL_DIR = pathlib.Path(__file__).resolve().parent / 'cells'

PAGE = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<link rel="icon" href="data:,">
<meta name="description" content="__DESC__">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Patrick+Hand&display=swap" rel="stylesheet">
<style>
  :root{ --bg:#fffdf8; --paper:#fff; --ink:#2a2a2a; --muted:#6b6f76; --line:#e2ddd2; --acc:__ACC__;
    --hand:"Patrick Hand","Segoe Print","Chalkboard SE","Comic Sans MS",cursive;
    --serif:Georgia,"Times New Roman",serif;
    --sans:system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
    --mono:ui-monospace,"SF Mono",Menlo,Consolas,monospace; }
  *{box-sizing:border-box}
  html{-webkit-text-size-adjust:100%}
  html,body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 var(--sans);-webkit-font-smoothing:antialiased}
  .wrap{margin:0 auto;padding:20px 16px 32px;max-width:1180px}
  a{color:#3d6fa8}
  .back{font-size:14px;color:var(--muted);text-decoration:none}
  .back:hover{text-decoration:underline}
  .kicker{font-family:var(--hand);font-size:19px;color:var(--acc);margin:14px 0 0}
  h1{font-family:var(--serif);font-weight:normal;font-size:clamp(30px,3.4vw,46px);margin:0 0 6px;letter-spacing:-.01em;line-height:1.1}
  .intro{margin:0 0 6px;max-width:46em;font-family:var(--serif);font-size:clamp(16.5px,1.35vw,19px);line-height:1.55}
  h2{font-family:var(--hand);font-weight:normal;font-size:clamp(28px,2.7vw,36px);margin:0 0 4px;line-height:1.1}
  h2 .n{display:inline-block;width:1.25em;height:1.25em;line-height:1.3em;text-align:center;border:2px solid var(--ink);border-radius:50%;font-size:.7em;margin-right:8px;vertical-align:.18em}
  .sub{margin:0 0 10px;color:var(--muted);max-width:52em}
  section{margin:34px 0 0;padding-top:24px;border-top:1.5px dashed var(--line)}
  .stage{display:grid;grid-template-columns:minmax(0,1.85fr) minmax(250px,1fr);gap:26px;align-items:start}
  svg.fig{display:block;width:100%;height:auto;background:var(--paper);border:1.5px solid var(--line);border-radius:14px}
  .part{cursor:pointer}
  .part:hover .ink,.part.on .ink{filter:drop-shadow(0 0 5px var(--acc))}
  .lbl{font-family:var(--hand);font-size:23px;fill:var(--ink);cursor:pointer;paint-order:stroke;stroke:#fff;stroke-width:5px;stroke-linejoin:round}
  .lbl.on{fill:var(--acc)}
  .lead{stroke:#8a8579;stroke-width:1.6;fill:none}
  .panel h3{font-family:var(--hand);font-weight:normal;font-size:clamp(26px,2.4vw,32px);margin:0 0 4px;line-height:1.15;color:var(--acc)}
  .panel p{margin:0 0 8px;font-size:16.5px;line-height:1.55}
  .panel .hint{color:var(--muted);font-size:14.5px}
  .chips{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 14px}
  .chip{font:inherit;font-size:14px;background:#fff;border:1.5px solid #cfc9bd;border-radius:999px;padding:4px 12px;cursor:pointer;color:var(--ink)}
  .chip[aria-pressed="true"]{background:var(--ink);border-color:var(--ink);color:#fff}
  .steps{list-style:none;margin:0;padding:0;counter-reset:s}
  .steps li{counter-increment:s;position:relative;padding:8px 0 8px 38px;color:#9a958a;font-size:16.5px;line-height:1.45;transition:color .3s}
  .steps li::before{content:counter(s);position:absolute;left:0;top:7px;width:26px;height:26px;border:1.8px solid currentColor;border-radius:50%;text-align:center;font:15px/23px var(--hand)}
  .steps li.on{color:var(--ink)}
  .steps li.on::before{background:var(--acc);border-color:var(--acc);color:#fff}
  .ctl{display:flex;gap:8px;margin-top:10px}
  .btn{font:inherit;font-size:14.5px;background:#fff;border:1.5px solid #bdb7aa;border-radius:6px;padding:5px 14px;cursor:pointer;color:var(--ink)}
  .btn:hover{border-color:var(--ink)}
  .pair{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:4px 0 12px}
  .pair figure{margin:0}
  .pair figcaption{font-family:var(--hand);font-size:21px;text-align:center;margin-top:4px}
  .wrongtxt{max-width:50em;font-family:var(--serif);font-size:17.5px;line-height:1.6}
  .q{background:#fff;border:1.5px solid var(--line);border-radius:12px;padding:14px 16px;margin:0 0 12px;max-width:52em}
  .q p{margin:0 0 8px;font-weight:600}
  .q .opts{display:flex;flex-wrap:wrap;gap:8px}
  .q button{font:inherit;font-size:15px;background:#fff;border:1.5px solid #cfc9bd;border-radius:8px;padding:6px 12px;cursor:pointer;color:var(--ink);text-align:left}
  .q button.right{border-color:#2a9d55;background:#eaf6ee}
  .q button.wrong{border-color:#c4473a;background:#fbecea}
  .q .fb{margin:8px 0 0;font-size:15px;min-height:1.4em}
  .related{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
  .related a{font-family:var(--hand);font-size:19px;text-decoration:none;color:var(--ink);background:#fff;border:1.5px solid #cfc9bd;border-radius:999px;padding:4px 14px}
  .related a:hover{border-color:var(--ink)}
  table.cmp{border-collapse:collapse;font-size:15.5px;margin:6px 0 0;max-width:100%}
  table.cmp th,table.cmp td{border-bottom:1.5px solid var(--line);padding:7px 14px 7px 0;text-align:left;vertical-align:top}
  table.cmp th{font-family:var(--hand);font-weight:normal;font-size:20px}
  .foot{margin-top:40px;padding-top:14px;border-top:1px dashed #c9c3b6;font-size:12.5px;color:var(--muted)}
  .foot p{margin:0 0 8px}
  .embed{display:flex;gap:8px;align-items:flex-start;flex-wrap:wrap}
  .embed code{flex:1;min-width:0;font-family:var(--mono);font-size:11.5px;background:#fff;border:1px solid var(--line);padding:5px 8px;overflow-wrap:anywhere}
  .embed button{font:inherit;font-size:12px;padding:4px 10px;background:#fff;border:1px solid #bdb7aa;border-radius:4px;cursor:pointer}
  :focus-visible{outline:2px solid #3d6fa8;outline-offset:2px}
  @media (max-width:860px){ .stage{grid-template-columns:minmax(0,1fr)} }
  @media (max-width:560px){ .pair{grid-template-columns:1fr} }
  @media (prefers-reduced-motion:reduce){ .steps li{transition:none} }
__EXTRACSS__
</style>
</head>
<body>
<div class="wrap">
  <a class="back" href="../">← All NeuroSims</a>
  <p class="kicker">__KICKER__</p>
  <h1>__TITLE__</h1>
  <p class="intro">__INTRO__</p>

  <section id="meet">
    <h2><span class="n">1</span>__MEETT__</h2>
    <p class="sub">Click any part of the drawing, or a name below, to learn what it does.</p>
    <div class="stage">
      <div>
        <div class="chips" id="chips" role="group" aria-label="Parts"></div>
        <div class="figwrap" style="position:relative">
        <svg class="fig" id="meetSvg" viewBox="0 0 900 540" role="img" aria-label="__TITLE__ drawing with labeled parts">
          __DEFS__
          __MEET__
        </svg>
        __MEETAFTER__
        </div>
      </div>
      <div class="panel" aria-live="polite"><h3 id="pName"></h3><p id="pText"></p><p class="hint" id="pHint">Tip: try every part.</p></div>
    </div>
  </section>

  __DOES__

  __WRONG__

  __EXTRA__

  <section id="check">
    <h2><span class="n">__QN__</span>Quick check</h2>
    <div id="quiz"></div>
    __RELATED__
  </section>

  <div class="foot">
    <p class="embed"><span>Embed:</span>
      <code id="embedCode">&lt;iframe src="https://nelurad.github.io/neurosims/__SLUG__/" width="100%" height="1400" style="border:0" title="__TITLE__"&gt;&lt;/iframe&gt;</code>
      <button id="copyBtn" type="button">Copy</button></p>
    __SOURCES__
    <p>Part of <a href="../">NeuroSims</a>, made by <a href="https://nelurad.github.io/">Nelu Radpour</a> (Florida State University). Content licensed CC BY 4.0; code licensed MIT. Free to use and adapt with credit.</p>
  </div>
</div>
<script>
const $ = id => document.getElementById(id);
const PARTS = __PARTS__, STEPS = __STEPS__, QUIZ = __QUIZ__, DUR = __DUR__;
// ---- meet: clickable parts
const meet = $('meetSvg'), chips = $('chips');
function pick(k){
  const p = PARTS.find(x => x.k === k); if (!p) return;
  $('pName').textContent = p.name; $('pText').innerHTML = p.text;
  meet.querySelectorAll('[data-p]').forEach(g => g.classList.toggle('on', g.dataset.p === k));
  chips.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', b.dataset.p === k));
  seen.add(k); $('pHint').textContent = seen.size < PARTS.length ? `${seen.size} of ${PARTS.length} parts explored.` : 'You explored every part!';
}
const seen = new Set();
PARTS.forEach(p => { const b = document.createElement('button'); b.className = 'chip'; b.type = 'button'; b.dataset.p = p.k; b.textContent = p.name; b.onclick = () => pick(p.k); chips.appendChild(b); });
meet.addEventListener('click', e => { const g = e.target.closest('[data-p]'); if (g) pick(g.dataset.p); });
pick(PARTS[0].k);
// ---- does: captions follow the SMIL clock
const does = $('doesSvg');
if (does && STEPS.length){
  const lis = [...document.querySelectorAll('#steps li')];
  let paused = false;
  const tick = () => { const t = (does.getCurrentTime() % DUR + DUR) % DUR; let k = 0; STEPS.forEach((s, i) => { if (t >= s.t) k = i; }); lis.forEach((li, i) => li.classList.toggle('on', i === k)); requestAnimationFrame(tick); };
  requestAnimationFrame(tick);
  $('pp').onclick = () => { paused = !paused; paused ? does.pauseAnimations() : does.unpauseAnimations(); $('pp').textContent = paused ? '▶ Play' : '❚❚ Pause'; };
  $('rs').onclick = () => { does.setCurrentTime(0); };
  lis.forEach((li, i) => { li.style.cursor = 'pointer'; li.onclick = () => does.setCurrentTime(STEPS[i].t + .05); });
  if (matchMedia('(prefers-reduced-motion: reduce)').matches){ does.pauseAnimations(); paused = true; $('pp').textContent = '▶ Play'; }
}
// ---- quiz
QUIZ.forEach((q, qi) => {
  const d = document.createElement('div'); d.className = 'q';
  d.innerHTML = `<p>${qi + 1}. ${q.q}</p><div class="opts"></div><p class="fb" aria-live="polite"></p>`;
  q.opts.forEach((o, oi) => { const b = document.createElement('button'); b.type = 'button'; b.innerHTML = o;
    b.onclick = () => { const ok = oi === q.a; b.classList.add(ok ? 'right' : 'wrong'); d.querySelector('.fb').innerHTML = (ok ? '✓ ' : '✗ ') + (ok ? q.why : (q.hint || 'Not quite. Try another answer.')); };
    d.querySelector('.opts').appendChild(b); });
  $('quiz').appendChild(d);
});
$('copyBtn').addEventListener('click', () => { navigator.clipboard.writeText($('embedCode').textContent).then(() => { $('copyBtn').textContent = 'Copied'; setTimeout(() => $('copyBtn').textContent = 'Copy', 1500); }); });
__EXTRAJS__
</script>
</body>
</html>
'''

DEFS = '''<defs>
  <filter id="rough" x="-3%" y="-3%" width="106%" height="106%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="3.2"/></filter>
  <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#6b6f76"/></marker>
</defs>'''


def does_block(c, n):
    if not c.get('does'):
        return ''
    steps = ''.join(f'<li>{s["text"]}</li>' for s in c['steps'])
    return f'''<section id="does">
    <h2><span class="n">{n}</span>{c.get('does_title', 'What it does')}</h2>
    <p class="sub">{c.get('does_sub', 'Watch it work. Click a step to jump to it.')}</p>
    <div class="stage">
      <svg class="fig" id="doesSvg" viewBox="0 0 900 520" role="img" aria-label="Animation: {html.escape(c.get('does_title', 'what it does'))}">{DEFS}{c['does']}</svg>
      <div><ol class="steps" id="steps">{steps}</ol>
        <div class="ctl"><button class="btn" id="pp" type="button">❚❚ Pause</button><button class="btn" id="rs" type="button">↺ Restart</button></div></div>
    </div>
  </section>'''


def wrong_block(c, n):
    w = c.get('wrong')
    if not w:
        return ''
    return f'''<section id="wrong">
    <h2><span class="n">{n}</span>When it goes wrong: {w['name']}</h2>
    <div class="pair">
      <figure><svg class="fig" viewBox="0 0 440 300" role="img" aria-label="{html.escape(w['a_cap'])}">{DEFS}{w['a']}</svg><figcaption>{w['a_cap']}</figcaption></figure>
      <figure><svg class="fig" viewBox="0 0 440 300" role="img" aria-label="{html.escape(w['b_cap'])}">{DEFS}{w['b']}</svg><figcaption>{w['b_cap']}</figcaption></figure>
    </div>
    <p class="wrongtxt">{w['text']}</p>
  </section>'''


def build(c):
    n = 2
    does = does_block(c, n); n += 1 if does else 0
    wrong = wrong_block(c, n); n += 1 if wrong else 0
    extra = ''
    if c.get('extra'):
        extra = f'<section id="extra"><h2><span class="n">{n}</span>{c["extra_title"]}</h2>{c["extra"]}</section>'; n += 1
    related = ''
    if c.get('related'):
        related = f'<p class="sub" style="margin-top:18px">{c.get("related_label", "Meet more cells:")}</p><div class="related">' + ''.join(f'<a href="../{s}/">{t}</a>' for s, t in c['related']) + '</div>'
    sources = f'<p>Sources: {c["sources"]}</p>' if c.get('sources') else ''
    rep = {
        '__KICKER__': c.get('kicker', 'Cells of the Nervous System'), '__TITLE__': c['title'], '__DESC__': html.escape(c['desc']), '__ACC__': c['acc'], '__INTRO__': c['intro'],
        '__DEFS__': DEFS, '__MEET__': c['meet'], '__DOES__': does, '__WRONG__': wrong, '__EXTRA__': extra,
        '__QN__': str(n), '__RELATED__': related, '__SLUG__': c['slug'], '__SOURCES__': sources,
        '__PARTS__': json.dumps(c['parts']), '__STEPS__': json.dumps(c.get('steps', [])), '__QUIZ__': json.dumps(c['quiz']),
        '__DUR__': str(c.get('dur', 10)), '__MEETT__': c.get('meet_title', 'Meet the cell'), '__MEETAFTER__': c.get('meet_after', ''), '__EXTRAJS__': c.get('extra_js', ''), '__EXTRACSS__': c.get('extra_css', ''),
    }
    out = PAGE
    for k, v in rep.items():
        out = out.replace(k, v)
    d = ROOT / c['slug']; d.mkdir(exist_ok=True)
    (d / 'index.html').write_text(out)
    return d / 'index.html'


if __name__ == '__main__':
    import sys
    names = sys.argv[1:] or sorted(p.stem for p in CELL_DIR.glob('*.py'))
    for nm in names:
        spec = importlib.util.spec_from_file_location(nm, CELL_DIR / f'{nm}.py')
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        print('built', build(m.CELL))
