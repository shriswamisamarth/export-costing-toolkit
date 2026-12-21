# export-costing-toolkit

Deterministic, dependency-free calculations for small exporters.
No AI guessing at arithmetic: every number here is a formula you can audit.

## What it does

- `bags_needed(tonnes, kg_per_bag)` — exact bag count, rounding partial
  bags up. 20 tonnes in 25 kg bags is **800 bags**, computed, not recalled.
- `landed_cost(...)` — per-unit landed cost from ex-works price, freight,
  insurance, and duty percentage, with every component shown separately.
- `cbam_flag(destination_is_eu, hs_code, verified_emissions)` — flags EU
  shipments of HS 7318 fasteners that lack verified embedded-emissions
  data, where default values plus a mark-up can hit the importer.

## Quick start

```bash
PYTHONPATH=src python3 examples/demo.py
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

```python
from export_costing import bags_needed, landed_cost, cbam_flag

bags_needed(20, 25)                       # 800
landed_cost(unit_price=100, units=800, freight_total=16000,
            insurance_total=800, duty_percent=5)
cbam_flag(True, "7318.15", verified_emissions=False)   # warning string
```

## Honest limits

Formulas, not advice. Duty rates, HS classification, and CBAM rules change;
verify against official sources before quoting a buyer.

## Contributing

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for good first issues and how to run the tests.

## License

MIT. See [LICENSE](LICENSE).
