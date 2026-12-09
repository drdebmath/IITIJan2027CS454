# Content of the CS454/654 outline decks. One representative problem per lecture; each
# lecture adds or changes one assumption (at most two) and follows the arc
# motivation -> assumption -> problem -> solution -> focus.
# Facts come from Mobility Matters (data/ as of commit 534c1a4, verified variants only).

MODULES = [
    ('1', 'Models and fundamentals', 'Robots that act together in rounds, then less and less synchrony; lights, and agents on graphs.'),
    ('2', 'Coordination algorithms', 'Meeting, electing and breaking symmetry; what identifiers, randomness and communication buy.'),
    ('3', 'Pattern formation and fault tolerance', 'Forming shapes, seeing less, and surviving robots that crash or lie.'),
    ('4', 'Graph and advanced algorithms', 'Markers, teams, hostile networks, continuous search and programmable matter.'),
]

LEVELS = ['solvability', 'time', 'memory', 'other']

SIMS = {
    'gathering': ('LCMmodel/?embed&loop=1&algorithm=Gathering&robots=10&seed=3', 'LCMmodel/?algorithm=Gathering&robots=10&seed=3',
                  'Each robot looks, computes the centre of gravity of the robots it sees, and moves towards it.'),
    'circle': ('LCMmodel/?embed&loop=1&algorithm=CircleFormation&robots=12&seed=7', 'LCMmodel/?algorithm=CircleFormation&robots=12&seed=7',
               'Asynchronous robots in the Look-Compute-Move cycle spread themselves evenly on a circle.'),
    'limited': ('LCMmodel/?embed&loop=1&algorithm=GoToCenter&points=-80,10;0,0;95,-5&visibility=100&scheduler=sequential&speed=turn:1&links=1',
                'LCMmodel/?algorithm=GoToCenter&points=-80,10;0,0;95,-5&visibility=100&scheduler=sequential&speed=turn:1&links=1',
                'Three robots that see only 100 units converge without losing sight of each other; the lines show who sees whom.'),
    'crash': ('LCMmodel/?embed&loop=1&algorithm=Gathering&robots=10&seed=3&num_of_faults=2&fault_type=crash',
              'LCMmodel/?algorithm=Gathering&robots=10&seed=3&num_of_faults=2&fault_type=crash',
              'The same centre of gravity rule when two robots, chosen at random, crash and stop for good.'),
    'dispersion': ('CCMModel/?embed&loop=1&algorithm=rooted&family=random&nodes=14&agents=14&seed=7',
                   'CCMModel/?algorithm=rooted&family=random&nodes=14&agents=14&seed=7',
                   'Agents that start together at one node of an unknown graph spread out until every agent has a node of its own.'),
    'treasure': ('MobileAutomata/treasure/?embed=1&autoplay=1&loop=1', 'MobileAutomata/treasure/',
                 'One agent with no map follows exploration sequences of doubling length through the port numbers until it reaches the treasure.'),
    'bhs': ('BlackHoleSearch/?embed&loop=1&algorithm=one_two_two&n=8&hole=4', 'BlackHoleSearch/?algorithm=one_two_two&n=8&hole=4',
            'Agents on an oriented ring locate the node that destroys every agent entering it, and some of them survive to report it.'),
    'gather-fsync': ('LCMmodel/?embed&loop=1&algorithm=Gathering&robots=10&seed=3&scheduler=fsync', 'LCMmodel/?algorithm=Gathering&robots=10&seed=3&scheduler=fsync',
                     'Every robot acts in every round: each looks, computes the centre of gravity of the robots it sees, and moves towards it.'),
    'gather-ssync': ('LCMmodel/?embed&loop=1&algorithm=Gathering&robots=10&seed=3&scheduler=ssync', 'LCMmodel/?algorithm=Gathering&robots=10&seed=3&scheduler=ssync',
                     'In each round only some robots act; each active robot moves towards the centre of gravity of its snapshot.'),
    'silbot': ('SILBOT/?embed&loop=1&scenario=shaft&detect_trapped=1&auto_complete=1&scheduler=synchronous',
               'SILBOT/?scenario=shaft&detect_trapped=1&auto_complete=1&scheduler=synchronous',
               'Particles that cannot communicate enter through one funnel and fill a narrow shaft, each reading only its twelve neighbouring cells.'),
}


def C(cid, title, level, kw='', req=()):
    return {'id': cid, 'title': title, 'level': level, 'keywords': kw, 'requires': list(req)}


def S(arc, sid, h, bullets, concepts=(), fig=None, sim=None, table=None):
    return {'arc': arc, 'id': sid, 'h': h, 'b': bullets, 'concepts': list(concepts), 'fig': fig, 'sim': sim, 'table': table}


# Each lecture: assumption = (id, label, axis, kind) where kind is 'adds', 'changes' or 'new model'.
# needs = assumption ids from earlier lectures that the lecture relies on.
LECTURES = []


def L(**kw):
    LECTURES.append(kw)


# ---------------------------------------------------------------- Module 1
L(n=1, module='1', title='Robots in rounds: gathering under FSYNC',
  sub='The robot model, with every robot acting in every round',
  assumption=('oblot', 'The robot model under FSYNC: anonymous, silent, oblivious, disoriented points that Look, Compute and Move together in rounds', 'model: robots in the plane; scheduler', 'new model'),
  needs=[], focus=['solvability'],
  bridge=('Algorithms you know see the whole input', [
      'In design and analysis of algorithms, one processor reads the whole input and writes the output.',
      'In distributed computing, many processes each see part of the input and must cooperate.',
      'In this course the processes move: a position is both what a robot knows and what it outputs.',
      'Our question in every lecture: what can be solved, under which assumptions, and at what cost?']),
  slides=[
      S('Motivation', 'why-move', 'Four models of computing by moving', [
          'Mobile agents on graphs: software or robots moving along the edges of a network.',
          'Robots in the plane: a swarm of very weak robots that only see and move.',
          'Search in geometric domains: robots looking for a target at an unknown place.',
          'Programmable matter: tiny particles on a lattice that reshape themselves.'],
        [C('m1-models', 'Four models of computing by moving', 'solvability', 'agents robots search programmable matter')]),
      S('Motivation', 'assumption-ladder', 'Problems, settings and assumptions', [
          'A problem is a task: gather, explore, form a pattern, find a target.',
          'A setting fixes the assumptions: synchrony, memory, visibility, agreement, faults, knowledge.',
          'Mobility Matters orders each assumption on an axis: level 0 assumes nothing, higher levels assume more.',
          'The course starts with the easiest robots to reason about: every robot acts in every round.',
          'Lectures 2 and 3 then remove synchrony; later lectures add the other assumptions one at a time.'],
        [C('m1-axes', 'Assumption axes and levels', 'solvability', 'setting variant axis level', ['m1-models'])]),
      S('Assumption', 'a-oblot', 'The robot model', [
          'Robots are points in the plane: anonymous (no identifiers), identical (same algorithm) and silent (no messages).',
          'Each robot repeats a cycle: Look (a snapshot in its own coordinates), Compute, Move.',
          'Oblivious: nothing survives from one cycle to the next. Disoriented: no common axes, unit of length or handedness.',
          'FSYNC (fully synchronous): time runs in rounds, and in every round all robots Look, Compute and Move together.'],
        [C('a-oblot', 'Look-Compute-Move robots (OBLOT) under FSYNC', 'solvability', 'look compute move oblivious anonymous disoriented fsync round', ['m1-axes'])],
        fig='lcm'),
      S('Assumption', 'why-fsync', 'Why start with FSYNC', [
          'A scheduler decides when each robot acts. We think of the scheduler as an adversary.',
          'FSYNC is the friendliest scheduler: every robot sees the same configuration at the same moment.',
          'No robot moves while another looks, so no snapshot is ever out of date.',
          'Lectures 2 and 3 take these guarantees away and show what each removal breaks.'],
        [C('m1-scheduler', 'The scheduler as an adversary', 'solvability', 'scheduler adversary activation', ['a-oblot'])]),
      S('Problem', 'gathering', 'Gathering', [
          'n robots start at distinct points.',
          'All of them must reach one common point in finite time and stay there.',
          'The robots choose the point themselves.',
          'For n = 2 the problem is called rendezvous.'],
        [C('m1-gathering', 'Gathering', 'solvability', 'gathering meet point rendezvous', ['a-oblot'])]),
      S('Solution', 'cog-rule', 'Move to the centre of gravity', [
          'Look: take the snapshot of all robot positions.',
          'Compute: the centre of gravity, which is the average of the positions.',
          'Move: go towards it.',
          'The centre of gravity is the same point in every coordinate system, so disoriented robots agree on it.',
          'A move is rigid when the robot always reaches its destination. With rigid moves, all robots meet in one round.'],
        [C('m1-cog', 'Centre of gravity rule', 'solvability', 'centre of gravity average rigid', ['m1-gathering'])]),
      S('Correctness', 'gather-fsync-proof', 'Same snapshot, same destination', [
          'In FSYNC all robots compute from the same snapshot, so all of them head for the same point.',
          'A move is non-rigid when the adversary may stop the robot early, after it has moved at least a fixed distance δ.',
          'With non-rigid moves robots may meet early; Balabonski et al. adapt the rule so that early meetings do no harm.',
          'Mobility Matters: oblivious, disoriented robots gather under FSYNC from distinct points, even with non-rigid moves. The proof is checked in the Coq proof assistant.'],
        [C('m1-gather-fsync', 'Gathering in FSYNC', 'solvability', 'fsync gathering non-rigid coq', ['m1-cog', 'm1-scheduler'])]),
      S('Simulator', 'sim-fsync', 'Gathering in rounds in the simulator', [], sim='gather-fsync'),
      S('Focus', 'focus', 'What the solution focused on', [
          'Solvability: under FSYNC, oblivious and disoriented robots gather with a rule of one line.',
          'The robots needed no memory, no identifiers and no common axes.',
          'Next lecture: robots that do not all act in every round.']),
  ],
  summary=['The robot model: anonymous, silent, oblivious, disoriented points in Look-Compute-Move cycles.',
           'FSYNC: every robot acts in every round.',
           'Under FSYNC, moving to the centre of gravity gathers the robots, even with non-rigid moves.'],
  reading=[('Why compute by moving', 'overview/why-move-to-compute/'), ('Mobile robots in the plane', 'model/mobile-robots-in-the-plane/'),
           ('Gathering', 'problem/gathering/'), ('Gathering, FSYNC', 'problem/gathering/fsync/')])

L(n=2, module='1', title='Not all at once: convergence under SSYNC',
  sub='What breaks when only some robots act in a round',
  assumption=('ssync', 'SSYNC (semi-synchronous): rounds remain, but in each round the scheduler chooses which robots act', 'scheduler', 'removes'),
  needs=['oblot'], focus=['solvability'],
  bridge=('Rounds made gathering easy', [
      'Under FSYNC all robots see the same snapshot and compute the same point.',
      'Real robots rarely share a clock.',
      'Today we remove the guarantee that every robot acts in every round.']),
  slides=[
      S('Motivation', 'why-ssync', 'What if robots do not move at the same time?', [
          'Robots wake up at different times: one sensor is slower, one battery is low.',
          'The scheduler now decides which robots act in each round.',
          'Fairness: the scheduler activates every robot infinitely often. Without fairness, a robot could sleep forever.']),
      S('Assumption', 'a-ssync', 'Removed: every robot acts in every round', [
          'SSYNC: time still runs in rounds, and each Look, Compute and Move happens inside one round.',
          'In each round the scheduler chooses a nonempty set of robots to act; the others wait.',
          'Why the removal matters: the scheduler can let one robot move while its partner waits, and keep the robots apart.'],
        [C('a-ssync', 'SSYNC: some robots act in each round; fairness', 'solvability', 'ssync semi-synchronous round fairness', ['m1-scheduler'])],
        fig='schedulers'),
      S('Assumption', 'ssync-breaks', 'What breaks: gathering', [
          'Multiplicity detection means seeing whether a point holds more than one robot. So far robots see only positions.',
          'Prencipe: without multiplicity detection, deterministic oblivious robots cannot gather in SSYNC, for any n ≥ 2.',
          'Proof idea: the scheduler picks the active robots so that the robots never all reach one point (in class).'],
        [C('m1-ssync-impossible', 'Gathering without multiplicity detection is impossible in SSYNC', 'solvability', 'impossibility multiplicity prencipe', ['a-ssync', 'm1-gather-fsync'])]),
      S('Problem', 'convergence', 'The new idea: ask for less', [
          'Convergence: for every distance ε > 0, from some time on all robots stay within ε of each other.',
          'Robots need never meet. Convergence relaxes gathering.',
          'Question: does the centre of gravity rule still bring the robots together?'],
        [C('m1-convergence', 'Convergence', 'solvability', 'converge epsilon relaxation', ['m1-ssync-impossible'])]),
      S('Solution', 'cog-ssync', 'The same rule, applied by some robots at a time', [
          'Each active robot moves towards the centre of gravity of its snapshot.',
          'Waiting robots stay where they are, so the snapshot of an active robot is still true when it moves.',
          'The rule uses only the current snapshot: no memory, no identifiers and no common axes.']),
      S('Correctness', 'cog-proof', 'The convex hull never grows', [
          'The centre of gravity lies inside the convex hull of the positions, so every destination does.',
          'Invariant: no robot ever leaves the current convex hull.',
          'Progress: fairness makes every robot move, so the hull keeps shrinking and its diameter tends to 0 (proof idea in class).',
          'Cohen and Peleg prove that the centre of gravity rule converges for any n, even under ASYNC (next lecture).'],
        [C('m1-hull', 'Invariant and progress: the convex hull', 'solvability', 'invariant potential convex hull diameter', ['m1-convergence', 'm1-cog'])]),
      S('Simulator', 'sim-ssync', 'Some robots at a time in the simulator', [], sim='gather-ssync'),
      S('Focus', 'focus', 'What the solution focused on', [
          'Solvability: once robots stop acting together, gathering needs more than positions.',
          'The fix in this lecture: relax gathering to convergence, which the same rule solves.',
          'Next lecture: remove the rounds as well.']),
  ],
  summary=['SSYNC: in each round only some robots act.',
           'Without multiplicity detection, gathering is impossible in SSYNC, for every n ≥ 2.',
           'Convergence survives: under the centre of gravity rule the convex hull keeps shrinking.'],
  reading=[('Gathering without multiplicity detection', 'problem/gathering/no-multiplicity/'), ('Convergence', 'problem/convergence/'),
           ('Weak robots in the plane', 'overview/weak-robots/')])

