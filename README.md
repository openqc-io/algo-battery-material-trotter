# Battery Material Simulation (Trotter)

Simulate time evolution of a simplified lithium-ion intercalation Hamiltonian using Trotter-Suzuki decomposition for battery research.

## Provenance

This algorithm was ported from the in-image builtin registry in
`vortex-common/vortex_common/algorithm_executor.py` during the
M-DoD-B (Migration Done) phase. The algorithm itself is unchanged;
it now lives in this standalone repo so it ingests through the
canonical catalog sync pipeline (algorithm.json + template.py at a
pinned commit), like every other algorithm.

## Input

```json
{
  "type": "object",
  "required": [],
  "properties": {
    "time": {
      "type": "number",
      "description": "Evolution time (default 1.0)"
    },
    "steps": {
      "type": "integer",
      "description": "Trotter steps (default 4)"
    },
    "coupling": {
      "type": "number",
      "description": "Lattice coupling strength (default 0.5)"
    }
  }
}
```

## Output

```json
{
  "type": "object",
  "properties": {
    "final_state_distribution": {
      "type": "object"
    },
    "trotter_fidelity_estimate": {
      "type": "number"
    }
  }
}
```

## License

Apache-2.0 — see [LICENSE](./LICENSE).
