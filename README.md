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

## Using it

```python
from health_check_aggregator import HealthAggregator

agg = HealthAggregator()
agg.add("api", lambda name: (True, 0.042))
agg.add("db",  lambda name: (False, 1.9))

report = agg.check_all()
# {"healthy_ratio": 0.5, "healthy": 1, "total": 2, "targets": [...]}
print(agg.target_status("db"))   # latency, failure_streak, total_checks
```

## API

| Call | Behaviour |
| --- | --- |
| `add(name, checker)` | `checker(name) -> (healthy, latency_seconds)`; any callable works, so probes are pluggable |
| `check_all()` | Probes every target once, updates latency, resets or extends each failure streak, and returns `summary()` |
| `summary()` | `healthy_ratio` (healthy ÷ total), the counts, and per-target status; an empty aggregator reports `0.0` rather than dividing by zero |
| `target_status(name)` | One target's last latency, current streak and total checks |

Nothing is probed until `check_all()` is called: the module owns no thread and no timer, so it drops into whatever loop already runs in the calling process.
