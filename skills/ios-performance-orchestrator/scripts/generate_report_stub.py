#!/usr/bin/env python3
"""Generate a JSON stub that follows investigation-report.schema.json.

This is mainly a convenience helper so agents can quickly start filling
in Observation / Hypotheses / Proof plan / Fix plan / Validation / Risks.
"""

import json, sys

module = sys.argv[1] if len(sys.argv) > 1 else "ios-performance"

stub = {
    "module": module,
    "observation": [],
    "hypotheses": [],
    "proof_plan": [],
    "fix_plan": [],
    "validation": [],
    "risks": []
}

print(json.dumps(stub, indent=2))