L(n=3, module='1', title='No rounds: convergence under ASYNC',
  sub='Robots that act on old snapshots',
  assumption=('async', 'ASYNC (asynchronous): no rounds; each Look, Compute and Move takes an arbitrary finite time', 'scheduler', 'removes'),
  needs=['ssync'], focus=['solvability'],
  bridge=('Convergence under SSYNC', [
      'Under SSYNC a robot always moves on a snapshot that is still true.',
      'The convex hull shrank, so the robots converged.',
      'Today we remove the rounds, and snapshots can go out of date.']),
  slides=[
      S('Motivation', 'why-async', 'What if every robot keeps its own time?', [
          'Robots run on separate clocks. Each Look, Compute and Move takes a time the robot does not control.',
          'A robot may look while another robot is halfway through a move.',
          'ASYNC is the weakest scheduler: an algorithm that works under ASYNC works under every scheduler.']),
      S('Assumption', 'a-async', 'Removed: rounds', [
          'ASYNC: each cycle of each robot has an arbitrary finite length, and cycles of different robots overlap freely.',
          'Time is counted in epochs. An epoch is a shortest interval in which every robot completes at least one cycle.',
          'Why the removal matters: a robot may compute on a snapshot that is no longer true, and move on it.'],
        [C('a-async', 'ASYNC: cycles of arbitrary length; epochs', 'solvability', 'async asynchronous epoch', ['a-ssync'])]),
      S('Assumption', 'sched-hierarchy', 'How results move between schedulers', [
          'An algorithm that works under ASYNC also works under SSYNC and FSYNC.',
          'An impossibility under FSYNC also holds under SSYNC and ASYNC.',
          'So each relaxation can remove solutions and can never add one.'],
        [C('m1-sched-hierarchy', 'ASYNC ⇒ SSYNC ⇒ FSYNC: how results transfer', 'solvability', 'hierarchy transfer impossibility', ['a-async'])]),
      S('Problem', 'stale', 'What breaks: old snapshots', [
          'Robot A looks. Robot B then moves. Robot A computes and moves on its old snapshot.',
          'Rules that work under SSYNC can fail here: a robot heads for a point computed from positions the others have left.',
          'Question: does convergence with the centre of gravity rule survive?']),
      S('Solution', 'stale-safe', 'Destinations inside the hull stay safe', [
          'An old snapshot shows positions that lay inside the convex hull at the time of the Look.',
          'The hull never grows, so the old centre of gravity still lies inside the current hull.',
          'A robot moving on an old snapshot therefore never pushes the hull outwards.'],
        [C('m1-stale', 'Moves on old snapshots stay inside the hull', 'solvability', 'stale snapshot old view hull', ['m1-hull', 'a-async'])]),
      S('Correctness', 'cog-async-proof', 'Convergence under ASYNC', [
          'Cohen and Peleg: moving to the centre of gravity makes oblivious robots converge in ASYNC, for any n.',
          'The invariant is the one from Lecture 2: no robot leaves the convex hull.',
          'The progress argument is harder than under SSYNC; its outline is given in class.']),
      S('Simulator', 'sim-async', 'Robots on their own clocks in the simulator', [], sim='gathering'),
      S('Focus', 'focus', 'What the solution focused on', [
          'Solvability: convergence survives the weakest scheduler.',
          'Time is open: Mobility Matters records no bound on the number of epochs for convergence in ASYNC.',
          'Next lecture: gathering under ASYNC, with one extra bit of vision.']),
  ],
  summary=['ASYNC: cycles of arbitrary length, so robots act on old snapshots.',
           'Results for ASYNC hold under SSYNC and FSYNC; impossibilities move the other way.',
           'The centre of gravity rule still converges, because every destination stays inside the hull.'],
  reading=[('Convergence, ASYNC', 'problem/convergence/async/'), ('Mobile robots in the plane', 'model/mobile-robots-in-the-plane/')])

L(n=4, module='1', title='Multiplicity detection: gathering under ASYNC',
  sub='Seeing that a point holds more than one robot',
  assumption=('multiplicity', 'Weak multiplicity detection: a robot sees whether a point holds one robot or more', 'multiplicity detection', 'adds'),
  needs=['async'], focus=['solvability'],
  bridge=('Convergence is not gathering', [
      'Under ASYNC the centre of gravity rule makes robots converge, but they may never meet.',
      'Without multiplicity detection, no algorithm gathers them under SSYNC or ASYNC (Lecture 2).',
      'Today we keep ASYNC and add one extra bit of vision.']),
  slides=[
      S('Motivation', 'why-mult', 'What a snapshot shows', [
          'Several robots at one point form a multiplicity.',
          'A point robot cannot tell, from positions alone, how many robots stand at a point.',
          'Once robots start meeting, the snapshot must say something about multiplicities.']),
      S('Assumption', 'a-multiplicity', 'Three levels of multiplicity detection', [
          'None: a point looks the same with one robot or many.',
          'Weak: a robot sees whether a point holds one robot or more than one.',
          'Strong: a robot sees the exact number.',
          'Why it is needed: without it, gathering is impossible in SSYNC and ASYNC (Lecture 2).'],
        [C('a-multiplicity', 'Multiplicity detection: none, weak, strong', 'solvability', 'multiplicity weak strong tower', ['m1-ssync-impossible'])]),
      S('Problem', 'gathering-n3', 'Gathering n ≥ 3 robots in ASYNC', [
          'The task of Lecture 1, now under ASYNC with non-rigid moves.',
          'Robots are oblivious and disoriented, and detect multiplicities weakly.',
          'Two robots are excluded: rendezvous behaves differently (Lecture 5).']),
      S('Solution', 'gather-weak', 'Make one multiplicity point and keep it unique', [
          'Once a single point holds more than one robot, it is a target every robot can recognise.',
          'From a configuration without multiplicity, move robots so that exactly one multiplicity point appears.',
          'Every other robot then moves to it, without creating a second multiplicity on the way.',
          'The case analysis by configuration type is the heart of the proof (outline in class).'],
        [C('m1-gather-weak', 'Gathering n ≥ 3 robots with weak multiplicity detection', 'solvability', 'unique multiplicity point async', ['a-multiplicity'])]),
      S('Correctness', 'gather-weak-proof', 'The multiplicity point stays unique', [
          'Invariant: after it forms, the multiplicity point stays unique.',
          'ASYNC hazard: a robot moves on an old snapshot, so destinations must stay safe for every possible delay.',
          'Mobility Matters: Cieliebak, Flocchini, Prencipe and Santoro show that n ≥ 3 oblivious, disoriented ASYNC robots with non-rigid moves and weak multiplicity detection gather from any start.'],
        [C('m1-unique-target', 'Invariant: a unique target point', 'solvability', 'invariant unique multiplicity', ['m1-gather-weak', 'm1-stale'])]),
      S('Focus', 'focus', 'What the solution focused on', [
          'Solvability: one bit of extra vision (one robot or more) makes gathering possible again under ASYNC.',
          'Time: Mobility Matters lists the number of epochs for ASYNC gathering with weak multiplicity detection as open.',
          'Next lecture: what goes wrong with two robots, and memory in the form of a light.'],
        [C('m1-open-epochs', 'Open: epochs for ASYNC gathering', 'time', 'open problem epochs', ['m1-gather-weak'])]),
  ],
  summary=['Multiplicity detection: none, weak, strong.',
           'With weak multiplicity detection, n ≥ 3 robots gather in ASYNC: create one multiplicity point, keep it unique.',
           'The number of epochs needed is open.'],
  reading=[('Gathering, ASYNC with weak multiplicity detection', 'problem/gathering/async-weak/'), ('Gathering across models', 'overview/gathering-across-models/')])

L(n=5, module='1', title='Lights: rendezvous of two robots',
  sub='A constant number of colours as memory and communication',
  assumption=('lights', 'Lights (LUMI): a light with a few colours that every robot sees', 'memory and lights', 'adds'),
  needs=['ssync', 'async'], focus=['solvability', 'memory'],
  bridge=('Gathering for n ≥ 3 robots', [
      'Weak multiplicity detection let n ≥ 3 robots gather in ASYNC.',
      'With two robots there is no third robot to break ties.',
      'Today: two robots, and the first form of memory.']),
  slides=[
      S('Motivation', 'rv-plane', 'Two robots must meet', [
          'Rendezvous is gathering with n = 2.',
          'In FSYNC it is easy: both move to the midpoint.',
          'In SSYNC the scheduler may activate only one robot, and the two robots can be kept symmetric.'],
        [C('m1-rendezvous', 'Rendezvous of two robots', 'solvability', 'rendezvous two robots midpoint', ['m1-gathering'])]),
      S('Assumption', 'why-lights', 'Two oblivious robots cannot meet in SSYNC', [
          'Suzuki and Yamashita: two oblivious robots without a common orientation cannot meet in SSYNC.',
          'Proof idea: choose the robots\' frames so that their views are symmetric, and choose whom to activate so that they never coincide.',
          'Rendezvous was the first task to separate SSYNC from FSYNC.'],
        [C('m1-rv-impossible', 'Impossibility of rendezvous for oblivious robots in SSYNC', 'solvability', 'impossibility symmetry adversary', ['m1-rendezvous', 'a-ssync'])],
        fig='rendezvous'),
      S('Assumption', 'a-lights', 'Lights: memory and communication with c colours', [
          'Each robot carries a light showing one of c colours, set during Compute.',
          'The light persists between cycles, so it is memory.',
          'Other robots see it in their Look, so it is also communication.',
          'The number of colours is a measure: how much memory does a task need?'],
        [C('a-lights', 'Luminous robots (LUMI)', 'memory', 'light colours luminous memory communication', ['a-oblot'])]),
      S('Problem', 'rv-lights-problem', 'Rendezvous with lights in ASYNC', [
          'Two robots, ASYNC scheduler, non-rigid moves, any initial colours.',
          'How many colours are needed?']),
      S('Solution', 'rv-lights', 'Colours tell each robot what the other is doing', [
          'A robot reads the other robot\'s colour to learn which phase it is in.',
          'Colours decide who moves to whom, or both to the midpoint, without races caused by old snapshots.',
          'Heriban, Défago and Tixeuil: 2 colours suffice in ASYNC with non-rigid moves, from any initial colours, and 2 is optimal.'],
        [C('m1-rv-lights', 'Rendezvous with two colours in ASYNC', 'memory', 'two colours optimal self-stabilizing', ['a-lights', 'm1-rv-impossible'])]),
      S('Correctness', 'rv-lights-proof', 'Every reachable state leads to a meeting', [
          'Enumerate the pairs (colour, position) a robot can observe; show every reachable state leads to a meeting.',
          'Self-stabilising: correct from any initial colours.',
          'Lower bound, in SSYNC and ASYNC: with one colour the robots are oblivious, and Suzuki and Yamashita apply.']),
      S('Solution', 'rv-fsta-fcom', 'Half a light: internal or external', [
          'FSTA (finite state): a robot sees only its own light, which is internal memory.',
          'FCOM (finite communication): a robot sees only the other robot\'s light, which is a message.',
          'In SSYNC with FCOM, 3 colours suffice and 2 are impossible.',
          'In SSYNC with FSTA, 3 colours suffice with rigid moves, or with non-rigid moves if the robots know δ; 2 are impossible.'],
        [C('m1-fsta-fcom', 'Light models FSTA and FCOM', 'memory', 'fsta fcom internal external light', ['a-lights']),
         C('m1-rv-three', 'Rendezvous in SSYNC with three colours', 'memory', 'three colours fcom fsta', ['m1-fsta-fcom', 'm1-rv-lights'])]),
      S('Focus', 'focus', 'What the solution focused on', [
          'Solvability: one light turns an impossible task into a solvable one.',
          'Memory: 2 colours for rendezvous in ASYNC with full lights; 3 colours in SSYNC with half a light.',
          'Open: whether robots with internal lights (FSTA) can meet in ASYNC at all.',
          'Next lecture: a new model, agents on graphs, where memory is counted in bits.'],
        [C('m1-fsta-async-open', 'Open: FSTA rendezvous in ASYNC', 'solvability', 'open problem fsta async', ['m1-rv-three'])]),
  ],
  summary=['Two oblivious robots cannot meet in SSYNC.',
           'A light is memory and communication; 2 colours suffice for rendezvous in ASYNC, and are optimal.',
           'With only an internal or only an external light, 3 colours suffice in SSYNC; FSTA rendezvous in ASYNC is open.'],
  reading=[('Rendezvous, SSYNC', 'problem/gathering/two-ssync/'), ('Rendezvous with full lights', 'problem/gathering/two-lights/'),
           ('Rendezvous, FCOM, SSYNC', 'problem/gathering/two-fcom-ssync/'), ('Rendezvous, FSTA, SSYNC', 'problem/gathering/two-fsta/'),
           ('Rendezvous, FSTA, ASYNC', 'problem/gathering/two-fsta-async/')])
