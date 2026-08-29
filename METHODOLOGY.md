# Methodology: when RadarOnly misses CoCoRaHS

Question: When does RadarOnly miss CoCoRaHS daily rain at held-out Indiana stations?

Parent amount science `ac36f0f` is frozen. This tree does not re-fit inches.

## Label

Amount miss: `|RadarOnly − CoCoRaHS| > 0.25 in`. CSI miss: wet/dry disagreement at 0.10 in. Union is the headline miss.

Gage and the 24H cell amount are the label. They are not features.

## Sample

Same windows and spatial block rule as the parent (0.5°, stride 4, offset 0). Train through 2024-09-30. Holdout stations from 2024-10-01. RadarOnly 24H at 12Z. Observation hour kept (5:00 to 9:00).

Summer-only. The northwest sector is lake-shore geography on this sample, not winter lake-effect events.

## Features

obs_hour; is_central (7am vs 12Z); range_km; lake_sector (lat >= 41.3 and lon <= -86.8); convective texture (3x3 std of 24H).

## Figures

1. Held-out station miss rate. Residual miss, not water. 12Z 24h vs 7am local; volunteer QC.
2. Miss rate by those factors. Dashed line is overall prevalence.

## Claims

Allowed: when RadarOnly misses; miss rates; 7am split, range, northwest sector, texture.

Banned: inches RMSE as the product; GaugeCorr is independent; miss map is water; flood warning; fixture skill rescues live; a third figure.
