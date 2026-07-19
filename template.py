"""Ported from the in-image builtin registry (was added during
the enrichment phase; this file finishes the migration to a standalone
openqc-io/algo-* repo so the algorithm lives in the catalog like every
other one).

Sandbox: no imports — all logic is pure dict construction on Python
built-ins. See vortex_common.algorithm_executor.validate_template_ast
for the full rule set.
"""


class AlgorithmTemplate:

    def build(self, input_data, ctx):
        backend = ctx.get("backend", "auto") if isinstance(ctx, dict) else "auto"
        return {
            "type": "circuit",
            "backend_id": backend,
            "provider": "vortex",
            "qasm_code": _build_trotter_material_circuit(
                input_data.get("time", 1.0),
                input_data.get("steps", 4),
                input_data.get("coupling", 0.5),
            ),
            "shots": 4096,
        }

    def interpret(self, raw_result, input_data):
        result = raw_result
        return {
            "final_state_distribution": result.get("counts", {}),
            "trotter_fidelity_estimate": 1.0 - (0.1 / max(input_data.get("steps", 4), 1)),
        }


# ── helpers restored from the retired in-image builtin registry (18187b8^) ──


def _build_trotter_material_circuit(
    time: float = 1.0, steps: int = 4, coupling: float = 0.5,
) -> str:
    """Build Trotter circuit for a simplified 4-qubit lattice Hamiltonian.

    H = coupling * (XX + YY + ZZ) on nearest-neighbor pairs, linear chain.
    """
    dt = time / steps
    lines = [
        "OPENQASM 2.0;",
        'include "qelib1.inc";',
        "qreg q[4];",
        "creg c[4];",
        "// Initial state: single excitation",
        "x q[0];",
    ]
    for _ in range(steps):
        lines.append(f"// Trotter step (dt={dt:.4f})")
        for i in range(3):  # 3 nearest-neighbor pairs in 4-qubit chain
            j = i + 1
            angle = coupling * dt
            # ZZ interaction
            lines.append(f"cx q[{i}],q[{j}];")
            lines.append(f"rz({2*angle:.4f}) q[{j}];")
            lines.append(f"cx q[{i}],q[{j}];")
            # XX interaction
            lines.append(f"h q[{i}];")
            lines.append(f"h q[{j}];")
            lines.append(f"cx q[{i}],q[{j}];")
            lines.append(f"rz({2*angle:.4f}) q[{j}];")
            lines.append(f"cx q[{i}],q[{j}];")
            lines.append(f"h q[{i}];")
            lines.append(f"h q[{j}];")
            # YY interaction
            lines.append(f"sdg q[{i}];")
            lines.append(f"sdg q[{j}];")
            lines.append(f"h q[{i}];")
            lines.append(f"h q[{j}];")
            lines.append(f"cx q[{i}],q[{j}];")
            lines.append(f"rz({2*angle:.4f}) q[{j}];")
            lines.append(f"cx q[{i}],q[{j}];")
            lines.append(f"h q[{i}];")
            lines.append(f"h q[{j}];")
            lines.append(f"s q[{i}];")
            lines.append(f"s q[{j}];")
    for i in range(4):
        lines.append(f"measure q[{i}] -> c[{i}];")
    return "\n".join(lines)
