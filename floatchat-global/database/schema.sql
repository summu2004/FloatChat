-- Prefer delayed over real-time copies of the same individual file family.
-- Do not collapse different vertical sampling schemes or synthetic profiles.
CREATE VIEW profiles AS
WITH candidates AS (
 SELECT *, regexp_replace(source_file, '/([RDSB]+)([0-9]+_[0-9]+[A-Z]?[.]nc)$', '/\\2') AS family,
 CASE WHEN regexp_matches(source_file, '/(BD|SD|D)[0-9]') THEN 0 ELSE 1 END AS priority
 FROM profiles_raw
), ranked AS (
 SELECT *, row_number() OVER (PARTITION BY family, profile_index ORDER BY priority, source_file) AS rn FROM candidates
)
SELECT * EXCLUDE (family, priority, rn) FROM ranked WHERE rn=1;
CREATE VIEW core AS SELECT m.* FROM core_raw m SEMI JOIN profiles p USING (source_file, profile_index)
WHERE NOT regexp_matches(m.source_file, '/(S[RD]|B[RD])[0-9]');
CREATE VIEW bgc AS SELECT m.* FROM bgc_raw m SEMI JOIN profiles p USING (source_file, profile_index)
WHERE NOT regexp_matches(m.source_file, '/S[RD][0-9]');
CREATE VIEW measurements AS SELECT * FROM core UNION ALL BY NAME SELECT * FROM bgc;
