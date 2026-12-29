# Ledgerleaf Payments API

Ledgerleaf is an invented company used to test compliance scans. Nothing here is a real product.

The payments API records invoices and the payments made against them. It is owned by the Payments team and runs in
three separate environments: development, staging and production.

## Getting started

1. Install Python 3.12.
2. Run `pip install -r requirements.txt -r requirements-dev.txt`.
3. Run `pytest --cov=app`.

## Documentation

- [API specification](docs/openapi.yaml)
- [Architecture](docs/architecture.md)
- [Data dictionary](docs/data-dictionary.md)
- [Runbook](docs/runbook.md)
- [How we work](CONTRIBUTING.md)
