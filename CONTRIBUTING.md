# Contributing to FloatChat

Contributions to scientific correctness, reliability, accessibility and documentation are welcome.

1. Discuss substantial changes in an issue without sharing private data or credentials.
2. Fork the repository or create a feature branch from `main`.
3. Make focused changes in `floatchat-global/` and add regression tests.
4. From that directory install `requirements.txt` and run `python -m pytest tests -ra`.
5. For frontend changes run `npm install` (or `npm ci` when a lockfile exists) and `npm run build` in `frontend/`.
6. Open a pull request describing the change, test results, limitations and scientific assumptions.

## Scientific standards

Preserve units, data modes, quality flags, source provenance and missing values. Distinguish raw and adjusted measurements. Document filtering, interpolation and aggregation assumptions. Prefer small synthetic fixtures and cite authoritative Argo or TEOS-10 documentation for scientific changes.

## Repository hygiene

Do not commit datasets, secrets, private endpoints, virtual environments, generated bundles or runtime storage. Keep dependency lockfiles when introduced. Do not run a full global sync in CI. Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md).

Contribute only material you have the right to submit under the repository license; preserve third-party notices.
