# Parallel review board

Persisted worker and validation states; inspect run.json and logs before retrying.
Schema/provenance validation is not semantic verification.

| Job | Agent | Topics | Docs | Wave | State | Detail |
|---|---|---|---:|---:|---|---|
| job01 | opencode | T01, T02, T03, T04, T05 | 10 | 1 | schema_validated | Schema/provenance checks passed; semantics not independently verified |
| job02 | cline | T06, T07, T08, T09, T10 | 10 | 1 | schema_validated | Schema/provenance checks passed; semantics not independently verified |
| job03 | kilo | T11, T12, T13, T14, T15 | 10 | 1 | schema_validated | Schema/provenance checks passed; semantics not independently verified |
| job04 | codex | T16, T17, T18, T19, T20 | 10 | 1 | schema_validated | Schema/provenance checks passed; semantics not independently verified |
| job05 | opencode | T21, T22, T23, T24, T25 | 10 | 2 | schema_validated | Schema/provenance checks passed; semantics not independently verified |
| job06 | cline | T26, T27, T28, T29, T30 | 10 | 2 | schema_validated | Schema/provenance checks passed; semantics not independently verified |
| job07 | kilo | T31, T32, T33, T34, T35 | 10 | 2 | schema_validated | Schema/provenance checks passed; semantics not independently verified |
| job08 | codex | T36, T37, T38, T39, T40 | 10 | 2 | schema_validated | Schema/provenance checks passed; semantics not independently verified |
| job09 | opencode | T41, T42, T43, T44, T45 | 10 | 2 | needs_attention | Agent exited unsuccessfully; inspect local logs |
| job10 | cline | T46, T47, T48, T49, T50 | 6 | 2 | schema_validated | Schema/provenance checks passed; semantics not independently verified |
