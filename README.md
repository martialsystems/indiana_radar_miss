# Indiana RadarOnly misses vs CoCoRaHS

When does RadarOnly miss CoCoRaHS daily rain at held-out Indiana stations?

The named summer knobs barely matter. Wet-day miss rate sits at 0.38 across almost every slice. Lake sector 0.375 vs 0.379 is a null. Central vs Eastern (7am split) is a null. Far range 0.403 vs 0.370 is the only bump, and it is small. HGB Brier 0.226 vs 0.235 and AUC 0.59: you cannot really predict the miss.

RadarOnly is close on inches (parent `ac36f0f`). When it is wrong in JJA, it is not mainly observer clock or lake-effect county. Those were winter/7am hypotheses tested on summer rain. Figure 2 is that null, not a mechanism. Miss map, not a new QPE. Do not chase a 0.03 range effect.

GaugeCorr stays out. Rain-stage stays frozen.

Parent: [![indiana_cocorahs_mrms](https://img.shields.io/badge/indiana__cocorahs__mrms-2e7d32?style=for-the-badge)](https://github.com/martialsystems/indiana_cocorahs_mrms)
[![Precip writeup](https://img.shields.io/badge/Precip_writeup-2e7d32?style=for-the-badge)](https://gist.github.com/martialsystems/b5f900aad37487bb8c0206a321c1ed5c)
[![Open the research console](https://img.shields.io/badge/Open_the_research_console-2e7d32?style=for-the-badge)](https://martialsystems.github.io/indiana_wx_pages/)

Holdout wet n=4898 (176 stations). 12Z 24h vs 7am local; volunteer QC.

![Figure 1. Miss map](logs/in_live/miss_map.png)

Figure 1. Held-out wet-day miss rate, not water. JJA. 12Z 24h vs 7am local; volunteer QC.

![Figure 2. Where misses sit](logs/in_live/miss_factors.png)

Figure 2. Lake 0.375 vs 0.379 and Central vs Eastern are nulls. Range 0.403 vs 0.370 is small. Winter/7am hypotheses on JJA rain, not a mechanism.

## Live rates (held-out wet days)

Locked from `logs/in_live/stage_c_report.json`.

| Slice | n | Miss rate |
|-------|--:|----------:|
| Union | 4898 | 0.378 |
| Amount > 0.25 in | 4898 | 0.223 |
| CSI at 0.10 in | 4898 | 0.177 |
| hour < 7 | 669 | 0.395 |
| hour >= 7 | 4229 | 0.375 |
| Central tz | 1239 | 0.383 |
| Eastern tz | 3659 | 0.376 |
| NW lake sector | 907 | 0.375 |
| not lake | 3991 | 0.379 |
| range >= 80 km | 1200 | 0.403 |
| range < 80 km | 3698 | 0.370 |
| high 3x3 std | 3128 | 0.359 |
| low 3x3 std | 1770 | 0.411 |

## Stage 0

Synthetic stations with planted lake-sector and far-range misses. CI oracle. Does not rescue live skill.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=src:. python3 scripts/run_fixture.py logs/stage0_fixture
.venv/bin/python -m pytest tests -q
PYTHONPATH=src:. python3 scripts/run_live.py logs/in_live data/raw/mrms
```

Do not use stock `/usr/bin/python3 -m pytest`. HTTP 404 or empty CoCoRaHS stops (`run_live.py` exit 2). Two figures max.

| File | Role |
|------|------|
| [METHODOLOGY.md](METHODOLOGY.md) | Locked contract |
| [AGENTS.md](AGENTS.md) | Agent rules |
| [CHECKLIST.md](CHECKLIST.md) | Operator list |
| `src/radmiss/` | Pair, labels, spatial split, rates, miss map |
| `missforge/` | GraphForge pin |
