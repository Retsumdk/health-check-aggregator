from health_check_aggregator import HealthAggregator


def test_aggregate_ratio():
    agg = HealthAggregator()
    agg.add("up", lambda n: (True, 0.01))
    agg.add("down", lambda n: (False, 0.5))
    s = agg.check_all()
    assert s["healthy_ratio"] == 0.5
    assert s["healthy"] == 1


def test_success_resets_streak():
    agg = HealthAggregator()
    agg.add("flaky", lambda n: (False, 0.2))
    agg.check_all()
    agg.targets["flaky"].checker = lambda n: (True, 0.01)
    agg.check_all()
    assert agg.targets["flaky"].failure_streak == 0
    assert agg.targets["flaky"].healthy is True