L(n=6, module='1', title='Agents on graphs: exploring a tree',
  sub='A new model, and memory measured in bits',
  assumption=('graph-agent', 'Agents on graphs: mobile agents on an anonymous port-labelled graph, here a tree', 'model: agents on graphs; topology', 'new model'),
  needs=[], focus=['solvability', 'memory'],
  bridge=('Colours as memory', [
      'For robots in the plane, memory is a light with a few colours.',
      'Robots see positions; on a network there is nothing to see but the current node.',
      'Today: the second model, where agents move along edges and memory is counted in bits.']),
  slides=[
      S('Motivation', 'why-graphs', 'Software and robots that move through a network', [
          'Mobile agents visit the nodes of a network to collect, deliver or check.',
          'Nodes may be anonymous: no names, for privacy or because they are simple devices.',
          'Question: how much memory does an agent need to do anything useful?']),
      S('Assumption', 'a-graph-agent', 'Anonymous port-labelled graphs', [
          'Graph with n nodes, m edges, maximum degree Δ, diameter D; nodes carry no names.',
          'At node v the edges are numbered 1, ..., deg(v): the ports. The two ends of an edge are numbered independently.',
          'An agent sees deg(v) and the port it arrived by; it has persistent memory, counted in bits.',
          'Synchronous rounds: in each round an agent computes and moves through one port or stays.'],
        [C('a-graph-agent', 'Agents on anonymous port-labelled graphs', 'solvability', 'port label anonymous node agent memory bits', ['m1-models'])],
        fig='portgraph'),
      S('Assumption', 'why-tree', 'Why start with trees', [
          'On arbitrary graphs an agent cannot recognise a node it has seen before.',
          'Budach: no finite automaton explores every graph.',
          'On a tree there is only one way back: the topology does part of the work.'],
        [C('m1-topology', 'Topology as an assumption: trees', 'solvability', 'tree topology budach automaton', ['a-graph-agent'])]),
      S('Problem', 'explore-tree', 'Perpetual exploration of a tree', [
          'One agent starts at some node of an unknown tree.',
          'Perpetual exploration: every node is visited, and the agent need not stop.',
          'How many bits of memory are needed?'],
        [C('m1-exploration', 'Graph exploration: perpetual, with stop, with return', 'solvability', 'exploration perpetual stop return', ['a-graph-agent'])]),
      S('Solution', 'basic-walk', 'Leave by the next port', [
          'Arriving at a node by port p, leave by port (p mod deg(v)) + 1.',
          'On a tree this walk traverses every edge once in each direction, then repeats.',
          'The agent only has to remember the port it entered by: about log Δ bits.'],
        [C('m1-basic-walk', 'The next port walk on trees', 'solvability', 'basic walk dfs euler tour', ['m1-exploration', 'm1-topology'])]),
      S('Correctness', 'basic-walk-proof', 'Why the walk works, and its memory', [
          'The walk follows the boundary of the tree drawn with ports in cyclic order: an Euler tour of the doubled edges.',
          'Upper bound: storing one port takes O(log Δ) bits.',
          'Mobility Matters: on trees of maximum degree Δ, perpetual exploration needs Θ(log Δ) bits.'],
        [C('m1-tree-memory', 'Θ(log Δ) bits for perpetual tree exploration', 'memory', 'memory log delta port', ['m1-basic-walk'])]),
      S('Focus', 'focus', 'What the solution focused on', [
          'Solvability on trees, then memory: Θ(log Δ) bits, tight.',
          'Stopping is harder: on trees, exploration with stop without knowing n has an open memory gap.',
          'Next lecture: arbitrary graphs, made explorable by knowing a bound on n.']),
  ],
  summary=['Agents on anonymous port-labelled graphs; memory in bits.',
           'On a tree, leaving by the next port explores perpetually.',
           'On trees of maximum degree Δ, Θ(log Δ) bits are necessary and sufficient for perpetual exploration.'],
  reading=[('Mobile agents on graphs', 'model/mobile-agents-on-graphs/'), ('Exploration, trees, perpetual', 'problem/exploration/trees-perpetual/'),
           ('Finding your way', 'overview/finding-your-way/')])

L(n=7, module='1', title='Knowledge: exploring with stop',
  sub='What a bound on the size of the graph buys',
  assumption=('knowledge-n', 'Knowledge of n: the agent knows an upper bound on n; the graph is arbitrary', 'knowledge of the graph', 'adds'),
  needs=['graph-agent'], focus=['solvability', 'memory', 'time'],
  bridge=('Trees with Θ(log Δ) bits', [
      'On trees the next port walk explores perpetually.',
      'On arbitrary graphs an agent cannot recognise where it has been.',
      'And to stop, it must be sure that it has seen everything.']),
  slides=[
      S('Motivation', 'why-stop', 'Why stopping matters', [
          'An agent that never stops cannot report, return, or start the next task.',
          'Exploration with stop: visit every node, then halt.',
          'Treasure hunt asks for less: reach one unknown node, at a cost depending on its distance.']),
      S('Assumption', 'why-knowledge', 'Without knowledge, the agent cannot stop', [
          'If two graphs look the same to the agent up to some time, it acts the same in both.',
          'Attach unexplored nodes to a graph where they are never seen: the agent cannot tell.',
          'Mobility Matters: without a bound on n and without a way to mark a node, an agent can never be sure it has seen everything.'],
        [C('m1-indistinguishability', 'Indistinguishability arguments', 'solvability', 'indistinguishable executions impossibility', ['m1-exploration'])]),
      S('Assumption', 'a-knowledge-n', 'A known upper bound on n', [
          'By default agents know nothing about n, m, Δ, D or the number of agents.',
          'A result says what it assumes: a bound on n, a map, or a sense of direction.',
          'Today: the agent knows an upper bound on n.'],
        [C('a-knowledge-n', 'Knowledge of the graph: a bound on n', 'solvability', 'knowledge bound n map', ['m1-indistinguishability'])]),
      S('Problem', 'explore-stop', 'Exploration with stop in an arbitrary graph', [
          'One agent, anonymous graph, upper bound on n known.',
          'Visit every node and stop. Count memory (bits) and time (moves).']),
      S('Solution', 'ues', 'Follow a universal exploration sequence', [
          'A sequence of port offsets that, followed from any start, visits every node of every graph up to size n.',
          'The agent follows it step by step, then stops.',
          'Reingold: such sequences can be computed in logarithmic space, so an agent with O(log n) bits explores and stops in polynomial time.'],
        [C('m1-ues', 'Universal exploration sequences', 'memory', 'ues reingold log space', ['a-knowledge-n'])]),
      S('Correctness', 'random-walk', 'Universality, and random walks', [
          'Correctness: universality of the sequence for all graphs of size at most the bound.',
          'A random walk covers any graph in expected 2m(n − 1) steps.',
          'With a step counter and a bound on n, it stops after exploring, with good probability.'],
        [C('m1-random-walk', 'Exploration by random walk', 'time', 'random walk cover time', ['m1-exploration'])]),
      S('Simulator', 'sim-treasure', 'Treasure hunt by exploration sequences in the simulator', [], sim='treasure'),
      S('Focus', 'focus', 'What the solution focused on', [
          'Solvability: knowing a bound on n makes stopping possible.',
          'Memory: O(log n) bits; time: polynomial, with a large exponent.',
          'Module 2 next: coordination, starting with symmetry in the plane.']),
  ],
  summary=['Without a bound on n or a marker, exploration with stop is impossible.',
           'With a bound on n, universal exploration sequences give an agent with O(log n) bits that explores and stops.',
           'A random walk covers a graph in expected 2m(n − 1) steps.'],
  reading=[('Exploration with stop', 'problem/exploration/stop/'), ('Known n', 'problem/exploration/known-n/'),
           ('Treasure hunt', 'problem/treasure-hunt/'), ('Finding your way', 'overview/finding-your-way/')])

# ---------------------------------------------------------------- Module 2
L(n=8, module='2', title='Symmetry and leader election in the plane',
  sub='When can identical robots agree on one of them?',
  assumption=('chirality', 'Chirality: a shared clockwise direction, compared with no agreement', 'orientation and chirality', 'adds'),
  needs=['oblot'], focus=['solvability'],
  bridge=('Assumptions that make tasks solvable', [
      'Synchrony, multiplicity detection, lights and knowledge each made a task solvable.',
      'Lecture 5 showed the common enemy: symmetric robots that the adversary keeps symmetric.',
      'Module 2 asks how coordination breaks symmetry, starting in the plane.']),
  slides=[
      S('Motivation', 'why-leader', 'Why elect a leader?', [
          'Many algorithms are easy once one robot is distinguished.',
          'A leader can fix a common coordinate system for everyone.',
          'Anonymous robots can only use their positions to choose one.']),
      S('Assumption', 'symmetricity', 'Symmetric robots stay symmetric', [
          'The symmetricity ρ(R) of a configuration R is the order of its rotational symmetry about the centre of its smallest enclosing circle.',
          'If ρ(R) > 1, robots in symmetric positions can be given symmetric frames and activated together.',
          'They then compute symmetric moves forever: no single leader can emerge.'],
        [C('m2-symmetricity', 'Symmetricity of a configuration', 'solvability', 'symmetricity rotation smallest enclosing circle', ['m1-rv-impossible'])],
        fig='symmetry'),
      S('Assumption', 'a-chirality', 'Four levels of agreement on orientation', [
          'Disoriented: each robot has its own axes, unit and handedness.',
          'Chirality: all robots agree on what clockwise means.',
          'One axis: all agree on one direction (say North). Compass: all agree on both axes.',
          'Today we compare no agreement with chirality.'],
        [C('a-chirality', 'Orientation: chirality, one axis, compass', 'solvability', 'chirality handedness compass axis frame', ['a-oblot'])]),
      S('Problem', 'le-plane', 'Leader election in the plane', [
          'n anonymous robots at distinct points must agree on a single robot.',
          'Each robot decides from its own snapshot.',
          'Which configurations allow it, with and without chirality?'],
        [C('m2-le-plane', 'Leader election in the plane', 'solvability', 'leader election anonymous positions', ['m2-symmetricity'])]),
      S('Solution', 'sec-strings', 'Read the configuration around the smallest enclosing circle', [
          'The smallest enclosing circle is unique and every robot computes it from its snapshot.',
          'Describe the configuration as a cyclic string of angles and distances seen from the centre.',
          'Elect the robot whose string is lexicographically smallest, when the smallest string is unique.',
          'Without chirality, read the string in both directions.'],
        [C('m2-sec', 'Smallest enclosing circle and string encodings', 'solvability', 'smallest enclosing circle string lexicographic', ['m2-le-plane', 'a-chirality'])]),
      S('Correctness', 'lyndon', 'An exact characterisation', [
          'If the smallest rotation is unique, every robot computes the same leader.',
          'If not, the configuration has a symmetry that the adversary can preserve.',
          'Mobility Matters: Dieudonné, Levé, Petit and Villain characterise when leader election is possible, using Lyndon words, with and without chirality.']),
      S('Focus', 'focus', 'What the solution focused on', [
          'Solvability: an exact characterisation of the configurations that admit a leader.',
          'Leader election reappears as the core of pattern formation (Lecture 14).',
          'Next lecture: when the start is symmetric, randomness can break the tie.']),
  ],
  summary=['Symmetricity measures how symmetric a configuration is.',
           'Symmetric robots can be kept symmetric, so no leader emerges.',
           'Leader election is characterised by strings around the smallest enclosing circle.'],
  reading=[('Leader election in the plane', 'problem/leader-election-plane/'), ('Symmetry is the adversary', 'overview/symmetry-breaking/')])

L(n=9, module='2', title='Randomness: scattering',
  sub='Breaking symmetry with coin flips',
  assumption=('randomness', 'Randomized algorithms: each robot may flip coins', 'randomness', 'adds'),
  needs=['async', 'multiplicity'], focus=['solvability', 'time'],
  bridge=('Symmetric starts defeat leader election', [
      'A deterministic algorithm cannot break a symmetry that the adversary preserves.',
      'The strongest symmetry: several robots on the same point.',
      'Today: random bits.']),
  slides=[
      S('Motivation', 'why-scatter', 'Robots on top of each other', [
          'After a collision, or at the start, several robots may share a point.',
          'Most algorithms in the plane assume robots at distinct points.',
          'Scattering is the task of making all positions distinct again.']),
      S('Assumption', 'why-random', 'Deterministic scattering is impossible', [
          'Two robots at the same point see the same configuration.',
          'The adversary gives them the same frame and activates them together: they compute the same move.',
          'Dieudonné and Petit: scattering is deterministically impossible.'],
        [C('m2-scatter-impossible', 'Deterministic impossibility of scattering', 'solvability', 'co-located identical robots', ['m2-symmetricity', 'a-multiplicity'])]),
      S('Assumption', 'a-randomness', 'Random bits', [
          'Each robot may draw random bits during Compute.',
          'The adversary does not see future coin flips.',
          'Guarantees become probabilistic: with probability 1, or in expectation.'],
        [C('a-randomness', 'Randomized algorithms', 'solvability', 'random bits probability expected', ['m2-scatter-impossible'])]),
      S('Problem', 'scattering', 'Scattering', [
          'n robots, several possibly at the same point.',
          'Reach and keep a configuration in which all positions are distinct.',
          'SSYNC scheduler, strong multiplicity detection.'],
        [C('m2-scattering', 'Scattering', 'solvability', 'scattering distinct positions', ['m1-gathering'])]),
      S('Solution', 'scatter-random', 'Move to a random nearby point', [
          'A robot that shares its point picks a random destination in a small region that avoids all other robots.',
          'Two co-located robots choose the same destination with probability 0.',
          'Robots that are already alone stay put.'],
        [C('m2-scatter-random', 'Randomized scattering', 'time', 'random destination expected rounds', ['a-randomness', 'm2-scattering'])]),
      S('Correctness', 'scatter-proof', 'Every multiplicity splits quickly', [
          'Each round, every activated multiplicity splits with probability bounded below.',
          'Mobility Matters: with randomness and strong multiplicity detection, robots scatter in O(1) expected rounds (SSYNC).',
          'With only weak multiplicity detection, O(1) expected rounds is impossible; O(log log n) rounds suffice with an optimal number of random bits.']),
      S('Focus', 'focus', 'What the solution focused on', [
          'Solvability first (impossible deterministically, possible with coins), then time (expected rounds).',
          'Another parameter appears: the number of random bits.',
          'Next lecture: agents on graphs, where identifiers play the role of coins.']),
  ],
  summary=['Deterministic scattering is impossible.',
           'Random bits break the symmetry of co-located robots.',
           'With strong multiplicity detection, O(1) expected rounds in SSYNC.'],
  reading=[('Scattering', 'problem/scattering/'), ('Symmetry is the adversary', 'overview/symmetry-breaking/')])

