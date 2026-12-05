import json, os, subprocess, sys

from app.leaderboard import leaderboard

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_page_builds_with_references_and_crosscheck():
    subprocess.run([sys.executable, os.path.join(ROOT, "app", "make_page.py")], check=True, cwd=ROOT)
    page = open(os.path.join(ROOT, "app", "index.html")).read()
    assert "Reference: robust" in page and "Reference: fragile" in page
    assert "Beam theory vs FEA" in page and "data:image/png;base64," in page


def test_leaderboard_reads_model_runs(tmp_path):
    (tmp_path / "m1").mkdir()
    (tmp_path / "m1" / "result.json").write_text(json.dumps(
        {"model": "m1", "valid": True, "nominal_pass": True, "survival": 0.6, "mass_g": 40,
         "physics": {"nominal_pass": True, "survival": 0.4}}))
    (tmp_path / "reference").mkdir()
    (tmp_path / "reference" / "result.json").write_text("{}")
    rows = leaderboard(tmp_path)
    assert [r["model"] for r in rows] == ["m1"] and rows[0]["fea_survival"] == 0.4
