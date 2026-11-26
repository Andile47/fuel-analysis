"""Run the analysis in order.

    python run_all.py              builds the charts and prints the results
                                   from the saved CSV in data/
    python run_all.py --show       same, but also opens each chart on screen
    python run_all.py --refresh    downloads fresh data first (step 2).
                                   WARNING: this overwrites data/monthly_oil_rand.csv,
                                   so your numbers may differ from the README.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
args = sys.argv[1:]

steps = ["step3_charts.py", "step4_changes.py"]
if "--refresh" in args:
    print("WARNING: downloading fresh data and overwriting data/monthly_oil_rand.csv")
    steps.insert(0, "step2_clean.py")

extra = ["--show"] if "--show" in args else []

for step in steps:
    print(f"\n=== Running {step} ===")
    command = [sys.executable, str(ROOT / step)]
    if step != "step2_clean.py":
        command += extra
    subprocess.run(command, check=True)

print("\nDone. Charts are saved in the charts/ folder.")
