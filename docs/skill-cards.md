# Skill Cards

Reusable procedures are stored as skill cards so any agent can execute them the same way. A card is promoted from the method library after repeated verified use.

## Card template

| Field | Content |
|---|---|
| Problem | What this solves, in one line |
| Method | Steps, in order |
| Inputs | What must be known before starting |
| Acceptance | How success is verified |
| Limits | Known failure modes and stop conditions |
| Track record | Uses, improvements, last verified date |

## Example card: dual-source verification

| Field | Content |
|---|---|
| Problem | A single source can be wrong, stale, or hallucinated |
| Method | 1. State the claim 2. Find two independent sources 3. Compare; if they disagree, find a third or report the conflict |
| Inputs | The exact claim and what decision depends on it |
| Acceptance | Both sources cited; disagreement explicitly flagged, never averaged away |
| Limits | Sources copying each other are not independent |
| Track record | Used daily for prices, quotas, and policy checks |

## Promotion rule

A method used 5 times with 2 verified improvements is proposed as a standalone skill; the human approves before it becomes standard.
