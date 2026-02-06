# LinkedIn Post Drafts: "The only metric that matters: false approvals"

## Post Metadata

| Field | Value |
|-------|-------|
| Series | A - The Accuracy Trap |
| Post Number | 3 of 15 |
| Target Audience | Claims executives, risk/compliance |
| Voice | Teacher mode |
| Ending | Strong assertion, no CTA |

---

# Version A: "The Asymmetry Nobody Explains"

Stop asking for accuracy.

Start asking for false approve rate.

Here's why.

When your claims AI rejects a valid claim, the customer complains. You review it. You fix it. You pay. The customer is annoyed but whole. You lost time, not money.

When your claims AI approves an invalid claim, the money leaves. The customer doesn't complain. They got paid. You may never discover the error.

One is a service problem. The other is a financial loss.

We built a claims automation system that hit 96% accuracy. Sounds good.

But 4% of denials were wrong. And 20% of approvals were wrong.

Same overall accuracy. Very different risk profile.

One false approval we caught: A timing belt claim got approved. Policy explicitly excluded timing belts. The system saw that the "engine" category was covered. It didn't see that the specific part was excluded.

That's an overpayment. Hard to claw back. Easy to miss.

When you evaluate claims AI, don't ask "what's your accuracy?"

Ask "what's your false approve rate?"

A 90% accurate system with 2% false approves beats a 95% accurate system with 10% false approves.

The money only flows one direction.

---

**Word count:** 203
**Reading level:** Grade 5

---

# Version B: "Errors Have a Direction"

Errors have a direction.

Not all 5% error rates are equal.

When a claims AI rejects a valid claim, you get a complaint. You review. You pay. Problem solved.

When a claims AI approves an invalid claim, the money is gone. The customer won't tell you. Why would they?

One error is reversible. One is not.

We learned this building a vehicle warranty claims system.

Our system hit 96% decision accuracy. We celebrated.

Then we looked closer.

False reject rate: 0%. Every valid claim was approved.

False approve rate: 4%. One in twenty-five approvals was wrong.

On holdout data, it got worse. False approve rate jumped to 20%.

One example: An EGR valve claim got approved. The system found a keyword match to "brakes." Why? Because "asr" appeared inside the part name. ASR is brake-related. EGR is exhaust.

A substring bug. An overpayment.

The customer didn't complain. We only caught it in evaluation.

Here's what I learned:

Accuracy tells you how often you're wrong. It doesn't tell you which direction you're wrong.

In claims, direction is everything.

Approve when you shouldn't, and the money is gone.

Measure what you can't get back.

---

**Word count:** 201
**Reading level:** Grade 5

---

# Version C: "The Error You Won't Catch"

Some errors announce themselves.

Others walk out the door with your money.

When a claims AI rejects a valid claim, the customer calls. They're angry. You investigate. You find the mistake. You pay.

It's painful. But you catch it.

When a claims AI approves an invalid claim, nobody calls. The customer got paid. They're happy. The money is gone.

You might never know.

We built a claims system that reached 96% accuracy. We were proud.

Then we measured false approve rate separately.

4% of approvals were wrong on our dev set.

20% were wrong on holdout.

One in five approvals should have been denied.

One case: A timing belt claim. Policy excluded timing belts explicitly. System approved it because the engine category was covered.

The money left. The error hid.

Another case: A substring match approved an exhaust part under brakes. Three letters caused an overpayment.

These errors don't complain. They don't escalate. They just cost money.

When you evaluate claims AI, ask one question:

"What percentage of approvals are wrong?"

Not "what's your accuracy." Accuracy hides the direction.

The errors that announce themselves aren't the problem.

The silent ones are.

---

**Word count:** 206
**Reading level:** Grade 5

---

# Recommendation

| Version | Strength | Best For |
|---------|----------|----------|
| **Version A** | Direct opening. "Stop asking / Start asking" creates immediate contrast. | Executives who skim |
| **Version B** | "Errors have a direction" is a memorable frame. Technical but accessible. | Analytical audience |
| **Version C** | "Walk out the door with your money" is visceral. Story-driven. | Emotional resonance |

**My pick:** Version C. "The Error You Won't Catch" taps into fear of the unknown. The ending ("The silent ones are") is strong and memorable. Risk/compliance people will share this.
