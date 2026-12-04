#!/usr/bin/env python3
import subprocess
from pathlib import Path
import matplotlib
matplotlib.use("Agg")              # save the plot to a file, no window needed
import matplotlib.pyplot as plt

# ---- CHANGE THIS to the bin folder you found in Step 3 ----
GMAT_BIN = Path("/home/dharshinisubramani/GMAT/R2026a/bin")
# -----------------------------------------------------------

GMAT_CONSOLE = GMAT_BIN / "GmatConsole"
PROJECT = Path(__file__).resolve().parent
TEMPLATE = PROJECT / "collision_template.script"
RESULTS = PROJECT / "results"
RESULTS.mkdir(exist_ok=True)

BURN_SIZES = [0.0, 0.0005, 0.001, 0.002, 0.005]   # km/s, along-track

results = []
for burn in BURN_SIZES:
    report = RESULTS / f"miss_report_{burn}.txt"
    script = RESULTS / f"run_burn_{burn}.script"

    # fill in the template
    text = TEMPLATE.read_text()
    text = text.replace("{{BURN}}", str(burn)).replace("{{REPORT}}", str(report))
    script.write_text(text)

    # delete any old report so we never read stale results
    if report.exists():
        report.unlink()

    # run GMAT from its own bin folder (it needs its startup file there)
    subprocess.run([str(GMAT_CONSOLE), str(script)], cwd=GMAT_BIN, check=True)

    # read the report: skip the header line, keep (time, distance)
    rows = [r.split() for r in report.read_text().splitlines()[1:] if r.strip()]
    data = [(float(r[0]), float(r[1])) for r in rows]
    t_min, d_min = min(data, key=lambda row: row[1])

    results.append((burn, d_min))
    print(f"Burn {burn} km/s -> min miss distance {d_min:.3f} km at ~{t_min:.0f} s")

burns, dists = zip(*results)
plt.plot(burns, dists, marker="o")
plt.xlabel("Burn size (km/s, along-track)")
plt.ylabel("Minimum miss distance (km)")
plt.title("Collision avoidance burn trade-off")
plt.grid(True)
plt.savefig(RESULTS / "burn_tradeoff.png", dpi=150)
print("Saved plot to results/burn_tradeoff.png")
