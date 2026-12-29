import numpy as np

def absolute_salinity(practical_salinity, pressure, longitude, latitude):
    import gsw
    sp = np.asarray(practical_salinity, dtype=float)
    return gsw.SA_from_SP(np.where(sp >= 0, sp, np.nan), pressure, longitude, latitude)

def practical_salinity(absolute_salinity, pressure, longitude, latitude):
    import gsw
    return gsw.SP_from_SA(absolute_salinity, pressure, longitude, latitude)
