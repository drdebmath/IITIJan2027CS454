// CS 454/654 lecture plan: one representative problem per lecture; each lecture adds or
// changes one assumption (at most two) and focuses on one or more levels of the hierarchy
// solvability, time, memory, other parameters. No dates, rooms or grading: none is decided.
// Generated together with the decks and course-concepts.js.
(function () {
    'use strict';

    const modules = [
        {
                "id": "1",
                "title": "Models and fundamentals",
                "description": "The weakest robots and agents, and the first assumptions that make tasks solvable."
        },
        {
                "id": "2",
                "title": "Coordination algorithms",
                "description": "Meeting, electing and breaking symmetry; what identifiers, randomness and communication buy."
        },
        {
                "id": "3",
                "title": "Pattern formation and fault tolerance",
                "description": "Forming shapes, seeing less, and surviving robots that crash or lie."
        },
        {
                "id": "4",
                "title": "Graph and advanced algorithms",
                "description": "Markers, teams, hostile networks, continuous search and programmable matter."
        }
    ];

    const levels = [{"id": "solvability", "label": "Solvability"}, {"id": "time", "label": "Time"}, {"id": "memory", "label": "Memory"}, {"id": "other", "label": "Other parameters"}];

    const lectures = [
        {"id": 1, "title": "Robots that compute by moving", "subtitle": "Convergence of the weakest robots", "module": "1", "file": "lecture1.html", "assumption": {"id": "oblot", "label": "The baseline robot model: anonymous, silent, oblivious, disoriented points in Look-Compute-Move cycles, under ASYNC", "axis": "model: robots in the plane", "kind": "new model"}, "needs": [], "focus": ["solvability"]},
        {"id": 2, "title": "Synchrony: gathering under FSYNC", "subtitle": "What a fully synchronous scheduler buys", "module": "1", "file": "lecture2.html", "assumption": {"id": "fsync", "label": "Full synchrony (FSYNC): every robot acts in every round", "axis": "scheduler", "kind": "adds"}, "needs": ["oblot"], "focus": ["solvability"]},
        {"id": 3, "title": "Multiplicity detection: gathering under ASYNC", "subtitle": "Seeing that a point holds more than one robot", "module": "1", "file": "lecture3.html", "assumption": {"id": "multiplicity", "label": "Weak multiplicity detection: a robot sees whether a point holds one robot or more", "axis": "multiplicity detection", "kind": "adds"}, "needs": ["oblot", "fsync"], "focus": ["solvability"]},
        {"id": 4, "title": "Lights: rendezvous of two robots", "subtitle": "A constant number of colours as memory and communication", "module": "1", "file": "lecture4.html", "assumption": {"id": "lights", "label": "Lights (LUMI): a light with a few colours that every robot sees", "axis": "memory and lights", "kind": "adds"}, "needs": ["oblot", "fsync"], "focus": ["solvability", "memory"]},
        {"id": 5, "title": "Internal and external lights", "subtitle": "Splitting memory from communication", "module": "1", "file": "lecture5.html", "assumption": {"id": "fsta-fcom", "label": "Internal or external lights (FSTA, FCOM): a light that only its owner sees, or only the others see", "axis": "memory and lights", "kind": "changes"}, "needs": ["lights", "fsync"], "focus": ["memory"]},
        {"id": 6, "title": "Agents on graphs: exploring a tree", "subtitle": "A new model, and memory measured in bits", "module": "1", "file": "lecture6.html", "assumption": {"id": "graph-agent", "label": "Agents on graphs: mobile agents on an anonymous port-labelled graph, here a tree", "axis": "model: agents on graphs; topology", "kind": "new model"}, "needs": [], "focus": ["solvability", "memory"]},
        {"id": 7, "title": "Knowledge: exploring with stop", "subtitle": "What a bound on the size of the graph buys", "module": "1", "file": "lecture7.html", "assumption": {"id": "knowledge-n", "label": "Knowledge of n: the agent knows an upper bound on n; the graph is arbitrary", "axis": "knowledge of the graph", "kind": "adds"}, "needs": ["graph-agent"], "focus": ["solvability", "memory", "time"]},
        {"id": 8, "title": "Symmetry and leader election in the plane", "subtitle": "When can identical robots agree on one of them?", "module": "2", "file": "lecture8.html", "assumption": {"id": "chirality", "label": "Chirality: a shared clockwise direction, compared with no agreement", "axis": "orientation and chirality", "kind": "adds"}, "needs": ["oblot"], "focus": ["solvability"]},
        {"id": 9, "title": "Randomness: scattering", "subtitle": "Breaking symmetry with coin flips", "module": "2", "file": "lecture9.html", "assumption": {"id": "randomness", "label": "Randomized algorithms: each robot may flip coins", "axis": "randomness", "kind": "adds"}, "needs": ["oblot", "fsync", "multiplicity"], "focus": ["solvability", "time"]},
        {"id": 10, "title": "Identifiers: rendezvous of two agents", "subtitle": "Labels break symmetry on graphs", "module": "2", "file": "lecture10.html", "assumption": {"id": "ids", "label": "Identifiers: agents carry distinct labels", "axis": "identifiers", "kind": "adds"}, "needs": ["graph-agent"], "focus": ["solvability", "time"]},
        {"id": 11, "title": "Anonymous agents: rendezvous with little memory", "subtitle": "Identical agents that start asymmetrically", "module": "2", "file": "lecture11.html", "assumption": {"id": "asymmetric-start", "label": "Asymmetric starts: no labels; the start positions are asymmetric, or one agent starts later", "axis": "identifiers; initial configuration", "kind": "changes"}, "needs": ["graph-agent", "ids"], "focus": ["memory"]},
        {"id": 12, "title": "Teams of agents: leader election", "subtitle": "Many labelled agents that talk when they meet", "module": "2", "file": "lecture12.html", "assumption": {"id": "local-comm", "label": "Local communication: a team of n labelled agents that talk when they share a node", "axis": "communication; number of agents", "kind": "adds"}, "needs": ["graph-agent", "ids"], "focus": ["time", "memory"]},
        {"id": 13, "title": "Communication: collaborative tree exploration", "subtitle": "How much faster is a team, and what must it say?", "module": "2", "file": "lecture13.html", "assumption": {"id": "comm-range", "label": "Communication range: none, whiteboards only, or complete", "axis": "communication", "kind": "changes"}, "needs": ["graph-agent", "local-comm"], "focus": ["time"]},
        {"id": 14, "title": "Agreement: arbitrary pattern formation", "subtitle": "Which shapes can robots form, and from where?", "module": "3", "file": "lecture14.html", "assumption": {"id": "compass", "label": "Stronger agreement: one common axis, or a full compass", "axis": "orientation and chirality", "kind": "adds"}, "needs": ["oblot", "chirality"], "focus": ["solvability"]},
        {"id": 15, "title": "Non-rigid moves: uniform circle formation", "subtitle": "A pattern that needs no agreement", "module": "3", "file": "lecture15.html", "assumption": {"id": "non-rigid", "label": "Non-rigid moves: the adversary may stop a robot after it has moved at least δ", "axis": "movement", "kind": "changes"}, "needs": ["oblot"], "focus": ["solvability"]},
        {"id": 16, "title": "Opacity: mutual visibility", "subtitle": "Robots that hide each other, and lights that help", "module": "3", "file": "lecture16.html", "assumption": {"id": "opacity", "label": "Opaque robots: a robot hides the robots behind it on a line of sight", "axis": "opacity", "kind": "adds"}, "needs": ["lights", "fsync", "non-rigid"], "focus": ["memory", "time"]},
        {"id": 17, "title": "Limited visibility: convergence", "subtitle": "Robots that see only within a radius", "module": "3", "file": "lecture17.html", "assumption": {"id": "limited-vis", "label": "Limited visibility: a robot sees only robots within distance V", "axis": "visibility", "kind": "adds"}, "needs": ["oblot", "fsync", "compass"], "focus": ["solvability", "time"]},
        {"id": 18, "title": "Crash faults: gathering despite failures", "subtitle": "Robots that stop for good", "module": "3", "file": "lecture18.html", "assumption": {"id": "crash", "label": "Crash faults: a robot may stop forever at any time", "axis": "faults", "kind": "adds"}, "needs": ["oblot", "fsync", "multiplicity"], "focus": ["solvability", "other"]},
        {"id": 19, "title": "Byzantine faults: gathering against liars", "subtitle": "Robots and agents that behave arbitrarily", "module": "3", "file": "lecture19.html", "assumption": {"id": "byzantine", "label": "Byzantine faults: a faulty robot or agent may behave arbitrarily", "axis": "faults", "kind": "changes"}, "needs": ["crash", "fsync"], "focus": ["solvability", "other"]},
        {"id": 20, "title": "Pebbles: exploring without knowing n", "subtitle": "Exploring with a marker the agent carries", "module": "4", "file": "lecture20.html", "assumption": {"id": "pebble", "label": "Pebbles: the agent carries tokens it can drop and pick up", "axis": "node memory and markers", "kind": "changes"}, "needs": ["graph-agent"], "focus": ["solvability", "memory"]},
        {"id": 21, "title": "Rooted starts: dispersion", "subtitle": "k agents spread out so that each has its own node", "module": "4", "file": "lecture21.html", "assumption": {"id": "rooted", "label": "Rooted start: k ≤ n labelled agents start together on one node", "axis": "initial configuration; number of agents", "kind": "adds"}, "needs": ["graph-agent", "ids", "local-comm"], "focus": ["time", "memory"]},
        {"id": 22, "title": "Dynamic graphs: exploring a changing ring", "subtitle": "An adversary that removes edges", "module": "4", "file": "lecture22.html", "assumption": {"id": "dynamic", "label": "Dynamic graphs: edges change every round, but every snapshot stays connected (1-interval connectivity)", "axis": "graph dynamics", "kind": "changes"}, "needs": ["graph-agent"], "focus": ["solvability", "other"]},
        {"id": 23, "title": "Hostile nodes: black hole search", "subtitle": "Find the node that destroys agents", "module": "4", "file": "lecture23.html", "assumption": {"id": "black-hole", "label": "A black hole: a node that destroys every agent entering it; agents use whiteboards; asynchronous", "axis": "faults (in the network); timing", "kind": "adds"}, "needs": ["graph-agent", "pebble"], "focus": ["other"]},
        {"id": 24, "title": "Intruders: network decontamination", "subtitle": "Clean a network that recontaminates", "module": "4", "file": "lecture24.html", "assumption": {"id": "intruder", "label": "Recontamination: contamination spreads back to unguarded nodes, like an invisible, arbitrarily fast intruder", "axis": "environment", "kind": "adds"}, "needs": ["graph-agent"], "focus": ["other"]},
        {"id": 25, "title": "Continuous search: the cow path problem", "subtitle": "Find a target at an unknown distance", "module": "4", "file": "lecture25.html", "assumption": {"id": "geom", "label": "Search in a known continuous domain: robots with unit speed, target at an unknown point", "axis": "model: search in geometric domains", "kind": "new model"}, "needs": [], "focus": ["time"]},
        {"id": 26, "title": "Communication in search: evacuation", "subtitle": "Getting every robot out through an unknown exit", "module": "4", "file": "lecture26.html", "assumption": {"id": "search-comm", "label": "Communication in search: several robots talk face-to-face or wirelessly", "axis": "communication (search)", "kind": "adds"}, "needs": ["geom"], "focus": ["time"]},
        {"id": 27, "title": "Distinct speeds: patrolling", "subtitle": "Keep every point of a fence visited", "module": "4", "file": "lecture27.html", "assumption": {"id": "speeds", "label": "Distinct speeds: robots with different maximum speeds", "axis": "speeds", "kind": "changes"}, "needs": ["geom"], "focus": ["time", "other"]},
        {"id": 28, "title": "Programmable matter: leader election", "subtitle": "Particles on a lattice that move by expanding and contracting", "module": "4", "file": "lecture28.html", "assumption": {"id": "amoebot", "label": "The amoebot model: anonymous particles with constant memory on the triangular lattice", "axis": "model: programmable matter", "kind": "new model"}, "needs": ["chirality"], "focus": ["solvability", "time"]}
    ];

    window.CS454Data = Object.freeze({ modules, levels, lectures });
}());
