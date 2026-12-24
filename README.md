# Multi-AI Coordination System

A personal multi-agent system that coordinates ten specialized AI assistants as one team, built and operated daily by Andy Hung (Vancouver, Canada).

## What it does

- **Role-based agents**: each assistant has a defined position (commander, strategist, engineer, reviewer/inspector, archivist, publisher, operations, intelligence, advisor, summarizer) with daily/weekly duties and rotation slots.
- **Pipeline workflow**: intake -> strategy -> execution -> cross-review -> delivery -> archive. Important tasks get two independent proposals before a decision; every output is cross-reviewed.
- **Nightly evolution review**: agents submit one improvement each night, graded S/A/B/C/D. Outward, financial, or irreversible actions (S-level) always stop for human approval.
- **Compute dispatch**: free-tier compute across multiple providers is inventoried, scheduled, and reconciled daily, targeting near-full use of expiring quota without producing filler work. Every dispatched task has acceptance criteria and verified output.
- **Shared knowledge hub**: a single source of truth for rules, decisions, and handoffs, mirrored to backup stores; flat broadcast so every agent works from the same current rules.
- **Human-in-the-loop by design**: the human only sets direction and approves decisions; agents execute, verify, and report results.

## Where Grok fits

Grok currently serves as the team's intelligence and coding-backup seat (X intelligence scanning and code review backup). With Grok for Builders / Ultra, Grok would take on real dispatched work through the shared pool: Grok Build for engineering tasks, Grok API for batch review and intelligence, and chat/Imagine/Voice for content work.

## Status

Running daily since December 2026: nightly reviews, scheduled compute dispatch with acceptance checks, and a live command-center dashboard tracking agent status, quota, and pending decisions.

## Documentation

- [Architecture](docs/architecture.md) - roles, hub, design principles
- [Compute Dispatch](docs/compute-dispatch.md) - expiring-quota scheduling
- [Nightly Review & Grading](docs/review-grading.md) - S/A/B/C/D decision grades
- [Skill Cards](docs/skill-cards.md) - reusable procedure format
- [Example: dispatch queue](examples/dispatch_queue.py) - runnable Python demo
