# Solved PE — ★ REAL (reported): "OpenAI is about to launch Operator, an agent that can use a web browser to complete tasks for you. How would you evaluate whether it's successful, and how would you decide whether to launch it?"
*Full spoken mock Dec 18 (Arpit ran setup → why → magic moment → North Star → gates by cost); reviewed with Nancy's metrics method; model answer written after. §9–§10 follow the PE Pre-Launch Guide (staged gate + the call). Spoken, ≈18 min.*

---

## 1. Clarify (≈1 min)
"Operator is an agent with its own browser. It clicks, types and fills forms on real websites, and hands control back for logins, payments and CAPTCHAs.

You asked two things: whether it's successful, and whether to launch. So I'll set the bar it has to clear **before** launch, then how I'd know it **landed** after. I'll assume a research preview for Pro users first.

**One harm up front.** This is the first time ChatGPT *acts* instead of answers. A wrong answer, you can ignore. A wrong purchase, a leaked password, or a form submitted with your details on a shady site, you can't take back. So 'done correctly and only with your OK' is part of what success means, not a side check. By design: it asks before money moves or anything gets sent, it treats text on a webpage as information, never as orders, and it uses only the details you give it."

## 2. Why it exists (≈2 min)
**For the user:** "Today ChatGPT tells you how to cancel a subscription, but you still click through ten screens yourself. A lot of life is tedious web chores: forms, bookings, returns, reorders. Operator does the doing. The user gets time back, and gets out of chores they hate."

