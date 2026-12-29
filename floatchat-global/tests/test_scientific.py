import numpy as np
import pytest
from scientific.profiles import interpolate_profile
from scientific.statistics import summarize

def test_interpolation():
    result = interpolate_profile([0,100],[20,10],[-1,50,101])
    assert np.isnan(result[[0,2]]).all()
    assert result[1] == 15

def test_statistics():
    assert summarize([1,3,np.nan])['mean'] == 2

def test_depth_roundtrip():
    pytest.importorskip('gsw')
    from scientific.depth import pressure_to_depth, depth_to_pressure
    assert depth_to_pressure(pressure_to_depth(1000,30),30) == pytest.approx(1000,rel=1e-5)
