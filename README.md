# 1499 Lift Station Demo

A minimal, zero-XML **IEC 61499** control + HMI reference project authored in plain-text `.1499` and `VIEW` v1 and qualified with [**ErrorHalt**](https://errorhalt.com) (**Free Starter** tier — no license key required; optional **Pro** behavioral & HMI `*.laws.1499` proofs included in `specs/`).

Instead of checking thousands of lines of brittle vendor XML into Git, the entire dual-pump wet-well lift station—derived types, typed adapter bus, Execution Control Charts (ECC), Structured Text algorithms, technical HTML documentation, operator faceplate, system topology, and formal safety contracts—lives in ~350 lines of clean, diff-friendly source files.

---

## Architecture

```mermaid
flowchart LR
  subgraph HMI["Operator Overview Screen (sOverview)"]
    SH["Station_HMI\n(sPanel Faceplate)"]
  end

  subgraph PLC["StationPLC · ControlRes"]
    ARB["Arbiter : LevelArbiter\nLead/Lag + E-Stop"]
    P1["Pump1 : PumpDrive"]
    P2["Pump2 : PumpDrive"]
  end

  ARB <-->|"IPumpLink (PumpA)"| P1
  ARB <-->|"IPumpLink (PumpB)"| P2
  ARB <--> SH
  P1 --> SH
  P2 --> SH
```

---

## Project Layout

```text
1499-lift-station-demo/
├── errorhalt.toml                         # Zero-flag workspace config (sources = ["lib", "src"])
├── AGENTS.md                              # Guardrails for AI coding agents
├── .github/workflows/check.yml            # Free <50 ms GitHub Actions CI gate
├── lib/                                   # Reusable IEC 61499 & VIEW v1 library
│   ├── WellBand.1499                      # Derived ENUM data type (BAND_LOW, BAND_LEAD, BAND_LAG, BAND_HIGH)
│   ├── IPumpLink.1499                     # Bidirectional command + fault-feedback ADAPTER
│   ├── WellClassifier.1499                # Wet-well level clamp & hydraulic band Basic FB
│   ├── WellClassifier.html                # Technical HTML doc sidecar
│   ├── LevelArbiter.1499                  # Wet-well lead/lag staging Basic FB (ECC + ST)
│   ├── LevelArbiter.html                  # Technical HTML doc sidecar
│   ├── PumpDrive.1499                     # Variable-speed pump Basic FB with overload latch
│   ├── PumpDrive.html                     # Technical HTML doc sidecar
│   ├── Station_HMI.1499                   # Operator SIFB boundary for the lift station
│   └── Station_HMI_sPanel.view.1499       # Reusable VIEW v1 FACEPLATE panel
├── src/                                   # Application & deployment topology
│   ├── LiftStation.1499                   # SYSTEM, APPLICATION, ADAPTER_CONNECTIONS & MAPPINGS
│   └── LiftStation_sOverview.view.1499    # VIEW v1 SCREEN binding Station_HMI.sPanel
└── specs/
    ├── WellClassifier.spec                # Executable IEC 61499 SERVICE sequence trace
    ├── WellClassifier.laws.1499           # Locked FB behavioral contract (Pro)
    ├── PumpDrive.laws.1499                # Locked FB overload-latch contract (Pro)
    └── LiftStation.laws.1499              # Locked SYSTEM + VIEW_VISIBLE/VIEW_ENABLED HMI contract (Pro + HMI Pack)
```

---

## Quickstart (100% Free Starter)

### 1. Install `errorhalt`

**macOS / Linux:**
```bash
curl -fsSL https://errorhalt.com/install.sh | sh
```

**Windows (PowerShell):**
```powershell
irm https://errorhalt.com/install.ps1 | iex
```

### 2. Run `< 50 ms` Buildtime, HMI & FORTE Qualification

```bash
errorhalt check --forte
```

Checks in a single pass:
- IEC 61499 Annex B syntax, types, `WITH` data bindings, ECC transitions, ST algorithms, and whole-adapter `ADAPTER_CONNECTIONS`
- Control-to-HMI (`VIEW` v1) dead-wire detection across `FACEPLATE` and `SCREEN` bindings
- Workspace architecture gates (`lib-references-src`, `lib-forbids-system`, `lib-forbidden-namespace`, and exact-line `invalid-doc-html` validation on `lib/*.html`)
- Eclipse 4diac / FORTE dialect compatibility (`--forte`)

### 3. Inspect Interfaces & Search Blocks

```bash
# Inspect all function blocks, adapters, types, ECC states, and system mappings
errorhalt inspect

# Find blocks in lib/ matching an adapter port or passing a behavioral SERVICE trace
errorhalt find --fits Pump1.DriveLink
errorhalt find --passes specs/WellClassifier.spec

# Syntax-check the locked law suites (free in Starter)
errorhalt parse specs/WellClassifier.laws.1499
errorhalt parse specs/PumpDrive.laws.1499
errorhalt parse specs/LiftStation.laws.1499
```

### 4. Export to Eclipse 4diac / FORTE & Native Bundle

```bash
# Preview exact XML emission plan without writing files
errorhalt export --4diac-out dist/4diac --forte --dry-run

# Export Eclipse 4diac 3.x Type Library (.dtp, .adp, .fbt) and FORTE bootfile (.fboot)
errorhalt export --4diac-out dist/4diac --fboot dist/station.fboot --forte

# Export native control + HMI bundle
errorhalt export --out dist/bundle
```

---

## Optional: Formal Behavioral & HMI Proofs (ErrorHalt Pro)

All three `specs/*.laws.1499` suites are pre-locked (`*.laws.lock.json`). With **ErrorHalt Pro** (and the **HMI Pack** for `VIEW_VISIBLE`/`VIEW_ENABLED` screen predicates), you can formally prove every safety and HMI obligation with Z3:

```bash
# Single-FB behavioral proofs (ErrorHalt Pro)
errorhalt check lib --laws specs/WellClassifier.laws.1499 --all
errorhalt check lib --laws specs/PumpDrive.laws.1499 --all

# System-wide + control-to-screen HMI proof (ErrorHalt Pro + HMI Pack)
errorhalt check lib src --laws specs/LiftStation.laws.1499 --all
```

---

## License

[MIT](LICENSE)
