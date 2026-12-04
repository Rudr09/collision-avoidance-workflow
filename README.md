# Collision Avoidance Planning Workflow (GMAT + Python on Linux)

A learning project demonstrating a simplified collision-avoidance planning workflow in NASA GMAT, automated with Python on Ubuntu Linux. **Not operational experience**: it uses simplified assumptions (below).

## What it does
1. Sets up a satellite (Sat) and a debris object (Debris) in near-identical 620 km sun-synchronous orbits with a 0.05° RAAN offset, creating a close approach.
2. Propagates both for 100 minutes and measures their separation every 60 s.
3. Applies a single along-track avoidance burn to Sat and measures the new minimum miss distance.
4. Sweeps the burn size automatically with Python and plots the trade-off.

## Assumptions
- Earth gravity only (JGM2, 4x4); no Sun/Moon, drag or solar radiation pressure.
- Close approach engineered (same altitude and inclination, small RAAN offset), not from real tracking data; no uncertainty modelled.
- One idealised impulsive burn (instant velocity change), not a finite thruster burn.

## Inputs
| Element | Sat | Debris |
|---|---|---|
| SMA (km) | 7000 | 7000 |
| ECC | 0.001 | 0.001 |
| INC (deg) | 98 | 98 |
| RAAN (deg) | 0 | 0.05 |
| AOP, TA (deg) | 0, 0 | 0, 0 |

Epoch 01 Jan 2027 00:00:00 UTC. Propagator RungeKutta89, accuracy 1e-11. Burn sizes swept: 0, 0.0005, 0.001, 0.002, 0.005 km/s (along-track, VNB frame).

## How to run
Requirements: Ubuntu (tested on WSL), Python 3, matplotlib, GMAT R2026a for Linux.

1. Edit one line in `automate_sweep.py`: set `GMAT_BIN` to your GMAT `bin` folder.
2. Run:
   ```
   python3 automate_sweep.py
   ```

## Results
| Burn (km/s) | Min miss distance (km) | Time of minimum (s) |
|---|---|---|
| 0 (no burn) | 0.854 | ~4380 |
| 0.0005 | 1.066 | ~1440 |
| 0.001 | 1.818 | ~1380 |
| 0.002 | 3.237 | ~1260 |
| 0.005 | 5.880 | ~840 |

![Burn trade-off](results/burn_tradeoff.png)

**Trade-off:** miss distance rises with burn size, most efficiently around 1-2 m/s (~1.4 km gained per 1 m/s). Beyond that, returns diminish: the minimum moves earlier in the run, towards the ~6 km separation the objects start with.

## Verification
All three checks pass; details in `verification/verification_notes.md`.

| Check | Result |
|---|---|
| Orbit period vs Kepler | GMAT 5824.25 s vs 5828.5 s (0.07%), PASS |
| Zero-burn sanity | 0.0 burn = baseline 0.854 km, PASS |
| Repeatability | Two runs identical (`diff`), PASS |

## Troubleshooting
- **`For I = ...` error**: the loop counter needs `Create Variable I;` before `BeginMissionSequence`.
- **Burn fails to initialise ("either Earth or Sat was not set")**: `AvoidBurn.Origin` must be a celestial body (`Earth`), not the spacecraft.
- **Duplicate rows in the report**: don't use `MissReport.Add` together with a `Report` command in the loop.
- **Report not where expected**: GMAT writes relative filenames to its own `output/` folder; this project passes full paths.
- **GmatConsole not found**: `find ~ -iname "GmatConsole*"`, then fix `GMAT_BIN`.
- **libpython / libmex / OpenFrames warnings on start-up**: optional plugins, safe to ignore.
