import pytest

@pytest.mark.parametrize('mode,expected', [('D',20.1),('R',20.)])
def test_mode_selection(argo_profile, mode, expected):
    from processing.quality_control import QualityControl
    argo_profile['DATA_MODE'].values[0] = mode.encode()
    result = QualityControl.select_parameter(argo_profile, 'TEMP', 0)
    assert result['value'][0] == pytest.approx(expected)
    assert result['valid'].tolist() == [True,True,False]
