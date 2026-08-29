# Agent notes: indiana_radar_miss

Public GitHub. MIT. Question: When does RadarOnly miss CoCoRaHS daily rain at held-out Indiana stations?

Live wet-day miss union 0.378. CSI 0.177. Amount 0.223. Named summer factors barely move it. HGB vs prevalence is weak. Parent amount tree `indiana_cocorahs_mrms` science `ac36f0f` is frozen. Do not re-fit inches. Do not chase 0.009 in RMSE. GaugeCorr stays out. Do not restamp rain-stage.

Same stations, same summers, same spatial block split. Miss map is miss rate, not water. Features exclude gage and 24H amount.

`missforge/` is the GraphForge pin.

Lanes: https://github.com/martialsystems

## Verify

`python3 ~/agent_laws_verify_before_done/vbd_gate.py check --app-root . --claim-done`

`vbd.runtime.json` runs pytest, `scripts/run_fixture.py`, and `missforge/scripts/sanity_missforge.py`.
