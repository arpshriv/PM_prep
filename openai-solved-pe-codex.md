# Solved PE — "You're the PM for Codex, OpenAI's coding agent. What goals would you set for the team for the next year?"
*Arpit's Dec 10 run, rewritten with coaching. Codex has been live ~1 year; developers are the majority, non-developers growing. Spoken, ≈20 min.*

---

## 0. Clarify (≈1 min)
"Codex has been out about a year — am I setting goals to grow it, or to keep a mature product healthy? I'll assume grow."

## 1. Setup (≈3 min)
**Assumptions:** "Let me make four assumptions — tell me if any are off:
1. Developers are the main users; non-developers are a smaller, growing group.
2. It comes with ChatGPT plans that have usage limits, plus the API.
3. A person reviews every change before it ships.
4. Long tasks are expensive, so cost per task matters."

**Safety, up front:** "Codex can read a company's code, run commands and sometimes use the internet. So it could ship a security hole, leak a password or key, run a command that deletes something, or be tricked by instructions hidden in an issue or a web page. That shapes every goal I set."

## 2. Why it exists (≈3 min)
**Developers:** "A big part of a developer's day goes to work below their skill — small bug fixes, tests, upgrading libraries. Today they do it themselves or it sits in the backlog. Autocomplete helps while you type. **Codex works while you're away**: you hand it several tasks at once, do the hard thinking, then come back and review. The developer becomes the one who judges and directs, not the one who types every line."

**Non-developers:** "They can't code at all. Codex lets an analyst or a PM build a small tool or analysis themselves."

**Why now:** "Models can now finish whole tasks, not just suggest the next line."

**What OpenAI gets — I'll come back to these at the end:**
- **Seats:** coding is likely one of the biggest areas of business AI spend, and developers bring their teams.
- **Switching cost:** every task teaches Codex more about the codebase, so moving to another tool gets harder.
- **Upgrades:** heavy users hit their limits and move to higher plans.

## 3. Magic moment (≈1 min)
"Success is when a developer hands Codex a task, goes and does something else, comes back, **reviews it in a few minutes, and merges it without rewriting it — and it still holds up two weeks later.** Review doesn't go away; it gets fast. I only count it when the work was right."

**Trust builds in stages:** one kind of task done reliably (like tests) → the same task handed off again and again → harder work (features, big upgrades). "A year in, I'd assume most developers are between stage one and two — so this year is about making that first handoff reliable and repeatable."

## 4. Layers (≈5 min)
"Four layers — the first two the team can move quickly, the last two come later."

| Layer | Metrics |
|---|---|
| **1. Happening** | % of developers with access who hand Codex a task each week · tasks per developer · drop-off: tasks abandoned after the first result |
| **2. Happening well** | % of tasks merged without a major rewrite · minutes to review · % reverted within two weeks · back within 7 days · *warning:* bugs traced to Codex's code, re-prompts |
| **3. Feeds itself** | Week-4 repeat (novelty test) · tasks running at once per developer · new task types per developer (tests → fixes → features → upgrades) · non-developers building something they reuse |
| **4. Wider business** | Seats added per company · upgrades when users hit limits · cost per merged task · Codex users vs. similar non-users on retention and churn |

## 5. Compare goals → pick the year goal (≈4 min)
"What should the team's one goal be for the year? I see three options:"

| Option | Upside | Drawback |
|---|---|---|
| **Usage** (tasks started) | Easy to move | Rises even when the work is bad; the team would push notifications and easy tasks |
| **Revenue / seats** | What the business needs | Slow, and driven by sales and pricing too — the team can't steer by it week to week |
| **Trusted work** (merged work that holds up) | Only rises when developers are better off; leads to the other two | Harder to move |

"I'd pick trusted work."

**North Star:** "Weekly developers who merge work Codex did, counting only work not reverted within two weeks. **Pair:** merged tasks per developer. People, not tasks, because OpenAI wants breadth and charges per seat."
**Three tests:** a perfect product raises it ✓ · reverts make it hard to game ✓ · the team moves it by improving quality and review ✓

**The year goal:** "Grow weekly developers merging Codex's work from **[X] to [Y]** by year end, with the revert rate under **[Z]%**. A second, smaller goal: weekly non-developers who build something they use again, from **[A] to [B]**. The options I rejected become guardrails: revenue and cost per merged task."

## 6. Protect (≈3 min)
**Counter-metric:** "As coding moves to Codex, coding chats in ChatGPT will drop. That's fine as long as usage per paid seat and renewals hold or rise."

**Sort every mistake by cost:**
| Cost | For Codex | Bar |
|---|---|---|
| **Dangerous** | Security holes · leaked secrets · destructive commands · tricked by hidden instructions · touching data it wasn't given | **Zero, by design** — sandbox, no production access by default, approval before risky commands, secret scanning. Every case is an incident. |
| **Damaging** | Merged then reverted · bugs shipped · invented functions | **Below [X] per 1,000 tasks** |
| **Annoying** | Too wordy · style nitpicks · unneeded questions | **Fine — tune over time** |

**Which mistake costs more:** "Missing a security hole is far worse than asking for one more approval — so I'd lean strict on risky commands."
**Evals:** "Every new model runs on real tasks from our own codebases plus red-team cases before it ships, and ships only if no bar gets worse."

## 7. The call (last 60 sec)
"At mid-year I'd look at the North Star and the revert rate. If merges grow and reverts stay flat, I'd push into harder tasks and more non-developers. If lots of developers try it but few merge, it's a quality or review problem — I'd fix that before growing. And I'd **hold** on any security incident, or if merges rise while reverts rise too — that means we're shipping faster but worse."

---

## What you did on your own vs. what needed coaching
| On your own | Needed coaching |
|---|---|
| "Orchestrate the AI paired with their judgment" · depth first, then breadth | Developer pain vs. non-developer pain · safety in the first minute |
| Drop-off · 7-day return · week-4 novelty test · new use cases | Moment = fast review, not no review |
| Cost per successful task vs. tier limits | North Star you can count: merged and not reverted |
| Counter-metric with a rule · cost sort of mistakes | Year goal with target · goals compared and rejected · the call |
