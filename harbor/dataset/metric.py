"""Dataset-level metric aggregation for Valkyrie."""

def compute_metric(rewards: list[float]) -> float:
    if not rewards:
        return 0.0
    return sum(rewards) / len(rewards)
