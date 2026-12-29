import numpy as np

def great_circle_km(lat1, lon1, lat2, lon2):
    a,b,c,d = map(lambda x: np.radians(np.asarray(x,float)), (lat1,lon1,lat2,lon2))
    h = np.sin((c-a)/2)**2 + np.cos(a)*np.cos(c)*np.sin((d-b)/2)**2
    return 6371.0088 * 2*np.arcsin(np.sqrt(np.clip(h,0,1)))

def bounding_box_mask(latitude, longitude, south, north, west, east):
    if not -90 <= south <= north <= 90 or not (-180 <= west <= 180 and -180 <= east <= 180):
        raise ValueError('Invalid bounds')
    lat, lon = np.asarray(latitude,float), np.asarray(longitude,float)
    lon = (lon+180)%360-180
    if west == -180 and east == 180:
        inside = np.isfinite(lon)
    else:
        west, east = (west+180)%360-180, (east+180)%360-180
        inside = (lon>=west)&(lon<=east) if west<=east else (lon>=west)|(lon<=east)
    return (lat>=south)&(lat<=north)&inside
