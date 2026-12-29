import numpy as np

def oxygen_saturation_percent(oxygen_umol_kg, absolute_salinity, conservative_temperature, pressure, longitude, latitude):
    """Percent of TEOS-10 oxygen solubility at atmospheric equilibrium."""
    import gsw
    sol = gsw.O2sol(absolute_salinity, conservative_temperature, pressure, longitude, latitude)
    oxygen = np.asarray(oxygen_umol_kg, float)
    return np.divide(100*oxygen, sol, out=np.full(np.broadcast(oxygen, sol).shape, np.nan), where=(sol > 0) & (oxygen >= 0))

def apparent_oxygen_utilization(oxygen_umol_kg, absolute_salinity, conservative_temperature, pressure, longitude, latitude):
    import gsw
    return gsw.O2sol(absolute_salinity, conservative_temperature, pressure, longitude, latitude) - np.asarray(oxygen_umol_kg, float)