L(n=10, module='2', title='Identifiers: rendezvous of two agents',
  sub='Labels break symmetry on graphs',
  assumption=('ids', 'Identifiers: agents carry distinct labels', 'identifiers', 'adds'),
  needs=['graph-agent'], focus=['solvability', 'time'],
  bridge=('Coins break symmetry', [
      'In the plane, randomness separated co-located robots.',
      'On graphs, the classical deterministic alternative is a label: a distinct integer per agent.',
      'Today: two agents that must meet in an unknown graph.']),
  slides=[
      S('Motivation', 'why-rv-graph', 'Two agents in a network must meet', [
          'To exchange data, to merge maps, or to coordinate a later task.',
          'Neither knows the graph or where the other is.',
          'Rendezvous on graphs is the oldest coordination problem for agents.']),
      S('Assumption', 'why-ids', 'Identical agents may never meet', [
          'Two identical agents at symmetric positions that start at the same time move symmetrically.',
          'For example, on an oriented ring, opposite agents running the same algorithm stay opposite.',
          'Something must differ: labels, a start delay, or the positions.'],
        [C('m2-graph-symmetry', 'Symmetric positions on graphs', 'solvability', 'symmetric positions synchronous rounds', ['a-graph-agent', 'm1-rv-impossible'])]),
      S('Assumption', 'a-ids', 'Distinct labels', [
          'Each agent has a distinct positive integer label; λ denotes the smaller of the two labels.',
          'Anonymous: no labels. Homonymous: labels may repeat. Labelled: all distinct.',
          'Agents run the same algorithm, with the label as input.'],
        [C('a-ids', 'Identifiers: anonymous, homonymous, labelled', 'solvability', 'labels identifiers anonymous homonymous', ['m2-graph-symmetry'])]),
      S('Problem', 'rv-graph', 'Rendezvous of labelled agents', [
          'Two agents start at different nodes of an unknown connected port-labelled graph.',
          'Synchronous: they must be at the same node in the same round.',
          'Cost: number of rounds, as a function of n and the labels.'],
        [C('m2-rv-graph', 'Rendezvous of two agents in a graph', 'solvability', 'rendezvous graph rounds', ['a-ids', 'm1-exploration'])]),
      S('Solution', 'rv-label-schedule', 'Turn the label into a schedule', [
          'Write the label in binary; each bit decides a block: explore, or wait.',
          'Make sure the two schedules differ in some block in which one agent waits while the other explores.',
          'Exploration needs a procedure that covers the graph: on trees a full traversal, in general graphs exploration sequences.'],
        [C('m2-label-schedule', 'Schedules driven by labels', 'time', 'binary label explore wait', ['m2-rv-graph', 'm1-ues'])]),
      S('Correctness', 'rv-trees', 'Why the agents meet, and how fast', [
          'Correctness: in the differing block one agent sits still while the other visits every node.',
          'Trees: O(n + log λ) rounds, even with arbitrary delay; no algorithm is faster on all trees with n nodes.',
          'Arbitrary graphs: polynomial in n and log λ; Mobility Matters records the gap between the bounds.'],
        [C('m2-rv-tree-time', 'Optimal rendezvous time on trees', 'time', 'trees n log lambda optimal', ['m2-label-schedule'])]),
      S('Focus', 'focus', 'What the solution focused on', [
          'Solvability with labels, then time: optimal on trees, a remaining gap on general graphs.',
          'Rendezvous with a static partner is treasure hunt (Lecture 7).',
          'Next lecture: drop the labels again and count memory.']),
  ],
  summary=['Identical agents at symmetric positions may never meet.',
           'Distinct labels turn into schedules of exploring and waiting.',
           'On trees, rendezvous takes O(n + log λ) rounds, optimally.'],
  reading=[('Rendezvous', 'problem/rendezvous/'), ('Labelled agents in trees', 'problem/rendezvous/labelled-trees/'),
           ('Meeting at one place', 'overview/gathering-across-models/')])

L(n=11, module='2', title='Anonymous agents: rendezvous with little memory',
  sub='Identical agents that start asymmetrically',
  assumption=('asymmetric-start', 'Asymmetric starts: no labels; the start positions are asymmetric, or one agent starts later', 'identifiers; initial configuration', 'changes'),
  needs=['graph-agent', 'ids'], focus=['memory'],
  bridge=('Labels give a schedule', [
      'Labelled agents meet; on trees, optimally fast.',
      'Labels cost memory too: the agent must store and read its label.',
      'Today: identical agents, and the memory they need.']),
  slides=[
      S('Motivation', 'why-anonymous', 'Identical, cheap agents', [
          'Cheap agents built in bulk may have no identifiers at all.',
          'Then only the graph and the start can break symmetry.',
          'The question moves down the hierarchy: how little memory suffices?']),
      S('Assumption', 'a-asymmetric-start', 'Asymmetric positions or a delay', [
          'Remove the labels (back to anonymous agents).',
          'Assume instead that the two start nodes are not symmetric in the graph, or that the start is delayed long enough.',
          'Why: with symmetric positions and a simultaneous start, identical agents never meet (Lecture 10).'],
        [C('a-asymmetric-start', 'Asymmetric starts and start delays', 'solvability', 'asymmetric start delay anonymous', ['m2-graph-symmetry'])]),
      S('Problem', 'rv-anon', 'Rendezvous of identical agents', [
          'Two identical deterministic agents in an unknown graph.',
          'Which start pairs allow rendezvous, and how many bits of memory does it take?']),
      S('Solution', 'rv-anon-idea', 'Let the graph supply the label', [
          'Each agent computes a description of the graph as seen from its start node.',
          'If the start nodes are not symmetric, the two descriptions differ.',
          'Use the difference as a label in a schedule of exploring and waiting.'],
        [C('m2-view-label', 'Views of the graph as labels', 'memory', 'view quotient graph description', ['a-asymmetric-start', 'm2-label-schedule'])]),
      S('Correctness', 'rv-anon-memory', 'Logarithmic memory suffices', [
          'Identical agents meet whenever their positions are asymmetric, or are symmetric with a long enough delay.',
          'Θ(log n) bits suffice when the positions are not symmetric.',
          'Trees with simultaneous start: Θ(log ν + log log n) bits for ν leaves; with delay Θ(log n), an exponential gap.'],
        [C('m2-rv-memory', 'Memory for anonymous rendezvous', 'memory', 'log n bits trees leaves', ['m2-view-label'])]),
      S('Focus', 'focus', 'What the solution focused on', [
          'Memory: logarithmic, and on trees it depends on whether the start is simultaneous.',
          'Solvability was settled first: exactly the asymmetric starts (or delayed ones).',
          'Next lecture: many agents, and electing a leader among them.']),
  ],
  summary=['Without labels, asymmetric positions or a start delay break symmetry.',
           'The graph seen from the start node can serve as a label.',
           'Θ(log n) bits suffice for asymmetric positions.'],
  reading=[('Anonymous agents: memory', 'problem/rendezvous/anonymous/'), ('Anonymous agents in trees', 'problem/rendezvous/anonymous-trees-simultaneous/')])

L(n=12, module='2', title='Teams of agents: leader election',
  sub='Many labelled agents that talk when they meet',
  assumption=('local-comm', 'Local communication: a team of n labelled agents that talk when they share a node', 'communication; number of agents', 'adds'),
  needs=['graph-agent', 'ids'], focus=['time', 'memory'],
  bridge=('Two agents meet', [
      'Two agents meet, with labels or with asymmetric starts.',
      'With many agents, one agent can coordinate the rest once it is chosen.',
      'Today: n agents with labels, talking only when co-located.']),
  slides=[
      S('Motivation', 'why-le-agents', 'Why a team needs a leader', [
          'A leader can collect information, assign roles and decide when the task is done.',
          'Graph problems solved by agents (spanning trees, independent sets, dominating sets) often start with one.',
          'Leader election by agents is a recent line of work in Mobility Matters.']),
      S('Assumption', 'a-local-comm', 'Communication on the same node', [
          'Communication models: none, local (agents on the same node), h-hop, global.',
          'Today: local. Agents compute only by moving and by talking with agents on the same node.',
          'Why: without communication, agents cannot even learn that they are not alone.'],
        [C('a-local-comm', 'Communication models: none, local, h-hop, global', 'solvability', 'communication local global co-located', ['a-ids'])]),
      S('Problem', 'le-agents', 'Leader election by agents', [
          'n agents with distinct labels on an anonymous n node graph.',
          'Start: all on one node (rooted), one per node (dispersed), or arbitrary.',
          'All agents must agree on one leader. Count rounds and bits per agent.'],
        [C('m2-le-agents', 'Leader election by agents', 'time', 'leader election agents rounds', ['a-local-comm', 'm2-rv-graph'])]),
      S('Solution', 'le-agents-idea', 'Candidates compare labels when they meet', [
          'Every agent starts as a candidate for leader.',
          'When two candidates meet on a node, the candidate with the larger label drops out.',
          'The difficulty is to make candidates meet quickly without knowing the graph.',
          'The algorithm of Kshemkalyani et al. (DISC 2024) and its analysis are covered in class.']),
      S('Correctness', 'le-agents-bounds', 'Exactly one label survives', [
          'Labels are distinct, so exactly one candidate can survive every comparison.',
          'Mobility Matters: without knowledge of the graph, O(n) rounds with O(log n) bits.',
          'Knowing n and Δ: O(n log² n + DΔ log n) rounds with O(log n) bits.'],
        [C('m2-le-agents-time', 'Leader election in O(n) rounds with O(log n) bits', 'time', 'linear rounds logarithmic memory', ['m2-le-agents'])]),
      S('Focus', 'focus', 'What the solution focused on', [
          'Time first (rounds), then memory (bits per agent).',
          'Gathering in graphs is the sibling task: labelled agents gather even without talking.',
          'Next lecture: how much communication a team really needs.']),
  ],
  summary=['Local communication: agents talk only when on the same node.',
           'Leader election by agents: merge territories, keep the smallest label.',
           'O(n) rounds and O(log n) bits without knowledge of the graph.'],
  reading=[('Leader election by agents', 'problem/leader-election-agents/'), ('Gathering in graphs', 'problem/gathering-graphs/')])

L(n=13, module='2', title='Communication: collaborative tree exploration',
  sub='How much faster is a team, and what must it say?',
  assumption=('comm-range', 'Communication range: none, whiteboards only, or complete', 'communication', 'changes'),
  needs=['graph-agent', 'local-comm'], focus=['time'],
  bridge=('Local communication', [
      'Agents that talk when co-located elect a leader in O(n) rounds.',
      'How much does a team gain from communication, and from which kind?',
      'Today: k agents explore a tree together.']),
  slides=[
      S('Motivation', 'why-collab', 'A team should be faster than one agent', [
          'One agent explores a tree with n nodes in about 2n moves.',
          'k agents could, ideally, share the work: about n/k + D rounds.',
          'How close can an online team get without knowing the tree?']),
      S('Assumption', 'a-comm-range', 'What the team can say', [
          'Complete communication: every agent knows what every other has seen.',
          'Whiteboards only: agents write and read at the node they occupy.',
          'No communication: each agent is on its own.',
          'Why it matters: without communication, k agents are no faster than one.'],
        [C('a-comm-range', 'Communication range of a team', 'time', 'complete whiteboard silent communication', ['a-local-comm'])]),
      S('Problem', 'collab-trees', 'Collaborative tree exploration', [
          'k agents start at the root of an unknown tree with n nodes and depth D.',
          'In each round every agent traverses at most one edge; the team must visit every node.',
          'Measure: the competitive ratio against the offline optimum Θ(n/k + D).'],
        [C('m2-collab', 'Collaborative exploration and its competitive ratio', 'time', 'team exploration competitive ratio', ['m1-exploration', 'a-comm-range'])]),
      S('Solution', 'collab-idea', 'Split the team at unexplored branches', [
          'At a node with unexplored subtrees, divide the agents among them as evenly as possible.',
          'Agents that finish a subtree return and are reassigned.',
          'Fraigniaud, Gąsieniec, Kowalski and Pelc: splitting the team at branches gives an O(k / log k) competitive ratio.'],
        [C('m2-collab-split', 'Splitting the team at branches', 'time', 'split agents subtrees', ['m2-collab'])]),
      S('Correctness', 'collab-bounds', 'Known competitive ratios', [
          'Complete communication: the best known competitive ratio is O(log² k); for every k, some trees force a ratio of Ω(log k / log log k).',
          'Whiteboards only: the original algorithm still gives O(k / log k).',
          'No communication: k agents are no faster than one.',
          'Graphs with cycles: it is not known whether any algorithm beats depth-first search by more than a constant.']),
      S('Focus', 'focus', 'What the solution focused on', [
          'Time, through the competitive ratio, and its price as communication weakens.',
          'With k = n agents, exploration becomes dispersion (Lecture 21).',
          'Module 3 next: forming patterns in the plane.']),
  ],
  summary=['Competitive ratio against the offline optimum Θ(n/k + D).',
           'Complete communication: the ratio is O(log² k), and some trees force Ω(log k / log log k).',
           'No communication: no speed gain at all.'],
  reading=[('Collaborative exploration', 'problem/collaborative-exploration/'), ('From exploration to dispersion', 'overview/exploration-to-dispersion/')])

