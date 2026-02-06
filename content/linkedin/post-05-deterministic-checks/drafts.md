# LinkedIn Post Drafts: "11 deterministic checks before the LLM sees anything"

## Post Metadata

| Field | Value |
|-------|-------|
| Series | B - Hybrid > LLM-first |
| Post Number | 5 of 15 |
| Target Audience | Heads of claims ops, product leaders |
| Voice | Teacher mode |
| Ending | Strong assertion, no CTA |

---

# Version A: "The Gating Discipline"

11 checks run before the LLM sees anything.

That's the discipline.

We built a claims automation system. Every claim goes through a gauntlet of deterministic checks first.

Some checks are hard fails. VIN mismatch between documents? Stop. Policy expired? Stop. No primary component, just fasteners? Stop.

No LLM needed. The answer is already clear.

Some checks are soft flags. Service overdue by 800 days? Flag it. Let a human decide. Owner name doesn't match exactly? Flag it. Could be a data issue.

Hard fails stop bad claims immediately. Soft flags surface ambiguity for review.

Then come the rules. Known exclusions like disposal fees? Deterministic. Part number in the database? Lookup. German or French synonym? Keyword match.

Only after all of this does the LLM get involved.

The result: 57% of line items never touch the LLM.

That's 57% with zero LLM cost, zero latency, and 100% predictability.

LLMs are powerful. But power is expensive.

Gate first. Reason last.

---

**Word count:** 166
**Reading level:** Grade 5

---

# Version B: "What the LLM Never Sees"

57% of our coverage decisions never reach the LLM.

The LLM doesn't see them because it doesn't need to.

We built 11 deterministic checks that run first. Each check has one job. Catch what it can catch. Pass the rest.

**Hard fails stop immediately:**
- VIN doesn't match? Rejected.
- Policy expired? Rejected.
- Only fasteners, no real parts? Rejected.

**Soft checks flag for review:**
- Service overdue by 800 days? Flagged.
- Owner name mismatch? Flagged.

**Rules handle known patterns:**
- "ENTSORGUNG" (disposal fee)? Excluded.
- "MOTOROL" (engine oil)? Excluded.
- Part number in database? Resolved.

The LLM only sees items that pass all checks AND escape all rules.

The genuinely ambiguous ones. The ones that actually need reasoning.

Every LLM call costs money. Every LLM call adds latency. Every LLM call introduces variability.

So we made the LLM the last resort.

11 checks. 57% resolved. Zero LLM cost on more than half the items.

That's not caution. That's architecture.

---

**Word count:** 173
**Reading level:** Grade 5

---

# Version C: "Hard Fails, Soft Checks, Last Resort"

The LLM is the last resort, not the first attempt.

We built a claims automation system with 11 deterministic checks. Each claim runs through all of them before any LLM call.

The checks fall into three categories.

**Hard fails.** Policy expired? The claim stops. VIN mismatch between invoice and policy? The claim stops. No primary component, only bolts and screws? The claim stops. No reasoning needed. The answer is obvious.

**Soft checks.** Service overdue by 2 years? Flag it. Owner name slightly different? Flag it. These go to a human for judgment. The system doesn't reject. It asks for help.

**Deterministic rules.** Disposal fees are always excluded. Engine oil is never covered. German and French synonyms map to categories. These resolve instantly, with zero LLM cost.

The LLM handles what's left. The items that passed all checks. The items the rules don't recognize. The genuinely ambiguous ones.

57% of items resolve before the LLM.

That's not over-engineering. That's cost control.

Use the LLM for what only the LLM can do.

---

**Word count:** 180
**Reading level:** Grade 5

---

# Recommendation

| Version | Strength | Best For |
|---------|----------|----------|
| **Version A** | "The discipline" framing is memorable. Clear hard/soft distinction. | Ops leaders who value process |
| **Version B** | Leads with the 57% number. Bullet structure is scannable. | Analytical audience |
| **Version C** | "Last resort" hook is strong. Three-category breakdown is clean. | Product/engineering leaders |

**My pick:** Version C. The "last resort, not first attempt" hook is punchy and memorable. The three-category structure (hard fails, soft checks, deterministic rules) is easy to grasp. The ending ("Use the LLM for what only the LLM can do") echoes Post 4's message and reinforces the series theme.
