# Indiana RadarOnly misses vs CoCoRaHS

When does RadarOnly miss CoCoRaHS daily rain at held-out Indiana stations?

On wet days, about 38% of the time. CSI disagreement at 0.10 in is 18%. Amount error over 0.25 in is 22%. The named summer factors barely move those rates. Far range and observers before 7am are a little worse. The northwest lake sector is not a hotspot on July-September. HGB Brier 0.226 vs prevalence 0.235 (AUC 0.59) is weak. This is a miss map, not a new inches model.

Same stations and summers as `ac36f0f`. Do not chase 0.009 in RMSE. GaugeCorr stays out. Rain-stage stays frozen.

Parent: https://github.com/martialsystems/indiana_cocorahs_mrms  
Write-up: https://gist.github.com/martialsystems/a1b032d2f353c56f3f91caeb09748978  
Amount gist: https://gist.github.com/martialsystems/b5f900aad37487bb8c0206a321c1ed5c  
Research index: https://github.com/martialsystems/.github/blob/main/RESEARCH.md

Holdout wet n=4898 (176 stations). 12Z 24h vs 7am local; volunteer QC. Northwest sector on these summers is lake-shore geography, not winter lake-effect snow.

![Figure 1. Miss map](logs/in_live/miss_map.png)

Figure 1. Held-out station miss rate among wet days. Not water. 12Z 24h vs 7am local; volunteer QC.

![Figure 2. Where misses sit](logs/in_live/miss_factors.png)

Figure 2. Miss rate by hour, Central-time 7am split, northwest sector, radar range, and 24H texture. Dashed line is 0.38.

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