# ---------------------------------------------------------------- Module 3
L(n=14, module='3', title='Agreement: arbitrary pattern formation',
  sub='Which shapes can robots form, and from where?',
  assumption=('compass', 'Stronger agreement: one common axis, or a full compass', 'orientation and chirality', 'adds'),
  needs=['oblot', 'chirality'], focus=['solvability'],
  bridge=('Breaking symmetry', [
      'Lecture 8: leader election in the plane is decided by symmetry.',
      'Pattern formation generalises gathering: form any given shape.',
      'Today: how much agreement on orientation pattern formation needs.']),
  slides=[
      S('Motivation', 'why-patterns', 'Robots that take a shape', [
          'Formations for coverage, sensing or transport.',
          'Gathering, circle formation and uniform circle formation are special patterns.',
          'Pattern formation became the testbed of the theory of robots in the plane.']),
      S('Assumption', 'why-agreement', 'Symmetry limits the reachable patterns', [
          'With chirality, a pattern F is formable from a configuration R exactly when ρ(R) divides ρ(F).',
          'Without agreement, an arbitrary pattern is formable exactly from the configurations in which a leader can be elected.',
          'Symmetric starts limit which patterns are reachable.'],
        [C('m3-apf-symmetry', 'The symmetry condition for pattern formation', 'solvability', 'rho divides formable', ['m2-symmetricity', 'a-chirality'])]),
      S('Assumption', 'a-compass', 'One axis or a compass', [
          'One axis: all robots agree on the direction North.',
          'Compass: all robots agree on both axes.',
          'Agreement removes the rotations the adversary could exploit.'],
        [C('a-compass', 'One common axis; full compass', 'solvability', 'one axis north compass agreement', ['a-chirality'])]),
      S('Problem', 'apf', 'Arbitrary pattern formation', [
          'Every robot is given the same pattern P of n points, in its own coordinates.',
          'The robots must reach a configuration similar to P (up to translation, rotation, scaling; reflection too without chirality) and stay.',
          'ASYNC, oblivious robots.'],
        [C('m3-apf', 'Arbitrary pattern formation', 'solvability', 'pattern similar formation', ['m1-gathering'])]),
      S('Solution', 'apf-idea', 'Agree on a frame, then fill the pattern', [
          'Use agreement (or an elected leader) to fix a common coordinate system.',
          'Map the pattern to target points in the common frame.',
          'Move robots one at a time to targets, never creating a symmetry or changing the reference.'],
        [C('m3-apf-frame', 'Fix a frame, then place robots', 'solvability', 'common frame targets one at a time', ['m3-apf', 'm2-le-plane'])]),
      S('Correctness', 'apf-results', 'The reference survives every step', [
          'Invariant: the reference (leader or frame) is recognisable in every intermediate configuration.',
          'Compass: any number of robots forms any pattern.',
          'One axis: any odd number of robots forms any pattern; an even number cannot, in the worst case.',
          'With chirality, pattern formation and leader election are equivalent for n ≥ 4.'],
        [C('m3-apf-le', 'Pattern formation versus leader election', 'solvability', 'equivalence leader election n ge 4', ['m3-apf-frame'])]),
      S('Focus', 'focus', 'What the solution focused on', [
          'Solvability: exact conditions, ladder step by ladder step (none, chirality, one axis, compass).',
          'Randomness also helps: with one random bit per cycle, n ≥ 5 robots form any pattern except gathering.',
          'Next lecture: a pattern that needs no agreement at all.']),
  ],
  summary=['Pattern formation is limited by symmetricity: with chirality, ρ(R) must divide ρ(F).',
           'Compass: any pattern; one axis: any pattern for odd n.',
           'With chirality, pattern formation and leader election are equivalent for n ≥ 4.'],
  reading=[('Pattern formation', 'problem/pattern-formation/'), ('Compass', 'problem/pattern-formation/compass/'),
           ('One axis', 'problem/pattern-formation/one-axis/')])

L(n=15, module='3', title='Non-rigid moves: uniform circle formation',
  sub='A pattern that needs no agreement',
  assumption=('non-rigid', 'Non-rigid moves: the adversary may stop a robot after it has moved at least δ', 'movement', 'changes'),
  needs=['oblot'], focus=['solvability'],
  bridge=('Arbitrary patterns need agreement', [
      'Arbitrary patterns need agreement or a leader.',
      'Some patterns are as symmetric as the start can be.',
      'Today: the regular polygon, with the weakest robots and the weakest movement.']),
  slides=[
      S('Motivation', 'why-circle', 'Spread evenly on a circle', [
          'Even spacing on a circle: patrolling a perimeter, or a starting formation.',
          'A regular n-gon has the largest possible rotational symmetry for n points.',
          'So symmetric starts are less of an obstacle.'],
        [C('m3-circle', 'Circle formation', 'solvability', 'circle distinct points', ['m3-apf'])]),
      S('Assumption', 'a-non-rigid', 'Rigid and non-rigid moves', [
          'Rigid: a robot always reaches the destination it computed.',
          'Non-rigid: the adversary may stop it early, but only after a distance δ > 0 (or at the destination).',
          'Today we insist on non-rigid moves and no agreement: the ASYNC robots of Lecture 3.'],
        [C('a-non-rigid', 'Rigid versus non-rigid movement', 'solvability', 'rigid non-rigid delta stop', ['a-oblot'])]),
      S('Problem', 'ucf', 'Uniform circle formation', [
          'n robots at distinct points must reach the vertices of a regular n-gon (any position and size) and stay.',
          'Oblivious, disoriented, ASYNC, non-rigid.'],
        [C('m3-ucf', 'Uniform circle formation', 'solvability', 'regular polygon uniform circle', ['m3-circle', 'a-non-rigid'])],
        fig='ngon'),
      S('Solution', 'ucf-idea', 'First a circle, then even spacing', [
          'A common approach uses the smallest enclosing circle as the target circle.',
          'Move robots onto it without changing it.',
          'Then shift robots along the circle towards equal angles, never breaking the circle.',
          'Special configurations need their own moves (outline in class).'],
        [C('m3-ucf-phases', 'Circle first, then spacing', 'solvability', 'phases smallest enclosing circle angles', ['m3-ucf', 'm2-sec'])]),
      S('Correctness', 'ucf-proof', 'From SSYNC to ASYNC', [
          'Show each phase is entered and left correctly under every ASYNC schedule and every early stop.',
          'Défago and Konagaya (SSYNC): form a circle, then converge towards uniform; Dieudonné, Labbani-Igbida and Petit: first deterministic solution for n ≥ 5 in SSYNC.',
          'Flocchini, Prencipe, Santoro and Viglietta: oblivious, disoriented, non-rigid ASYNC robots form a regular n-gon from any configuration of distinct points, for every n (n = 4 by Mamino and Viglietta).']),
      S('Simulator', 'sim-circle', 'Uniform circle formation in the simulator', [], sim='circle'),
      S('Focus', 'focus', 'What the solution focused on', [
          'Solvability for the weakest robots and movement.',
          'Time is open: can oblivious robots without lights form a uniform circle in O(1) epochs?',
          'Next lecture: robots that block each other\'s view, and lights that restore visibility.'],
        [C('m3-ucf-time-open', 'Open: uniform circle in O(1) epochs without lights', 'time', 'open epochs', ['m3-ucf-phases'])]),
  ],
  summary=['Non-rigid moves: the adversary may stop a robot after δ.',
           'Uniform circle formation is solvable for oblivious, disoriented, non-rigid ASYNC robots, for every n.',
           'Constant time without lights is open.'],
  reading=[('Uniform circle formation', 'problem/uniform-circle-formation/'), ('Circle formation', 'problem/circle-formation/')])

L(n=16, module='3', title='Opacity: mutual visibility',
  sub='Robots that hide each other, and lights that help',
  assumption=('opacity', 'Opaque robots: a robot hides the robots behind it on a line of sight', 'opacity', 'adds'),
  needs=['lights', 'async', 'non-rigid'], focus=['memory', 'time'],
  bridge=('The weakest robots form a circle', [
      'So far every robot saw every other robot.',
      'Real robots are bodies: they block lines of sight.',
      'Today: opaque robots, and lights from Lecture 5 to cope.']),
  slides=[
      S('Motivation', 'why-opacity', 'When robots block the view', [
          'Three collinear robots: the middle one hides the outer two from each other.',
          'Every algorithm that needs a full snapshot breaks.',
          'So first make everyone visible to everyone.']),
      S('Assumption', 'a-opacity', 'Opaque and fat robots', [
          'Opaque point robots hide the robots behind them on the same line of sight.',
          'Fat robots: unit discs that block both view and motion.',
          'Default so far: transparent points.'],
        [C('a-opacity', 'Opaque and fat robots', 'solvability', 'opaque obstruction fat discs', ['a-oblot'])],
        fig='opaque'),
      S('Problem', 'mutual-visibility', 'Mutual visibility', [
          'n opaque robots at distinct points.',
          'Reach a configuration with no three collinear robots, so everyone sees everyone, without collisions.'],
        [C('m3-mutual-visibility', 'Mutual visibility', 'solvability', 'no three collinear', ['a-opacity'])]),
      S('Solution', 'mv-idea', 'Move to the convex hull, coordinated by colours', [
          'Robots inside the hull move out towards its boundary; corners and sides behave differently.',
          'A light announces a robot\'s role and phase, so robots that cannot see everything still avoid conflicts.',
          'Mobility Matters: opaque luminous robots reach mutual visibility in rigid SSYNC with 2 colours, which is optimal.'],
        [C('m3-mv-lights', 'Mutual visibility with two colours', 'memory', 'convex hull colours', ['m3-mutual-visibility', 'a-lights'])]),
      S('Correctness', 'mv-proof', 'No new collinearity, and a trade-off', [
          'Invariant: no move creates a new collinearity or a collision.',
          'Non-rigid SSYNC: 2 colours suffice, optimal; rigid ASYNC: 2 colours suffice, optimal.',
          'Time: O(1) epochs are achievable in rigid ASYNC with 47 colours: more memory buys speed.'],
        [C('m3-colour-time', 'Trading colours for time', 'time', 'colours epochs trade-off', ['m3-mv-lights'])]),
      S('Focus', 'focus', 'What the solution focused on', [
          'Memory (number of colours) first, then time, and the trade-off between them.',
          'Open: non-rigid ASYNC without agreement on an axis.',
          'Next lecture: robots that see only nearby robots.']),
  ],
  summary=['Opaque robots hide each other; mutual visibility removes collinearities.',
           'Two colours suffice and are optimal in several schedulers.',
           'More colours buy constant time.'],
  reading=[('Mutual visibility', 'problem/mutual-visibility/'), ('Lights, ASYNC, rigid', 'problem/mutual-visibility/lights-async-time/')])

L(n=17, module='3', title='Limited visibility: convergence',
  sub='Robots that see only within a radius',
  assumption=('limited-vis', 'Limited visibility: a robot sees only robots within distance V', 'visibility', 'adds'),
  needs=['ssync', 'compass'], focus=['solvability', 'time'],
  bridge=('Robots that block the view', [
      'Opaque robots see less because others block them.',
      'Robots whose sensors have a short range see less because of distance.',
      'Today: back to the first problem of the course, convergence, under limited visibility.']),
  slides=[
      S('Motivation', 'why-limited', 'Sensors with a short range', [
          'Real sensors have a range.',
          'A robot may not even know how many robots exist.',
          'Global rules like the centre of gravity of everyone are no longer computable.']),
      S('Assumption', 'a-limited-vis', 'A visibility radius', [
          'A robot sees only robots within distance V.',
          'Visibility graph: robots joined when within distance V; it is assumed connected at the start.',
          'Why it is hard: moving to the centre of gravity of visible robots can break the visibility graph apart.'],
        [C('a-limited-vis', 'Limited visibility and the visibility graph', 'solvability', 'visibility radius graph connected', ['a-oblot'])],
        fig='visibility'),
      S('Problem', 'conv-limited', 'Convergence with limited visibility', [
          'The task of Lecture 2: get arbitrarily close.',
          'Oblivious, disoriented robots; SSYNC; rigid moves; connected visibility graph at the start.']),
      S('Solution', 'go-to-center', 'Go-To-Center', [
          'Ando, Oasa, Suzuki and Yamashita: move towards the centre of the smallest enclosing circle of the visible robots.',
          'Limit each move so that no currently visible robot can be lost.',
          'Invariant: edges of the visibility graph are never broken.'],
        [C('m3-gtc', 'Go-To-Center and connectivity preservation', 'solvability', 'go to center smallest enclosing circle connectivity', ['a-limited-vis', 'm1-hull'])]),
      S('Correctness', 'gtc-proof', 'Connectivity is kept, and the hull shrinks', [
          'Connectivity: each robot\'s move stays within a region that keeps every neighbour in range.',
          'Progress: the convex hull shrinks within each connected component.',
          'Mobility Matters: oblivious robots under SSYNC with rigid moves converge within each connected component of the visibility graph.']),
      S('Simulator', 'sim-limited', 'Go-To-Center in the simulator', [], sim='limited'),
      S('Focus', 'focus', 'What the solution focused on', [
          'Solvability: convergence is solved under SSYNC and whenever the asynchrony is bounded; full ASYNC is open.',
          'Time, with agreement: with a compass and rigid moves, ASYNC robots gather in time linear in the initial diameter, which is optimal.',
          'Without agreement, FSYNC gathering takes O(Δ₀²) rounds for initial diameter Δ₀.'],
        [C('m3-limited-time', 'Gathering time with limited visibility', 'time', 'linear diameter compass fsync', ['m3-gtc', 'a-compass'])]),
  ],
  summary=['Limited visibility: keep the visibility graph connected.',
           'Go-To-Center converges in SSYNC with rigid moves.',
           'With a compass, gathering time is linear in the initial diameter.'],
  reading=[('Convergence, limited visibility', 'problem/convergence/limited-ssync/'), ('Limited visibility, asynchronous', 'problem/convergence/limited-async/'),
           ('Gathering with a compass, rigid', 'problem/gathering/limited-compass-rigid/')])

