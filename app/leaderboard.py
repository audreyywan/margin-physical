"""Aggregate saved model runs (results/physical/<model>/result.json) into leaderboard rows."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def leaderboard(results=ROOT / "results" / "physical"):
    rows = []
    for p in sorted(Path(results).glob("*/result.json")):
        if p.parent.name in ("reference", "crosscheck"):
            continue
        r = json.loads(p.read_text())
        phys = r.get("physics", {})
        rows.append({"model": r.get("model", p.parent.name), "valid": r.get("valid", False),
                     "nominal_pass": r.get("nominal_pass", False), "beam_survival": r.get("survival", 0.0),
                     "fea_nominal_pass": phys.get("nominal_pass", False), "fea_survival": phys.get("survival", 0.0),
                     "mass_g": r.get("mass_g"), "dir": p.parent.name})
    rows.sort(key=lambda x: (-x["fea_survival"], -x["beam_survival"], x["mass_g"] or 1e9))
    return rows
