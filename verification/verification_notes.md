# Verification notes

Run on Ubuntu Linux (WSL), GMAT R2026a GmatConsole.

| Check | Result | Status |
|---|---|---|
| 1. Orbit period vs hand calculation | GMAT 5824.25 s vs Kepler 5828.5 s; difference 4.3 s (0.07%), consistent with the J2 term in the force model | PASS |
| 2. Zero-burn sanity check | BURN = 0.0 gives min miss distance 0.854 km, identical to the no-burn baseline | PASS |
| 3. Repeatability | run_burn_0.001.script run twice; `diff run1.txt run2.txt` shows no differences | PASS |

Period check method: Sat propagated from the ascending equator crossing until the next one (`Sat.EarthMJ2000Eq.Z = 0`), see `period_check.script`.
