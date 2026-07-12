# csv-contract-checker

A dependency-free CLI for validating CSV imports against a versionable JSON data contract.

## Quick start

```bash
python checker.py import.csv contract.json
```

Contracts declare column requirements, integer types and minimums, plus unique values. The checker reports row and column-specific errors as JSON and exits nonzero when an import violates the contract.

## Test

```bash
python -m unittest discover -v
```

## License

MIT.
