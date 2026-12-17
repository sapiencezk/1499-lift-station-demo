# AGENTS.md — ErrorHalt `.1499` Workflow

When writing or modifying IEC 61499 control and HMI logic in this repository:

- **Never hand-edit generated XML** (`.fbt`, `.sub`, `.adp`, `.dtp`, `.sys`, `.fboot`). Always edit the plain-text `.1499`, `*.view.1499`, and `<Name>.html` source files.
- Keep reusable types, adapters, function blocks, and `FACEPLATE`/`SYMBOL` views in `lib/`; keep project applications, `SYSTEM` configurations, and `SCREEN` views in `src/`.
- Run `errorhalt check --forte` after every change (`< 50 ms` Buildtime, HMI pin-binding, FORTE, and workspace coherence qualification).
- Run `errorhalt inspect` or `errorhalt find` to explore available blocks and verify interfaces before wiring new instances.
- Preview and export artifacts cleanly with `errorhalt export --4diac-out dist/4diac --fboot dist/station.fboot --forte` or `errorhalt export --out dist/bundle`.
- Never modify human-locked `specs/*.laws.1499`, `specs/*.spec`, or `specs/*.laws.lock.json` files; if you have ErrorHalt Pro, verify behavioral & HMI contracts with `errorhalt check lib src --laws specs/<Suite>.laws.1499 --all`.
