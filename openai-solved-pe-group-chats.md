# Solved PE — PRACTICE: "ChatGPT launched group chats, where several people can chat together with ChatGPT in the same conversation. How would you define success metrics?"
*Drill Dec 18 (Arpit: purpose, success sentence, four-layer metrics, North Star, 3 follow-ups); reviewed with Nancy's metrics method; model answer written after. Spoken, ≈12 min.*

---

## 1. Clarify (≈1 min)
"Group chats let several people talk together with ChatGPT in one conversation. ChatGPT reads the room and answers when it's useful. Since it's launched, I'll define success for how it's doing now, not launch readiness. Is that right?

I'll assume friends and family planning everyday things, like trips, dinners and gifts, since that's the consumer use. I'll assume it's open to free users too, because that matters for growth. **And one harm up front:** in a group, my private context from my memory and my chats must never leak to other people."

## 2. Why it exists (≈2 min)
**For people:** "Today ChatGPT makes one person smarter, but group decisions still happen the old way. Someone asks ChatGPT, screenshots the answer into WhatsApp, and three people say 'what about…', so it goes back and forth. The AI helps one person, then drops out exactly where the hard part is: getting five people with different budgets, dates and tastes to agree.

This is a **collaboration tool, not an efficiency tool**. It doesn't save one person time. It helps a group get to a decision together."

**For OpenAI** (kept separate; I'll come back to these):
- **Growth.** Every group chat brings people in. Friends invite friends, including some who've never used ChatGPT. That's a way to grow that solo chat doesn't have.
- **Stickier use.** Once a group's plans live here, they come back here for the next plan. That makes ChatGPT harder to leave.

## 3. Where it's used + the magic moment (≈1 min)
"Where are people when they use this? On their phones, at different times, each half paying attention. So it has to work for people who jump in and out.

The mood shifts when the group stops going in circles. ChatGPT pulls everyone's constraints together and offers a plan, and people say 'works for me.' No one person had to herd everyone.

**Success in one sentence:** groups reach plans everyone can live with, faster and with less back-and-forth, and come back to plan the next thing."

## 4. What counts (≈1 min)
I only count a plan as agreed when:
- **enough people took part:** at least [40]% of members posted, so one loud person deciding doesn't count;
- **people said yes**, through a thumbs-up or a reply like 'I'm in' or 'works for me';
- **it held:** nobody said 'this doesn't work for me' within [3] days.

If someone's circumstances changed, I don't count that against us. If the plan broke because ChatGPT got a fact wrong, like a hotel that's actually full, it counts as a failure.

## 5. Metrics in four layers (≈3 min)
**Is it happening?**
- **Participation:** weekly people who post in a group chat with at least one other person. Base: weekly ChatGPT users.
- **Volume:** average active group chats per weekly group-chat user.

**Is it happening well?** (the magic moment)
- **Agreed-plan rate:** % of active groups that reach an agreed plan by the rule above. Base: groups with at least 2 people posting that week.
- **Rounds to agreement:** median number of ChatGPT revisions before the plan is agreed. Fewer means ChatGPT understood everyone's constraints sooner.
- **Negative signals:**
  - % of agreed plans reopened within 3 days because ChatGPT got a fact wrong;
  - % of groups where someone mutes ChatGPT.

**Does it feed itself?**
- **Invite growth:** new people joining a group chat per week, and the share of them who are new to ChatGPT.
- **Spread:** % of people who joined someone else's group and then start their own within [30] days.
- **Return:** % of groups that reach a plan and come back with a new plan within [30] days.

**What does OpenAI get?** (closes the two goals)
- **Growth:** new ChatGPT users who came through a group invite and are still active 4 weeks later.
- **Stickiness:** compare group-chat users with similar users who don't use groups, matched on how much they used ChatGPT before. Look at 8-week retention and free-to-paid upgrades.

## 6. The North Star (≈2 min)
"**Weekly people who were in at least one group that reached an agreed plan**, using the rule I gave: enough people took part, they said yes, and it held. **Paired with agreed plans per active group.**"

- **Why people, not groups:** OpenAI serves everyone and earns per person. And a collaboration product needs breadth first: more people getting value matters more than a few busy groups. I count each person once a week, however many groups they're in, so there's no double counting.
- **Why not groups created or messages:** most groups go quiet, and a group arguing in circles sends *more* messages. Messages rise in exactly the bad version.
- **Why not upgrades:** too slow to steer by. That's my month-3 check.

"And I'd set expectations: far fewer people use group chats than solo chat, and that's normal. I'd judge growth on its own curve."

## 7. Counter-metric with its rule (≈1 min)
"Some planning will move out of people's solo chats into groups, so solo chat may dip. That's fine **if each member's total ChatGPT use holds or rises.** If solo chat drops and total use drops too, groups are replacing ChatGPT, not growing it."

## 8. Guardrails (≈1 min)
- **Privacy, zero:** confirmed cases where something from a member's private memory or chats appeared in a group, per 10,000 group replies. Found through reports plus a sample audit.
- **Wrong facts that break plans:** % of agreed plans reopened because a fact ChatGPT gave was wrong (price, availability, opening hours). Bar: under [X]%.
- **Talks too much:** % of groups where a member mutes ChatGPT within 7 days. Base: new groups that week.
- **Safety:** reports of harassment or bullying per 1,000 groups, especially with minors present.

## 9. Close (≈30 sec)
"So: success is people reaching plans together that hold. The North Star is people in groups that got there. And it pays off for OpenAI if invites bring in new users who stay, and group users come back and upgrade more than similar people who don't use groups."

---

## Lessons from this drill
- **Strong already:** purpose-first story (solo AI stops where group work begins); the quality rules in what counts (≥40% participation, "didn't work for me," no penalty for changed circumstances); a product-specific failure (a wrong fact reopens the whole plan); comparing users with non-users.
- **Say OpenAI's goals up front.** Growth through invites is the biggest business reason, and it was missing until the end.
- **Count people, not groups, first time.** Breadth + earns per person; count each person once a week to avoid double counting.
- **Always add a counter-metric with its rule**, plus the risk only this product has. Here that's private context leaking into the group.
- **Check the prompt's context:** "correct answer" fits work questions, not "where should we eat Friday."
