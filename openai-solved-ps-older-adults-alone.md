# Solved PS — "Design an AI product that helps older adults who live alone."
*Arpit's Dec 12 runs (two attempts), rebuilt with coaching to follow the PS card. Each point is said once, and nothing before the solutions assumes the solution. Uses his own material: the cycle of life, "that one call," loneliness + dignity, the parties map, the stakes axis, Steph, the spouse-voice idea, the family agent, kids' calendar privacy, the birthday Imagine. Numbers in [brackets] are assumptions. Spoken, ≈17 min.*

> **Check before solutions:** would this line still be true if you picked a different solution? If not, it belongs in solutions.

---

## 1. Clarify (≈1 min)
"It could be hardware or software, so I'll keep it open. By 'live alone' I mean on their own: widowed, divorced, or never married. I'm the PM at OpenAI.

Two risks shape everything. Lonely people are easy targets for scams. And an AI that keeps someone company could end up replacing the people in their life instead of bringing them closer."

## 2. The problem (≈2 min)
"**Today**, it's a cycle of life. Kids leave for college and work, settle in other cities, and then a partner passes. The family is still there, but far away: Thanksgiving, maybe once every few years. They scroll Facebook to see the grandkids' recital, so they're watching their family's life from outside.

**What's new:** AI can now hold a natural spoken conversation, remember a person over time, and act for them. So help no longer has to wait for someone to be free.

**Underneath** loneliness is dignity: *'My kids are busy. I don't want to be a burden, so I just wait for that one call.'* For many of them, that call is what they wait for all day.

**It's worst when** the family is far away and busy, **and** nothing urgent is happening, so there's no reason to call.

**So:** at its best, this brings the family back into their day. At its worst, it gives them an AI instead of people. And if millions of families use it, kids may feel 'Dad's covered' and call less."

## 3. Why OpenAI + mission (≈1 min)
"OpenAI wants ChatGPT in every part of people's lives, not just work. Today ChatGPT is a tool one person uses for tasks. It isn't part of people's relationships yet, and that's where Meta and Apple are strong: Steph watches his grandkids on Facebook.

It's buildable now: natural voice and memory already exist, and voice removes the screen barrier for older adults. And their adult kids already use ChatGPT every day, so trust can travel through them.

The price is trust: failing a lonely person is a bad headline, so we start where the stakes are low. The assumption I'm least sure of is whether families want AI involved in something this personal. If they don't, this isn't the right place for OpenAI to start.

**Mission:** help older adults living alone feel part of their family's everyday life, without having to ask."

## 4. Who — the 2×2 (≈3 min)
"One rule first, no matter what: **it brings people to them, it never stands in for people.** Success is counted in time with family, not time with the AI.

Three parties matter: the older adult, their kids, and the care system. I'm building for the older adult, but the kids matter too: anything that adds work for them won't last. Mobility and illness are about physical care, which I'd add later because the risks are higher. Tech skills I'll design around: nobody has to open an app.

My axes come from 'worst when': **how close they are to family** × **what's at stake**."

| | Low stakes (everyday) | High stakes (falls, illness) |
|---|---|---|
| **In regular touch** | Calls already happen, wants more | Family watching out, needs alerts |
| **Far away and busy** | **Watching family from outside ← start** | Alone in a crisis, needs real people fast |

"I'd start bottom-left. If we do nothing, loneliness spreads into eating, health and going out. The top-left needs us least: they already talk. By 'far away' I mean distance and busy lives, not a falling-out. An estranged family is a different problem, and not one this should try to fix. I'd skip high stakes for now: when a life is at risk, I don't want a model to be the one responding."

## 5. Pains (≈2.5 min)
"Steph is 72. His wife passed last year. His kids live in other cities. He stays in the house they grew up in, because it holds the memories.

**His sentence:** 'I want to be part of my family's life, but I don't want to bother them, so I just wait.'

1. **He misses the moments.** He sees Sarah's recital on Instagram a week later.
2. **He won't ask to be included,** because he doesn't want to be a burden.
3. **Even when he's there, he's not seen.** On a group call he's a face nobody talks to.
4. Heavy groceries and broken appliances are real, but they're about tasks, not loneliness, so I'll set them aside.

I'll solve 1 and 2, the two halves of his sentence, and keep 3 in mind."

## 6. Solutions → MVP (≈5 min)
"**S1: recreate his wife's voice from old recordings so he can talk to her.** It fails my rule. It stands in for a person, it can get in the way of grieving, and she can't consent. I wouldn't build it.

**S2: a family agent.** Today every AI works for one person; this one works across a family. His daughter's ChatGPT knows Sarah's recital is tonight and asks, 'Share this with Dad?' She taps yes. At 6:50 Steph's phone rings like a normal call: 'Sarah's on in ten minutes. Want to watch?' And it's two-way: Sarah's family sees him too, so he's not just watching, he's there.
- **No app for Steph.** It rings him, and he talks.
- **Kids approve each moment in one tap.** Calendars only, nothing shared by default.
- **It never pretends to be family,** and it never asks him for money or passwords.

**S3: S2 plus a family space.** Grandkids leave voice notes for Grandpa anytime, and he replies by talking.

**My MVP is S2.** S1 replaces a person. S3 only works once S2 does. S2 brings real people into his day without him leaving home or asking. For Steph, it means being in the moment and being seen. For OpenAI, it's a first step into family life, where Meta is strong today. If it's unsure whether to share something, it asks the kid first."

## 7. Close (≈1.5 min)
"**My bet** is that older adults feel less alone when family comes to them, not when an AI keeps them company.

**Metric:** weekly live moments where Steph and his family see each other. **Guardrail:** his time with the AI shouldn't grow while his time with family stays flat. If it does, we're replacing people.

**What would change my mind:** if kids stop approving moments after the first month, sharing is too much work for them, and I'd test letting Steph ask the agent himself.

**Imagine** Steph on a Saturday. His phone rings: 'Sarah's about to cut her cake. Want to see?' There she is, four years old, frosting on her face. She leans into the camera: 'Grandpa, did you see?' He says yes, out loud, and she hears him. He didn't have to ask to be there."

---

## What you did on your own vs. what needed coaching
| On your own | Needed coaching |
|---|---|
| Cycle of life · "that one call is all they wait for" · watching family on Facebook | Safety in the first minute, turned into one rule that rejects the spouse voice |
| Loneliness + dignity (attempt 1) | Dignity back in the crux, in his words · best/worst + "what if millions use it" |
| Parties map · several ways to split · skip high stakes | Axes from the crux, not who they are · design around tech skills instead of picking tech-savvy |
| Steph · five pains · pain pick matches MVP (attempt 2) | Why OpenAI: relationships gap vs. Meta/Apple, no "1%" · mission about family, not "engaging" |
| Spouse voice, family agent, calendar privacy, Seth's permission | Nothing before solutions assumes the solution · two-way moment · bet + metric + what would change my mind |
| Imagine with only the MVP (attempt 2) | Imagine ends on Steph being heard |
