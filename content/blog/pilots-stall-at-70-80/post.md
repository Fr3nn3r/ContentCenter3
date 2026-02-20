# Why claims AI pilots stall at 70–80%

Your claims AI pilot hit 94% accuracy. Everyone celebrated. The vendor started drafting a case study. Six months later, you're still not in production.

What happened is almost always the same thing: that 94% was measured on data the model had already seen. When you run it against claims it hasn't, with different policy types, unfamiliar document formats, the edge cases that show up once a quarter, accuracy falls to the mid-70s. The vendor calls it "expected variance." Your compliance team calls it a problem.

I've been through this. Not as an observer, as the person staring at a holdout evaluation that said 18% when the dev set said everything was fine. The path from there to production isn't more budget or a better model. It's honest measurement.

---

## The accuracy illusion

When someone reports "95% accuracy," the first question is: measured on what?

Most pilot evaluations use a development set, a curated collection of claims the system has been tuned against. The model has seen these patterns. It's been adjusted to handle them. Of course it performs well. This is testing a student with the exact questions they practiced.

What matters is the holdout set: claims the system has never seen, pulled from real production data, covering the full range of policy types, document formats, and edge cases your adjusters deal with every day.

The gap between those two numbers is where pilots die.

We measured both. The dev set reached 98%, 50 out of 50 decisions correct. The holdout set told a different story: 76.7%, with entire categories of claims failing silently. Nobody noticed until we looked.

This isn't unusual. Vendor materials talk about "above 99% accuracy," but that typically means field-level extraction accuracy on clean documents with human review in the loop, not end-to-end claims decisioning on messy production data. When McKinsey frames claims accuracy improvement potential at 3-5 percentage points, they're acknowledging how hard this actually is.

If your pilot accuracy was measured on a dev set, your real production number is likely 15-25 points lower. That's not a rounding error. That's the difference between something you can deploy and something that creates regulatory exposure.

---

## What changes between demo and production

The gap has a name: distribution shift. Your demo data and your production data come from different worlds. Here's what we ran into.

We started with 5 coverage categories. Production needed 13. When SYNC module repairs, cooling system components, and comfort electronics hit the pipeline, the system didn't degrade gracefully. It returned wrong answers with high confidence. Adding those 8 missing categories drove a 34-point accuracy jump, from 28% to 62%, in a single iteration. The model wasn't wrong. It just didn't know what it didn't know.

Language caught us too. Our system processes claims in German and French. The initial keyword vocabulary was German only: *Ventil*, *Ölpumpe*, *Dichtung*. French claims came in with *Injecteur d'huile* and *Joint*, and the system rejected every single approved French claim. All of them. German compound words like *Abgasrückführungsventil* (exhaust gas recirculation valve) need decomposition that doesn't transfer to the French *Vanne EGR*. Two languages, completely different failure modes.

Document formats were another surprise. One invoice type uses dual columns for labor and parts across multiple pages. Standard extraction missed an entire labor column, CHF 1,696 gone from a single claim. Another format duplicated parts entries across page breaks, inflating totals in the other direction.

And then the edge cases that look absurd in isolation but cost real money. A 3-letter substring match on "ASR" (German abbreviation for ABS/ASR brakes) triggered inside the string "EGR," classifying an exhaust component as a brake part. That approved a claim that should have been denied.

Your production data is messier than any demo set. If you haven't tested against it, your accuracy number is a guess.

---

## The three metrics that actually matter

"Accuracy" is a single number that hides what executives need to know. A system at 90% accuracy could mean very different things.

Scenario A: 2% false approve rate, 8% false deny rate. Scenario B: 15% false approve rate, 5% false deny rate. Scenario B looks "more accurate" on paper because denials outnumber approvals. It's also a regulatory disaster.

False approve rate is your financial and regulatory exposure. A false approval means the system paid a claim it shouldn't have: overpayment, coverage leakage, potential fraud slipping through. PwC benchmarks claims leakage at roughly 3% industry-wide, with observed extremes up to 25%. Every false approval feeds that number. Our false approve rate started at 44%. Getting it below 5% took focused iteration, not model upgrades.

