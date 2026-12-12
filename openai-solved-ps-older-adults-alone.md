# Solved PS — "Design an AI product that helps older adults who live alone."
*Arpit's Dec 12 run, rewritten with coaching to follow the PS card. Each point is said once. Uses his own material: why they live alone, loneliness + dignity, the stakes axis, Steph, the shared family agent, kids' calendar privacy. Numbers in [brackets] are assumptions. Spoken, ≈17 min.*

---

## 1. Clarify (≈1 min)
"A few quick things. I'm the PM at OpenAI. It could be hardware or software, and I'll keep that open for now. I'm assuming many of these users aren't comfortable with apps, so whatever we build has to work with no learning curve.

Up front, two risks shape everything. People who are lonely are easy targets for scams. And an AI that keeps someone company could end up replacing the people in their life instead of bringing them closer. I'll keep both in view. Let me know if any of that is off."

## 2. The problem (≈2 min)
"**Today**, kids grow up and move to other cities for work. Parents see them at Thanksgiving, maybe once a year. Help for an older adult today means a person: a visit, a call, paid help. All of it is scarce, and it breaks when everyone is busy. **What's new:** AI can be there all day, remember what matters to them, and connect them with the people they love.

**Underneath** 'help them with daily life,' the real problem is that they feel alone, and their dignity stops them from asking for help. In their words: *'My kids are busy. I don't want to be a burden, so I just wait for them to call.'*

**It's worst when** they've drifted away from family **and** nothing urgent is happening, so there's no reason for anyone to call.

**So:** at its best, this makes them feel part of their family's life again. At its worst, the AI becomes their only company, and the family calls even less because 'Dad has the AI.'"

## 3. Why OpenAI + mission (≈1 min)
"Why OpenAI? This needs voice and memory, which OpenAI already has. And the people who'd set it up, their adult kids, already use ChatGPT every day, so the kids are the way in. It also closes a gap: ChatGPT works for one person at a time today, and this is a low-risk place to learn how one agent works across a family. The price is trust: if this fails a lonely person, it's a bad headline, so we start where the stakes are low.

**Mission:** help older adults living alone feel part of their family's everyday life, without having to ask, so no one ages alone."

## 4. Who — the 2×2 (≈3 min)
"One rule first, no matter what: **this AI's job is to bring people back to them, not to stand in for people.** We count success in time with real people, not time talking to the AI.

My axes come straight from 'worst when': **how connected they still are to family** × **what's at stake.**"

| | Low stakes (everyday life) | High stakes (falls, illness, emergencies) |
|---|---|---|
| **Still close to family** | Regular calls, just wants more of it | Family already watching out, needs alerts |
| **Drifted apart** | **Lonely, healthy, nothing pulling family in ← start** | Alone in a crisis, needs real people fast |

"I'd start bottom-left: drifted apart, low stakes. If we do nothing, loneliness spreads into everything else: eating, health, going out. It's the root, not one symptom.

I'd **skip high stakes for now.** When a life is at risk, I don't trust a model to be the one who responds. That needs people and emergency services, and we can add it once reliability is proven."

## 5. Pains (≈3 min)
"Steph is 72. His wife passed last year. His kids live in other cities with kids of their own. He stays in the house they grew up in because it holds the memories, and he won't move to a senior center.

**His sentence:** 'I want to be part of my family's life, but I don't want to bother them, so I just wait.'

His pains:
1. **He's left out of everyday family moments.** He hears about the recital a week later.
2. **He won't ask to be included,** because he doesn't want to be a burden.
3. **When they do call, it's two minutes,** with nothing specific to talk about.

I'll solve the first two, the two halves of his sentence. The third gets better on its own once he's part of the moments. I'm leaving out making new friends nearby for now: it matters, but it needs him to go out, which he finds hard."

## 6. Solutions → MVP (≈5 min)
"**S1, small:** a daily voice check-in that asks how he's doing and plans his day. It fills the day, but doesn't bring family any closer.

**S2, medium:** a matcher for neighbors and activities, like coffee with someone four houses down. It adds people, but it needs him to go out. Strangers also bring scam risk, so it would need verified identities, public places first, and never anything about money.

**S3, ambitious: a family agent.** Today every AI works for one person. This one sits across a family. His daughter's ChatGPT already knows Sarah's recital is tonight. It asks her, 'Want to share this with your dad?' She taps yes, and Steph's phone rings like a normal call: 'Sarah's recital is at 7. Want to watch live?' He just says yes.
- **No app for Steph.** It rings him, or he talks to it.
- **The kids choose what's shared.** Nothing is shared by default.
- **It never pretends to be family,** and it never asks him for money or passwords.

**My MVP is S3.** S1 fills his day but doesn't bring family closer. S2 adds people, but needs him to go out. S3 brings his family into his day without him leaving home or asking. For Steph, it means being included. For OpenAI, it means learning how one agent works across a family, sold through people who already pay. If it's unsure whether something should be shared, it asks the kid first. S2 comes next, for the weeks when family moments are thin."

## 7. Close (≈1.5 min)
"**My bet** is that older adults feel less alone when family comes to them, not when an AI keeps them company.

**Metric + guardrail:** weekly real moments shared between him and family: a live event watched, a call that came from a shared moment. Guardrail: time talking to the AI shouldn't keep growing while time with family stays flat. If it does, we're replacing people, and I'd change the design.

**What would change my mind:** if kids stop sharing after the first month, the work on their side is too much, and I'd start with S2 instead.

**Imagine** Steph's phone ringing on a Tuesday morning. 'Sarah's recital is tonight. Want to watch live?' At 7pm he's in his armchair watching her dance. Afterwards she waves at the camera: 'Did you see me, Grandpa?' He never had to ask."

---

## What you did on your own vs. what needed coaching
| On your own | Needed coaching |
|---|---|
| Why they live alone (kids move for work, visits once a year) | Safety specific to this prompt: scams, AI replacing people |
| Crux: loneliness + dignity stops them asking | Crux in his own words + best/worst from the same idea |
| Stakes axis; skip high stakes because models aren't reliable enough | Axis from the crux (connected to family), not healthy/disability |
| Steph: wife passed, family home | Why OpenAI = kids are the way in + family-agent gap; mission about family, not "smooth" |
| Shared family agent, solo AI → family AI | Pains re-picked to match the MVP (left out + won't ask) |
| Kids won't share their whole calendar | No app for Steph · Imagine shows only the MVP · bet + metric + what would change my mind |