L(n=18, module='3', title='Crash faults: gathering despite failures',
  sub='Robots that stop for good',
  assumption=('crash', 'Crash faults: a robot may stop forever at any time', 'faults', 'adds'),
  needs=['ssync', 'multiplicity'], focus=['solvability', 'other'],
  bridge=('Every robot followed the algorithm', [
      'All robots so far followed the algorithm forever.',
      'Hardware fails: a robot can stop.',
      'Today: crash faults, and the gathering problem of Lecture 4.']),
  slides=[
      S('Motivation', 'why-faults', 'What can go wrong', [
          'Crash: a robot stops acting forever.',
          'Mobility fault: a robot stops moving but keeps its light working.',
          'Byzantine: a robot behaves arbitrarily (next lecture).',
          'Each kind of fault changes a different measure, from team size to feasibility.']),
      S('Assumption', 'a-crash', 'Crash faults', [
          'Up to f robots may crash, at any time chosen by the adversary.',
          'A crashed robot stays at its point; the others still see it.',
          'The correct robots must gather; they cannot tell crashed robots from slow ones.'],
        [C('a-crash', 'Crash and mobility faults', 'solvability', 'crash fault mobility fault', ['m1-scheduler'])]),
      S('Problem', 'crash-gathering', 'Gathering the correct robots', [
          'n robots, up to f of which may crash.',
          'All correct robots must reach one point and stay.',
          'SSYNC, weak multiplicity detection, no common orientation.']),
      S('Solution', 'crash-idea', 'Target a point that survives crashes', [
          'Choose a target that the correct robots can always agree on, whoever has crashed.',
          'A multiplicity point is a natural target: crashed robots there do no harm.',
          'Mobility Matters: with weak multiplicity detection and no common orientation, the correct robots gather in SSYNC despite up to n − 1 crashes.'],
        [C('m3-crash-gather', 'Gathering despite up to n − 1 crashes', 'other', 'fault tolerance crashes', ['a-crash', 'm1-gather-weak'])]),
      S('Correctness', 'crash-proof', 'Crashed robots look like slow robots', [
          'A crashed robot is indistinguishable from one the scheduler has not activated yet.',
          'So the algorithm must make progress whichever robots move.',
          'Under ASYNC, known results are weaker: up to ⌊n/2⌋ − 2 crashes for n ≥ 7 from restricted starts (with instantaneous computation).']),
      S('Simulator', 'sim-crash', 'Two crashed robots in the simulator', [], sim='crash'),
      S('Focus', 'focus', 'What the solution focused on', [
          'Solvability, then another parameter: the number of faults tolerated.',
          'Mobility faults with lights: two robots meet at the faulty robot\'s position in ASYNC with exactly 3 colours.',
          'Next lecture: faulty robots that lie.'],
        [C('m3-fault-count', 'Number of faults tolerated as a measure', 'other', 'fault count tolerance', ['m3-crash-gather'])]),
  ],
  summary=['Crash and mobility faults; crashed robots look like slow ones.',
           'With weak multiplicity detection, correct robots gather in SSYNC despite up to n − 1 crashes.',
           'The number of faults tolerated is a measure.'],
  reading=[('Gathering, crash faults', 'problem/gathering/crash/'), ('When agents fail', 'overview/faults-across-models/')])

L(n=19, module='3', title='Byzantine faults: gathering against liars',
  sub='Robots and agents that behave arbitrarily',
  assumption=('byzantine', 'Byzantine faults: a faulty robot or agent may behave arbitrarily', 'faults', 'changes'),
  needs=['crash', 'oblot'], focus=['solvability', 'other'],
  bridge=('Up to n − 1 crashes', [
      'Crashed robots are harmless once they stop.',
      'A Byzantine robot keeps moving, adversarially.',
      'Today: how many Byzantine robots can gathering tolerate?']),
  slides=[
      S('Motivation', 'why-byzantine', 'Faults that act', [
          'A compromised or malfunctioning robot can move to mislead the others.',
          'On graphs a Byzantine agent can also lie in what it says.',
          'Weak Byzantine agents cannot fake their identifiers; strong ones can.']),
      S('Assumption', 'a-byzantine', 'Byzantine robots', [
          'Up to f robots behave arbitrarily, controlled by the adversary.',
          'Why it is harder than crashes: with three robots and one Byzantine robot, gathering and even convergence are impossible in SSYNC.'],
        [C('a-byzantine', 'Byzantine faults, weak and strong', 'solvability', 'byzantine arbitrary weak strong', ['a-crash'])]),
      S('Problem', 'byz-gathering', 'Byzantine gathering in FSYNC', [
          'n robots, up to f Byzantine; FSYNC.',
          'The correct robots must gather at one point.',
          'For which n and f is it possible?']),
      S('Solution', 'byz-idea', 'A target that a minority cannot move', [
          'Choose a target point robust to f outliers (for example, one defined by a majority of positions).',
          'Every correct robot sees the same configuration in FSYNC, so all compute the same target.',
          'Byzantine robots can shift the target only within limits the correct majority controls.'],
        [C('m3-byz-robust', 'Robust targets against Byzantine robots', 'other', 'robust target majority', ['a-byzantine'])]),
      S('Correctness', 'byz-bounds', 'How many Byzantine robots can be tolerated', [
          'Mobility Matters: in FSYNC, gathering tolerates f Byzantine robots when n ≥ 3f + 1.',
          'Round robin, rigid moves, strong multiplicity detection: f ≤ ⌊√n / 2⌋ tolerated; no algorithm tolerates f = ⌈n/2⌉.',
          'On graphs, with f strongly Byzantine agents, f + 1 good agents (n known) or f + 2 (n unknown) are necessary and sufficient to gather.'],
        [C('m3-byz-graphs', 'Byzantine gathering on graphs: f + 1 or f + 2 good agents', 'other', 'byzantine agents good agents', ['a-byzantine', 'm2-rv-graph'])]),
      S('Focus', 'focus', 'What the solution focused on', [
          'Solvability (impossible in SSYNC for three robots), then the number of faults tolerated and the number of good agents.',
          'Byzantine faults also appear in search and evacuation (Lecture 25).',
          'Module 4 next: markers, teams and hostile networks.']),
  ],
  summary=['Three robots with one Byzantine robot cannot gather or converge in SSYNC.',
           'In FSYNC, gathering tolerates f Byzantine robots when n ≥ 3f + 1.',
           'On graphs, f + 1 or f + 2 good agents are needed.'],
  reading=[('Byzantine faults, SSYNC', 'problem/gathering/byzantine-ssync/'), ('Byzantine faults, FSYNC', 'problem/gathering/byzantine-fsync/'),
           ('Gathering in graphs, Byzantine', 'problem/gathering-graphs/byzantine/')])

# ---------------------------------------------------------------- Module 4
L(n=20, module='4', title='Pebbles: exploring without knowing n',
  sub='Exploring with a marker the agent carries',
  assumption=('pebble', 'Pebbles: the agent carries tokens it can drop and pick up', 'node memory and markers', 'changes'),
  needs=['graph-agent'], focus=['solvability', 'memory'],
  bridge=('Exploration with stop needed knowledge', [
      'Exploration with stop needed a bound on n.',
      'Without it, the agent cannot be sure it has seen everything.',
      'Today: replace knowledge by a marker the agent can carry.']),
  slides=[
      S('Motivation', 'why-pebbles', 'Leave a mark, recognise it later', [
          'Breadcrumbs: the oldest exploration trick.',
          'In an anonymous graph, a marker is the only way to recognise a node.',
          'Markers come as whiteboards (memory at nodes) or as movable tokens and pebbles.']),
      S('Assumption', 'a-pebble', 'Pebbles, tokens and whiteboards', [
          'Pebble or token: an object the agent drops at a node and picks up later.',
          'Whiteboard: a little memory at every node that visiting agents read and write.',
          'Why: without a marker or a bound on n, exploration with stop is impossible (Lecture 7).'],
        [C('a-pebble', 'Markers: pebbles, tokens, whiteboards', 'solvability', 'pebble token whiteboard marker', ['m1-indistinguishability'])]),
      S('Problem', 'explore-pebble', 'Exploration with stop and pebbles', [
          'One agent, anonymous graph, nothing known about n.',
          'Visit every node and stop (or return). Count memory and pebbles.']),
      S('Solution', 'pebble-idea', 'Test whether a node is new', [
          'Drop the pebble, walk, and see whether you come back to it; returning to the pebble recognises a node.',
          'Repeating such tests builds a map node by node.',
          'With k ≥ 1 distinct markers, an agent builds a map of the graph in O(mn) moves.'],
        [C('m4-pebble-test', 'Recognising nodes with a pebble', 'solvability', 'pebble test map construction', ['a-pebble', 'm1-exploration'])]),
      S('Correctness', 'pebble-bounds', 'Pebbles against memory', [
          'One pebble makes stopping possible; in the worst case over graphs with n nodes, the agent then needs Ω(log n) bits.',
          'Θ(log log n) pebbles are necessary and sufficient for an agent with constant memory, which explores in polynomial time and returns.',
          'A memoryless automaton explores every connected graph with 2 pebbles, and 2 is the minimum.'],
        [C('m4-pebble-memory', 'Pebbles versus memory', 'memory', 'log log n pebbles constant memory', ['m4-pebble-test'])]),
      S('Focus', 'focus', 'What the solution focused on', [
          'Solvability (a marker replaces knowledge), then memory: a trade-off between bits and pebbles.',
          'Directed graphs, with no way back, need far more memory.',
          'Next lecture: many agents, where settled agents act as markers.']),
  ],
  summary=['A marker replaces knowledge of n.',
           'One pebble makes stopping possible; in the worst case over graphs with n nodes, the agent needs Ω(log n) bits.',
           'Θ(log log n) pebbles suffice for an agent with constant memory.'],
  reading=[('Exploration with one pebble', 'problem/exploration/one-pebble/'), ('Pebbles', 'problem/exploration/pebbles/'),
           ('Map construction', 'problem/map-construction/')])

L(n=21, module='4', title='Rooted starts: dispersion',
  sub='k agents spread out so that each has its own node',
  assumption=('rooted', 'Rooted start: k ≤ n labelled agents start together on one node', 'initial configuration; number of agents', 'adds'),
  needs=['graph-agent', 'ids', 'local-comm'], focus=['time', 'memory'],
  bridge=('Markers recognise nodes', [
      'A pebble lets one agent recognise nodes.',
      'In a team, an agent that stays at a node is a marker for the others.',
      'Today: dispersion, collaborative exploration with as many agents as nodes.']),
  slides=[
      S('Motivation', 'why-dispersion', 'One agent per node', [
          'Agents that must each serve a node, or start a graph computation from every node.',
          'Dispersing first is the standard opening move for computing graph structures with agents.',
          'Dispersion was posed in 2018, relating it to collaborative exploration with n agents.']),
      S('Assumption', 'a-rooted', 'A rooted start', [
          'Initial configuration: arbitrary, rooted (all on one node) or dispersed.',
          'Today: rooted, with k ≤ n agents with distinct labels and local communication.',
          'Why: one starting point means a single traversal suffices.'],
        [C('a-rooted', 'Initial configurations: rooted, dispersed, arbitrary', 'solvability', 'rooted start initial configuration', ['a-ids', 'a-local-comm'])]),
      S('Problem', 'dispersion', 'Dispersion', [
          'k ≤ n agents on an anonymous n node graph.',
          'Reach a configuration in which every node hosts at most one agent, and stay.',
          'Measures: rounds and bits per agent.'],
        [C('m4-dispersion', 'Dispersion', 'time', 'dispersion one agent per node', ['a-rooted', 'm2-collab'])]),
      S('Solution', 'rooted-dfs', 'Depth-first search that leaves an agent behind', [
          'The group performs a DFS from the root.',
          'At each newly discovered node, the agent with the smallest label settles there.',
          'Settled agents mark their nodes, so the DFS recognises visited nodes.'],
        [C('m4-rooted-dfs', 'Rooted dispersion by DFS', 'time', 'dfs settle smallest label', ['m4-dispersion', 'm4-pebble-test'])],
        fig='dispersion'),
      S('Correctness', 'dispersion-bounds', 'Linear time is achievable', [
          'Each DFS step either settles an agent or backtracks along a tree edge.',
          'Lower bound: for every k, a path with all k agents at one end needs Ω(k) rounds.',
          'Mobility Matters: O(k) rounds with O(log(k + Δ)) bits (Kshemkalyani et al., 2025), which is optimal in time.'],
        [C('m4-dispersion-bounds', 'Dispersion in O(k) rounds', 'time', 'linear time lower bound path', ['m4-rooted-dfs'])]),
      S('Simulator', 'sim-dispersion', 'Rooted dispersion in the simulator', [], sim='dispersion'),
      S('Focus', 'focus', 'What the solution focused on', [
          'Time first (settled at Θ(k)), now memory.',
          'Open: is O(k) time possible with O(log k) bits, independent of Δ?',
          'Next lecture: graphs that change while agents move.'],
        [C('m4-dispersion-memory-open', 'Open: O(k) time with O(log k) bits', 'memory', 'open memory delta', ['m4-dispersion-bounds'])]),
  ],
  summary=['Dispersion: one agent per node.',
           'From a rooted start, a DFS that leaves one agent per new node solves it.',
           'Θ(k) rounds is achievable with O(log(k + Δ)) bits; whether O(log k) bits suffice is open.'],
  reading=[('Dispersion', 'problem/dispersion/'), ('Rooted dispersion', 'problem/dispersion/rooted/'),
           ('From exploration to dispersion', 'overview/exploration-to-dispersion/')])

