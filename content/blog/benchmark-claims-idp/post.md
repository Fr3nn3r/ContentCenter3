# How to build a claims IDP benchmark that actually works

Vendor A claims 99% accuracy. Vendor B claims 97%. Which one should you buy?

You can't tell. They're almost certainly measuring different things. One might be counting field-level extraction on clean scans. The other might be measuring document classification with a human correcting mistakes in the background. Neither number tells you what happens when the system makes a coverage decision on a messy, multilingual claim file with eight documents and a borderline deductible.

There is no ImageNet for claims processing. No standard benchmark, no agreed-upon metrics, no shared test set. Every vendor defines accuracy on their own terms, against their own data. The result is apples-to-oranges comparisons dressed up as objective evaluation.

We needed to solve this for ourselves, so we built one. Here's the framework, including what we got wrong the first time.

---

## Why you can't compare vendor accuracy numbers

Computer vision has ImageNet. Natural language processing has GLUE. Claims document intelligence has nothing.

Each vendor picks its own test data, defines its own accuracy metric, and reports the number that looks best. "Above 99% accuracy" in a case study usually means field-level extraction accuracy on clean, single-language documents with human review correcting errors before they're counted. That number tells you very little about end-to-end claims decisioning.

The problem isn't that vendors are dishonest. Without a shared benchmark, everyone is measuring something different. Document types vary. Languages vary. Claim complexity varies. A system that handles German motor claims well might fall apart on French ones. A system that extracts invoice totals correctly might still get coverage decisions wrong.

McKinsey frames the realistic improvement potential for claims accuracy at 3-5 percentage points. That's a long way from 99%. The gap between vendor claims and operational reality is where money and reputation get lost.

If you can't control the benchmark, you can't trust the number. So build your own.

---

## Five components of a useful benchmark

After building and iterating on ours through 47 evaluation cycles, here's what we think a claims benchmark needs.

### 1. A real dataset

Start with 50 claims minimum. Ours had exactly 50: 25 approved, 25 denied, roughly 60% French and 40% German, with 3-8 documents per claim, 20+ vehicle brands, and an average claim value of CHF 1,450. The split matters. If your test set is 90% approvals, your system will look great at approving things and you'll have no idea how it handles denials.

Pull claims from a 6-month production window so you get seasonal variation. Exclude anything pending, withdrawn, or incomplete. And once you've built the set, quarantine it. Never use it for tuning. Never peek at results to adjust the system. The moment you optimize against your holdout, it stops being a holdout.

### 2. A labeling protocol

Someone with domain expertise needs to label every claim. In our case, a senior adjuster with 15+ years of experience reviewed each one. Budget about 12-15 minutes per claim for the initial labeling, plus engineering review time for calculation verification. Total effort for a 50-claim set: roughly 20 person-hours.

Label at three levels. Claim-level: the correct decision (approve/deny), the correct amounts, and the denial reason if applicable. Field-level: mark each extracted field as LABELED (with the truth value), UNVERIFIABLE (with the reason), or UNLABELED. Document-level: whether the document type was classified correctly.

Handle ambiguity by documenting it, not hiding it. We had one claim where the "correct" answer depended on external policy status data that wasn't in any document the system could access. We updated the ground truth: the correct output is whatever a system should produce given available information, not what the original adjuster decided with data the system can't see.

### 3. Metric definitions

Define exactly what you're measuring before you start.

| Metric | Definition |
|---|---|
| Decision accuracy | Percentage of correct approve/deny decisions |
| False approve rate (FAR) | Percentage of denials the system incorrectly approved |
| False deny rate (FDR) | Percentage of approvals the system incorrectly denied |
| Amount accuracy | Percentage of payouts within 5% of ground truth |
| Refer rate | Percentage of claims routed to human review |

Decision accuracy alone is misleading. Our system reached 98% decision accuracy, but payout accuracy was only 64%. That's 49 out of 50 decisions correct, but 18 claims with the wrong amount. Seven were within 5% of ground truth (rounding differences), six were 5-15% off (line item coverage disagreements), and five were more than 15% off (extraction errors). The "correct" answer is more than approve or deny.

### 4. Acceptance thresholds

Set these before you evaluate, not after. Otherwise you'll move the goalposts.

