# Margin Physical

Does AI-written CAD hold up in a real room? A model writes a parametric script for a 3D-printed PLA wall shelf bracket from a tidy brief (5 kg at the tip of a 200 mm shelf). Code turns it into a solid and loads it with cases the brief never mentioned: leaning (2× and 4×), 2× mid-shelf, a 40 °C room and a sideways tug.

Two physics checks grade every part:

- **Beam checker** (`physical/checker.py`): validity, print fit, 1.2 mm minimum wall, bending stress and tip deflection at every 1 mm section.
- **2D FEA re-check** (`physical/fea.py`): independent plane-stress finite elements for the in-plane cases.

On 68 parametric designs the two agree on 299 of 340 verdicts. In every disagreement, beam theory passed a part that FEA failed.

Extends the Margin real-data design eval in [chiaraluey/Frontier-AI-hackathon](https://github.com/chiaraluey/Frontier-AI-hackathon).

## Run

```sh
python -m pip install -r requirements.txt
python -m pytest tests -q                      # 16 tests
python physical/make_reference.py              # robust / fragile reference parts
python -m physical.crosscheck                  # 68-design beam vs FEA sweep (about 40 s)
OPENAI_API_KEY=... python bracket_eval.py --model MODEL_ID --base-url https://api.openai.com/v1
```

| Path | What it is |
|---|---|
| `physical/checker.py` | brief, load cases, beam checker |
| `physical/fea.py` | 2D plane-stress FEA re-check |
| `physical/crosscheck.py` | parametric sweep, beam vs FEA |
| `physical/designs/` | hand-made robust and fragile references |
| `bracket_eval.py` | asks a model for a design, runs it sandboxed, grades it |
| `results/physical/` | reference grades, sweep results, stress plots |
