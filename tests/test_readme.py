# Copyright (c) 2026 Martial Systems LLC

from pathlib import Path

from radmiss.claims import scan_text
from radmiss.config import QUESTION

REPO = Path(__file__).resolve().parents[1]


def test_readme_opens_with_the_question() -> None:
    text = (REPO / "README.md").read_text(encoding="utf-8")
    body = "\n".join(text.splitlines()[1:]).lstrip()
    assert body.startswith(QUESTION)
    assert "RadarOnly" in text
    assert "CoCoRaHS" in text
    assert "held-out" in text
    assert "ac36f0f" in text
    assert "indiana_cocorahs_mrms" in text
    assert "b5f900aad37487bb8c0206a321c1ed5c" in text
    assert "github.com/martialsystems" in text
    assert "Radar vs rain gauges" in text
    assert "indiana__cocorahs__mrms" not in text
    assert "Parent: [![" not in text
    assert any(
        "[![Radar vs rain gauges]" in line
        and "[![Precip writeup]" in line
        and "[![Open the research console]" in line
        for line in text.splitlines()
    )
    assert "Open_the_research_console-2e7d32" in text
    assert "martialsystems.github.io/indiana_wx_pages" in text
    assert ".github/blob/main/RESEARCH.md" not in text
    assert scan_text(text) == []
    assert "—" not in text
    assert "What it is not" not in text
    assert "miss_map.png" in text
    assert "not a mechanism" in text
    assert "0.375 vs 0.379" in text
    assert "GaugeCorr is independent" not in text
    import json

    live = json.loads((REPO / "logs" / "in_live" / "stage_c_report.json").read_text(encoding="utf-8"))
    assert f"{live['prevalence']['union']:.3f}" in text
    assert str(live["n_holdout_wet"]) in text
