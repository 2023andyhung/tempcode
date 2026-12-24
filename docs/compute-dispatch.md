# Compute Dispatch

Free-tier compute across several providers expires on different clocks. The dispatch system inventories every pool, schedules work against expiry, and reconciles daily — targeting near-full use of expiring quota without producing filler.

```mermaid
flowchart LR
    P[Pool inventory<br/>quota + reset clock] --> Q[Task pool<br/>priority + acceptance criteria]
    Q --> D{Dispatch windows}
    D -->|morning| A[Plan ~70% / scarce pools ~50%]
    D -->|before reset| B[Sprint to 99% of expiring]
    D -->|night| C[Reconcile + verify]
    A --> V[Acceptance check]
    B --> V
    V -->|pass| L[Ledger: actual usage]
    V -->|fail| Q
```

## Rules

| Rule | Detail |
|---|---|
| Expiring first | Only quota about to expire must be used; accumulable balance is reserve, not waste |
| No filler | Every task maps to a goal, has a deliverable and acceptance criteria |
| Retry cap | Two retries, then park and report the blocker |
| Honest accounting | Failed or unverified work does not count as usage |
| Scarce pools | Rate-limited pools are planned at 50%, released before reset |
| Daily check | One reconciliation pass verifies instructions actually executed |

## Example day

| Window | Action |
|---|---|
| 09:30 | Plan dispatch against pool inventory |
| 14:00 | Sprint pools resetting at 16:00 |
| 20:00 | Reconcile ledger, check compliance |
| 22:00 | Sprint pools resetting at midnight |
