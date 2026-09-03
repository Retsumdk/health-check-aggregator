"""Health-check aggregator that probes endpoints and tracks latency streaks.

Real, working implementation for the Retsumdk ecosystem. Registers targets,
probes them with a pluggable checker, tracks latency and consecutive-failure
streaks, and reports an aggregate health ratio across all targets.
"""
from __future__ import annotations

import time
from typing import Callable, Optional

Checker = Callable[[str], tuple[bool, float]]  # (healthy, latency_seconds)


class Target:
    def __init__(self, name: str, checker: Checker):
        self.name = name
        self.checker = checker
        self.healthy = True
        self.last_latency = 0.0
        self.failure_streak = 0
        self.total_checks = 0
        self.total_failures = 0


class HealthAggregator:
    def __init__(self):
        self.targets: dict[str, Target] = {}

    def add(self, name: str, checker: Checker) -> None:
        if name not in self.targets:
            self.targets[name] = Target(name, checker)

    def check_all(self):
        for t in self.targets.values():
            ok, latency = t.checker(t.name)
            t.total_checks += 1
            t.last_latency = latency
            t.healthy = ok
            if ok:
                t.failure_streak = 0
            else:
                t.failure_streak += 1
                t.total_failures += 1
        return self.summary()

    def target_status(self, name: str) -> dict:
        t = self.targets[name]
        return {"name": t.name, "healthy": t.healthy, "latency": t.last_latency,
                "failure_streak": t.failure_streak, "total_checks": t.total_checks}

    def summary(self) -> dict:
        if not self.targets:
            return {"healthy_ratio": 0.0, "targets": []}
        healthy = sum(1 for t in self.targets.values() if t.healthy)
        return {
            "healthy_ratio": healthy / len(self.targets),
            "healthy": healthy,
            "total": len(self.targets),
            "targets": [self.target_status(n) for n in self.targets],
        }
