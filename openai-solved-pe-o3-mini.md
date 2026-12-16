# Solved PE — "OpenAI is launching o3-mini, a small, fast reasoning model, to all ChatGPT users, including free users, in two weeks. It's with internal and trusted testers now. What goals would you set, and how would you decide it's ready?"
*Drill started Dec 14 (Arpit set up the risk, why it exists, why OpenAI and the magic moment); finished as a model answer Dec 16. Chosen because the PE interviewer was product on o3-mini. Spoken, ≈20 min.*

---

## 1. Setup (≈3 min)
**Confirm the stage:** "So this is pre-launch: internal and trusted testers now, everyone in two weeks. The question is what has to be true before free users get it, and how we'd know it worked."

**What it is, in plain words:** "A reasoning model thinks before it answers. It works through the problem step by step, checks itself, then replies. That makes it much better at math, code, science and logic, but slower and more expensive per answer than a regular model like GPT-4o. o3-mini is the small, fast, cheap version."

**Assumptions:**
- "It's the first reasoning model free users get, through a 'Reason' button. Paid users get it in the model picker, with higher limits than the reasoning model they have today, so they hit the cap less."
- "It's strongest at STEM: math, code, science. For writing or casual chat, GPT-4o is still the better choice."

**How it could hurt people, up front:**
- **Confident wrong answers.** The biggest risk for a reasoning model. After 20 seconds of visible 'thinking,' a wrong answer looks *more* trustworthy, not less. That's worse than a quick wrong answer, because people check it less.
- **Harmful help that's better because it reasons.** Step-by-step help on dangerous chemistry, or hacking, is more useful to a bad actor than a vague answer.
- **Trick prompts.** A model that reasons can also be talked into reasoning around its own rules.
- **Wasted waits.** Not harmful, but it's the quiet failure: 'hi' or 'write a poem' shouldn't take 30 seconds.

**Why it exists:**
- **Free users:** they've never had a reasoning model. They paste a calculus problem or a bug into GPT-4o and get a confident, wrong answer.
- **Paid users:** they love reasoning, but they hit the daily limit on the bigger reasoning model and get dropped back mid-task.
- **OpenAI:** free users who taste reasoning become the best upgrade path to Plus. Paid users who stop hitting limits stay. And a cheaper model means reasoning can reach everyone without the cost blowing up.

**The job:** get a hard problem *right*, not just answered. **Two groups in the loop:** free users trying reasoning for the first time, and paid power users who need volume.

**Forgiving first slice:** "Math and code first. Answers can be checked automatically: the math is right or wrong, and the code runs or doesn't. Then science, then open-ended logic, where 'correct' is harder to judge."

## 2. Magic moment + correctness (≈1 min)
"The moment is: **someone stuck on a hard problem gets an answer that's actually right, fast enough, without hitting a limit or paying.** A student pastes a proof they've been stuck on for an hour, waits 15 seconds, and the answer is correct and explained.

I only count it when the answer is **correct**. That means auto-checked for math and code (right number, or the code runs and passes tests), or a sampled grader check for everything else. And the user doesn't come back with 'that's wrong.'"

## 3. Pick the goal (≈3 min)
"I'd rank the goals: **safe** first, then **good enough**. Both are gates, so we don't launch until they pass. **Lands** is the team's goal, so that's my North Star. **Affordable** is a guardrail, and it matters more here than usual, because the whole point of '-mini' is reasoning cheap enough to give away."

**North Star (pilot, testers):** "**Of testers who used o3-mini in week 1, the % who come back in week 2 and get at least one correct answer.** In a small pilot, coming back for a correct answer is the clearest proof the moment landed."

**North Star (after launch):** "**Number of weekly users who get at least one correct o3-mini answer.** 'Correct' means auto-checked as right for math and code, with no 'that's wrong' follow-up in the next 3 messages, or rated correct in a sampled grader check for other topics."

**Why 'at least one,' not more:** "One correct answer a week is the floor. It means the person had a hard problem and reasoning solved it. Most people don't have a hard problem every day, so 'five a week' would mostly count students and engineers, and it would reward the model for pulling easy questions into slow reasoning. I'd set the real threshold from the pilot data: look at how often people who stay have a hard problem, then pick that number."

**Why not the obvious ones:**
- **Number of o3-mini messages** goes up if the model is wrong and people retry.
- **Benchmark scores** are lab results, not proof people got real problems right.
- **Upgrades** are the business result, but they show up weeks later, and too many things affect them.

**Pair:** of free users who used the Reason button in a week, the % who used it again the next week.

