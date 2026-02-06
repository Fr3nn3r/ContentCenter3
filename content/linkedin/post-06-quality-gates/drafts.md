# LinkedIn Post Drafts: "When to block automation: quality gates that actually work"

## Post Metadata

| Field | Value |
|-------|-------|
| Series | B - Hybrid > LLM-first |
| Post Number | 6 of 15 |
| Target Audience | Heads of claims ops, compliance, product leaders |
| Voice | Teacher mode |
| Ending | Strong assertion, no CTA |

---

# Version A: "The Three States"

Automation needs to know when to stop.

Most systems have two states: success or failure. That's not enough.

We built a claims automation system with three states.

**PASS.** All checks clear. VIN matches. Policy valid. Primary component found. Required fields extracted. Continue automation.

**WARN.** Something flagged but not blocking. Service overdue. Name slightly different. Confidence below ideal but above minimum. Continue with a note.

**FAIL.** Critical issue. VIN mismatch. Policy expired. Required field missing. Document unrecognized. Stop immediately. Refer to human.

The difference matters.

Two-state systems guess when uncertain. They push forward with low confidence. They propagate errors.

Three-state systems know their limits. They flag ambiguity. They stop when they should.

Every field in our system carries provenance. Source document. Page number. Confidence score. Quality gates check: Is it present? Is it confident? Is it traceable?

If not, the system doesn't guess.

It asks for help.

Confident automation or confident handoff. Never uncertain continuation.

---

**Word count:** 164
**Reading level:** Grade 5

---

# Version B: "Confident Handoff"

The best automation systems know when to stop.

Not stopping is easy. Stopping at the right moment is hard.

We built quality gates with three states.

**PASS** means proceed. VIN matches across documents. Policy dates valid. All required fields present. Automation continues.

**WARN** means flag. Service overdue by 800 days. Owner name doesn't match exactly. Confidence is 65% instead of 80%. Automation continues, but someone will review.

**FAIL** means stop. VIN mismatch between invoice and policy. Expired policy. Missing claim number. No primary component found. Automation stops. Human takes over.

This isn't caution. This is architecture.

A system that doesn't know its limits is dangerous. It guesses when it shouldn't. It approves claims it can't justify. It creates liability.

Our system knows exactly what it needs:
- Claim number
- Policy number
- Vehicle VIN
- Claim date
- Line items

Missing any of these? FAIL state. Refer to human.

Confident automation or confident handoff.

That's the only way to build trust.

---

**Word count:** 172
**Reading level:** Grade 5

---

# Version C: "When to Stop"

Knowing when to stop is half the job.

Any system can process a claim. The hard part is knowing when NOT to process a claim.

We built quality gates into every step.

**Three states, not two.**

PASS: Everything checks out. Continue.

WARN: Something is off. Continue, but flag it.

FAIL: Something is wrong. Stop. Hand off to a human.

**What triggers FAIL:**

VIN mismatch between documents. Policy expired. Required field missing. Document type unknown. No primary component found.

These aren't edge cases. These are signals. The system is telling you: I don't have what I need.

**What triggers WARN:**

Service overdue. Name mismatch. Low confidence on extraction. These get flagged, but automation continues. Someone reviews later.

**The principle:**

Two-state systems guess. Three-state systems ask.

Every field in our pipeline carries a source. Document ID. Page number. Confidence score. If the source is missing or weak, the gate fails.

The goal is not maximum automation.

The goal is confident automation or confident handoff.

Never uncertain continuation.

---

**Word count:** 175
**Reading level:** Grade 5

---

# Recommendation

| Version | Strength | Best For |
|---------|----------|----------|
| **Version A** | Clear three-state breakdown. Provenance mention adds technical depth. | Product/engineering leaders |
| **Version B** | "Required fields" list is concrete. Trust-building framing resonates with compliance. | Compliance audience |
| **Version C** | "Knowing when to stop" hook is strong. Bullet structure is scannable. Question framing ("What triggers FAIL") is engaging. | General audience |

**My pick:** Version C. The "knowing when to stop is half the job" hook is memorable and positions you as operationally mature. The question structure ("What triggers FAIL" / "What triggers WARN") makes it easy to scan. The ending ("Never uncertain continuation") is punchy and quotable.