False deny rate is customer experience and legal exposure. A false denial means a valid claim got rejected. The policyholder complains, the ombudsman gets involved, regulators notice. Under EU Motor Insurance Directives, insurers must provide a "reasoned reply" within three months. A system-generated denial that can't be explained is worse than a slow human one. Our most persistent false denials came from overly strict rules: a service compliance check that hard-rejected claims instead of flagging them, and an exhaustive parts list that rejected valid subcomponents.

Refer rate tells you whether you've actually automated anything. If your AI refers 60% of claims to human reviewers, you've added a step, not removed one. Our initial pipeline returned REFER_TO_HUMAN on 60% of claims because the coverage lookup couldn't classify items. Fixing vocabulary and confidence thresholds brought it below 5%.

The question for your next vendor meeting: "What's your false approve rate on a holdout set, broken out by claim type?" Most vendors can't answer it.

---

## What actually works

The path from 18% to 98% wasn't a better model. It was 47 iterations of measuring, diagnosing, fixing, and re-testing over six days. Here's what made the difference.

Rigorous holdout testing, first. We built a 50-claim set, stratified by approval/denial, claim value, language, vehicle brand, and document complexity. A senior adjuster with 15+ years of experience labeled every claim, about 20 person-hours of work. That set was quarantined: never used for tuning, never peeked at. It cost us two weeks. That's nothing compared to deploying a system that fails in production.

Second, a hybrid architecture. 57% of coverage decisions in our pipeline are handled by deterministic rules and keyword matching. Zero LLM cost, fully reproducible, completely auditable. The LLM handles the remaining 43%: ambiguous items where language understanding actually matters. Rules are bad at language. LLMs are bad at rules. So we stopped asking each to do what the other does better.

The confidence thresholds are asymmetric on purpose: 60% confidence required for approvals (you're committing money), 40% for denials (the customer can appeal). Below both thresholds, route to a human. This isn't a trick. It's just acknowledging that not all errors cost the same.

Third, regression discipline. Every fix got checked against every previously passing claim. The progression:

- Iteration 1: 18%, baseline, LLM-only
- Iteration 3: 28%, added French keyword vocabulary
- Iteration 13: 76%, prompt refinement, expanded coverage categories
- Iteration 25+: 98%, stable across runs

The single largest accuracy jump, 34 points, came from adding 8 coverage categories. Not a model upgrade. Domain knowledge.

---

## The uncomfortable truth

Most claims AI pilots are measured wrong from day one. The incentives don't help. Vendors benefit from showing dev set numbers because they're higher and they close deals. Internal teams benefit from optimistic results because they justify the budget. Nobody wants to say "our real accuracy is 76%, not 94%."

But 76% on a holdout set is honest. You can improve from there. 94% on a dev set is a trap. It gives you confidence without competence.

FINMA's Guidance 08/2024 says it directly: AI results "often cannot be understood, explained, or reproduced." If your system can't survive a holdout test, it won't survive an audit. Half of EU non-life insurers are already using AI. The question isn't whether to automate claims. It's whether to do it with your eyes open.

Breaking through the 70-80% plateau doesn't require more technology. It requires more honesty about what your numbers mean.

---

## What to do this month

Before your next vendor call, ask: "How is your accuracy measured? What's in the holdout set? How was it stratified?" If they can't answer, that's your answer.

Build a 50-claim evaluation set. Stratify by approval/denial, claim value, language, and document complexity. Have a senior adjuster label it. Budget 20 person-hours. This will be the most valuable asset your AI program owns.

Stop reporting a single "accuracy" number. Break it into false approvals, false denials, and referrals. Each has a different owner and a different risk tolerance.

And ask yourself: would I bet my job on this number? If not, you're not ready for production. That's fine, as long as you know it.

If you want a structured framework for running this evaluation, we've published a [Claims IDP Benchmark Kit](#) with metrics definitions, stratification guidance, and reporting templates.

---

*Frederic Brunner is co-founder and CTO of True Aim AG. He spent 20+ years in enterprise automation, including time at Zurich Insurance and Guidewire, before co-founding True Aim to build compliance-grade AI for regulated industries.*