L(n=22, module='4', title='Dynamic graphs: exploring a changing ring',
  sub='An adversary that removes edges',
  assumption=('dynamic', 'Dynamic graphs: edges change every round, but every snapshot stays connected (1-interval connectivity)', 'graph dynamics', 'changes'),
  needs=['graph-agent'], focus=['solvability', 'other'],
  bridge=('Dispersion in a static graph', [
      'Every algorithm so far assumed the graph never changes.',
      'Wireless and mobile networks change all the time.',
      'Today: an adversary that removes edges, and the simplest graph, a ring.']),
  slides=[
      S('Motivation', 'why-dynamic', 'Networks that change', [
          'Links appear and disappear in mobile and wireless networks.',
          'In the model, an adversary chooses the edges in each round.',
          'Without a constraint the adversary could isolate the agent forever.']),
      S('Assumption', 'a-dynamic', '1-interval connectivity', [
          'A dynamic graph is a sequence G₁, G₂, ... on one node set.',
          '1-interval connected: every snapshot is connected. Temporal connectivity is weaker.',
          'Static graphs are the strongest assumption on the dynamics axis.'],
        [C('a-dynamic', 'Dynamic graphs: 1-interval and temporal connectivity', 'solvability', 'dynamic graph interval connectivity temporal', ['a-graph-agent'])]),
      S('Problem', 'dyn-ring', 'Exploring a 1-interval connected ring', [
          'A ring from which the adversary may remove one edge in each round.',
          'Agents must visit every node. How many agents are needed?']),
      S('Solution', 'dyn-ring-idea', 'Why one agent fails, and how two succeed', [
          'One agent: the adversary always removes the edge in front of it.',
          'Two agents moving in opposite directions: only one of them can be blocked at a time.',
          'Mobility Matters: two agents with a known bound N on n explore in 3N − 6 rounds.'],
        [C('m4-dyn-ring', 'Two agents explore a dynamic ring', 'other', 'two agents opposite directions 3N-6', ['a-dynamic', 'm1-exploration'])]),
      S('Correctness', 'dyn-proof', 'Counting blocked rounds, and beyond rings', [
          'Count the rounds in which each agent is blocked; at most one is blocked per round.',
          'Any graph that stays connected at every step: 2m − n + 1 silent agents explore it.',
          'Some graphs with n nodes and m edges need m − n + 1 agents, even with a central offline scheduler.',
          'Dispersion is impossible on 1-interval connected graphs with only local communication.'],
        [C('m4-dyn-team', 'Team size for dynamic exploration', 'other', 'agents needed cyclomatic', ['m4-dyn-ring'])]),
      S('Focus', 'focus', 'What the solution focused on', [
          'Solvability (one agent cannot), then another parameter: the number of agents.',
          'Time: 3N − 6 rounds for two agents on a ring.',
          'Next lecture: a network with a hostile node.']),
  ],
  summary=['1-interval connectivity: every snapshot connected.',
           'One agent cannot explore a dynamic ring; two can, in 3N − 6 rounds.',
           'Team size becomes the measure.'],
  reading=[('Exploration of dynamic graphs', 'problem/dynamic-exploration/'), ('Dispersion, dynamic graphs', 'problem/dispersion/dynamic/')])

L(n=23, module='4', title='Hostile nodes: black hole search',
  sub='Find the node that destroys agents',
  assumption=('black-hole', 'A black hole: a node that destroys every agent entering it; agents use whiteboards; asynchronous', 'faults (in the network); timing', 'adds'),
  needs=['graph-agent', 'pebble'], focus=['other'],
  bridge=('An adversary that removes edges', [
      'The dynamic adversary blocked agents but never harmed them.',
      'A black hole destroys every agent that enters, leaving no trace.',
      'Today: how many agents must be sacrificed, and how many moves are needed?']),
  slides=[
      S('Motivation', 'why-bhs', 'A node that kills visitors', [
          'A crashed host that deletes incoming agents, or a malicious one.',
          'Agents must locate it, and at least one must survive and know where it is.',
          'The measures are team size and cost (moves).']),
      S('Assumption', 'a-black-hole', 'A black hole and whiteboards', [
          'Exactly one node is a black hole; all others are safe; agents start at a safe home base.',
          'Asynchronous agents: an agent that has not returned may just be slow.',
          'Whiteboards at nodes let agents leave warnings.'],
        [C('a-black-hole', 'Black holes: a network fault', 'other', 'black hole home base asynchronous', ['a-pebble', 'm4-dyn-team'])],
        fig='ring'),
      S('Problem', 'bhs-ring', 'Black hole search in a ring', [
          'An anonymous ring of known size n, two co-located asynchronous agents with whiteboards.',
          'Locate the black hole; at least one agent survives.',
          'Count the moves.']),
      S('Solution', 'cautious-walk', 'Cautious walk, and dividing the work', [
          'Cautious walk: before crossing an unexplored edge, leave a mark saying so; after returning safely, mark the edge safe.',
          'No other agent enters an edge marked as being explored, so at most one agent is lost on it.',
          'The two agents explore disjoint parts of the ring and repeatedly split the remaining unexplored part.'],
        [C('m4-cautious', 'Cautious walk', 'other', 'cautious walk mark edge', ['a-black-hole'])]),
      S('Correctness', 'bhs-bounds', 'Team size and number of moves', [
          'When only one unexplored node remains, it is the black hole.',
          'Mobility Matters: in a ring of known size, two co-located asynchronous agents are necessary and sufficient, at optimal cost Θ(n log n).',
          'Arbitrary graphs without a map: Δ + 1 agents suffice, and some graphs of maximum degree Δ need Δ + 1.',
          'Without a map, the cost is Θ(n²) moves in the worst case over graphs with n nodes.'],
        [C('m4-bhs-bounds', 'Team size and cost of black hole search', 'other', 'n log n moves delta plus one agents', ['m4-cautious'])]),
      S('Simulator', 'sim-bhs', 'Black hole search in the simulator', [], sim='bhs'),
      S('Focus', 'focus', 'What the solution focused on', [
          'Other parameters: number of agents first, then number of moves.',
          'Tokens can replace whiteboards: with a map, two agents and one pebble each, Θ(n log n) moves.',
          'Next lecture: a contaminated network, where the hostile entity moves.']),
  ],
  summary=['A black hole destroys every agent that enters.',
           'Cautious walk limits losses to one agent per edge being explored.',
           'Ring: two agents, Θ(n log n) moves; arbitrary graphs: Δ + 1 agents, Θ(n²) moves.'],
  reading=[('Black hole search', 'problem/black-hole-search/'), ('Asynchronous ring', 'problem/black-hole-search/async-ring/'),
           ('When agents fail', 'overview/faults-across-models/')])

L(n=24, module='4', title='Intruders: network decontamination',
  sub='Clean a network that recontaminates',
  assumption=('intruder', 'Recontamination: contamination spreads back to unguarded nodes, like an invisible, arbitrarily fast intruder', 'environment', 'adds'),
  needs=['graph-agent'], focus=['other'],
  bridge=('A hostile node that stays put', [
      'The black hole is static.',
      'An intruder moves, invisibly and arbitrarily fast.',
      'Today: clean the network so that no intruder can survive.']),
  slides=[
      S('Motivation', 'why-decon', 'Capturing an intruder', [
          'A virus or an intruder hides in a network and moves faster than the agents.',
          'Cleaning every node is equivalent to capturing it.',
          'The measure is the number of agents.']),
      S('Assumption', 'a-intruder', 'Recontamination', [
          'All nodes start contaminated; a visited node becomes clean.',
          'A clean node with a contaminated neighbour and no agent on it becomes contaminated again.',
          'Agents start at a home base; the clean part must stay connected.'],
        [C('a-intruder', 'Contamination and recontamination', 'other', 'contaminated recontaminated guard', ['a-graph-agent', 'm4-dyn-team'])]),
      S('Problem', 'decon-trees', 'Decontaminating a tree', [
          'A tree, agents at a home base.',
          'Find the minimum number of agents and a strategy that cleans every node.'],
        [C('m4-decontamination', 'Network decontamination', 'other', 'decontamination intruder capture', ['a-intruder'])]),
      S('Solution', 'decon-idea', 'Guard the frontier, clean subtrees in order', [
          'Monotone strategy: a clean node is never recontaminated.',
          'Keep a guard on every clean node that still has a contaminated neighbour.',
          'Clean the subtrees of a node in an order that keeps the number of guards small (computed from the leaves upwards).'],
        [C('m4-monotone', 'Monotone strategies', 'other', 'monotone frontier guard', ['m4-decontamination'])]),
      S('Correctness', 'decon-bounds', 'The clean part only grows', [
          'Correctness: the frontier stays guarded, so the clean part only grows.',
          'Mobility Matters: on trees, the minimum team and a strategy are computed in linear time.',
          'A hypercube with n nodes needs Θ(n / √log n) agents, matching its pathwidth.',
          'In unknown graphs, monotone cleaning costs a factor Θ(n / log n) in agents over the optimum.']),
      S('Focus', 'focus', 'What the solution focused on', [
          'Another parameter: the number of agents, with moves and time secondary.',
          'Black hole search (a hostile node) and decontamination (a hostile intruder) both count agents.',
          'Next lecture: a new model, continuous search.']),
  ],
  summary=['Contamination spreads back to unguarded nodes.',
           'Monotone strategies guard the frontier.',
           'On trees, the optimal team is computed in linear time.'],
  reading=[('Network decontamination', 'problem/decontamination/'), ('Trees', 'problem/decontamination/trees/')])

L(n=25, module='4', title='Continuous search: the cow path problem',
  sub='Find a target at an unknown distance',
  assumption=('geom', 'Search in a known continuous domain: robots with unit speed, target at an unknown point', 'model: search in geometric domains', 'new model'),
  needs=[], focus=['time'],
  bridge=('Agents on graphs', [
      'Graphs are discrete; the agent learns the network as it moves.',
      'In geometric search the domain is known; only the target is unknown.',
      'Today: the third model, and its simplest problem.']),
  slides=[
      S('Motivation', 'why-search', 'Searching an unbounded line', [
          'A robot on a road looking for an exit, without knowing in which direction or how far.',
          'Bellman posed the linear search problem in 1963; Beck analysed it in 1964.',
          'Rediscovered in computer science as the cow path problem.']),
      S('Assumption', 'a-geom', 'Robots in a known domain', [
          'Robots move with at most unit speed in a known domain: a line, rays, a disk, a polygon.',
          'A target lies at an unknown point; a robot recognises it only when it reaches it.',
          'Measure: the competitive ratio, the largest value over all target positions of the search time divided by the distance to the target.'],
        [C('a-geom', 'Search in geometric domains; competitive ratio', 'time', 'unit speed known domain competitive ratio', ['m1-models'])]),
      S('Problem', 'linear-search', 'Linear search', [
          'One robot at the origin of a line; the target at unknown distance d ≥ 1, on either side.',
          'Minimise the competitive ratio.'],
        [C('m4-linear-search', 'Linear search (cow path)', 'time', 'cow path linear search', ['a-geom'])]),
      S('Solution', 'doubling', 'Double the turning point', [
          'Go 1 to the right, back, 2 to the left, back, 4 to the right, and so on.',
          'Each excursion doubles the distance.',
          'Worst case: the target lies just beyond a turning point.'],
        [C('m4-doubling', 'The doubling strategy', 'time', 'doubling turning point', ['m4-linear-search'])],
        fig='doubling'),
      S('Correctness', 'ratio-nine', 'Ratio 9 is optimal', [
          'Sum the excursions before the target is found: a geometric series gives at most 9d.',
          'Lower bound: an adversary places the target just past the turning point of any strategy.',
          'Mobility Matters: doubling gives competitive ratio 9, and nothing deterministic does better.'],
        [C('m4-ratio-nine', 'Competitive ratio 9 is optimal', 'time', 'ratio nine optimal lower bound', ['m4-doubling'])]),
      S('Focus', 'focus', 'What the solution focused on', [
          'Time, as an exact constant: the competitive ratio.',
          'm rays: the optimal deterministic ratio is 1 + 2mᵐ / (m − 1)ᵐ⁻¹; randomization lowers the line\'s ratio to about 4.5911.',
          'Next lecture: several robots, and how they communicate.']),
  ],
  summary=['Search in a known domain; competitive ratio.',
           'Doubling the turning point gives ratio 9 on the line.',
           'No deterministic strategy does better.'],
  reading=[('Linear search', 'problem/linear-search/'), ('One robot on a line', 'problem/linear-search/line/'),
           ('From the cow path to evacuation', 'overview/search-to-evacuation/')])

