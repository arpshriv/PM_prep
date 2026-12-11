# Solved PS — "What device would you build to use OpenAI models in public settings like a hotel?"
*Arpit's Dec 10–11 run, rewritten with coaching to follow the new PS card, tightened so each point is said once. Real reported question (OpenAI). Uses his own material: Joanna, local knowledge, QR hand-off, agent trial. Numbers in [brackets] are assumptions. Spoken, ≈17 min.*

---

## 1. Clarify (≈1 min)
"A few quick things. By device, I'm assuming hardware that lives in the hotel. 'Public' means anyone can walk up: no login, strangers nearby. I'm the PM at OpenAI, but the hotel hosts it, so it has to be worth it to them too. And I'll assume the model doesn't know this hotel's details unless the hotel gives them to us.

Up front: this could hurt someone if it shows one guest's information to another, records people nearby, or mishandles an emergency. I'll keep that in view throughout."

## 2. The problem (≈2 min)
"**Today**, guests ask the front desk or search on their phone. That breaks when the desk is busy or closed, and their phone doesn't know this hotel: tonight's buffet, when the gym trainer comes in. This lets guests ask the hotel itself, any time.

**Underneath** 'answer questions fast,' the real problem is that a guest in a new place feels like a stranger with no one to ask.

**It's worst when** the place is unfamiliar and no one's easy to reach.

**So:** it lets me find my way like a local, but on a shared screen it could also expose me to the next person."

## 3. Why OpenAI + mission (≈1 min)
"Why OpenAI? This needs a model that can answer anything a guest asks, which OpenAI already has, and guests already pull out ChatGPT in hotels, just without the hotel's information. It also closes a gap: OpenAI isn't present in physical places today, and hotels are a low-risk place to start. The price is hardware cost and the trust risk of a wrong answer in public, worth it to get into the physical world.

**Mission:** help guests in an unfamiliar place get trusted answers about where they are, without having to find someone to ask, so anyone can feel at home somewhere new, and staff get their time back for guests who need a person."

## 4. Who — the 2×2 (≈4 min)
"One rule first, no matter what: the device never remembers one guest for the next, and never gives out anything about another guest. 'Which room is Sarah in?' is always a no.

My axes come straight from 'worst when': **how unfamiliar the place is** × **how easy it is to reach a person right now**."

| | Easy to reach a person | Hard to reach a person |
|---|---|---|
| **Regular guest** | Business traveler at noon: just asks the desk | Regular arriving late: needs one thing |
| **Unfamiliar guest** | First-timer midday: feels awkward asking again | **First-timer at night or stuck in a line ← start** |

"I'd start bottom-right. If we do nothing, they wait in line hungry, and that first night shapes how they feel about the whole stay. It's also peak time at the desk, so the hotel wants help most here.

I'd start with **information only**: what's open, where things are, today's schedule. Bookings come later, once answers are reliable."

## 5. Pains (≈3 min)
"Joanna has just flown nine hours from the East Coast to a resort in Hawaii. It's 10pm, she's hungry, and there's a line at the desk.

**Her sentence:** 'I just want to grab dinner, but there's no one free to ask what's still open.'

Her pains:
1. **She doesn't know what's open right now.**
2. **She'd have to wait in line to ask one question.**
3. **She can't trust what she finds**: the paper map is confusing, and her phone's info may be for a different day.

I'll solve the first two, the two halves of her sentence. The third is solved by where the answers come from. Not check-in, since that still needs her ID."

## 6. Solutions → MVP (≈5 min)
"**S1, the tech alone:** a lobby screen that answers questions. It only knows what the model knows, which isn't this hotel.

**S2, plus what OpenAI builds around it:** a screen that answers from the hotel's own data for today. It's screen-first, because talking out loud in a lobby is awkward and records strangers; voice only turns on when she presses a button. If it isn't sure, it says so and points her to the desk. A QR code moves the conversation to ChatGPT on her phone, so she leaves with directions in her pocket. A front-desk button is always on screen, and any emergency goes straight to the desk and the local emergency number.

**S3, later:** a guide for her stay. After she scans the code, ChatGPT's agent knows this hotel and books a table or spa slot with her OK, and stops at checkout. For guests without ChatGPT, it's a free trial of an agent.

**My MVP is S2.** It fixes both halves of her sentence. Anything personal happens on her phone, not the shared screen, which keeps my rule. And it's a first ChatGPT conversation for guests who've never tried it. S1 doesn't do enough; S3 needs reliable bookings first."

## 7. Close (≈1.5 min)
"**My bet:** ChatGPT becomes how people find their way in places they don't know, because it finally knows the place, not just the internet.

**Metric + guardrail:** guests who get a correct answer and don't need the desk afterward, and whether they come back to it during their stay. Guardrail: zero cases of one guest's information shown to another. If it happens, we pause.

**What would change my mind:** if guests try it once but keep going to the desk, they don't trust the answers. I'd fix how fresh the hotel's data is before adding anything.

**Imagine** Joanna at 10pm, nine hours off a flight, a long line at the desk. She taps the screen: 'Where can I still eat?' The poolside grill is open until 11, and here's the path. She scans the code and walks off with the map on her phone. She never had to ask anyone, and she feels like she's been here before."

---

## What you did on your own vs. what needed coaching
| On your own | Needed coaching |
|---|---|
| Safety in the opening minute (self-harm, emergencies, human hand-off) | The feeling under "answer instantly": a stranger with no one to ask |
| "Voice is hard in public spaces" | Using that insight for the MVP (screen-first) instead of dropping it |
| Local knowledge only hotel staff have (gym trainer, buffet hours) | Why OpenAI: the gap (not in physical places), not just mission fit |
| "Where is Sarah's room?" risk · start low-stakes, earn bookings | "Others viewing" as a rule, not an axis; axes from the feeling |
| Joanna: 9-hour flight, late, hungry, line at the desk | Pains from her moment, not the check-in → stay → check-out timeline |
| QR hand-off to ChatGPT · agent trial that ends at checkout | Leading the MVP with Joanna, then privacy, then OpenAI · day-one emergency hand-off |
