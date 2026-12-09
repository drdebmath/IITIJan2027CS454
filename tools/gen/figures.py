# Inline SVG figures: viewBox width 900, currentColor, translucent fills, aria-label,
# no <defs>, arrowheads drawn as polygons, minimum font size 15, figure-specific classes.
import math
import re

ACC = 'rgba(37,99,235,0.18)'
ACC2 = 'rgba(234,88,12,0.22)'


def backdrop(body):
    # Give translucent node discs an opaque backing so that edges do not show through them.
    pat = re.compile(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="(\d+)" fill="rgba')
    return pat.sub(lambda m: f'<circle cx="{m.group(1)}" cy="{m.group(2)}" r="{m.group(3)}" style="fill:var(--course-surface)"/><circle cx="{m.group(1)}" cy="{m.group(2)}" r="{m.group(3)}" fill="rgba', body)


def svg(cls, h, label, body):
    body = backdrop(body)
    lines = [l for l in body.strip().splitlines() if l.strip()]
    return (f'<svg class="course-figure {cls}" viewBox="0 0 900 {h}" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg">\n'
            + '\n'.join('  ' + l.strip() for l in lines) + '\n</svg>')


def arrow(x1, y1, x2, y2, w=2.5, head=12, extra=''):
    a = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - head * math.cos(a), y2 - head * math.sin(a)
    p1 = (bx + head * 0.5 * math.sin(a), by - head * 0.5 * math.cos(a))
    p2 = (bx - head * 0.5 * math.sin(a), by + head * 0.5 * math.cos(a))
    return (f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{bx:.0f}" y2="{by:.0f}" stroke="currentColor" stroke-width="{w}" {extra}/>'
            f'<polygon points="{x2:.0f},{y2:.0f} {p1[0]:.0f},{p1[1]:.0f} {p2[0]:.0f},{p2[1]:.0f}" fill="currentColor"/>')


def t(x, y, s, size=18, anchor='middle', weight='400', extra=''):
    return f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" {extra}>{s}</text>'


def fig_lcm():
    b = []
    boxes = [(150, 'Look', 'snapshot of positions'), (450, 'Compute', 'destination from snapshot'), (750, 'Move', 'towards destination')]
    for x, name, sub in boxes:
        b.append(f'<rect x="{x-115}" y="60" width="230" height="96" rx="14" fill="{ACC}" stroke="currentColor" stroke-width="2"/>')
        b.append(t(x, 100, name, 22, weight='600'))
        b.append(t(x, 130, sub, 16))
    b.append(arrow(265, 108, 335, 108))
    b.append(arrow(565, 108, 635, 108))
    b.append('<path d="M750 156 C750 230 150 230 150 156" fill="none" stroke="currentColor" stroke-width="2.5" stroke-dasharray="7 6"/>')
    b.append('<polygon points="150,158 143,172 157,172" fill="currentColor"/>')
    b.append(t(450, 252, 'repeat; an oblivious robot forgets everything between cycles', 17))
    b.append(t(450, 30, 'One cycle of a robot', 19, weight='600'))
    return svg('cs454-lcm-figure', 280, 'A cycle of three boxes. Look takes a snapshot of the robot positions. Compute turns the snapshot into a destination. Move goes towards the destination. A dashed arrow returns from Move to Look: the cycle repeats, and an oblivious robot forgets everything between cycles.', '\n'.join(b))


def fig_schedulers():
    b = [t(450, 28, 'Three robots, one time line per scheduler', 19, weight='600')]
    rows = [('FSYNC', 80, [(0, 1), (1, 1), (2, 1), (3, 1)], 'all robots, every round'),
            ('SSYNC', 190, [(0, 1), (1, 0), (2, 1), (3, 0)], 'some robots, each round'),
            ('ASYNC', 300, None, 'cycles of any length')]
    for name, y, rounds, note in rows:
        b.append(t(10, y + 40, name, 18, anchor='start', weight='600'))
        b.append(t(10, y + 64, note, 15, anchor='start'))
        for r in range(3):
            yy = y + 12 + r * 26
            b.append(f'<line x1="200" y1="{yy+9}" x2="890" y2="{yy+9}" stroke="currentColor" stroke-width="1" opacity="0.35"/>')
        if rounds is not None:
            pattern = {0: [1, 1, 1], 1: [1, 0, 1], 2: [0, 1, 1], 3: [1, 1, 0]} if name == 'SSYNC' else {i: [1, 1, 1] for i in range(4)}
            for i in range(4):
                for r in range(3):
                    if pattern[i][r]:
                        x = 205 + i * 170
                        b.append(f'<rect x="{x}" y="{y+12+r*26}" width="150" height="18" rx="4" fill="{ACC}" stroke="currentColor" stroke-width="1.5"/>')
        else:
            spans = [[(205, 340), (410, 660), (720, 870)], [(240, 550), (590, 640), (680, 885)], [(200, 270), (330, 500), (550, 830)]]
            for r, ss in enumerate(spans):
                for a, c in ss:
                    b.append(f'<rect x="{a}" y="{y+12+r*26}" width="{c-a}" height="18" rx="4" fill="{ACC2}" stroke="currentColor" stroke-width="1.5"/>')
    b.append(t(545, 410, 'each bar is one Look-Compute-Move cycle of one robot', 16))
    return svg('cs454-sched-figure', 430, 'Three time lines of three robots each. FSYNC: every robot runs one cycle in every round, aligned. SSYNC: rounds are aligned, but in each round only some robots act. ASYNC: cycles have different lengths and start at different times. Each bar is one Look-Compute-Move cycle of one robot.', '\n'.join(b))


def fig_rendezvous():
    b = [t(450, 28, 'Two robots with mirror-image views', 19, weight='600')]
    b.append('<line x1="450" y1="50" x2="450" y2="270" stroke="currentColor" stroke-width="1.5" stroke-dasharray="6 6" opacity="0.6"/>')
    b.append(t(450, 292, 'axis of symmetry', 15))
    for x, s in ((250, 1), (650, -1)):
        b.append(f'<circle cx="{x}" cy="160" r="16" fill="{ACC}" stroke="currentColor" stroke-width="2.5"/>')
        b.append(arrow(x, 160, x + s * 70, 160, 2))
        b.append(arrow(x, 160, x, 90, 2))
        b.append(t(x + s * 82, 166, 'x', 17))
        b.append(t(x - 14 * s, 82, 'y', 17))
    b.append(arrow(268, 210, 360, 210, 2, extra='stroke-dasharray="5 5"'))
    b.append(arrow(632, 210, 540, 210, 2, extra='stroke-dasharray="5 5"'))
    b.append(t(250, 250, 'robot a', 17))
    b.append(t(650, 250, 'robot b', 17))
    b.append(t(450, 330, 'Each robot sees the same picture, so both compute mirror-image moves.', 17))
    return svg('cs454-rv-figure', 350, 'Two robots, a and b, on either side of a dashed axis of symmetry. Their local coordinate axes are mirror images, so each robot sees the same picture and computes a mirror-image move, shown by dashed arrows towards each other.', '\n'.join(b))


def fig_portgraph():
    nodes = {'a': (150, 170), 'b': (380, 80), 'c': (380, 260), 'd': (620, 170), 'e': (800, 90)}
    edges = [('a', 'b', 1, 2), ('a', 'c', 2, 1), ('b', 'd', 1, 3), ('c', 'd', 2, 1), ('d', 'e', 2, 1), ('b', 'c', 3, 3)]
    b = [t(450, 28, 'An anonymous graph with port numbers', 19, weight='600')]
    for u, v, pu, pv in edges:
        (x1, y1), (x2, y2) = nodes[u], nodes[v]
        b.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="currentColor" stroke-width="2"/>')
        for (xa, ya), (xb, yb), p in (((x1, y1), (x2, y2), pu), ((x2, y2), (x1, y1), pv)):
            fx, fy = xa + (xb - xa) * 0.2, ya + (yb - ya) * 0.2
            b.append(f'<circle cx="{fx:.0f}" cy="{fy:.0f}" r="13" fill="{ACC2}"/>')
            b.append(t(fx, fy + 6, str(p), 16, weight='600'))
    for name, (x, y) in nodes.items():
        b.append(f'<circle cx="{x}" cy="{y}" r="22" fill="{ACC}" stroke="currentColor" stroke-width="2.5"/>')
    b.append(f'<circle cx="150" cy="170" r="9" fill="currentColor"/>')
    b.append(t(150, 225, 'agent', 16))
    b.append(t(450, 318, 'Nodes have no names. Each node numbers its own edges 1, 2, 3, ...', 17))
    return svg('cs454-port-figure', 340, 'Five unnamed nodes joined by six edges. Next to each end of every edge is a small port number; each node numbers its own edges 1, 2, 3 independently of its neighbours, so the two ends of one edge can carry different numbers. An agent sits at the leftmost node.', '\n'.join(b))


def fig_symmetry():
    b = [t(225, 28, 'symmetricity 3', 19, weight='600'), t(675, 28, 'symmetricity 1', 19, weight='600')]
    cx, cy, r = 225, 175, 110
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="currentColor" stroke-width="1.5" stroke-dasharray="6 6"/>')
    for k in range(3):
        for off, rr in ((0, r), (0.6, 60)):
            a = math.radians(90 + 120 * k) + off
            x, y = cx + rr * math.cos(a), cy - rr * math.sin(a)
            b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="12" fill="{ACC}" stroke="currentColor" stroke-width="2"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="4" fill="currentColor"/>')
    pts = [(675, 65), (580, 230), (770, 230), (640, 160), (720, 120), (690, 205)]
    b.append('<circle cx="675" cy="175" r="110" fill="none" stroke="currentColor" stroke-width="1.5" stroke-dasharray="6 6"/>')
    for x, y in pts:
        b.append(f'<circle cx="{x}" cy="{y}" r="12" fill="{ACC2}" stroke="currentColor" stroke-width="2"/>')
    b.append(t(225, 320, 'turning by 120° maps the six robots onto themselves', 16))
    b.append(t(675, 320, 'no rotation maps the six robots onto themselves', 16))
    return svg('cs454-sym-figure', 340, 'Two configurations of six robots inside their smallest enclosing circles, drawn dashed. Left: two rings of three robots; turning the picture by 120 degrees about the centre maps the robots onto themselves, so the symmetricity is 3. Right: six robots placed irregularly; no rotation maps them onto themselves, so the symmetricity is 1.', '\n'.join(b))


def fig_ngon():
    b = [t(225, 28, 'start', 19, weight='600'), t(675, 28, 'regular 8-gon', 19, weight='600')]
    start = [(120, 120), (200, 90), (330, 140), (290, 230), (160, 260), (240, 180), (110, 200), (340, 280)]
    for x, y in start:
        b.append(f'<circle cx="{x}" cy="{y}" r="11" fill="{ACC2}" stroke="currentColor" stroke-width="2"/>')
    cx, cy, r = 675, 180, 115
    pts = [(cx + r * math.cos(math.radians(22.5 + 45 * k)), cy + r * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)]
    b.append('<polygon points="' + ' '.join(f'{x:.0f},{y:.0f}' for x, y in pts) + '" fill="none" stroke="currentColor" stroke-width="1.5" stroke-dasharray="6 5"/>')
    for x, y in pts:
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="11" fill="{ACC}" stroke="currentColor" stroke-width="2"/>')
    b.append(arrow(400, 180, 520, 180))
    b.append(t(450, 330, 'any start of distinct points can end as a regular polygon', 17))
    return svg('cs454-ngon-figure', 350, 'Left: eight robots at arbitrary distinct points. An arrow leads to the right: the same eight robots at the corners of a regular octagon, drawn dashed. Any start of distinct points can end as a regular polygon.', '\n'.join(b))


def fig_opaque():
    b = [t(450, 28, 'Three robots on one line', 19, weight='600')]
    xs = [180, 450, 720]
    b.append('<line x1="180" y1="150" x2="720" y2="150" stroke="currentColor" stroke-width="1.5" stroke-dasharray="6 6" opacity="0.6"/>')
    for i, x in enumerate(xs):
        b.append(f'<circle cx="{x}" cy="150" r="22" fill="{ACC if i != 1 else ACC2}" stroke="currentColor" stroke-width="2.5"/>')
    b.append(t(180, 205, 'a', 18, weight='600'))
    b.append(t(450, 205, 'b', 18, weight='600'))
    b.append(t(720, 205, 'c', 18, weight='600'))
    b.append('<line x1="200" y1="75" x2="430" y2="75" stroke="currentColor" stroke-width="2"/>')
    b.append('<line x1="470" y1="75" x2="700" y2="75" stroke="currentColor" stroke-width="2"/>')
    b.append(t(315, 62, 'a sees b', 16))
    b.append(t(585, 62, 'c sees b', 16))
    b.append(t(450, 255, 'b blocks the line of sight: a and c do not see each other', 17))
    return svg('cs454-opaque-figure', 280, 'Three robots a, b and c on one straight line, with b in the middle. Robot a sees b and robot c sees b, but b blocks the line of sight, so a and c do not see each other.', '\n'.join(b))


def fig_visibility():
    pts = [(160, 190), (290, 130), (300, 260), (440, 190), (580, 140), (700, 230), (800, 150)]
    V = 165
    b = [t(450, 28, 'Visibility graph for visibility radius V', 19, weight='600')]
    b.append(f'<circle cx="440" cy="190" r="{V}" fill="{ACC}" stroke="currentColor" stroke-width="1.5" stroke-dasharray="6 6"/>')
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            (x1, y1), (x2, y2) = pts[i], pts[j]
            if math.hypot(x1 - x2, y1 - y2) <= V:
                b.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="currentColor" stroke-width="2"/>')
    for i, (x, y) in enumerate(pts):
        b.append(f'<circle cx="{x}" cy="{y}" r="13" fill="{ACC2 if i == 3 else "rgba(120,120,130,0.25)"}" stroke="currentColor" stroke-width="2"/>')
    b.append(arrow(440, 190, 440 + V * 0.6, 190 + V * 0.8, 1.8))
    b.append(t(530, 330, 'V', 18, weight='600'))
    b.append(t(450, 395, 'Two robots are joined when they are within distance V of each other.', 17))
    return svg('cs454-vis-figure', 415, 'Seven robots along a line. A dashed disc of radius V is drawn around the middle robot. Lines join every two robots within distance V of each other; the lines form a connected visibility graph.', '\n'.join(b))


def fig_ring():
    cx, cy, r = 450, 185, 130
    b = [t(450, 28, 'Black hole search on a ring of 8 nodes', 19, weight='600')]
    pts = [(cx + r * math.cos(math.radians(-90 + 45 * k)), cy + r * math.sin(math.radians(-90 + 45 * k))) for k in range(8)]
    for k in range(8):
        (x1, y1), (x2, y2) = pts[k], pts[(k + 1) % 8]
        b.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="currentColor" stroke-width="2"/>')
    for k, (x, y) in enumerate(pts):
        if k == 4:
            b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="20" fill="currentColor"/>')
        else:
            b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="20" fill="{ACC if k == 0 else "rgba(120,120,130,0.18)"}" stroke="currentColor" stroke-width="2"/>')
    b.append(t(pts[0][0] + 75, pts[0][1] + 6, 'home base', 16, anchor='start'))
    b.append(t(pts[4][0] + 32, pts[4][1] + 6, 'black hole', 16, anchor='start'))
    b.append(t(450, 365, 'Every agent that enters the black hole is destroyed without trace.', 17))
    return svg('cs454-ring-figure', 385, 'A ring of eight nodes. The top node is the home base where the agents start. The bottom node, filled solid, is the black hole: every agent that enters it is destroyed without trace. The other six nodes are safe.', '\n'.join(b))


def fig_doubling():
    b = [t(450, 28, 'Doubling the turning point on a line', 19, weight='600')]
    ox, unit = 450, 26
    b.append('<line x1="40" y1="300" x2="860" y2="300" stroke="currentColor" stroke-width="2"/>')
    b.append(f'<line x1="{ox}" y1="290" x2="{ox}" y2="310" stroke="currentColor" stroke-width="2"/>')
    b.append(t(ox, 335, 'origin', 16))
    turns = [1, -2, 4, -8, 16]
    y = 60
    pos = 0
    for k, tp in enumerate(turns):
        x0, x1 = ox + pos * unit, ox + tp * unit
        x1 = max(50, min(850, x1))
        b.append(arrow(x0, y, x1, y, 2))
        b.append(arrow(x1, y + 14, ox, y + 14, 1.5, 9, 'opacity="0.55"'))
        b.append(t(x1 + (16 if tp > 0 else -16), y + 6, ('+' if tp > 0 else '−') + str(abs(tp)), 15, anchor='start' if tp > 0 else 'end'))
        y += 44
    b.append(t(450, 375, 'go out 1, 2, 4, 8, 16 alternately right and left, returning to the origin each time', 16))
    return svg('cs454-doubling-figure', 395, 'A horizontal line with the origin marked. Five excursions are drawn one above the other: to +1 and back, to −2 and back, to +4 and back, to −8 and back, and to +16. Each excursion goes twice as far as the previous one, on the other side, and returns to the origin.', '\n'.join(b))


def fig_amoebot():
    b = [t(450, 28, 'An amoebot moves by expanding and contracting', 19, weight='600')]

    def hexgrid(x0):
        s = []
        for i in range(4):
            for j in range(2):
                x = x0 + i * 50 + (25 if j else 0)
                yy = 140 + j * 43
                s.append(f'<circle cx="{x}" cy="{yy}" r="4" fill="currentColor" opacity="0.4"/>')
        return s
    labels = ['contracted', 'expanded', 'contracted again']
    for k, x0 in enumerate((60, 360, 660)):
        b += hexgrid(x0)
        if k == 0:
            b.append(f'<circle cx="{x0+50}" cy="140" r="20" fill="{ACC}" stroke="currentColor" stroke-width="2.5"/>')
        elif k == 1:
            b.append(f'<rect x="{x0+30}" y="120" width="90" height="40" rx="20" fill="{ACC}" stroke="currentColor" stroke-width="2.5"/>')
        else:
            b.append(f'<circle cx="{x0+100}" cy="140" r="20" fill="{ACC}" stroke="currentColor" stroke-width="2.5"/>')
        b.append(t(x0 + 75, 235, labels[k], 17))
    b.append(arrow(260, 150, 340, 150))
    b.append(arrow(560, 150, 640, 150))
    b.append(t(450, 290, 'one node, then two adjacent nodes, then the new node only', 17))
    return svg('cs454-amoebot-figure', 310, 'Three panels on a triangular lattice. Left: a contracted particle occupies one node. Middle: the particle has expanded and occupies two adjacent nodes. Right: it has contracted into the new node. Arrows lead from panel to panel.', '\n'.join(b))


def fig_dispersion():
    # Stepper: rooted DFS dispersion on a small tree; one agent settles per new node.
    nodes = {0: (450, 70), 1: (280, 170), 2: (620, 170), 3: (190, 280), 4: (370, 280), 5: (620, 280)}
    edges = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5)]
    order = [0, 1, 3, 4, 2, 5]
    frames = []
    captions = ['all 6 agents start at the root; the agent with the smallest label settles there',
                'the group moves to a new node; one more agent settles',
                'depth first: go deeper; another agent settles',
                'back up one edge, then down to the next new node',
                'back to the root, then into the other subtree',
                'every node now holds exactly one agent']
    for s in range(6):
        g = [f'<g data-step="{s}">']
        for u, v in edges:
            (x1, y1), (x2, y2) = nodes[u], nodes[v]
            g.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="currentColor" stroke-width="2"/>')
        settled = order[:s + 1]
        head = order[s]
        for n, (x, y) in nodes.items():
            fill = ACC if n in settled else 'rgba(120,120,130,0.15)'
            g.append(f'<circle cx="{x}" cy="{y}" r="24" fill="{fill}" stroke="currentColor" stroke-width="2"/>')
            if n in settled:
                g.append(t(x, y + 6, 'a' + str(order.index(n) + 1), 16, weight='600'))
        hx, hy = nodes[head]
        left = 6 - (s + 1)
        if left:
            g.append(f'<rect x="{hx+30}" y="{hy-34}" width="96" height="28" rx="8" fill="{ACC2}" stroke="currentColor" stroke-width="1.5"/>')
            g.append(t(hx + 78, hy - 14, f'{left} moving', 15))
        g.append(t(450, 350, captions[s], 17))
        g.append('</g>')
        frames.append('\n'.join(g))
    body = t(450, 28, 'Rooted dispersion by depth-first search', 19, weight='600') + '\n' + '\n'.join(frames)
    s = svg('cs454-dispersion-figure', 370, 'Step-through figure of six agents dispersing on a tree of six nodes by depth-first search from the root. In each step the moving group reaches a new node and the agent with the smallest label among them settles there, until every node holds exactly one agent.', body)
    return '<figure class="course-stepper" data-course-stepper>\n' + s + '\n</figure>'


FIGURES = {
    'lcm': fig_lcm, 'schedulers': fig_schedulers, 'rendezvous': fig_rendezvous, 'portgraph': fig_portgraph,
    'symmetry': fig_symmetry, 'ngon': fig_ngon, 'opaque': fig_opaque, 'visibility': fig_visibility,
    'ring': fig_ring, 'doubling': fig_doubling, 'amoebot': fig_amoebot, 'dispersion': fig_dispersion,
}
