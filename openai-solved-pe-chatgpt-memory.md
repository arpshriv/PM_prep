# Solved PE — "ChatGPT's memory feature has been live for over a year. You're the new PM. How would you measure its success?"
*Arpit's Dec 13 mock, rewritten with coaching, plus the three interviewer follow-ups. Follows the Launched Goals guide: 1 Setup → 2 Moment → 3 Ways → North Star → 4 Protect → 5 The call. Spoken, ≈14 min + follow-ups.*

*What memory is (from the interviewer): ChatGPT remembers things about you across conversations — your job, that you're vegetarian, how you like answers formatted. It saves some details on its own, you can say "remember that…", and it can draw on past chats. You can see, delete, or turn off memories, or use a temporary chat. Free and paid users have it.*

---

**Open:** "Let me make sure I understand the question. Then I'll set out what success means, pick a North Star, say what I'd protect, and end with what I'd do next."

## 1. Setup (≈3 min)

**Stage + what I'll answer:** "It's been live over a year. Is the goal to grow it or keep it healthy?" *(Interviewer: grow.)* "So the question is how we'd know it's working, and what we'd do next."

**Assumptions** (I'll use each one):
1. It's on by default for most free and paid users, and it decides on its own what to save and when to use it.
2. Users can see, edit and delete memories, or turn it off.
3. Like any model, it will sometimes remember wrong, or use something that's no longer true.

**Risks, each with a design choice:** "Up front: it keeps personal details across chats, for hundreds of millions of people. So it could:
- keep something sensitive the person didn't mean to save, like a health issue;
- bring it up at the wrong moment, like while they're sharing their screen;
- act on something out of date — 'since you're vegetarian' a year after they stopped.

So by design, it doesn't save sensitive topics unless asked, it shows when it used a memory, and any memory is one tap to delete. People forget what they told it, so being able to see it matters. Safety shapes every goal that follows."

**Why it exists — user · OpenAI · why now:**
"Today, every chat starts from zero. If I want a meal plan, I re-type that I'm vegetarian and cook for two kids — every time. Memory lets ChatGPT already know, so answers fit my life without me explaining it.

For OpenAI — and I'll come back to these at the end:
- **Switching cost:** the more it knows you, the harder it is to move to another chatbot. The models are all pretty good; context is the difference.
- **Retention:** better, more personal answers bring people back.
- **Upgrades:** more useful answers → more use → more people hitting free limits.

Why now: models can hold more context and pick which past detail matters for this question."

**→** "Before I get to metrics, let me say what success looks like for one person — that's where the North Star comes from."

## 2. Moment + what counts (≈1 min)

"Success is when someone asks a question and gets an answer that already fits their life — **without re-explaining themselves** — so they come back.

I only count it when **the memory it used was right**: they didn't correct it ('I'm not vegetarian anymore'), didn't thumbs it down, and didn't turn memory off right after.

Trust builds in stages: first it remembers the basics correctly, then people rely on it, then they tell it things on purpose. A year in, I'd guess most people are at stage one — it's working for them, but they haven't chosen it. So the goal is making those memory-shaped answers reliably right."

**→** "So, keeping that moment in mind, there are a few ways to look at whether it's working."

## 3. Ways to see success → North Star (≈6 min)

"There are four ways to look at whether it's working: reach, value, habit and business. I'll give a metric for each, then pick."

| Way | Memory metrics | Drawback as the goal |
|---|---|---|
| **Reach** | % of weekly users with memory on who have 3+ memories saved (enough to help) · % who turn it off, split into soon after first use vs. later | It's on by default and automatic, so most people "have" it without choosing it — reach says little |
| **Value** | % of memory-using answers not corrected or thumbs-down · weekly people with 1+ such answer (= the North Star) · % of chats where the user re-types something already saved (memory missed) | Harder to measure — needs a way to grade "right" |
| **Habit** | % of weekly users with memory on who add a memory themselves ("remember that…") in a month · % of weekly users with memory on who open their memory settings or edit a memory in a month · % of people who got a memory-using answer in week 1 who come back and use ChatGPT in weeks 3–4 | Can be pushed by nagging people to add memories |
| **Business** | Retention, upgrades and usage of people whose answers use memory vs. similar people whose answers don't · cost per memory-using answer | Slow, and pricing and other features move it too |

**Pick:** "Reach is weak here because it's automatic — being on doesn't mean it helps. Business is too slow to steer by. Value only goes up when people are actually better off, and it drives the other two. So my North Star is:

> **Weekly people who get an answer that correctly used something ChatGPT remembered about them** — counted only when they didn't correct it or thumbs it down.

Pair: memory-using answers per person. People, not amount, because OpenAI wants breadth and charges per user."

**How we'd count it:** "The system logs which memories went into each answer — that's 'used.' 'Right' is no correction in the next message, no thumbs-down, no turn-off right after. And people grade a small sample each week to check those signals really mean 'right.'"

**Goal number:** "Say ChatGPT has about 800M weekly users, and today about [200M] a week get a correct memory-using answer. Two levers: better choices about what to save, so fewer wrong or stale memories, and using memory more often when it clearly helps. Together I think that reaches about **[250M] in a year**. The ceiling is the 800M, and not every question needs memory, so 250M is ambitious but realistic. I'd lock it after a quarter of real data."