| Metric | Pilot | Production |
|---|---|---|
| Decision accuracy | ≥90% | ≥95% |
| False approve rate | ≤10% | ≤5% |
| False deny rate | ≤15% | ≤10% |
| Refer rate | ≤30% | ≤10% |

The asymmetry between false approve and false deny thresholds is deliberate. A false approval costs money and creates regulatory exposure. A false denial generates a complaint the customer can appeal. Both are bad, but they're not equally bad.

### 5. An error taxonomy

When something fails, "wrong answer" isn't useful. You need to know why it failed so you can fix the right thing.

We categorize errors into five buckets: matching (vocabulary gaps, substring collisions), extraction (format handling, field confusion), coverage logic (rule strictness, confidence thresholds), calculation (order of operations, rounding), and data quality (missing information, ambiguous ground truth). Of our 14 documented failure modes, 7 were coverage logic, 2 were matching, 2 were extraction, 1 was calculation, and 2 were data quality. Without the taxonomy, we'd have been guessing. With it, we could see where to focus.

---

## Building your evaluation set

Here's the process, step by step.

1. Pull a sample from the last 6 months of production claims. You want recency and seasonal coverage.
2. Stratify by outcome (50/50 approve/deny), claim value (low, medium, high), and language.
3. Filter out anything incomplete, pending, or withdrawn. You want clean claims with known outcomes.
4. Have a senior adjuster label each claim at the claim, field, and document level. Budget 12-15 minutes per claim.
5. Lock the set. No tuning against it. No "just one more look." If you need to develop and iterate, use a separate dev set.

Start with 50 claims. Expand to 100 when you're ready for production validation. Document every labeling decision, especially the edge cases. If investigation reveals a labeling error, update the ground truth and record why. Ours had one correction: a claim originally labeled DENIED was changed to APPROVED because the denial reason ("policy not valid") wasn't detectable from the available documents.

The whole effort is about 20 person-hours. Two and a half days of adjuster time. That's nothing compared to deploying a system blind.

---

## Why "accuracy" alone will mislead you

A system reporting 90% accuracy could be hiding a 20% false approve rate. That's one in five denied claims getting paid anyway. PwC benchmarks claims leakage at around 3% industry-wide, with extremes up to 25% in some contexts. A 20% false approve rate isn't a metrics problem. It's a financial one.

False approve rate is where money and compliance intersect. Ours started at 44% and took focused iteration to bring below 5%. False deny rate is where customer experience and legal risk live. Our most persistent false denials came from rules that were too strict, not from the model itself. And if the refer rate is above 30%, you haven't automated anything. Our initial system referred 60% of claims to humans because the coverage lookup couldn't classify items. Vocabulary and confidence threshold fixes brought it below 5%.

We use asymmetric confidence thresholds: 60% required before the system approves (you're committing money), 40% before it denies (the customer can appeal). Below either threshold, the claim goes to a human. This isn't bias. It's acknowledging that different errors have different costs.

---

## Making the benchmark operational

A benchmark that runs once is a report. A benchmark that runs on every release is a quality gate.

Establish your baseline metrics before making any changes. Then run the holdout on every release and compare. Plot trends over time. Set an alert: any metric degrading by more than 2 percentage points triggers investigation before deployment.

Block any release that regresses on the holdout. Maintain a subset of 10-15 of the hardest claims for fast smoke testing between full runs. And document every fix with its measured accuracy impact. Over 47 iterations, our single biggest improvement was 34 percentage points from adding 8 missing coverage categories. Without tracking, we'd never have known what actually moved the number versus what just felt like progress.

---

## Where to start

Build your first 50-claim evaluation set this month. The effort is about 20 person-hours. That investment will pay for itself the first time it prevents you from deploying a system that isn't ready, or the first time it gives you hard numbers for a vendor conversation.

Establish your baseline before the next vendor meeting. When someone says "99% accuracy," you'll be able to ask: on what data, with what metrics, against what thresholds? And if they can't answer, you'll have your own benchmark to propose instead.

If you don't control the benchmark, the vendor does. And they have every reason to pick the one that makes their numbers look best.

We've published a [Claims IDP Benchmark Kit](#) with metric definitions, stratification templates, and threshold guidance if you want a head start.

---

*Frederic Brunner is co-founder and CTO of True Aim AG. He spent 20+ years in enterprise automation, including time at Zurich Insurance and Guidewire, before co-founding True Aim to build compliance-grade AI for regulated industries.*
