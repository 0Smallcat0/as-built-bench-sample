Four patch strips of a signal rack were cabled by hand and nobody kept a list. Before the strips are replaced, every cable has to be written down exactly as it is.

- `/app/photos/`: eight photos of the rack, taken by hand from all sides. Camera positions were not recorded.
- `/app/blocks.csv`: a rough sketch of the rack seen from above, x to the right and y up: each block, how many terminals it has, about where its middle is (whole cm) and at which end its white dot is. Terminal 1 is at the white dot; the terminals count on from there and are called by block and number: P1.1, P1.2 and so on.

Each wire joins two terminals, and a terminal takes at most one wire. All wires are grey. Every wire can be followed over its whole length when the photos are used together. Some terminals are empty.

Write `/app/answer.json`, one entry per wire, the two terminals in any order. The form, with a made-up wire: `{"wires": [{"from": "P1.1", "to": "P4.2", "colour": "grey"}, ...]}`. The list is right when it holds every wire of the rack with the right two terminals and the right colour, and nothing else.
