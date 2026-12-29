from .query_ocean_data import query_ocean_data

def search_floats(filters):
    result = query_ocean_data(filters)
    return {**result, 'float_ids': sorted({r['float_id'] for r in result['rows'] if r.get('float_id')})}
