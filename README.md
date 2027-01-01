# As-Built Bench: public sample

As-Built Bench asks an agent to reconstruct a complete connection record from five to eight photos and a rough sketch or position list, without camera positions. A program grades the whole answer exactly. Claude Opus 5.6 failed all three counted attempts on the rack with tied bundles.

中文：給 AI 五到八張設備照片和一張草圖或位置表，要它還原整套接線或管路。程式逐條比對，錯一條就不算過。

## Sample tasks

| Folder | Sample | Contents |
|---|---|---|
| `tasks/tierack` | Wiring rack with tied bundles | 44 wires, five bundles, eight photos |
| `tasks/tiepanel` | Wiring panel with tied bundles | 42 wires, five bundles, eight photos |
| `tasks/rack5` | Wiring rack from five photos | 44 loose wires |
| `tasks/patchg48` | Patch bay | 48 loose cables, eight photos |
| `tasks/wire44c1` | One-color panel | 44 loose wires, eight photos |
| `tasks/pipesr` | Pipe skid | 12 separate runs, 60 valves |

## Results

Three attempts per model and task in Claude Code, 60 minutes each. `results/runs.jsonl` has one line per attempt and `results/answers/` every answer the models wrote.

| Task | Claude Haiku 5.5 | Claude Sonnet 5.6 | Claude Opus 5.6 |
|---|---|---|---|
| Signal rack, 44 wires, five tied bundles, 8 photos | 0/3 | 0/3 | 0/3 |
| Control panel, 42 wires, five tied bundles, 8 photos | 0/3 | 0/3 | 1/3 |
| Signal rack, 44 loose wires, 5 photos | 0/3 | 0/3 | 2/3 |
| Patch bay, 48 loose cables, 8 photos | 0/3 | 0/3 | 3/3 |
| Control panel, 44 loose wires, 8 photos | 0/3 | 0/3 | 3/3 |
| Pipe skid, 12 separate runs, 60 valves | 0/3 | 0/3 | 3/3 |
| All | 0/18 | 0/18 | 12/18 |

## Run one task

```bash
harbor run -p tasks/tierack --agent oracle
```

The reference solution scores 1 and a no-op scores 0 on every task; the workflow in `.github/` checks this on each push. After the measurement, the made-up example line in the wiring instructions was changed to real block names and wire colors, and the checker was changed to accept `A1` for `A.1`; all stored answers were scored with the changed checker.

Tasks use Docker and a Linux Python environment without a GPU or display. Each attempt has six CPU cores and 8 GB RAM.

## Licenses

Code: Apache-2.0.

Public tasks: CC BY 4.0.
