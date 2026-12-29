# FloatChat Global — Data dictionary

The following describes the previously supplied processing schemas and database views. Nullable fields represent missing or unavailable observations; never replace missing values with zero.

## Profile table
| Field | Type | Meaning |
|---|---|---|
| profile_id | string | Derived hash; not guaranteed unique across sampling schemes |
| float_id | string | Platform/WMO identifier; preserve as text |
| cycle_number | int32 | Float cycle |
| direction | string | Ascending/descending direction |
| profile_index | int32 | Zero-based N_PROF index in source |
| timestamp | UTC timestamp, microseconds | JULD decoded to UTC |
| latitude, longitude | float64 | Degrees north/east; longitude normalized to [-180,180) |
| position_qc, time_qc | string | Original position/time flags |
| data_mode | string | R, A or D profile mode |
| platform_type | string | Instrument type when available |
| source_file | string | Relative raw file path |
| year | int16 | UTC calendar year |
| position_valid, time_valid | bool | QC 1 or 2 and valid coordinate/time |
| max_pressure_dbar | float64 | Maximum accepted pressure |
| has_deep_observations | bool | Accepted pressure above 2000 dbar; not instrument classification |

## Measurement table (core and bgc)
| Field | Type | Meaning |
|---|---|---|
| profile_id, float_id, source_file | string | Profile provenance |
| profile_index, level_index | int32 | Source profile and level indices |
| timestamp | UTC timestamp | Profile time |
| latitude, longitude | float64 | Profile position in degrees |
| year | int16 | UTC year |
| parameter | string | Argo variable name |
| pressure_dbar | float64 | Selected pressure in dbar |
| pressure_valid | bool | Pressure passed selection/QC |
| depth_m | float64 | Positive-down TEOS-10 depth estimate |
| raw_value, adjusted_value | float64 | Original and adjusted measurement |
| raw_qc, adjusted_qc | string | Corresponding quality flags |
| adjusted_error | float64 | Reported adjusted uncertainty, when available |
| value | float64 | Selected raw or adjusted value |
| qc | string | Selected quality flag |
| value_source | string | raw or adjusted |
| data_mode | string | Parameter mode when available |
| is_valid | bool | Selected finite value and accepted QC/mode |
| is_deep_observation | bool | Accepted pressure above 2000 dbar |
| usable_for_depth_analysis | bool | Accepted value and pressure; does not guarantee valid position |
| units | string | Source NetCDF units attribute |

## Parameters and interpretation
PRES: sea pressure (dbar); TEMP: in-situ temperature (degrees Celsius); PSAL: practical salinity (dimensionless); DOXY: dissolved oxygen (typically micromol/kg); NITRATE: typically micromol/kg; CHLA: typically mg/m³; PH_IN_SITU_TOTAL: total-scale pH. Verify units from each source before combining. R selects raw; A/D select adjusted without silent fallback. Default QC accepts 1 and 2; flags 0, 3, 4, 5, 8, 9 are retained where present but not accepted by default.

## Query views
`profiles`, `core`, `bgc`, `measurements` are analytical views. Join on `(source_file, profile_index)` rather than profile_id alone. Source-level measurement identity also includes parameter and level_index. The default query requires valid measurement, pressure, position and time; it is ordered by timestamp and bounded by a limit. Returned rows are not a representative sample or complete population.
