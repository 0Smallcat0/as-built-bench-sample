A pipe skid has to go back into service and nobody has its flow sheet. Before water is let in, it must be clear which inlets feed which outlets with the valves as they stand now.

- `/app/photos/`: eight photos of the skid, taken by hand from all sides and once from above. Camera positions were not recorded.
- `/app/ports.csv`: the inlets (A, blue flanges) and outlets (B, brown flanges) with the place of each flange (mm; z up from the base plate).

Pipes run in straight lines between elbows (round) and tees (thicker collars); where two pipes only cross, one passes above the other. Brass bodies with a red lever are ball valves: lever along the pipe is open, lever across the pipe is shut. Every pipe can be followed over its whole length when the photos are used together.

Write `/app/answer.json`, one entry per outlet with every inlet that is connected to it through open valves, an empty list when there is none: `{"feed": {"B1": ["A3", "A4"], "B2": [], ...}}`. The sheet is right when all outlets are right.
