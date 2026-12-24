# Architecture

A ten-agent team coordinated through one shared knowledge hub. Every agent reads the same current rules before starting work and writes a four-line handoff when finishing.

```mermaid
flowchart TD
    H[Human: direction + approvals] --> C[Commander]
    C --> S[Strategist: independent second proposal]
    C --> E[Engineers: build / automate / publish]
    C --> R[Reviewer: cross-check every output]
    E --> R
    S --> R
    R -->|pass| A[Archivist: knowledge hub + backups]
    R -->|fail| E
    A --> C
    C -->|S-level only| H
```

## Design principles

| Principle | How it works |
|---|---|
| Single source of truth | One hub holds rules, decisions, and state; mirrors are read-only backups |
| Flat broadcast | Rule changes go to all agents at once; nobody works from stale rules |
| Independent proposals | Important tasks get two proposals written without seeing each other |
| Cross-review | No output reaches the human unchecked; reviewer is never the author |
| Human only for direction | Outward / financial / irreversible actions stop for approval |

## Roles

| Seat | Responsibility |
|---|---|
| Commander | Intake, dispatch, merge, present decisions |
| Strategist | Second opinion, creative alternatives |
| Archivist | Knowledge base, documents, drawings |
| Lead engineer | Deep coding, machine control |
| Inspector | Hard tasks, final review |
| Advisor | Independent spot-check (human-relayed) |
| Automator | Reports, batch jobs |
| Publisher | Final formatting and delivery |
| Operations | Fast tasks, scheduled checks |
| Intelligence | Web/X scanning, coding backup |
