import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import LECTURES, MODULES, LEVELS, SIMS, WORLDS, MAP
from figures import FIGURES

OUT = sys.argv[1]
MM = 'https://debasishpattanayak.com/mobility-matters/'
SITE = 'https://debasishpattanayak.com/'
LEVEL_LABEL = {'solvability': 'Solvability', 'time': 'Time', 'memory': 'Memory', 'other': 'Other parameters'}
KIND = {'adds': 'Assumption added', 'changes': 'Assumption changed', 'removes': 'Assumption removed', 'new model': 'New model'}
ARC_LABEL = {'Motivation': 'Motivation', 'Assumption': 'Assumption', 'Problem': 'Problem', 'Solution': 'Solution',
             'Correctness': 'Correctness', 'Simulator': 'Simulator', 'Focus': 'Focus'}

esc = lambda s: html.escape(s, quote=False)


def ladder(focus):
    parts = []
    for i, lv in enumerate(LEVELS):
        if i:
            parts.append('<i>→</i>')
        parts.append(f'<span class="{"is-focus" if lv in focus else ""}">{LEVEL_LABEL[lv]}</span>')
    return f'<p class="course-ladder" aria-label="Hierarchy: solvability, time, memory, other parameters. This lecture: {", ".join(LEVEL_LABEL[f] for f in focus)}">' + ''.join(parts) + '</p>'


def ul(items):
    return '<ul>\n' + '\n'.join(f'        <li>{esc(b)}</li>' for b in items) + '\n    </ul>'


def section(sid, cls, inner):
    idattr = f' id="{sid}"' if sid else ''
    clsattr = f' class="{cls}"' if cls else ''
    return f'<section{idattr}{clsattr}>\n    {inner}\n</section>'


assumption_lecture = {}
for lec in LECTURES:
    assumption_lecture[lec['assumption'][0]] = lec['n']

concepts = []      # flat list in order of introduction
concept_ids = {}


def deck(lec):
    n = lec['n']
    aid, alabel, axis, kind = lec['assumption']
    prev = next((l for l in LECTURES if l['n'] == n - 1), None)
    out = []
    needs_txt = ''
    if lec['needs']:
        needs_txt = '<p class="course-title-meta">Builds on: ' + ', '.join(
            f'{esc(next(l for l in LECTURES if l["assumption"][0] == a)["assumption"][1].split(":")[0])} (Lecture {assumption_lecture[a]})' for a in lec['needs']) + '</p>'
    out.append(section('title', 'course-title-slide', '\n    '.join([
        f'<span class="course-kicker">CS 454/654 · Module {lec["module"]} · Lecture {n}</span>',
        f'<h1>{esc(lec["title"])}</h1>',
        f'<p class="course-title-meta">{esc(lec["sub"])}</p>',
        f'<p class="course-assumption"><b>{KIND[kind]}:</b> {esc(alabel)}</p>',
        needs_txt,
        ladder(lec['focus']),
        '<p class="course-outline-note">Outline. Each slide lists what the lecture will cover; the full slides will replace the outline.</p>'])))
    bh, bb = lec['bridge']
    out.append(section('bridge', 'course-bridge-slide', '\n    '.join([
        f'<span class="course-kicker">{"Starting point" if not prev else "From Lecture " + str(n - 1)}</span>',
        f'<h2>{esc(bh)}</h2>', ul(bb)])))
    for s in lec['slides']:
        parts = [f'<span class="course-kicker">{ARC_LABEL[s["arc"]]}</span>', f'<h2>{esc(s["h"])}</h2>']
        if s['arc'] == 'Focus':
            parts.append(ladder(lec['focus']))
        if s['sim']:
            embed, full, cap = SIMS[s['sim']]
            parts.append(f'<iframe class="course-sim" data-sim="{esc(embed)}" title="{esc(s["h"])}" loading="lazy" allow="fullscreen"></iframe>')
            parts.append(f'<p class="course-sim-caption">{esc(cap)} <a href="{SITE}{esc(full)}" target="_blank" rel="noopener">Open the full simulator</a></p>')
        elif s['fig']:
            fig = FIGURES[s['fig']]()
            if s['b']:
                parts.append(f'<div class="course-split">\n    <div>{ul(s["b"])}</div>\n    <div>{fig}</div>\n    </div>')
            else:
                parts.append(fig)
        else:
            parts.append(ul(s['b']))
        out.append(section(s['id'], f'course-arc-{s["arc"].lower()}', '\n    '.join(parts)))
        for c in s['concepts']:
            c = dict(c)
            c['href'] = f'lecture{n}.html#{s["id"]}'
            c['lecture'] = n
            c['assumption'] = aid
            c['introduces'] = c['id'] == 'a-' + aid
            c['needs'] = ['a-' + a for a in lec['needs']] if c['introduces'] else []
            if c['id'] in concept_ids:
                raise SystemExit('duplicate concept ' + c['id'])
            concept_ids[c['id']] = c
            concepts.append(c)
            c['module'] = lec['module']
    reading = ', '.join(f'<a href="{MM}{p}">{esc(label)}</a>' for label, p in lec['reading'])
    out.append(section('summary', 'course-summary-slide', '\n    '.join([
        '<h2>Summary</h2>', ul(lec['summary']),
        f'<p class="course-reading"><strong>Reading:</strong> Mobility Matters: {reading}.</p>'])))
    title = f'Lecture {n}: {lec["title"]}'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="CS 454/654 Lecture {n} outline: {esc(lec["title"])}">