L(n=26, module='4', title='Communication in search: evacuation',
  sub='Getting every robot out through an unknown exit',
  assumption=('search-comm', 'Communication in search: several robots talk face-to-face or wirelessly', 'communication (search)', 'adds'),
  needs=['geom'], focus=['time'],
  bridge=('One robot, ratio 9', [
      'One robot finds a target on a line with ratio 9.',
      'With several robots, what they can tell each other changes the answer.',
      'Today: evacuation, where the last robot counts.']),
  slides=[
      S('Motivation', 'why-evac', 'Everybody out', [
          'Search ends when the first robot finds the target; evacuation when the last robot reaches the exit.',
          'Robots must spread out to find the exit fast.',
          'They must also stay close enough to reach the exit soon after one of them finds it.',
          'Posed for a disk by Czyzowicz et al. at DISC 2014.']),
      S('Assumption', 'a-search-comm', 'Face-to-face or wireless', [
          'Face-to-face: robots exchange information only when they meet.',
          'Wireless: a message reaches every robot instantly.',
          'Variants with communication in one direction: one robot can only send, the other can only receive.'],
        [C('a-search-comm', 'Face-to-face versus wireless communication', 'time', 'face-to-face wireless communication search', ['a-geom', 'a-local-comm'])]),
      S('Problem', 'evac-disk', 'Evacuating two robots from a disk', [
          'Two robots start at the centre of a unit disk.',
          'The exit is at an unknown point of the boundary.',
          'Minimise the time until both reach the exit, over all exit positions.'],
        [C('m4-evacuation', 'Evacuation', 'time', 'evacuation disk exit', ['a-search-comm', 'm4-linear-search'])]),
      S('Solution', 'evac-idea', 'Split, search the boundary, call the other robot', [
          'Both robots go to the same boundary point and search it in opposite directions.',
          'Wireless: the finder calls; the other robot goes straight to the exit along a chord.',
          'Face-to-face: the finder must chase the other robot to tell it.'],
        [C('m4-evac-split', 'Split and search in opposite directions', 'time', 'opposite directions chord', ['m4-evacuation'])]),
      S('Correctness', 'evac-bounds', 'The wireless optimum and the face-to-face gap', [
          'Worst case: the exit is found just as the robots are as far apart as the strategy allows.',
          'Mobility Matters: two wireless robots evacuate the unit disk in exactly 1 + 2π/3 + √3 ≈ 4.826.',
          'Face-to-face: between about 5.255 and about 5.6234, a gap open since 2019.'],
        [C('m4-evac-gap', 'Wireless optimum and the face-to-face gap', 'time', 'evacuation bounds open gap', ['m4-evac-split'])]),
      S('Focus', 'focus', 'What the solution focused on', [
          'Time, as exact constants, and the price of weaker communication.',
          'On a line: face-to-face robots evacuate with ratio exactly 9 (extra robots do not help); wireless ratio 3.',
          'Next lecture: robots that patrol forever, with different speeds.']),
  ],
  summary=['Evacuation ends when the last robot exits.',
           'Two wireless robots: exactly 1 + 2π/3 + √3.',
           'Face-to-face: a gap open since 2019.'],
  reading=[('Evacuation', 'problem/evacuation/'), ('Two wireless robots, disk', 'problem/evacuation/disk-two-wireless/'),
           ('Two face-to-face robots, disk', 'problem/evacuation/disk-two-f2f/')])

L(n=27, module='4', title='Distinct speeds: patrolling',
  sub='Keep every point of a fence visited',
  assumption=('speeds', 'Distinct speeds: robots with different maximum speeds', 'speeds', 'changes'),
  needs=['geom'], focus=['time', 'other'],
  bridge=('Evacuation with identical robots', [
      'All robots so far had the same speed.',
      'Patrolling never ends: robots move forever to keep watch.',
      'Today: robots with different speeds.']),
  slides=[
      S('Motivation', 'why-patrol', 'Watching a fence', [
          'Boundary surveillance: no point of a fence should stay unvisited for long.',
          'The task never terminates: the measure is the worst gap between visits.',
          'Posed for agents with distinct speeds at ESA 2011.']),
      S('Assumption', 'a-speeds', 'Distinct speeds', [
          'k robots with maximum speeds v₁, ..., v_k.',
          'With equal speeds, spreading the robots evenly is natural; with distinct speeds it is not obvious.',
          'Speeds are an axis of the search model in Mobility Matters.'],
        [C('a-speeds', 'Robots with distinct speeds', 'other', 'distinct speeds', ['a-geom'])]),
      S('Problem', 'patrolling', 'Patrolling a segment', [
          'k robots move forever along a segment (an open fence).',
          'Idle time: the longest interval during which some point is not visited.',
          'Minimise the idle time.'],
        [C('m4-patrolling', 'Patrolling and idle time', 'time', 'patrolling idle time fence', ['a-speeds'])]),
      S('Solution', 'partition', 'Partition the fence', [
          'Give each robot a piece proportional to its speed, and let it sweep back and forth.',
          'Simple and natural: the partition strategy.'],
        [C('m4-partition', 'The partition strategy', 'time', 'partition proportional speed', ['m4-patrolling'])]),
      S('Correctness', 'partition-bounds', 'Is partitioning optimal?', [
          'Mobility Matters: partitioning is optimal for 2 and 3 robots; for some larger teams, other schedules do better.',
          'Optimal schedules can patrol a segment almost, but never quite, twice as long.',
          'On a circle where robots move in one direction, the cyclic strategy is optimal for up to four robots.',
          'For larger teams on such a circle, the cyclic strategy can miss the optimum by more than any constant factor.']),
      S('Focus', 'focus', 'What the solution focused on', [
          'Time (idle time) and another parameter, the speeds.',
          'Graphs with unreliable patrollers: idle time between (f + 1)|E|/k and (f + 1)·CPT(G)/k, and computing it is NP-hard.',
          'Next lecture: the fourth model, programmable matter.']),
  ],
  summary=['Patrolling minimises idle time, forever.',
           'Partitioning by speed is optimal for 2 and 3 robots; some larger teams do better with other schedules.',
           'Distinct speeds make even a segment hard.'],
  reading=[('Patrolling', 'problem/patrolling/'), ('Open fence, distinct speeds', 'problem/patrolling/segment/')])

L(n=28, module='4', title='Programmable matter: leader election',
  sub='Particles on a lattice that move by expanding and contracting',
  assumption=('amoebot', 'The amoebot model: anonymous particles with constant memory on the triangular lattice', 'model: programmable matter', 'new model'),
  needs=['chirality'], focus=['solvability', 'time'],
  bridge=('Robots in continuous domains', [
      'Robots in the plane are points that see far; particles touch only their neighbours.',
      'Programmable matter asks again the questions of robots in the plane on a lattice.',
      'Today: the fourth model, and its first problem.']),
  slides=[
      S('Motivation', 'why-pm', 'Matter that computes', [
          'Toffoli and Margolus coined programmable matter: matter that changes its properties under program control.',
          'Tiny particles with constant memory must organise themselves into a shape.',
          'Most algorithms for shape formation first elect a leader.']),
      S('Assumption', 'a-amoebot', 'Amoebots', [
          'Each particle occupies one node of the triangular lattice (contracted) or two adjacent nodes (expanded).',
          'It moves by expanding into an empty neighbour and contracting into one of its two nodes.',
          'Particles are anonymous, have constant memory and talk only to neighbours; an adversarial scheduler activates them.'],
        [C('a-amoebot', 'The amoebot model', 'solvability', 'amoebot lattice expand contract constant memory', ['m1-models', 'm1-scheduler'])],
        fig='amoebot'),
      S('Problem', 'pm-le', 'Leader election in programmable matter', [
          'A connected configuration of n anonymous particles.',
          'Reach a state with exactly one leader, all others knowing they are not.',
          'Time in asynchronous rounds.'],
        [C('m4-pm-le', 'Leader election in programmable matter', 'solvability', 'leader election particles', ['a-amoebot', 'm2-le-plane'])]),
      S('Solution', 'pm-le-idea', 'Compete along the outer boundary', [
          'Particles on the outer boundary can detect that they are on it from their neighbourhood.',
          'Candidates on the boundary compete and eliminate each other, using chirality to agree on a direction along it.',
          'Holes in the configuration need extra care (details in class).'],
        [C('m4-pm-boundary', 'Elimination along the boundary', 'time', 'outer boundary candidates chirality', ['m4-pm-le', 'a-chirality'])]),
      S('Correctness', 'pm-le-bounds', 'Known bounds on rounds', [
          'Mobility Matters: deterministic leader election with chirality in O(L_out + D) rounds, holes allowed (L_out the length of the outer boundary).',
          'Without chirality, a unique leader is still elected deterministically, in O(L_out · n²) rounds.',
          'Stationary particles with chirality elect a unique leader unless the configuration is k-symmetric; then k ∈ {2, 3, 6} leaders, which cannot be avoided.']),
      S('Simulator', 'sim-silbot', 'Silent particles fill a shaft (SILBOT) in the simulator', [], sim='silbot'),
      S('Focus', 'focus', 'What the solution focused on', [
          'Solvability, then time in rounds; symmetry returns as in Lecture 8.',
          'SILBOT removes memory and messages: silent oblivious particles elect at most three adjacent leaders in configurations without holes in O(n) rounds.',
          'The open questions of every lecture are collected in Mobility Matters.'],
        [C('m4-silbot', 'SILBOT: silent oblivious particles', 'other', 'silbot silent oblivious particles', ['m4-pm-le', 'a-oblot'])]),
  ],
  summary=['Amoebots: particles with constant memory on the triangular lattice.',
           'With chirality, leader election in O(L_out + D) rounds.',
           'Symmetric configurations force up to 2, 3 or 6 leaders for stationary particles.'],
  reading=[('Programmable matter', 'model/programmable-matter/'), ('Leader election in programmable matter', 'problem/leader-election-amoebots/'),
           ('From robots to particles', 'overview/robots-to-particles/'), ('The most consequential open problems', 'overview/consequential-open-problems/')])


# The concept map on the syllabus page. Each lecture sits in one world and carries its problem
# as a plain question and its assumption change as a plain phrase (the step into the lecture).
WORLDS = [
    ('plane', 'Robots in the plane', 'Points that look, compute and move.'),
    ('graphs', 'Agents on graphs', 'Agents that walk along the edges of a network.'),
    ('faults', 'Faults and hostile networks', 'Robots that fail, and networks that fight back.'),
    ('search', 'Search', 'Robots looking for a target on a line or in the plane.'),
    ('matter', 'Programmable matter', 'Tiny particles on a lattice.'),
]

MAP = {
    1: ('plane', 'Can robots meet at one point?', 'Start: every robot moves in every round'),
    2: ('plane', 'Can robots get close when they cannot meet?', 'What if only some robots move in each round?'),
    3: ('plane', 'Do robots still get close on their own clocks?', 'What if each robot keeps its own time?'),
    4: ('plane', 'Can robots meet after all?', 'Let robots see where two or more stand together'),
    5: ('plane', 'Can two robots meet?', 'Give each robot a light'),
    6: ('graphs', 'Can an agent visit every node of a tree?', 'New world: agents walk along the edges of a network'),
    7: ('graphs', 'Can an agent explore a network and know it is done?', 'Tell the agent how big the network is'),
    8: ('plane', 'Can robots choose a leader?', 'Let robots agree on clockwise'),
    9: ('plane', 'Can robots spread out?', 'Let robots flip coins'),
    10: ('graphs', 'Can two agents meet in a network?', 'Give each agent a name'),
    11: ('graphs', 'Can agents without names meet?', 'Take the names away; start at different places or times'),
    12: ('graphs', 'Can a team of agents choose a leader?', 'Let agents talk when they share a node'),
    13: ('graphs', 'How fast can a team explore a tree?', 'Change how far agents can talk'),
    14: ('plane', 'Can robots form any shape?', 'Let robots agree on a direction'),
    15: ('plane', 'Can robots stand evenly on a circle?', 'What if a move can stop early?'),
    16: ('plane', 'Can every robot see every other robot?', 'What if robots block the view?'),
    17: ('plane', 'Can short-sighted robots get close?', 'What if robots see only nearby robots?'),
    18: ('faults', 'Can robots meet when some crash?', 'Some robots crash'),
    19: ('faults', 'Can robots meet when some lie?', 'Some robots lie'),
    20: ('graphs', 'Can an agent explore without knowing the size?', 'Take the size away; give the agent a pebble'),
    21: ('graphs', 'Can agents spread out, one per node?', 'Start every agent on the same node'),
    22: ('graphs', 'Can an agent explore a ring that keeps changing?', 'What if links break and come back?'),
    23: ('faults', 'Find the deadly node', 'One node destroys every agent that enters'),
    24: ('faults', 'Can agents catch an invisible intruder?', 'Unguarded nodes get dirty again'),
    25: ('search', 'How fast can a robot find a point on a line?', 'New world: robots search a line or the plane'),
    26: ('search', 'How fast can two robots leave a disk?', 'Let searchers talk, face to face or by radio'),
    27: ('search', 'How often can robots patrol a fence?', 'Give robots different speeds'),
    28: ('matter', 'Can particles choose a leader?', 'New world: tiny particles on a lattice'),
}
