# Solved PS — "Design a ChatGPT product for people who don't own a smartphone."
*Practice question (not a reported OpenAI question) — picked for a consumer interviewer from the ChatGPT phone / WhatsApp launch. Model answer, Dec 15. Follows the PS guide: 1 Clarify → 2 Problem → 3 Why OpenAI + mission → 4 Who (2×2) → 5 Pains → 6 Solutions → MVP → 7 Close. Spoken.*

---

## 1. Clarify
"Two assumptions. First, this is **software on the phone they already have**: a basic phone that only does calls and texts. A new device costs money these people don't have. Second, it has to work by **voice, in their own language**, because many can't read long texts comfortably.

Up front, the risks: people with less access to information may trust a confident voice more, and they have fewer ways to double-check it. And any well-known number gets copied by scammers. Both shape what I build."

## 2. Problem
**Dig first (out loud):**
"Why does anyone need a smartphone? Communication is the baseline. On top of that, a smartphone gives you **access to information and services**: prices, health, news, government schemes. So people without one aren't missing apps; they're missing access to knowledge.

Who are they? Two groups: people who **can't afford** a smartphone or data, and people who **choose not to** use one. The first group has far less access to anything else, so the pain is much bigger there.

How do they cope today? They ask someone: a neighbor, a shopkeeper, a son in the city. Or they go without."

**The five lines:**
1. **Today:** people with basic phones get information by asking whoever is nearby, and that person often isn't an expert, or has their own interest.
2. **What's new:** an expert you can *call* or *text*, in your own language, with no app and no data.
3. **The feeling:** *"I have to depend on someone else to know things, and sometimes they take advantage of that."*
4. **Hurts most when:** money or health is on the line **AND** there's no one trustworthy nearby to ask.
5. **Best use + biggest risk:** what you can know no longer depends on what phone you own, or a confident wrong answer reaches someone with no way to check it.

## 3. Why OpenAI
"OpenAI has strong real-time voice in many languages, and it has already put ChatGPT on a phone line, so the basics exist. The gap is that ChatGPT today is mostly built for smartphones and laptops.

The assumption I'm least sure of is whether people will trust a voice on the phone over a person they know. I'd test that first.

Mission: **help people with basic phones get trustworthy answers to the decisions that shape their lives, without being misled or charged for something they can't afford, so that the phone you own doesn't decide what you can know.**"

*(If asked about price: toll-free, paid for through telecom or government partners.)*

## 4. Who (2×2)
"I'll split on the two parts of 'hurts most when'. **What's at stake:** an everyday question, or money or health on the line. **Who's around:** someone I trust to ask, or no one I can trust.

| | Everyday question | Money or health on the line |
|---|---|---|
| **Someone I trust to ask** | Train times, asked of a son in the city | A sick child, with a nurse in the village |
| **No one I can trust** | A government form no one explains | **A farmer whose crop is failing, and the only advice comes from the shop selling pesticide** ← **START** |

I'll **start with the farmer.** The stakes are high, there's a clock, and the advice he gets today comes from someone with a conflict of interest. **Next** is health questions at night. That's even higher stakes, so it needs a proper handoff to a human before I open it up. **Last** are everyday questions, which people already manage.

People who *choose* not to own a smartphone are real, but they can afford other options, like a laptop. They're not first."

## 5. Pains
"One person: **Ramesh, 45, a small tomato farmer in rural India, with a basic phone.** It's Monday morning and his tomato leaves have brown spots. The shop owner, who also sells pesticide, says to buy a spray that costs a week's income. He's in my 'money on the line, no one I can trust' box.

What we're trying to prevent: *'I spent what I had on the wrong thing, because the only person I could ask was selling it.'*

Pains:
1. **"I can't show anyone the leaf, and describing it over the phone gets me nowhere."** He has no camera to send a photo.
2. **"The only advice near me comes from someone who profits from my answer."**
3. **"I sell at whatever price the trader tells me."**

I'm solving 1 and 2, because they're the same moment: a sick crop and a decision this week. Not 3: it's real, but it's a different moment (selling, weeks later). It's a natural next step."

## 6. Solutions
"**S1, the technology alone:** call a number and ask anything by voice, in your language. It works, but Ramesh says 'brown spots' and gets a generic list of ten diseases.

**S2, adding what OpenAI brings, where the pain happens: Kisan Line (the Farmer Line). This is my MVP.**
- **It asks like an expert would:** 'Are the spots on old leaves or new ones? Do they have yellow rings? Has it rained a lot?' His answers become the photo he can't send.
- **It gives the cheapest safe fix first** and names the *kind* of treatment (for example, 'a copper-based spray'), never a brand. So the conflict of interest is gone.
- **It says how sure it is.** If it isn't sure, it connects him to the government agriculture officer instead of guessing.
- **It calls him back in 3 days:** 'Did the spots spread?'
- **It sends a short text summary** he can show the shop.

**Safety built in:** one official number, announced through telecom companies and government channels; it never asks for money or one-time codes; and no pesticide dose beyond the label.

**S3, the bold version: the line calls him first.** When several farmers in his district describe the same spots, Kisan Line calls every tomato farmer nearby **before** it reaches their fields: 'Blight is two villages away. Here's what to do this week.' Ramesh goes from losing half his crop to never getting hit. It flips from answering after the damage to warning before it, and it acts across a whole region at once.

**Mission check:** it never makes up a confident answer (it says how sure it is and hands off), it never sells him anything, and it's free, so all three pass the 'without'. They also work in different ways: S1 answers, S2 diagnoses and follows up, and S3 warns before the problem arrives."

## 7. Close
"**What would change my mind:** if pilot farmers act on wrong advice, even a few times, I'd pull back to 'connect to an officer' only. Their whole season is on the line.

**Imagine** Ramesh's phone ringing on a Monday morning, before he's seen a single spot. A calm voice, in Marathi, says: 'Blight is two villages away. Here's what to do.' He doesn't need a smartphone. He just needed someone on his side."

---

### Lessons
- Dig into *why* people need a smartphone first: communication is the baseline, and the missing piece is access to knowledge and services, not apps.
- Segment by situation (what's at stake × whether someone trustworthy is nearby), not by "can't afford vs. choose not to"; use that split in the dig instead.
- A basic phone has no camera: S2's expert-style questions replace the photo.
- Safety for this group: say how sure it is, hand off to a human, one official number, never asks for money.
