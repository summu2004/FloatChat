import numpy as np
import pytest

@pytest.fixture
def argo_profile():
    xr = pytest.importorskip('xarray')
    ds = xr.Dataset({
        'PRES': (('N_PROF','N_LEVELS'), [[0., 100., 200.]]),
        'TEMP': (('N_PROF','N_LEVELS'), [[20., 15., 10.]]),
        'TEMP_ADJUSTED': (('N_PROF','N_LEVELS'), [[20.1, 15.1, 10.1]]),
        'TEMP_QC': (('N_PROF','N_LEVELS'), [[b'1',b'2',b'4']]),
        'TEMP_ADJUSTED_QC': (('N_PROF','N_LEVELS'), [[b'1',b'2',b'4']]),
        'DATA_MODE': ('N_PROF', [b'D']),
        'PLATFORM_NUMBER': ('N_PROF', [b'5900001']),
        'CYCLE_NUMBER': ('N_PROF', [1]),
        'DIRECTION': ('N_PROF', [b'A']),
        'LATITUDE': ('N_PROF', [10.]),
        'LONGITUDE': ('N_PROF', [70.]),
        'JULD': ('N_PROF', np.array(['2020-01-01'], dtype='datetime64[ns]')),
    })
    yield ds
    ds.close()
