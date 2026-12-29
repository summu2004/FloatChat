from ..sql_generator import build_query

def query_ocean_data(filters):
    from database.duckdb_client import connect
    query = build_query(filters)
    with connect() as connection:
        rows = query.execute(connection).to_pylist()
    return {'rows': rows, 'returned': len(rows), 'possibly_truncated': len(rows) == query.limit, 'scope':'bounded query result, not population statistics'}
