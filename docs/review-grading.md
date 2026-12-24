# Nightly Review & Grading

Every night each agent submits one improvement. The chair cross-examines and grades it; grading decides who may act.

```mermaid
flowchart TD
    P[Proposal] --> G{Grade}
    G -->|S: outward / money / irreversible| H[Human decides<br/>max 3 per night]
    G -->|A: cross-cutting rule| C[Chair decides]
    G -->|B/C/D: local optimization| T[Trial + report<br/>rollback kept]
    T --> X[7 days, no rollback<br/>+ usage evidence = XP]
    H --> X
    C --> X
```

## Grading table

| Grade | Scope | Decider | Default if undecided |
|---|---|---|---|
| S | External, financial, irreversible | Human | Keep status quo |
| A | Rules affecting multiple agents | Chair | Smallest reversible step |
| B | Local workflow improvement | Agent, reported | Trial with rollback |
| C | Small fix | Agent, reported | Trial with rollback |
| D | Cosmetic | Agent, reported | Trial with rollback |

## Trust model

- Delivery earns trust; level adjusts autonomy only — never permission to bypass S-level approval.
- XP is credited only after 7 days live without rollback, with usage evidence.
- Repeated identical tasks earn diminishing XP; the fifth earns zero.
- Overreach or hidden failures are heavily penalized.
