A control panel was wired years ago and its papers are lost. Before it is changed, its wiring has to be written down exactly as it is.

- `/app/photos/`: eight photos of the panel, taken by hand from all sides. Camera positions were not recorded.
- `/app/terminals.csv`: every terminal of the panel with the place of its top opening (mm; z up from the plate). The white dot on each block marks the end where terminal 1 is.

Each wire joins two terminals, and a terminal takes at most one wire. All wires are blue. Every wire can be followed over its whole length when the photos are used together. Every terminal is in use.

Write `/app/answer.json`, one entry per wire, the two terminals in any order. The form, with a made-up wire: `{"wires": [{"from": "K1.1", "to": "X4.2", "colour": "blue"}, ...]}`. The list is right when it holds every wire of the panel with the right two terminals and the right colour, and nothing else.
