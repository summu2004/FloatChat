from .query_ocean_data import query_ocean_data

def analyze_profiles(filters):
    result = query_ocean_data(filters)
    result['profile_count'] = len({(r['source_file'],r['profile_index']) for r in result['rows']})
    return result
