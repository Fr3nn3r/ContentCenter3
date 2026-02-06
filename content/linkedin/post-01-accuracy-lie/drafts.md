# LinkedIn Post Drafts: "98% accuracy is often a lie"

## Post Metadata

| Field | Value |
|-------|-------|
| Series | A - The Accuracy Trap |
| Post Number | 1 of 15 |
| Target Audience | Claims executives |
| Voice | Teacher mode |
| Key Data | 100% dev vs 76.7% holdout |

---

# Version A: "The Celebration That Aged Badly"

98% accuracy means nothing.

I learned this building a claims automation system.

We processed vehicle warranty claims for a Swiss insurer. Five documents per claim. Three languages. Thirty line items per cost estimate.

After 47 iterations, we hit 100% accuracy.

50 claims. 50 correct decisions. Zero errors.

We celebrated.

Then we ran a holdout test.

30 claims the system had never seen. Not during development. Not during tuning. Completely fresh.

Result: 76.7%.

Seven claims broke.

One had a causal exclusion. The turbo failed because the engine failed first. Policy covers turbos. Policy does not cover damage caused by engines. System approved it. Wrong.

One had a component the policy didn't list explicitly. System rejected it. Human adjuster approved it. They interpreted "exhaust system" to include the sensor. System couldn't.

The dev set was too clean.

The holdout exposed reality.

Here's what I tell every claims exec now:

Ask your vendor for holdout accuracy. Not demo accuracy.

If they show you 95% on their test set, ask one question:

"What's your accuracy on claims you've never seen?"

If they can't answer, they don't have a system.

They have a demo.

What accuracy numbers are your vendors showing you?

---

**Word count:** 209
**Reading level:** Grade 5

---

# Version B: "The 23% Gap Nobody Talks About"

Your claims AI vendor is showing you the wrong number.

Here's the number that matters.

I built a claims automation system for a Swiss insurer. Vehicle warranties. Multilingual documents. Complex coverage rules.

We measured accuracy obsessively. 47 evaluation rounds. Exposed every bug. Fixed every edge case.

Final result on our evaluation set: 100%.

Fifty claims. Fifty correct. Perfect score.

Then we tested on 30 claims the system had never seen.

76.7%.

A 23% gap.

Not because the system was bad. Because the evaluation set was too narrow.

The holdout revealed failures we never anticipated:

A timing belt excluded by policy but approved by the system.

A turbo claim approved despite engine damage causing the failure.

A sensor rejected because the policy said "exhaust system" but didn't list sensors explicitly.

These patterns didn't exist in our development data.

Production always has patterns you haven't seen.

When you evaluate a claims AI vendor, ask this:

"Show me your holdout accuracy. Not your demo accuracy."

Demo accuracy is the number they trained against.

Holdout accuracy is the number that predicts production.

If they don't know the difference, walk away.

What's the biggest gap you've seen between a vendor's demo and reality?

---

**Word count:** 203
**Reading level:** Grade 5

---

# Version C: "100% Accuracy Is a Warning Sign"

100% accuracy should scare you.

I'm serious.

We built a claims AI for a Swiss vehicle warranty insurer. German. French. Italian. Thirty line items per invoice. Eleven coverage checks per claim.

After weeks of iteration, we hit 100% on our evaluation set.

Every claim correct. Every decision right.

I didn't celebrate. I got nervous.

100% means the system solved the test. It doesn't mean the system solved the problem.

So we ran a holdout test. Thirty claims the system had never touched.

76.7% accuracy.

Seven failures.

One claim approved a turbo repair. But the turbo failed because the engine failed. Policy excludes engine damage. System missed the causal chain.

One claim rejected a sensor. Policy covered "exhaust system." Human adjuster said the sensor counts. System said it doesn't.

These weren't bugs. These were gaps in the data we trained against.

The dev set was clean. Production is messy.

If your vendor shows you 98% accuracy, ask:

"Is that on your training data or on a holdout set?"

Training data accuracy tells you how well they memorized.

Holdout accuracy tells you how well they generalize.

One number is marketing. The other is engineering.

Which one are your vendors showing you?

---

**Word count:** 211
**Reading level:** Grade 5

---

# Visual Recommendations

## Visual 1: Two-Bar Gap Chart

**Description:**
Simple horizontal bar chart with two bars stacked vertically.

| Element | Specification |
|---------|--------------|
| Bar 1 | "Dev Set: 100%" (full width, green) |
| Bar 2 | "Holdout: 76.7%" (shorter, orange/red) |
| Gap highlight | Arrow or bracket showing "23.3% gap" |
| Caption | "The gap that matters" |

**Style notes:**
- Clean, minimal design
- No gridlines
- Large, bold percentages
- Swiss/corporate aesthetic (white background, dark text)

**Tools to create:**
- Figma (free tier)
- Canva (free tier)
- Google Slides (export as PNG)

---

## Visual 2: Before/After Timeline

**Description:**
Horizontal timeline showing the emotional journey.

```
[Iteration 47]          [Holdout Test]
    |                        |
    v                        v
  100%                     76.7%
"We celebrated"         "Reality check"
```

| Element | Specification |
|---------|--------------|
| Left side | Celebration moment (100%, green checkmark) |
| Right side | Reality moment (76.7%, orange warning) |
| Connector | Arrow or line between them |
| Subtext | "47 iterations" → "30 unseen claims" |

**Style notes:**
- Storytelling visual
- Two distinct moments
- Emotional contrast (celebration vs reality)

**Tools to create:**
- Figma
- Miro (export as image)
- PowerPoint

---

## Visual 3: Failure Mode Cards

**Description:**
Three small cards showing specific holdout failures. Makes the abstract concrete.

**Card 1: Causal Chain**
```
TURBO CLAIM
System: APPROVED ❌
Reality: DENIED

"Turbo failed because engine
failed first. Policy excludes
engine damage."
```

**Card 2: Interpretation Gap**
```
SENSOR CLAIM
System: DENIED ❌
Reality: APPROVED

"Policy says 'exhaust system.'
Adjuster included the sensor.
System didn't."
```

**Card 3: Vocabulary Gap**
```
FRENCH CLAIM
System: REFER ❌
Reality: APPROVED

"Keywords were German-only.
French terms returned
'unknown.'"
```

| Element | Specification |
|---------|--------------|
| Layout | 3 cards side by side |
| Each card | Title, System vs Reality, One-line explanation |
| Color coding | Red X for system error |

**Style notes:**
- Concrete examples beat abstract stats
- Shows the "why" behind the gap
- Memorable and shareable

**Tools to create:**
- Figma
- Canva
- Notion (screenshot as image)

---

# Recommendation

| Version | Best For |
|---------|----------|
| **Version A** | Storytelling. The "celebration" hook creates narrative tension. Best for broad reach. |
| **Version B** | Data-forward. Leads with the gap. Best for analytical executives. |
| **Version C** | Contrarian. "100% should scare you" is counterintuitive. Best for standing out. |

| Visual | Best For |
|--------|----------|
| **Visual 1** | Simplicity. One message. Easy to create. Use this if you want to post fast. |
| **Visual 2** | Storytelling. Matches Version A well. Shows the journey. |
| **Visual 3** | Depth. Proves you've done the work. Use for maximum credibility. |

**My pick:** Version A + Visual 1 for the first post. Save Visual 3 for a follow-up post on failure modes.

---

# Next Steps

1. Pick a version (A, B, or C)
2. Pick a visual (1, 2, or 3)
3. Create the visual (I can provide exact specs)
4. Post on Tuesday or Thursday (best engagement days for B2B)
5. Track: impressions, comments, DMs

Let me know which combination you want to finalize.