**→** "That's what I'd grow. Now, what I'd protect while growing it."

## 4. Protect (≈3 min)

**Counter-metric + rule:** "The way this North Star could go up while things get worse is memory getting more personal than people want. So I'd pair it with **people turning memory off or deleting memories**. The rule: if the North Star goes up but turn-offs and deletions rise more than [X]%, we count it as a loss — we're growing on something people don't trust."

**Guardrails, worst first:**

| How bad | What I'd watch | Bar |
|---|---|---|
| **Dangerous** (can't be undone) | A sensitive memory shown to the wrong person, or saved without consent | Zero, blocked by design |
| **Damaging** (people act on it) | Wrong or out-of-date memory used in an answer | Under [10] per 1,000 memory-using answers |
| **Annoying** | Creepy or pointless use — "since you're vegetarian…" on a car question · "how did it know that?" complaints | No worse than [Z]% |
| **Cost & speed** | Extra wait and cost from pulling memories in · cost vs. revenue per user by plan | Under [sec] · under [$] |

**New-model rule:** "Every new model runs the same checks — including whether it brings up memories at the wrong time — before it ships. If any guardrail slips, it doesn't go out, even if the North Star goes up."

**→** "So that's what I'd grow and what I'd protect. Here's how I'd decide what to do once a change is live."

## 5. The call (≈1 min)

"At week 3–4 after any memory change, I'd compare against a small group that doesn't get it.
- **Expand** if the North Star goes up and turn-offs hold — roll it to more people and more kinds of questions.
- **Fix first** if the North Star goes up but corrections or turn-offs rise — fix what it saves and when it brings it up.
- **Hold** on any sensitive memory showing up where it shouldn't.

The number that decides it is the turn-off rate.

And back to OpenAI's goals: I'd check that people whose answers use memory stay longer and upgrade more than similar people whose don't. That's the switching cost showing up. Growing the number isn't the goal — people getting answers that fit their life, and trusting it enough to come back, is."

---

## Follow-ups

### 1. "Your goal was adoption, 60% → 70%, but your North Star is value. Which is the team's goal?"
"Good catch — the North Star. Adoption is reach: it can rise without anyone being better off, especially since memory is on by default. So I'd set the goal on the North Star — from about [200M] to [250M] weekly people getting a correct memory-using answer. Adoption I'd watch, to see where people drop off."

*Your answer said adoption would follow if value was there, then moved to nudges. Pick one, say why, and move the number.*

### 2. "Six weeks after a memory update, the North Star is up 20%, but people turning memory off or deleting memories tripled. What's going on?"
"First I'd break it down: **who** turned it off — new or long-time users — and **right after what** — a sensitive topic, a wrong fact, or a memory used on an unrelated question.

That splits two causes:
- **It's wrong** — stale or wrong memories. I'd see corrections rising too, and people graders would mark the answers wrong.
- **It's right but too personal** — accurate, but people feel watched. Corrections stay flat; the turn-offs cluster on sensitive topics or surprise mentions.

If it's wrong, I'd fix recall quality. If it's too personal, I'd tighten what it saves and when it brings it up. Either way, I'd pause the update — growing the North Star while people switch it off is growing on lost trust. The number that decides it is turn-offs among long-time users."

*Your answer had the right instinct (sample, AI grader + people). Add the breakdown first, the second cause, and the call.*

### 3. "Your VP wants to hit the goal faster: turn memory on by default for everyone and save more automatically, without asking."
"I'd split it. On by default — yes, with a clear notice and a one-tap off. Saving more without asking — not for sensitive topics; those always ask first.

I'd test it: half get the new defaults with a notice, half stay as today. I'd go ahead only if turn-offs and deletions don't rise more than [X]% and 'how did it know that?' complaints stay flat. Short-term adoption isn't worth it if people stop trusting what ChatGPT knows about them — that's the switching cost we're trying to build."

*Your answer was strong — split the request, reason tied to trust, middle path. The test and the number turn it into a decision the VP can sign off on.*

---

## Your run vs. this version

| Section | You said | Fix |
|---|---|---|
| Clarify | "growing it or keeping this feature healthy" | ✅ Right question — ask it as a question |
| Assumptions | — | Add max 3; "sometimes remembers wrong" sets up the damaging guardrail |
| Risks | "used for training" | Memory's own harms: sensitive, wrong moment, out of date + a design choice |
| Why it exists | "every chat is not fresh" | ✅ Add one concrete example (meal plan) |
| OpenAI gets | switching cost, usage, upgrades | ✅ Say you'll come back to it — then do |
| Moment | "right answer without repeating context" | ✅ Add what counts: not corrected |
| Four ways | all four, reasons for reach + business | Reach "memory on" is weak — it's default; habit = adding memories on purpose |
| North Star | "queries without providing context" | Can't count what wasn't typed → "correct memory-using answer" |
| Goal | 60% → 70% adoption | Set it on the North Star |
| Counter-metric | memory missed | That's quality → real counter is turn-offs / deletions |
| Guardrails | dangerous / damaging / cost; "not sure about annoying" | Annoying = creepy or pointless memory use |
| Close | recap | The call: expand / fix first / hold + deciding number |