<title>{esc(title)} (outline) | CS 454/654</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">
<script src="lecture-runtime.js"></script>
<link rel="stylesheet" href="lecture-modern.css">
</head>
<body>
<div class="reveal"><div class="slides">
''' + '\n'.join(out) + '''
</div></div>
<script>Reveal.initialize({ hash: true });</script>
<script src="lecture-modern.js"></script>
</body>
</html>
'''


for lec in LECTURES:
    with open(os.path.join(OUT, f'lecture{lec["n"]}.html'), 'w') as f:
        f.write(deck(lec))

# validate references and order (DAG respecting lecture order)
order = {c['id']: i for i, c in enumerate(concepts)}
edges = []
for c in concepts:
    for r in c['requires']:
        if r not in order:
            raise SystemExit(f'{c["id"]} requires unknown {r}')
        if order[r] >= order[c['id']]:
            raise SystemExit(f'{c["id"]} requires later {r}')
        edges.append((r, c['id'], 'concept'))
    for r in c['needs']:
        if r not in order or order[r] >= order[c['id']]:
            raise SystemExit(f'{c["id"]} needs bad {r}')
        edges.append((r, c['id'], 'assumption'))

lectures_js = [{'id': l['n'], 'title': l['title'], 'subtitle': l['sub'], 'module': l['module'], 'file': f'lecture{l["n"]}.html',
                'assumption': {'id': l['assumption'][0], 'label': l['assumption'][1], 'axis': l['assumption'][2], 'kind': l['assumption'][3]},
                'needs': l['needs'], 'focus': l['focus'],
                'world': MAP[l['n']][0], 'question': MAP[l['n']][1], 'step': MAP[l['n']][2],
                'sim': any(s['sim'] for s in l['slides'])} for l in LECTURES]
assert set(MAP) == {l['n'] for l in LECTURES} and all(MAP[n][0] in {w[0] for w in WORLDS} for n in MAP)
worlds_js = [{'id': w, 'title': t, 'description': d} for w, t, d in WORLDS]
modules_js = [{'id': m, 'title': t, 'description': d} for m, t, d in MODULES]
with open(os.path.join(OUT, 'course-data.js'), 'w') as f:
    f.write('// CS 454/654 lecture plan: one representative problem per lecture; each lecture adds or\n'
            '// changes one assumption (at most two) and focuses on one or more levels of the hierarchy\n'
            '// solvability, time, memory, other parameters. No dates, rooms or grading: none is decided.\n'
            '// Generated together with the decks and course-concepts.js.\n'
            '(function () {\n    \'use strict\';\n\n'
            f'    const modules = {json.dumps(modules_js, ensure_ascii=False, indent=8)[:-1]}    ];\n\n'
            f'    const levels = {json.dumps([{"id": lv, "label": LEVEL_LABEL[lv]} for lv in LEVELS], ensure_ascii=False)};\n\n'
            '    const worlds = [\n' + ',\n'.join('        ' + json.dumps(w, ensure_ascii=False) for w in worlds_js) + '\n    ];\n\n'
            '    const lectures = [\n' + ',\n'.join('        ' + json.dumps(l, ensure_ascii=False) for l in lectures_js) + '\n    ];\n\n'
            '    window.CS454Data = Object.freeze({ modules, levels, worlds, lectures });\n}());\n')

with open(os.path.join(OUT, 'course-concepts.js'), 'w') as f:
    f.write('// CS 454/654 concept tree. Each concept links to the slide that introduces it, names the\n'
            '// assumption of its lecture, and sits at one level of the hierarchy (solvability, time,\n'
            '// memory, other). Edges: "requires" (concept prerequisites) and "needs" (assumptions\n'
            '// introduced in earlier lectures). Concepts whose id starts with "a-" introduce an assumption.\n'
            '// Generated together with the decks and course-data.js.\n'
            '(function () {\n    \'use strict\';\n\n    const concepts = [\n')
    rows = []
    for c in concepts:
        rows.append('        ' + json.dumps({k: c[k] for k in ('id', 'title', 'href', 'lecture', 'module', 'assumption', 'introduces', 'level', 'keywords', 'requires', 'needs')}, ensure_ascii=False))
    f.write(',\n'.join(rows) + '\n    ];\n\n')
    f.write('''    const modules = (window.CS454Data && window.CS454Data.modules) || [];
    window.CS454ConceptTree = modules.map((module) => Object.assign({}, module, {
        concepts: concepts.filter((concept) => concept.module === module.id)
    }));
    window.CS454ConceptEdges = concepts.flatMap((concept) => [
        ...concept.requires.map((from) => ({ from, to: concept.id, kind: 'concept' })),
        ...concept.needs.map((from) => ({ from, to: concept.id, kind: 'assumption' }))
    ]);
}());
''')

print('lectures', len(LECTURES), 'concepts', len(concepts), 'edges', len(edges),
      'concept-edges', sum(e[2] == 'concept' for e in edges), 'assumption-edges', sum(e[2] == 'assumption' for e in edges))
json.dump([[c['id'], c['title'], c['lecture'], c['level']] for c in concepts], open(os.path.join(os.path.dirname(__file__), 'concepts.json'), 'w'))
