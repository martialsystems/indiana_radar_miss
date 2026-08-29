# Copyright (c) 2026 Martial Systems LLC

import numpy as np
import pytest

from radmiss.errors import SplitError
from radmiss.fixture import build_fixture
from radmiss.split import assert_split, row_masks


def test_no_station_leak() -> None:
    pack = build_fixture()
    train, hold = row_masks(pack)
    assert_split(pack, train, hold)
    assert set(pack.station_id[train].astype(str)).isdisjoint(set(pack.station_id[hold].astype(str)))


def test_overlap_refused() -> None:
    pack = build_fixture()
    train, hold = row_masks(pack)
    hold[np.where(train)[0][0]] = True
    with pytest.raises(SplitError, match="overlap"):
        assert_split(pack, train, hold)
