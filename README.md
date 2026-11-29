# health-check-aggregator

> Health-check aggregator that probes endpoints, tracks latency and failure streaks, and reports an aggregate health ratio.

### What it is

Health-check aggregator that probes endpoints and tracks latency streaks.

Real, working Python for the Retsumdk ecosystem with an executable test suite.

## Getting started

```bash
pip install -r requirements.txt
pytest -q
```

## License

[MIT](LICENSE) © Retsumdk

## Usage

```python
from health_check_aggregator import HealthAggregator

agg = HealthAggregator()
agg.add("api", lambda name: (True, 0.042))      # checker returns (healthy, latency_seconds)
agg.add("cache", probe_redis)

agg.check_all()
print(agg.summary())          # aggregate health ratio across every target
print(agg.target_status("api"))
```

## API

- `add(name, checker)` — register a target with a callable returning `(healthy, latency_seconds)`
- `check_all()` — probe every target once; records latency, consecutive failure streak and totals
- `target_status(name)` — healthy flag, last latency, failure streak, checks and failures for one target
- `summary()` — `healthy_ratio`, `healthy` and `total` plus every target's status, so a dashboard can show one number

## Behaviour worth knowing

The checker is a plain callable, so nothing here opens a socket itself: pass a real probe in production and a lambda in tests. Failure streaks are tracked per target, which distinguishes a target that failed once from one that has been failing all morning.
