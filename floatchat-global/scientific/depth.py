import numpy as np

def pressure_to_depth(pressure, latitude):
    import gsw
    p, lat = np.broadcast_arrays(np.asarray(pressure, float), np.asarray(latitude, float))
    return -gsw.z_from_p(np.where(p >= 0, p, np.nan), np.where(abs(lat) <= 90, lat, np.nan))

def depth_to_pressure(depth, latitude):
    import gsw
    z, lat = np.broadcast_arrays(np.asarray(depth, float), np.asarray(latitude, float))
    return gsw.p_from_z(-np.where(z >= 0, z, np.nan), np.where(abs(lat) <= 90, lat, np.nan))
