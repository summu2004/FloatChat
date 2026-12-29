import numpy as np

def prepare_profile(depth, values):
    z, v = np.asarray(depth, float), np.asarray(values, float)
    if z.ndim != 1 or z.shape != v.shape:
        raise ValueError('Expected matching one-dimensional arrays')
    valid = np.isfinite(z) & np.isfinite(v) & (z >= 0)
    z, v = z[valid], v[valid]
    order = np.argsort(z)
    z, v = z[order], v[order]
    if np.any(np.diff(z) == 0):
        raise ValueError('Resolve duplicate depths before analysis')
    return z, v

def interpolate_profile(depth, values, target_depth, max_gap=100):
    if max_gap <= 0:
        raise ValueError('max_gap must be positive')
    z, v = prepare_profile(depth, values)
    t = np.asarray(target_depth, float)
    if not len(z):
        return np.full(t.shape, np.nan)
    out = np.interp(t, z, v, left=np.nan, right=np.nan)
    i = np.searchsorted(z, t)
    lo, hi = np.clip(i-1, 0, len(z)-1), np.clip(i, 0, len(z)-1)
    return np.where((z[hi]-z[lo] > max_gap) & (t != z[hi]), np.nan, out)
