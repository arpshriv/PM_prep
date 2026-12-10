# Solved PE — "You're the PM for Codex, OpenAI's coding agent. What goals would you set for the team for the next year?"
*Arpit's Dec 10 run, rewritten with coaching. Codex has been live ~1 year; developers are the majority, non-developers growing. Spoken, ≈20 min.*

---

## 1. Setup (≈6 min)
**Clarify:** "Codex has been out about a year — am I setting goals to grow it, or to keep a mature product healthy? I'll assume grow."

**Assumptions:** "Let me make four assumptions — tell me if any are off:
1. Developers are the main users; non-developers are a smaller, growing group.
2. It comes with ChatGPT plans that have usage limits, plus the API.
3. A person reviews every change before it ships.
4. Long tasks are expensive, so cost per task matters."

**Safety, up front:** "Codex can read a company's code, run commands and sometimes use the internet. So it could ship a security hole, leak a password or key, run a command that deletes something, or be tricked by instructions hidden in an issue or a web page. That shapes every goal I set."

**Why it exists — developers:** "A big part of a developer's day goes to work below their skill — small bug fixes, tests, upgrading libraries. Today they do it themselves or it sits in the backlog. Autocomplete helps while you type. **Codex works while you're away**: you hand it several tasks at once, do the hard thinking, then come back and review. The developer becomes the one who judges and directs, not the one who types every line."

**Why it exists — non-developers:** "They can't code at all. Codex lets an analyst or a PM build a small tool or analysis themselves."

**Why now:** "Models can now finish whole tasks, not just suggest the next line."

**What OpenAI gets — I'll come back to these at the end:**
- **Seats:** coding is likely one of the biggest areas of business AI spend, and developers bring their teams.
- **Switching cost:** every task teaches Codex more about the codebase, so moving to another tool gets harder.
- **Upgrades:** heavy users hit their limits and move to higher plans.

## 2. Moment + correctness (≈1 min)
"Success is when a developer hands Codex a task, goes and does something else, comes back, **reviews it in a few minutes, and merges it without rewriting it — and it still holds up two weeks later.** Review doesn't go away; it gets fast. I only count it when the work was right."

**Trust builds in stages:** one kind of task done reliably (like tests) → the same task handed off again and again → harder work (features, big upgrades). "A year in, I'd assume most developers are between stage one and two — so this year is about making that first handoff reliable and repeatable."

## 3. Ways to see success → North Star (≈7 min)
"There are four ways to see success for Codex: reach, value, habit and business. Let me go through each one, then pick."

| Way | What it asks | Codex metrics | Drawback as the year goal |
|---|---|---|---|
| **Reach** | Are people using it? | % of developers with access who hand Codex a task each week · tasks per developer · drop-off: tasks abandoned after the first result | Rises even when the work is bad; the team would push notifications and easy tasks |
| **Value** | Does the moment happen, done right? | % of tasks merged without a major rewrite · minutes to review · % reverted within two weeks · *warning:* bugs traced to Codex, re-prompts | Harder to move |
| **Habit** | Do they come back and use it for more? | Week-4 repeat (novelty test) · tasks running at once per developer · new task types per developer (tests → fixes → features → upgrades) · non-developers building something they reuse | Can reward running lots of tasks nobody needed |
| **Business** | Does it pay off for OpenAI? | Seats added per company · upgrades when users hit limits · cost per merged task · Codex users vs. similar non-users on retention | Slow, and driven by sales and pricing too — the team can't steer by it week to week |

"Reach can go up even when the work is bad. Business moves too slowly to steer by. Value only goes up when developers are better off — and it leads to the other two. So I'd pick value."

**North Star:** "Weekly developers who merge work Codex did, counting only work not reverted within two weeks. **Pair:** merged tasks per developer. People, not tasks, because OpenAI wants breadth and charges per seat."

**The year goal:** "Grow weekly developers merging Codex's work from **[X] to [Y]** by year end, with the revert rate under **[Z]%**. A second, smaller goal: weekly non-developers who build something they use again, from **[A] to [B]**. The others become guardrails."

## 4. Protect (≈3 min)
**Counter-metric:** "As coding moves to Codex, coding chats in ChatGPT will drop. That's fine as long as usage per paid seat and renewals hold or rise."

**Guardrails — sort every mistake by cost:**
| Cost | For Codex | Bar |
|---|---|---|
| **Dangerous** | Security holes · leaked secrets · destructive commands · tricked by hidden instructions · touching data it wasn't given | **Zero, by design** — sandbox, no production access by default, approval before risky commands, secret scanning. Every case is an incident. |
| **Damaging** | Merged then reverted · bugs shipped · invented functions | **Below [X] per 1,000 tasks** |
| **Cost & speed** (compute) | Long tasks burning compute · tasks timing out or failing to finish · slow results | **Cost per merged task under [$Y] · tasks finished within [N] min · failed runs under [F]%** |
| **Annoying** | Too wordy · style nitpicks · unneeded questions | **Fine — tune over time** |

**Check — one guardrail from each group:**
- **Safety:** destructive commands · tricked by hidden instructions in issues or web pages
- **Integrity:** says tests passed when they didn't · invented functions · Codex's changes clearly labeled as AI-written
- **Privacy:** secrets / keys exposed · touching data it wasn't given · customer code not used for training without consent
- **Cost & speed:** cost per merged task · time to finish · failed runs

"If any bar is crossed, I'd slow the rollout even if the North Star is up."

**Which mistake costs more:** "Missing a security hole is far worse than asking for one more approval — so I'd lean strict on risky commands."
**Evals:** "Every new model runs on real tasks from our own codebases plus red-team cases before it ships, and ships only if no bar gets worse."

## 5. The call (last 60 sec)
"At mid-year I'd look at the North Star and the revert rate. If merges grow and reverts stay flat, I'd push into harder tasks and more non-developers. If lots of developers try it but few merge, it's a quality or review problem — I'd fix that before growing. And I'd **hold** on any security incident, or if merges rise while reverts rise too — that means we're shipping faster but worse."

---

## What you did on your own vs. what needed coaching
| On your own | Needed coaching |
|---|---|
| "Orchestrate the AI paired with their judgment" · depth first, then breadth | Developer pain vs. non-developer pain · safety in the first minute |
| Drop-off · 7-day return · week-4 novelty test · new use cases | Moment = fast review, not no review · reach / value / habit / business as the options |
| Cost per successful task vs. tier limits | North Star you can count: merged and not reverted |
| Counter-metric with a rule · cost sort of mistakes | Year goal with target · goals compared and rejected · the call |
