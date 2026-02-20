# Your claims AI gets the decision right and the amount wrong

Our claims AI achieved 98% decision accuracy. 49 out of 50 claims correctly approved or denied. We were pleased with ourselves.

Then we checked payout accuracy. Of the approved claims, only 64% had a calculated amount within 5% of what a senior adjuster determined. Only 14% were within 1%. We were getting the yes/no right and the dollar amount wrong on a third of claims.

This is a problem most teams don't catch because they're only measuring one thing. Here's why it happens and what to do about it.

---

## Two different problems that look like one

Decision accuracy and payout accuracy are fundamentally different tasks, but most teams report a single "accuracy" number that conflates them.

Decision accuracy is binary classification. Did we correctly approve or deny? It's a clean metric. 98% means 49 out of 50 correct. It sounds great because it is.

Payout accuracy is a continuous calculation. Did we arrive at the right amount? This involves extracting values from documents, applying coverage rules, calculating deductibles, applying reimbursement rates, adding VAT. Every step can introduce error, and errors compound.

| Metric | Result |
|---|---|
| Decision accuracy | 98% (49/50 correct) |
| Payout within 5% of ground truth | 64% (32/50) |
| Payout within 1% of ground truth | 14% (7/50) |

That table is the gap. You can be right about whether to pay and completely wrong about how much. A 98% decision accuracy number can sit comfortably in a board presentation while finance quietly discovers that a third of payouts are off by more than 5%.

---

## Why language models are bad at this

LLMs struggle with financial calculations for structural reasons, not because they're unintelligent.

Order of operations matters and policies don't always spell it out. Do you apply the deductible before or after the reimbursement rate? Is VAT included in the base or added on top? Are line items summed before or after per-category caps? The answer depends on the specific policy, and an LLM interpreting a prompt doesn't have a reliable way to enforce one interpretation consistently across claims.

Rounding compounds. Each calculation step introduces potential rounding error. A policy says "round to nearest 0.05 CHF." After five calculation steps, small rounding differences accumulate. We saw compound rounding errors of CHF 0.02 on individual claims. That's trivial per claim, but it's the kind of inconsistency that makes reconciliation impossible at volume.

Edge cases have exceptions that are hard to encode in a prompt. "First CHF 500 at 0%, remainder at 60%." "Maximum CHF 2,000 per category." "Deductible waived if total is under CHF 100." Prompt engineering can capture the common case. It misses the exceptions, and the exceptions are where the money is.

Extraction errors cascade into calculation errors. One field in our data was extracted as CHF 30,000 instead of CHF 376.65 because the extraction model confused the deductible field with the minimum excess field. That single error rejected a claim that should have been approved for roughly CHF 1,500. In another case, a dual-column invoice format caused the system to miss an entire labor column: CHF 1,696 gone from one claim. A third claim had the VAT rate extracted as 0% instead of 8.1%.

The extraction is where the LLM adds value. The calculation should never touch a language model.

---

## Where the mismatches come from

We dug into every payout mismatch to categorize what was going wrong. The breakdown was instructive.

About 35% of mismatches came from line item coverage disagreements. The system and the human adjuster disagreed on whether a borderline component was covered. One claim had an antenna part that the system excluded but the adjuster included. Another had a communication module the system classified as outside coverage. These aren't bugs. They're judgment calls where reasonable people disagree. The system and the adjuster are both following the policy; they're just interpreting it differently.

About 25% came from reimbursement rate interpretation. Several policies had mileage-based rates: "ab 80.000 Km zu 60%." Is a vehicle with exactly 80,000 km at 60% or at the next tier? The policy language doesn't say. The system picks one interpretation, the adjuster picks another, and the payout differs.

About 20% were deductible calculation issues. VAT applied before or after the deductible? Percentage calculated on covered total or on the full invoice? These are order-of-operations questions with real financial impact that aren't explicit in the policy documents.

The remaining 20% were extraction errors: wrong columns parsed from multi-page invoices, parts duplicated across page breaks, vendor-specific format variations the extraction model hadn't encountered.

Here's the number that surprised us: roughly 40% of payout mismatches aren't system bugs at all. They're legitimate interpretation differences where the adjuster's judgment and the system's logic diverge on an ambiguous policy clause. You can't fix those with better code. You fix them by deciding, explicitly, how your organization interprets each ambiguous case, and documenting that decision.

---

## The fix: separate extraction from calculation

The core principle is simple. Let the LLM do what it's good at (extracting values from messy documents) and let deterministic code do what it's good at (arithmetic).

In practice, that means five things.

First, extract raw values and calculate in code. The LLM reads the invoice and pulls out line item amounts, the deductible, the reimbursement rate, the VAT rate. Then a deterministic function takes those values and computes the payout. No LLM in the calculation path.

```python
def calculate_payout(items, deductible, rate, vat_rate):
    covered_total = sum(i.amount for i in items if i.covered)
    after_deductible = max(0, covered_total - deductible)
    reimbursement = after_deductible * rate
    with_vat = reimbursement * (1 + vat_rate)
    return round(with_vat, 2)
```

Second, reconcile at every step. Extracted line items should sum to the invoice total. The pre-deductible amount plus the deductible should equal the covered total. When they don't, flag the claim for review instead of pushing through a wrong number.

Third, define tolerance bands. We use four: within 1% is an exact match, acceptable for auto-approval. Within 5% is a close match, acceptable with a flag. Within 15% triggers human verification. Above 15% blocks the claim and triggers investigation.

Fourth, document your interpretation decisions. "We apply the deductible before VAT." "Mileage exactly at the threshold means the higher tier." "Rounding is always to nearest 0.05 CHF." Every ambiguous policy clause gets one documented interpretation that the system follows consistently. This is tedious work. It's also the only way to make payout calculations auditable.

Fifth, log the full calculation chain. Base amount, covered items, deductible applied, rate applied, VAT added, final amount. When finance asks "why is this CHF 1,247 and not CHF 1,300?" you can show every step instead of pointing at a model output.

---

## What finance needs to trust the system

Finance teams don't need to understand machine learning. They need to audit a calculation.

Give them payout accuracy reported by tolerance band, so they can see the distribution of variance. Give them average over- and under-payment rates separately, because those have different implications. Give them trends over time, so they can see whether accuracy is improving with each release.

On the controls side: set a hard cap on auto-approval amounts. Sample a percentage of auto-approved claims for manual audit. Set a variance threshold above which claims escalate automatically. Run periodic reconciliation of total system payouts against total approved amounts.

The thing that actually builds trust is showing the calculation, not just the answer. A payout amount with a full step-by-step breakdown is auditable. A payout amount from an LLM prompt is a black box, even if it happens to be correct.

---

## Where to start

Pull 10 approved claims from your system this week. Manually calculate what the payout should be. Compare it to what the system produced. If more than 2 or 3 are off by more than 5%, you have a payout accuracy problem that your decision accuracy metric is hiding.

Then measure decision accuracy and payout accuracy separately. Review your top 5 mismatches and classify them: is it a bug, an extraction error, or an interpretation difference? Audit whether your calculation logic is deterministic code or lives inside a prompt.

The decision is the headline. The payout is where the money is.

---

*Frederic Brunner is co-founder and CTO of True Aim AG. He spent 20+ years in enterprise automation, including time at Zurich Insurance and Guidewire, before co-founding True Aim to build compliance-grade AI for regulated industries.*
