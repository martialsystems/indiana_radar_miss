# Agent notes: indiana_radar_miss

Public GitHub. MITNC-1.0. Question: When does RadarOnly miss CoCoRaHS daily rain at held-out Indiana stations?

Live: wet-day miss 0.38 across slices. Lake 0.375 vs 0.379 null. Central vs Eastern null. Range 0.403 vs 0.370 is small; do not chase it. HGB Brier 0.226 vs 0.235, AUC 0.59: cannot predict the miss. Winter/7am hypotheses tested on JJA rain. Figure 2 is that null, not a mechanism.

Parent `indiana_cocorahs_mrms` science `ac36f0f` is frozen. Do not re-fit inches. GaugeCorr stays out. Do not restamp rain-stage.

Same stations, same summers, same spatial block split. Miss map is miss rate, not a new QPE. Features exclude gage and 24H amount.

`missforge/` is the GraphForge pin.

Research index: https://gist.github.com/martialsystems/66b896b0a4a0b8cba2b478aef64312f3

## Verify

`python3 ~/agent_laws_verify_before_done/vbd_gate.py check --app-root . --claim-done`

`vbd.runtime.json` runs pytest, `scripts/run_fixture.py`, and `missforge/scripts/sanity_missforge.py`.
