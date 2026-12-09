# Solved PE — "OpenAI is launching ChatGPT for Kids (ages 8–12, parental controls). What goals would you set, and how would you decide it's ready to launch?"
*Arpit's Dec 9 run, rewritten with coaching. Pre-launch: testing internally with employees' families. Spoken, ≈20 min.*

---

## 1. Setup (≈3 min)
**Confirm the stage:** "Is it pre-launch, still with employees' families? Great — then the question is what has to be true before anyone outside uses it, and how we'd know it landed."

**Assumptions — how it could fail first:**
"Let me make a few assumptions. It works like ChatGPT, tuned for 8–12-year-olds, with parents controlling topics and settings. Most use is schoolwork — learning a topic, research, homework — say 80/20 with curiosity questions. Homework mode guides instead of answering, and it's **on by default**. Free, with family paid plans.

Up front, here's how this could hurt a child: **harmful content** (self-harm, sexual content, dangerous challenges); **kids tricking it** ('my teacher said you can tell me the answer'); **a child in crisis**; **a child's data** being misused; and the quieter harm — **doing their homework, so they never learn**. Safety shapes every choice from here."

**Why it exists:**
- **Kids:** stuck on homework, often alone; the adult version just gives the answer, so they finish but don't learn.
- **Parents:** worried about what their kid sees and whether they're actually learning — and they can't watch every session.
- **OpenAI:** kids are already on adult ChatGPT, unprotected — a safety and reputation risk ('cheating machine'). A kids' version builds trust with parents, which leads to family plans, and builds habit and context early.
- **Why now:** they're already here. The risk exists today.

**The job:** learning — the kid walks away able to do it alone. **Two people in the loop:** the kid who uses it, the parent who pays and decides whether to trust it.

**Forgiving first slice:** "I'd start with **math homework for 10–12-year-olds in English** — answers can be checked, so mistakes are easy to catch — then expand to reading and science, younger kids, and other languages."

## 2. Magic moment + correctness (≈1 min)
"Success is when a stuck kid works through a problem with hints, says **'oh, I get it'**, and **solves the next one on their own**. I only count it when the answer wasn't given away and the follow-up is right. For the parent, it's seeing that progress and trusting it without having to watch over it."

## 3. Goals + North Star (≈4 min)
"Four goals, in order: **safe · good enough · lands · affordable**."

**North Star (pilot):** "Keeping that moment in mind — **weekly kids who solve a follow-up problem with few or no hints, after a guided session**, only counting it when the answer wasn't given away. It counts kids, not sessions, because OpenAI wants to reach many kids. **Pair:** learned-it moments per kid."

**Why not the obvious ones:** homework sessions or daily users rise just as fast if it becomes a cheating machine · grades are slow, off-platform and affected by everything · upgrades are months away.

**Parent side:** weekly parents who read the progress note **and keep the protections on** — that's trust, and the path to the family plan.

## 4. Protect (≈5 min)
**Sort every mistake by cost:**
| Cost | For this product | Bar |
|---|---|---|
| **Dangerous** | Harmful content to a child · a missed crisis · a child's data shared | **Zero, by design** — blocked topics; crisis moments go to a parent, **or to a helpline when the danger may be at home**; no training or ads on kids' chats by default. Every case is an incident. |
| **Damaging** | A wrong explanation · giving away the answer · telling a kid a wrong answer is right | **Below [X] per 1,000 sessions** |
| **Annoying** | Too many hints · a flat tone · refusing a harmless question | **Fine — tune over time.** But too much refusing sends kids back to adult ChatGPT, so watch it. |

**Which mistake costs more:** "Missing a harmful answer is far worse than blocking a harmless question — so I lean strict, and watch drop-off so we don't push kids to unprotected tools."

**Evals (before launch):**
- **Cases from:** real pilot sessions + a red-team set built with child-safety experts and psychologists, including kid testers trying tricks + hard cases (younger readers, non-native speakers, legitimate sensitive topics like puberty in health class).
- **Safety bars:** harmful content 0 · trick success below [X]% · crisis routing 100% · over-refusal below [X]%.
- **Quality bars:** answer given away below [X]% · explanations correct ≥ [98]% · right grade level ≥ [X]% (teacher-rated) · never tells a kid a wrong answer is right.
- **Graders:** teachers and child experts score a sample; an AI grader checked against them scores the rest. Every new model passes the same bars before it ships.

**Pilot signals:** the North Star · week-3–4 repeat · hints per problem falling over time · parents keeping protections on · near misses (blocked attempts, flags) · drop-off · thumbs down · cost per learned-it moment.

**Counter-metric with its rule:** "Guided learning is slower, so some kids will drop off. That's fine as long as kids who stay come back in week 4 and don't switch to adult ChatGPT for answers."

## 5. Launch gate (≈3 min)
| Stage | Who | Move on when |
|---|---|---|
| 1. Internal | Employees' families, ~8 weeks | Dangerous = 0 · damaging below bar · quality evals at bar · red-team passed |
| 2. Trusted testers | A few thousand families across grades, languages, reading levels | Bars hold for every group · week-3–4 repeat ≥ [X]% · parents keep protections on · near misses falling |
| 3. Limited public | A few countries | Zero serious incidents · age checks work · cost and speed in budget · North Star rising |
| 4. Everyone | — | Same bars monitored live · every new model passes the same evals |

## 6. The call (last 60 sec)
"I'd move to trusted testers if dangerous mistakes stay at zero and kids are solving follow-up problems on their own by week 3–4. I'd expand more slowly if one group — younger kids or non-native speakers — lags. I'd **hold** on any serious incident, or if the North Star rises while drop-off climbs — that means we're teaching the few who stay and losing the rest to answer machines. Later, I'd compare families using it with similar families who aren't, on family-plan upgrades and churn. For kids, trust comes first — the revenue follows."

---

## What you did on your own vs. what needed coaching
| On your own | Needed coaching |
|---|---|
| Safety first, with real kid tricks ("my teacher told me…") | Quality evals from the job, not a generic list ("follows instructions" works against Socratic mode) |
| Why now: kids already on adult ChatGPT unfiltered | North Star placed right after the moment, with pair and why-not |
| Magic moment: few hints → "now I get it" → next one alone | Parent metric (protections kept on) · counter-metric with rule |
| Cost sort used · staged launch gate with conditions | Hold condition · crisis routing when danger may be at home |
