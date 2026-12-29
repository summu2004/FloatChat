from .sql_validator import validate_filters

def build_query(filters):
    from database.query_builder import OceanQuery
    query = OceanQuery(**validate_filters(filters))
    query.build()  # enforce database range checks
    return query