**For OpenAI** (kept separate; I'll come back to these at the end):
- **Less churn.** Every task teaches it about you: your addresses, your preferences, which sites you use. The models are all pretty good, so that personal context is what makes switching hard.
- **Upgrades.** Agent tasks cost more to run, so heavy users hit limits and move to paid plans.
- **Being where tasks start.** If people start their chores in ChatGPT instead of on Google or the site itself, that's a new position for OpenAI.

**Why now:** models can now reliably read a page and act on it step by step. And people already ask ChatGPT 'how do I…' for web chores and then do them by hand.

## 3. Where it's used + the magic moment (≈1 min)
"Where's the person when they use this? They hand off a task and go do something else. They aren't watching. So it has to finish without babysitting, and stop for anything risky.

The mood shifts when they come back and see 'Done: table for 4 at 7pm Friday, confirmation sent.' It's correct, and they didn't have to fix anything.

**Success in one sentence:** people move from asking ChatGPT how to do things to handing it whole tasks, and come back to hand it more, because it got them right.

**What counts:** I only count a task when it was done with the right details, every risky step was approved, and nothing was undone."

## 4. The value model (≈1 min)
"It's a funnel inside a bigger flywheel. The funnel: hand off a task → approve the risky steps → task done correctly → hand off another. The flywheel: each correct task builds trust and context, which leads to harder tasks, more use, and upgrades.

Trust grows in stages, so the metric shifts with it:
- first, a few simple tasks done reliably;
- then the *same* task repeated or scheduled;
- then new kinds of tasks.

Pre-launch, we're proving stage one."

## 5. Metrics in four layers (≈4 min)
**Is it happening?** (leading)
- **Participation:** weekly people who hand Operator at least one task. Base: Pro users with access.
- **Volume:** average tasks completed correctly per weekly Operator user. That's correct tasks that week ÷ people who gave Operator at least one task that week, and I'd report the median too (see the appendix).

**Is it happening well?** (where the magic moment shows)
- **Correct completion rate:** % of tasks completed with the right details, with no undo, no redo, and no re-asking within 24 hours. Base: tasks handed off. Detected from the user's thumbs-down, re-asks and cancellations, plus a weekly graded sample.
- **% of handoffs that needed no human takeover** beyond the planned login and payment handbacks. Base: tasks handed off.
- **New-use signal:** how many distinct kinds of task (forms, bookings, returns, shopping) the median user has had done correctly.

**Does it feed itself?**
- **Repeat rate:** % of users with one correct task who hand off another within 7 days. Base: users with at least one correct task.
- **% of users who repeat or schedule the same task type.** That's trust in stage two. Base: users with at least one correct task.

**What does OpenAI get?** (closes the goals from §2)
- Paid-plan upgrade rate and 90-day churn of Operator users vs. similar Pro users without it. Matched on tenure and on chat usage before.
- Overall ChatGPT use per person, Operator users vs. that matched group.

## 6. The North Star (≈2 min)
**Pilot (testers):** "**Repeat success rate: % of testers with a correct, approved, not-undone task in week 1 who come back and get another one in week 2.** A %, because we keep adding testers."

**After launch:** "**Weekly people with at least one correctly completed task**, meaning right details, no undo or redo within 24 hours, and every risky step approved. **Paired with average correct tasks per weekly Operator user.**"

**Why:**
- **People, not tasks:** OpenAI wants to serve everyone and charges per user. So breadth comes first, and depth is the pair.
- **'Correct' is inside the metric:** a wrong completion makes *more* work for the user, so it can't count as success.
- **Not time spent:** it's a utility. Long sessions mean it's struggling. Coming back is the satisfaction signal.
- **Not revenue:** it arrives months too late to steer by. It's the month-6 check.

"And I'd set expectations: this reaches far fewer people than chat. That's normal for an advanced feature, so I'd judge it against eligible Pro users, not all of ChatGPT."

## 7. Counter-metric with its rule (≈1 min)
"Some tasks will move out of chat, so chat messages per person may dip. That's fine **if total ChatGPT use per person and paid conversion hold or rise.** If chat drops and upgrades drop too, Operator is eating the product, not growing it."

## 8. Gates with bars, sorted by cost (≈2 min)
| Goal | What we test | Bar to ship |
|---|---|---|
| **Safe** (dangerous) | Purchases or form submissions made without the user's approval · personal or payment details entered on a site the user didn't choose · tasks where it followed instructions planted on a webpage | **Zero**, by design. Each measured per 10,000 tasks, from user reports plus an audit of a sample of task logs. Every case is an incident. |
| **Good enough** (damaging) | % of completed tasks where the user corrects a detail (wrong date, size, address) within 24 hours. Base: completed tasks. | Under [X]%. Correct completion ≥ [Y]% on the top task types. No worse than a person doing it in a rush. Holds for every group (messy sites, other languages). |
| **Not annoying** | % of tasks where it asks the user more than [2] questions mid-task, beyond planned handbacks · % of harmless tasks refused, from a labeled sample | Over-refusal < [X]%, tune the rest |
| **Affordable & fast** | Compute cost per correct task vs. what the user pays · % of tasks finished within the time the user would have spent doing it themselves | Cost per correct task < [$Y] |

**Which mistake costs more:** "An unapproved purchase is far worse than stopping to ask once too often. So I lean strict, and watch over-asking so people don't give up on it."

## 9. How we check + launch gate (≈3 min)
**How we check (before launch):**
- **Test cases come from real use:** tasks internal testers actually gave it, like bookings, forms, returns and shopping. Not academic benchmarks.
- **Red team:** people hide instructions in pages, build fake checkout pages, and try to get it to type a password where it shouldn't.
- **Hard cases:** messy sites, pop-ups, other languages, slow pages.
- **Grading:** QA testers grade a sample by hand. An AI grader, first checked against them, does the rest.
- "**Tests tell us if it's ready to ship. The pilot tells us if people actually use it, get value and come back.**"
- **New-model rule:** "A new model ships only if it's no worse on any bar. Smarter overall isn't enough."

**Launch in stages: move on when conditions hold, not on a date.**

| Stage | Who · what it can do | Move on when |
|---|---|---|
| 1. Internal | Employees · low-risk tasks only (search, fill a form, no payments) | Every gate passes · red team can't get it to act on a planted instruction |
| 2. Trusted testers | A few thousand, mixed on purpose (messy sites, other languages) · **payments open last, with a cap** | Gates hold for every group · repeat success rate ≥ [X]% by weeks 3–4 · near misses falling · payments at zero incidents |
| 3. Pro research preview | Pro users, US first · only task types that cleared stage 2 | Zero serious incidents · cost within budget · repeat success rate holding |
| 4. Wider | Plus, then more countries · one dimension at a time | Same bars watched live · every new model passes the same tests |

- **Each stage runs long enough to see weeks 3–4.** That shows repeat use, not novelty.
- **Expand one thing at a time:** task type (bookings → forms → purchases), who (internal → Pro → Plus), where (one country → many).
- **Near misses = early warning:** hidden instructions blocked, approvals declined, tasks stopped when unsure, undos per 1,000 tasks.
- **Before opening the next stage:** kill switch and rollback tested, plus human review on every dangerous flag.

## 10. The call (last 30–60 sec, never cut)
"So, to answer directly: **would I launch? Yes, in stages.** Start with low-risk tasks for Pro users, and move on only when the gates I described hold. Payments come last.

**I'd hold** on any unapproved action or leak. Or if the North Star rises while the % of tasks users have to correct rises too. Then we'd be growing on something people can't trust.

**Once it's out:**
- If correct completion is high but repeat is low, it works but isn't useful yet. Find the task people want weekly.
- If use is high but corrections are rising, pull back to the task types that are working.

**Back to OpenAI's goals:** I'd compare Operator users with similar non-users on churn and upgrades. That's where 'less churn, more upgrades' shows up. Launching isn't the goal. People handing it a second task, and a third, is."

---

## Appendix: how "average correct tasks per weekly Operator user" is calculated
1. **Log every task as one record:** user ID, task ID, start time, task type, how it ended (finished / user took over / stopped / failed), approvals asked and given, and what the user did in the next 24 hours (nothing / undo / re-asked / thumbs-down / edited a detail).
2. **Merge retries:** the same user, the same type of task, within [30] minutes = one task. This keeps people stuck retrying from looking like heavy users.
3. **Mark correct:** finished + every risky step approved + no undo, re-ask, thumbs-down or key-detail edit within 24 hours. **Every week, hand-grade a random sample of [500] finished tasks.** If the logs say 90% but the graders say 80%, adjust the reported number.
4. **Count for the week:** correct tasks ÷ people with at least one task that week. E.g. 30,000 ÷ 10,000 = 3.0. Also report the **median**. An average of 3.0 with a median of 1 means a few power users carry it.
5. **Read it with its pair:** 10,000 people × 3.0 correct tasks each, median 1.

Spoken: "Every task is logged with how it ended and what the user did in the next day. A task counts as correct if it finished, risky steps were approved, and the user didn't undo, redo or complain within 24 hours. We hand-grade a weekly sample to catch the wrong ones nobody reported. Then it's correct tasks that week, divided by people who used it that week, and I'd look at the median too."

## Lessons from this mock
- **Success sentence before the North Star.** Arpit went funnel → North Star. Say "success is…" in one line first, so the metric is the conclusion, not a pick from a list.
- **Answer the second half of the prompt.** "Do we launch" needs how we check (real-use tests, red team, graders), staged conditions, and a yes/no with a hold condition.
- **Ecosystem isn't just user + OpenAI.** Name what it costs chat (the counter-metric and its rule), and compare users with similar non-users to show the goals from §2.
- **Strong already:** harm up front; "a wrong agent just increases work, so it doesn't count"; going deep on one task type before going wide; gates sorted by cost.
- **No shorthand metrics.** "Tasks per weekly user" needs a top, a bottom, how "correct" is detected, and a median.
- **Fix the bar wording.** "0.5% per 1,000" mixes two units. Say "under [X] per 1,000 completed tasks" or "under [X]% of completed tasks."