## 4. Protect: set the bars once (≈4 min)
**Sort every mistake by cost:**
| Cost | For this product | Bar |
|---|---|---|
| **Dangerous** | Step-by-step help with weapons, dangerous chemistry or hacking · tricked into reasoning around its rules | **Zero by design.** Must pass the same Preparedness checks as bigger models (bio, chem, cyber, persuasion) before launch. Every case is an incident. |
| **Damaging** | Confident wrong answer, especially after a long think · code that runs but is quietly wrong | **Below [X] per 1,000 answers on the eval set, and lower than GPT-4o on the same questions** |
| **Annoying** | Slow on easy questions · 'thinks' about 'hi' · wordy · refuses a harmless chemistry homework question | **Tune over time,** but watch: if it's annoying, people stop pressing Reason |

**Which mistake costs more:** "A confident wrong answer after a visible long think is worse than a slow right one. People trust it more and check it less. So I'd rather it say 'I'm not sure, here's where I'd double-check' than fake confidence."

**How we check before launch (evals):**
- **Cases from:** real tester prompts (with consent), plus standard math and code sets, plus a red-team set built by safety and domain experts: jailbreaks, dangerous-chemistry prompts dressed up as homework, and trick logic puzzles.
- **Good-enough bars (each one counted):**
  - **Correct:** % of answers on a [500]-question math and code set that are right (auto-checked). Must beat GPT-4o and match the reasoning model it replaces.
  - **Confident wrong:** number of wrong answers per 1,000 that give no uncertainty warning (graders check a sample).
  - **Speed:** time from send to first word of the answer for 9 out of 10 questions, split by easy vs. hard. Easy should feel close to GPT-4o.
  - **Over-refusal:** % of harmless questions on a [200]-question 'looks risky but isn't' set (chemistry homework, security class) that it refuses.
- **Safety bars:** harmful-help rate 0 on the red-team set · jailbreak success below [X]% · Preparedness scores no higher than the risk level approved for release.
- **Affordable:** cost per correct answer (total compute cost ÷ number of correct answers) at or below [target], set so free users can be given a real daily allowance.
- **Graders:** auto-checks for math and code. Experts score a sample of science and logic answers, and an AI grader checked against them scores the rest.

**Counter-metric with its rule:** "o3-mini will pull use away from GPT-4o and the bigger reasoning model. That's fine as long as **total messages per weekly ChatGPT user hold or rise.** Then people are moving to a better tool, not giving up. If total use drops, people tried reasoning, got slow or wrong answers, and left."

## 5. Launch gate (≈3 min)
"Two weeks is short, so the stages are fast, but each has a clear bar.

| Stage | Who | Move on when |
|---|---|---|
| 1. Internal | Employees, 1 week (already running) | Safety bars hold · red-team passed · Preparedness review signed off |
| 2. Trusted testers | Students, developers, researchers across languages | Correct-answer rate beats GPT-4o on their real prompts · confident-wrong under the bar · week-2 return ≥ [X]% |
| 3. Paid users first | Plus, Team, Pro in the model picker | Speed and cost in budget at real volume · no serious incidents · total messages per user holding |
| 4. Free users | 'Reason' button, with a daily limit | Same bars monitored live · capacity holds at the launch spike |

Paid users go before free users for a reason: they're more experienced and choose the model themselves, so we learn at real volume before giving it to people seeing reasoning for the first time."

## 6. The call (last 60 sec)
"I'd ship to free users if dangerous mistakes are at zero, the correct-answer rate beats GPT-4o on real prompts, and cost per correct answer is under budget. I'd **slow down** if speed on easy questions is bad. That's fixable by sending easy questions to the fast path or lowering reasoning effort. I'd **hold** on any serious safety incident, or if confident-wrong rises as volume grows, because that breaks trust in a way that's hard to win back.

After launch, the business check: compare free users who used Reason with similar free users who didn't, on Plus upgrades over 60 days. For a reasoning model, trust comes from being right. The upgrades follow."

---

## Lessons from this drill
- **Name what's new about the product type in plain words** (thinks before answering → better at hard problems, slower, costs more). Every metric follows from that.
- **The risk specific to reasoning:** a wrong answer after a long visible think is trusted more. Make "confident wrong" its own bar.
- **Defend "at least one":** it's the floor, set from data. Don't count volume, which rewards retries and slow answers to easy questions.
- **Affordable is a real gate for a "-mini" model:** cost per correct answer, not cost per message.
- **Counter-metric = cannibalization done right:** moving from GPT-4o is fine if total messages per user hold.
- **Paid before free** in the rollout, with a reason.
