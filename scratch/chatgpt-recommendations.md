

## The “spec that actually works” for autonomous agents

When you ask for “migrate filesystem storage to DB,” your *intent* is clear to a human, but ambiguous to an agent unless you pin down:

* What must remain backward-compatible
* What data must migrate (and how to verify integrity)
* What “done” means (tests, performance, rollout)
* What is explicitly *not* part of this change

### Use this 1-page “Autonomous Work Order” template

Copy/paste this as the *only* thing you hand to the agent (plus repo access):

```md
# Task: <short title>

## Objective (1–2 sentences)
<What outcome should exist when you're done?>

## Context (what to read first)
- Relevant dirs/files:
  - path/one
  - path/two
- Current behavior summary:
  - <1–3 bullets>
- Constraints from AGENTS.md apply.

## Non-goals (explicitly out of scope)
- <e.g., No UI changes>
- <e.g., No provider changes outside storage layer>

## Guardrails
- No new prod deps without approval.
- No network access.
- Do not modify anything outside the workspace.
- Keep changes in a single PR/branch.

## Deliverables
1) Design note: docs/<task>.md (approach + tradeoffs)
2) Implementation: code changes
3) Tests: unit + integration where applicable
4) Migration/rollout plan (if relevant)

## Acceptance criteria (must be objectively checkable)
- `make lint` passes
- `make test` passes
- New tests added for:
  - <case A>
  - <case B>
- Performance: <metric if needed>
- Backward compatibility: <what must remain stable>

## Verification commands
- `make setup`
- `make test`
- `make lint`
- `make test-integration` (if touched)

## Progress reporting
- Maintain docs/<task>-STATUS.md:
  - plan
  - checklist
  - what changed
  - how verified
```

## How to scale from “one task” to “complete the backlog”

### The trick: don’t ask for “finish the backlog,” ask for “run the backlog machine”

A backlog is messy: dependencies, priority shifts, unknown scope.

Instead, build a repeatable loop:

1. **Triage** (agent): identify highest-leverage, lowest-risk next item
2. **Plan** (agent): propose approach + test plan + boundaries
3. **Execute** (agent): implement + tests + docs
4. **Verify** (machine): CI + linters + integration tests
5. **Package** (agent): PR description + rollout notes

Codex supports this style well:

* It’s designed to read/edit/run code, locally or in cloud. ([OpenAI Developers][12])
* You can run it in automation/CI via `codex exec`. ([OpenAI Developers][9])
* You can schedule background automations and isolate parallel work using worktrees. ([OpenAI Developers][6])

### Make backlog items “agent-shaped”

Write issues that each produce a **single reviewable diff**:

* “Add DB storage provider behind interface + tests” (good)
* “Migrate entire platform to DB” (too big)

---

What is an “AI-assisted coding ready” codebase?

It’s a codebase where a capable engineer can land a change in a few hours without tribal knowledge.

Agents need the same thing—just more strictly.

The checklist that matters most
Reproducible setup

one command bootstraps dev: make setup / pnpm i / uv sync / etc.

pinned versions (node/python toolchain)

minimal “do this manual thing in a hidden place”

Deterministic verification

make test passes reliably

make lint and formatting are consistent

integration tests are runnable locally (even if slower)

Clear module boundaries

“where to put things” is obvious

interfaces exist at real seams (storage, external services, auth)

Good repo guidance for agents

AGENTS.md with:

how to run tests

how to run lint

architecture rules

security rules (PII, logging)
Codex is designed to read and follow that.

Fast feedback loops

tests run in minutes, not hours

CI catches issues before you review

Unsafe things are hard to do

secrets not in repo

prod credentials unavailable in dev

destructive commands gated by rules/approvals

If you do nothing else: make “run tests” reliable. That’s the foundation of unattended autonomy.

How do you enforce SOLID without triggering overengineering?

SOLID is great—until it becomes “Enterprise Patterns: The Musical.”

The key: apply SOLID at boundaries, not everywhere

Use SOLID to protect places where change is expensive:

external integrations

storage

auth

domain logic

compliance/PII workflows

Do not SOLID-ify every internal helper function.

Add explicit anti-overengineering rules

Put these in AGENTS.md and your PR review checklist:

Abstraction rules that prevent framework fever

Rule of 3: don’t create an abstraction until you have 3 real uses (or 2 implementations).

Interfaces only at seams: external systems, storage, messaging, auth, or heavy test pain.

Prefer functions over class hierarchies (unless language/ecosystem strongly pushes otherwise).

No DI containers unless the codebase already uses one and it’s paying rent.

Avoid “future-proofing” unless a real upcoming requirement is documented.

A simple metric:
If the change adds more files than tests, you’re probably building a cathedral.

How to influence agent behavior (reliably)

Agents follow examples + rules + friction.

Examples: keep one or two “golden modules” that show your ideal style.

Rules: write them in AGENTS.md (Codex reads this)

Friction: add linters, formatters, type checks, architectural tests (lightweight)

If you want one powerful trick:
write a “preferred patterns” section with a few short code examples. Agents copy patterns far more reliably than they follow abstract principles.