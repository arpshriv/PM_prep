# Solved PE — "How would you measure the success of ChatGPT Search?"
*Arpit's Dec 11 run, rewritten with coaching, plus the three interviewer follow-ups. ChatGPT Search is live for free and paid users: it answers with real-time information and links to its sources. Spoken, ≈17 min + follow-ups.*

---

## 1. Setup (≈5 min)
**Clarify:** "Is this a launched product I'm measuring ongoing, and is it open to free and paid users? I'll assume yes to both."

**Assumptions** (I'll use each one):
1. Free and paid users both have it, and free users have limits.
2. Search competes directly with Google for the same queries.
3. Each search costs more compute than a normal chat reply.

**Safety, up front:** "Search puts real-world facts in front of a lot of people. That means three risks. It can state something wrong with a citation that makes it look sourced. It can serve stale information on things that change. And it can surface harmful content on crisis queries. That shapes every metric I pick."

**Why it exists:** "Today you search, get ten ranked links, open five tabs, and stitch the answer together in your head. By the third site you've forgotten what you were looking for. ChatGPT Search does the stitching: you ask, you get one answer with its sources, and you can ask a follow-up."

**Why now:** "The models can already answer well. The gap was that they didn't know what happened today. Search closes it."

**What OpenAI gets** (I'll come back to these at the end):
- **Daily habit:** search is the most frequent thing people do online, so it brings people to ChatGPT every day.
- **Switching cost:** every search gives ChatGPT more context about the person, which makes switching harder.
- **Upgrades:** heavy searchers hit the free limits and upgrade to Go or Pro.

*(Those are company benefits. The user benefit is separate: no stitching, no five tabs.)*

## 2. Moment + correctness (≈1 min)
"Success is when someone needs current information, comes to ChatGPT first, gets an answer they can act on, and **doesn't open five tabs or go back to Google to check it.** Their mood changes when they read it and think 'that's it, I'm done.'

I count it only when the answer was right: **the facts match the sources it cites, the information is current, and they didn't re-ask or need to look elsewhere.** Thumbs up is too rare a signal to rely on. A follow-up that goes deeper counts as success. A follow-up that restates the same question counts as a miss."

**How I'd measure "didn't need to look elsewhere":** "I can't see where people go after ChatGPT, and I shouldn't track them without consent. So my everyday signal is re-asks and leaving without using the answer (no follow-up, copy or source click). I'd check those against a one-question survey on a small sample (\"Did you need to look anywhere else?\") and an opt-in panel of users who agree to share their browsing, so I know the signals really mean 'had to look elsewhere.'"

## 3. Ways to see success → North Star (≈6 min)
"There are four ways to see success: reach, value, habit and business. I'll go through each, then pick."

| Way | What it asks | Search metrics | Drawback as the goal |
|---|---|---|---|
| **Reach** | Are people using it? | Weekly people who search at least once · queries per person · drop-off after the first answer | Goes up even when the answers are bad |
| **Value** | Does the moment happen, done right? | % of queries answered with no re-ask and no need to look elsewhere · deeper follow-ups vs. restated questions · source clicks that confirm the answer | Harder to measure, because correctness needs evals |
| **Habit** | Do they come back? | Week-3–4 return (past the novelty) · searches moving from easy topics to ones that matter (health, money, plans) · *warning:* time spent, because long sessions mean people are hunting | Lags by weeks |
| **Business** | Does it pay off for OpenAI? | Free → Go/Pro upgrades from search users · churn · cost per successful answer vs. revenue per user · search users vs. similar non-users on retention | Too slow and driven by pricing, so the team can't steer by it |

"Reach can rise even when answers are bad. Habit and business come too late to steer by. Value is the one the team controls, and it leads to the other two."

**North Star:** "**Weekly people who get a correct, sourced answer without needing to look elsewhere.** **Pair:** successful answers per person. I count people, not queries, because OpenAI wants breadth and charges per user."

## 4. Protect (≈4 min)
**Counter-metric:** "Some regular chat will move into search, and that's expected. It's fine as long as **total weekly queries per person across ChatGPT** holds or rises. If that total drops, search is replacing chat, not adding to it."

**Guardrails, sorted by how much each mistake costs:**

| Cost | For Search | Bar |
|---|---|---|
| **Dangerous** | Harmful answers on self-harm or crisis queries · wrong facts on health or money topics | **Zero, by design.** Show crisis resources right away. Don't contact authorities, because that breaks privacy and stops people asking for help. |
| **Damaging** | Made-up or mismatched citations · stale answers on time-sensitive queries · ads changing which answer appears | **Below [X] per 1,000 answers.** Ads: never. |
| **Cost & speed** (compute) | Slow answers · cost per answer | **Latency close to Google's · cost per successful answer under [$Y]** |
| **Annoying** | Too long · too many sources listed | **Fine. Tune over time.** |

**Check: one guardrail from each group:**
- **Safety:** crisis queries · harmful content
- **Integrity:** citations match the claim · ads labeled and never shaping the answer · fair treatment of publishers
- **Privacy:** search history not exposed · no personal data surfaced about private people
- **Cost & speed:** latency · cost per successful answer

**The other side:** "Publishers are where the answers come from. I track **clicks we send to publishers per 1,000 answers**. If that falls, publishers block us and the answers get worse."

**Evals:** "Every model change runs on real logged queries, including fresh-news queries and red-team crisis queries. It ships only if no bar gets worse."

## 5. The call (last 60 sec)
"At the quarter, I'd look at the North Star next to citation accuracy and publisher clicks. If successful answers grow and the bars hold, I'd push into higher-stakes topics like health and money, with stricter bars. If many people try search but few get a done-in-one answer, it's a quality problem, and I'd fix that before growing. And I'd **hold** on any crisis-query failure, or if the North Star rises while citation errors rise too, because that means we're growing on answers people can't trust. That closes the loop on habit, switching cost and upgrades: they only follow if the answer is right."

---

## Interviewer follow-ups

**The pattern for any "your number went up, but something got worse" follow-up:** say what's really at stake → check one thing → make the call for both possible results → add a guardrail with a bar.
**The pattern for any "is it causal?" follow-up:** name the likely bias → compare like with like → run a random test → say what to tell people now.

### Follow-up 1: "North Star up 40%, but publisher traffic is down and big publishers threaten to block your crawler. What do you do?"
> "Publishers are the other side of this product. Our answers are only as good as the sources we can read. So a rising North Star with falling publisher traffic worries me. We may be winning now while losing the sources we'll need later.
>
> First, I'd check whether it's hurting users. I'd compare answer quality on queries that rely on publishers who blocked us against queries that rely on publishers who didn't.
>
> **If quality is lower**, I'd act this quarter. I'd make sources more visible and easier to click so we send more traffic back. I'd also open licensing or revenue-share talks with the top publishers in the topics where quality dropped.
> **If quality holds** because other sources cover the gap, I wouldn't overpay for deals now. I'd keep watching, because more publishers could block us.
>
> The North Star stays the same. But I'd add a guardrail next to it: **clicks we send to publishers per 1,000 answers**, with the bar at no lower than at launch."

### Follow-up 2: "Leadership wants ads in Search answers for shopping queries. You own quality. How do you decide, and what do you measure?"
> "For search, trust is the product. If people think an answer was bought, they go back to Google for anything that matters. So I'd say yes, with three rules set before launch:
> 1. **The ad never changes the answer.** We write the answer first, without knowing who's paying. The ad sits beside it, clearly labeled.
> 2. **No ads on sensitive topics:** health, money decisions, kids, or anyone in crisis.
> 3. **Only on shopping queries** where the person is already looking to buy.
>
> **Who sees them:** a small random share of shopping queries, with a group that sees no ads. I wouldn't start with loyal users, because they have the most trust to lose.
>
> **Measure each side:**
> - **Users:** the North Star on shopping queries, ads vs. no ads. Also how often people re-ask or need to look elsewhere, plus a survey question: 'Did this answer feel sponsored?' The bar is no worse than the no-ad group, within [X]%.
> - **Advertisers:** sales that happened *because* of the ad, measured against the no-ad group. Not clicks.
> - **Business:** revenue per 1,000 shopping queries.
>
> **The call:** if the user numbers hold and advertisers see real extra sales, I'd expand slowly. The number that decides it is **total weekly searches per person across all topics**, ads group vs. no-ad group. If people who see ads start searching less on non-shopping topics, trust is leaking. I'd pull back even if the revenue looks good."

### Follow-up 3: "Search users keep using ChatGPT 25% longer than non-users. Your VP wants it in the board deck as proof search drives retention. Agree?"
> "Not yet. It's a correlation. The people who try a new feature first are usually our most engaged users. They'd probably have stayed longer anyway.
>
> I'd check it three ways, cheapest first:
> 1. **Like with like:** compare search users with non-users who had the same usage before search, the same plan and the same tenure. If 25% shrinks to 3%, most of the gap was who they were.
> 2. **Same person, before and after:** did usage go up after their first search, compared with similar people who hadn't started yet?
> 3. **A random test:** use the staged rollout or a holdout group if we have one. If we don't, randomly prompt some users to try search and compare them with users who weren't prompted.
>
> This week I'd tell the VP: 'Say *search users stay 25% longer*, not *search drives retention*. We'll have the like-for-like number in two weeks.' Board numbers get repeated, and a wrong one costs credibility."

---

## What you did on your own vs. what needed coaching
| On your own | Needed coaching |
|---|---|
| Stitching links across five tabs as the pain · real-time info as the gap | Success sentence before metrics · North Star derived from it, with a pair |
| Deeper follow-up vs. restated question · week-3–4 novelty test | "Trusted" = correct and sourced, not thumbs up |
| Cost per successful query vs. revenue per user | Search-specific guardrails: citations, freshness, publishers, ads not shaping answers |
| Value is the metric the team controls | Counter-metric with a deciding number · crisis = resources, not authorities |
| Trust vs. monetization named · correlation vs. causation named | Follow-ups: a check → a call for both possible results → the deciding number |
