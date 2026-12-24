"""Toy dispatch queue: schedule tasks against expiring compute pools.

Demonstration only - no real data, no network calls.
Run: python3 dispatch_queue.py
"""
from dataclasses import dataclass, field


@dataclass
class Pool:
    name: str
    quota: int
    resets_in_hours: float
    used: int = 0

    @property
    def remaining(self) -> int:
        return self.quota - self.used

    @property
    def urgency(self) -> float:
        """Higher = use first: lots remaining, reset soon."""
        return (self.remaining / self.quota) / max(self.resets_in_hours, 0.1)


@dataclass
class Task:
    title: str
    cost: int
    priority: int  # lower = more important
    acceptance: str
    retries: int = 0


def dispatch(pools: list[Pool], tasks: list[Task]) -> list[str]:
    log = []
    for task in sorted(tasks, key=lambda t: t.priority):
        # Expiring-first: pick the most urgent pool that fits the task.
        candidates = [p for p in pools if p.remaining >= task.cost]
        if not candidates:
            log.append(f"PARK  {task.title}: no pool fits, retry cap {task.retries}/2")
            continue
        pool = max(candidates, key=lambda p: p.urgency)
        pool.used += task.cost
        log.append(f"RUN   {task.title} -> {pool.name} "
                   f"(accept: {task.acceptance})")
    for pool in pools:
        pct = 100 * pool.used / pool.quota
        log.append(f"POOL  {pool.name}: {pool.used}/{pool.quota} ({pct:.0f}%)")
    return log


if __name__ == "__main__":
    pools = [
        Pool("batch-lite", quota=500, resets_in_hours=2),
        Pool("scarce-main", quota=20, resets_in_hours=14),
        Pool("neurons", quota=10_000, resets_in_hours=6),
    ]
    tasks = [
        Task("Second proposal: roadmap", cost=1, priority=1,
             acceptance="independent draft delivered"),
        Task("Summarize 24 hub docs", cost=24, priority=2,
             acceptance="each summary spot-checked"),
        Task("Cross-review summaries", cost=5, priority=3,
             acceptance="fabrications flagged"),
        Task("Reconcile ledger", cost=200, priority=4,
             acceptance="totals match pool reports"),
    ]
    print("\n".join(dispatch(pools, tasks)))
