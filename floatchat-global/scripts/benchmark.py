"""Measure catalog opening and bounded analytical query latency."""
import argparse
import json
import statistics
import time
from database.duckdb_client import connect
from database.query_builder import OceanQuery

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--parameter', default='TEMP')
    parser.add_argument('--limit', type=int, default=1000)
    parser.add_argument('--runs', type=int, default=3)
    args = parser.parse_args()
    if args.runs < 1:
        parser.error('runs must be positive')
    query = OceanQuery(parameter=args.parameter, limit=args.limit)
    start = time.perf_counter()
    with connect() as con:
        opening = time.perf_counter() - start
        durations = []
        for _ in range(args.runs):
            start = time.perf_counter()
            table = query.execute(con)
            durations.append(time.perf_counter() - start)
    print(json.dumps({'open_seconds': opening, 'query_seconds': durations, 'median_seconds': statistics.median(durations), 'rows': table.num_rows}, indent=2))

if __name__ == '__main__':
    main()
