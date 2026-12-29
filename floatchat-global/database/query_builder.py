"""Bounded parameterized queries; no model-generated SQL execution."""
from dataclasses import dataclass
from datetime import date
import math
import re

@dataclass(frozen=True)
class OceanQuery:
    parameter: str
    start: date | None = None
    end: date | None = None  # exclusive
    south: float = -90
    north: float = 90
    west: float = -180
    east: float = 180
    min_pressure: float = 0
    max_pressure: float = 12000
    limit: int = 10000

    def build(self):
        if not re.fullmatch(r'[A-Z][A-Z0-9_]{0,63}', self.parameter):
            raise ValueError('Invalid parameter')
        if not (-90 <= self.south <= self.north <= 90 and -180 <= self.west <= 180 and -180 <= self.east <= 180):
            raise ValueError('Invalid bounding box')
        if not (math.isfinite(self.min_pressure) and math.isfinite(self.max_pressure) and 0 <= self.min_pressure <= self.max_pressure):
            raise ValueError('Invalid pressure range')
        if not isinstance(self.limit, int) or not 1 <= self.limit <= 100000:
            raise ValueError('Invalid limit')
        if self.start and self.end and self.start >= self.end:
            raise ValueError('Invalid date range')
        clauses = ['m.parameter = ?', 'm.is_valid', 'm.pressure_valid', 'p.position_valid', 'p.time_valid', 'm.latitude BETWEEN ? AND ?', 'm.pressure_dbar BETWEEN ? AND ?']
        args = [self.parameter, self.south, self.north, self.min_pressure, self.max_pressure]
        clauses.append('m.longitude BETWEEN ? AND ?' if self.west <= self.east else '(m.longitude >= ? OR m.longitude <= ?)')
        args.extend([self.west, self.east])
        for operator, value in [('>=', self.start), ('<', self.end)]:
            if value is not None:
                clauses.append(f'm.timestamp {operator} ?')
                args.append(value)
        sql = 'SELECT m.* FROM measurements m JOIN profiles p USING (source_file, profile_index) WHERE ' + ' AND '.join(clauses) + ' ORDER BY m.timestamp, m.source_file, m.profile_index, m.level_index LIMIT ?'
        return sql, args + [self.limit]

    def execute(self, connection):
        sql, args = self.build()
        return connection.execute(sql, args).fetch_arrow_table()
