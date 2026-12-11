# Solved PS — "What device would you build to use OpenAI models in public settings like a hotel?"
*Arpit's Dec 10–11 run, rewritten with coaching to follow the new PS card. Real reported question (OpenAI). Uses his own material: Joanna, local knowledge, QR hand-off, agent trial. Numbers in [brackets] are assumptions. Spoken, ≈20 min.*

---

## 1. Clarify (≈1 min)
"A few quick things before I start. By device, I'm assuming physical hardware that lives in the hotel, not an app. 'Public' means anyone can walk up to it: no login, and strangers nearby. I'm the PM at OpenAI, but the hotel hosts it, so it has to be worth it to them too. And I'll assume the model is good at general questions but doesn't know this hotel's details unless the hotel gives them to us.

And up front: this could hurt someone if it shows one guest's information to the next person, records people nearby who never agreed, or mishandles an emergency. I'll keep that in view the whole way."

## 2. The problem (≈3 min)
"Let me start with the problem.

**Today + what's new:** Today, guests ask the front desk or search on their phone. That breaks at night, in a long check-in line, or when Google doesn't know tonight's buffet hours or when the gym trainer comes in. Only someone who works here knows those things. This lets guests ask the hotel itself, any time, for the first time.

**The feeling:** Underneath 'answer questions fast,' the real problem is that a guest in a new place feels like a stranger with no one to ask.

**Worst when:** It's worst when two things meet: the place is unfamiliar, and no one's easy to reach. Late at night, a long line, or a language they don't speak.

**Best + worst:** It lets me find my way like a local, but the same thing on a shared screen could tell anyone about me or other guests."

## 3. Why OpenAI + why now + mission (≈2 min)
"Why should OpenAI build this, and not just any company?

This needs a model that can answer anything a guest asks, which OpenAI already has, and people already plan trips in ChatGPT. It closes a gap: today OpenAI isn't in physical places, since it lives on phones and laptops it doesn't own. A hotel is a safe first step, because the questions are low-risk and the facts come from the hotel, so we can check them. If it works, the same device goes to airports, hospitals and stores, and it brings deals with whole hotel chains. Why now: voice and vision are real-time, and guests already pull out ChatGPT in hotels, just without the hotel's information.

The price is hardware cost and trust risk, since a wrong answer in public is very visible. It's worth it because it's OpenAI's first presence in physical places.

**Mission:** help guests in an unfamiliar place get trusted answers about where they are, without having to find someone to ask, so anyone can feel at home somewhere new. Staff get their time back for the guests who need a person."

## 4. Who — the 2×2 (≈4 min)
"First, one rule I'd hold no matter what: the device never remembers one guest for the next, and it never gives out anything about another guest. If someone asks 'which room is Sarah in?', the answer is no, every time. That's a line, not a segment.

For segments, I'll go back to the problem: it's worst when the place is unfamiliar and no one's easy to reach. So my axes are **how unfamiliar the place is** (first time vs. a regular) and **how easy it is to reach a person right now** (a staffed lobby at noon vs. 1am or a long line)."

| | Easy to reach a person | Hard to reach a person |
|---|---|---|
| **Regular guest** | Business traveler at noon: just asks the desk | Regular arriving late: mostly knows the place, needs one thing |
| **Unfamiliar guest** | First-timer midday: can ask, but feels awkward asking again | **First-timer at night or stuck in a line: on their own ← start** |

"I'd start bottom-right. If we do nothing, they wait in line hungry, or eat from a vending machine, and that first night shapes how they feel about the whole stay. It's where the stranger feeling is strongest, and where the hotel most wants help, since it's peak time at the desk.

Within that box, I'd start with **information only**: what's open, where things are, today's schedule. Bookings come next, once answers are reliable. Anything that moves money or shares personal details waits until it runs on the guest's own phone."

## 5. Pains (≈3 min)
"Let me make it concrete. Joanna has just flown nine hours from the East Coast to a resort in Hawaii. It's 10pm, she's hungry, and there's a line at the front desk. She's one example of anyone who's just arrived somewhere new and needs one quick thing.

**Her sentence:** 'I just want to grab dinner, but there's no one free to ask what's still open.'

Her pains in that moment:
1. **She doesn't know what's open right now.** The website hours might be for a different day.
2. **She'd have to stand in line to ask one simple question.**
3. **She can't trust what she finds.** The paper map is confusing, and her phone doesn't know tonight's buffet.

I'll solve the first two, the two halves of her sentence. The third gets solved by where the answers come from. I'm not solving check-in, since that still needs her ID.

One more thing from earlier: talking out loud in a lobby is awkward, and it records strangers. So the device can't be voice-first."

## 6. Solutions → MVP (≈6 min)
"Three options.

**S1, the tech alone:** a screen in the lobby that answers questions. It helps with not knowing, but only as well as the model knows this hotel, which isn't very well.

**S2, the tech plus what OpenAI builds around it:** a screen-first device that answers from the hotel's own data for today: restaurant hours, the event schedule, the map. Joanna taps or types, and voice only turns on when she presses a button. When she's done, a QR code moves the conversation to ChatGPT on her phone, so she walks away with directions in her pocket. A 'call the front desk' button is always on screen, and any emergency gets the front desk and the local emergency number, with no AI judgment in between. It fixes both halves of her sentence: she knows what's open, and she didn't have to wait for anyone.

**S3, bold and later:** a personal guide for her stay. Once she's scanned the code, ChatGPT's agent knows this hotel and can book a table or a spa slot with her OK. It ends when she checks out. For guests without ChatGPT, that's a free trial of what an agent can do.

**My MVP is S2.**
- **For Joanna:** a trusted answer in under a minute, without waiting in line.
- **For privacy:** anything personal happens on her phone, never on the shared screen, which keeps my rule.
- **For OpenAI:** a first ChatGPT conversation for guests who've never tried it, and a reason for existing users to open the app.

S1 doesn't do enough, and S3 needs bookings to be reliable first.

**Here's the moment:** she taps 'Where can I still eat?' The screen says the poolside grill is open until 11, shows the path from the lobby, and offers the code. She scans it and walks off. If it isn't sure, say the buffet schedule wasn't updated, it says so and points her to the desk. A wrong answer at 10pm is worse than no answer."

## 7. Close (≈1.5 min)
"**My bet:** ChatGPT becomes how people find their way in places they don't know, because it finally knows the place, not just the internet.

**Metric + guardrail:** guests who get a correct answer and don't need the desk afterward, and whether they use it again during their stay. My guardrail is zero cases of one guest's information showing to another. If that ever happens, we pause.

**What would change my mind:** if guests try it once but keep going to the desk, they don't trust the answers. I'd fix how fresh the hotel's data is before adding anything new.

**Imagine** Joanna at 10pm, nine hours off a flight, with a long line at the desk. Instead of waiting, she taps the screen: 'Where can I still eat?' The poolside grill is open until 11, and here's the path. She scans the code and walks off with the map on her phone. She never had to ask anyone, and she feels like she's been here before."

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
