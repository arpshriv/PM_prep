# Solved PS — "OpenAI has built an AI that can smell as well as a trained dog. What would you build?"
*Model answer built in coaching drills (Dec 13): 2×2, pains and solutions worked through together; the other sections filled in to match. Follows the PS guide: 1 Clarify → 2 Problem → 3 Why OpenAI + mission → 4 Who (2×2) → 5 Pains → 6 Solutions → MVP → 7 Close. Spoken, ≈20 min.*

*Check before solutions: would this line still be true if you picked a different solution?*

---

**Open:** "Let me make sure I understand the question. Then I'll look at the problem underneath, pick who to start with, and land on an MVP."

## 1. Clarify (≈1 min)

**Questions that change the answer:** "What can it do today: name the smell, or just say something changed? Does it need a device in the room? Am I building for people directly, or for a business?"

**Assumptions:**
- "I'll assume it needs a small sensor near the smell, and it's very good at noticing a change but not perfect at naming it — so it starts with everyday things where a wrong call is cheap."
- "I'll assume I'm building for people at home, because that's where smells warn us most."

**Harm up front:** "Up front: smell can reveal private things about people who didn't agree — illness, alcohol, someone's habits. And if people trust it as an all-clear on something dangerous, a miss could hurt them. I'll keep both in view — they'll shape who I start with and what it never does."

**→** "Before I jump to users, let me look at the problem underneath."

## 2. The problem (≈3–4 min)

**Dig first (out loud):**
- **In → out:** "Air goes in; out comes 'something changed' or 'this is spoiled / gas / smoke.' What was hidden before: changes too small or too slow for a nose — or for people with no sense of smell at all."
- **What's close today:** "Smoke and gas alarms beep for two dangers. Nothing tells you the milk's off, the towel's damp, or that you smell."
- **Other end:** "Anyone in the room. It could pick up a guest's or a family member's health or habits."
- **Why people care about smell at all:** "It's an early warning — for danger, for food, for how we come across to others. Why does that matter? Because finding out late means getting hurt, getting sick, or getting embarrassed. Why does that matter? Because it decides whether you can look after yourself without depending on others."
- **Widen:** heal (illness signs) · do (cooking, cleaning) · connect (how others see you) · others nearby (kids, pets, guests). People come for the warning.
- **How they cope today:** "They ask someone. Or they guess — by date, by habit."
- **Pause:** "Is this really it? There's more: for millions who've lost their sense of smell, there's no warning at all."

**Say it:**
- **Today:** "Today people find out from their own nose, an alarm, or someone else — and it breaks when they can't smell it themselves."
- **What's new:** "What's new is that AI can now notice smells as well as a trained dog — tiny changes, before a person would."
- **The feeling:** "Underneath, the real problem is: *'I found out too late.'*"
- **Worst when:** "It's worst when **I can't notice the smell myself** AND **missing it costs a lot**."
- **Best + worst:** "At its best, this gives people back an early warning they've lost. At its worst, the same thing tells anyone in the room something private about someone who never agreed."

**→** "So why should OpenAI be the one to solve this, and why now?"

## 3. Why OpenAI + mission (≈1.5 min)

- **Strength + people already do it:** "Noticing a smell isn't enough — it has to explain what it means and what to do, in plain words. That's what OpenAI is best at. And people already ask ChatGPT things like 'is this still safe to eat?' — so the demand is there now."
- **Gap:** "It also closes a gap: OpenAI isn't in people's homes or the physical world today."
- **Competitors:** "Alarm makers and smart-home companies own the hardware in the home, so we'd win by understanding and explaining, not by one more beeping device."
- **Least sure:** "The assumption I'm least sure of is whether people will let something that smells sit in their home. So that's what I'd test first."
- **Mission:** "Help people who can't notice smells know what's off around them, **without exposing anyone's private life**, so that they live on their own terms, without asking for help."

**→** "That's still a big space, so let me pick who to start with."

## 4. Who — the 2×2 (≈4 min)

"I said it's worst when I can't notice it myself AND missing it costs a lot. So I'll split on those two: **can I notice it myself, or not?** and **is it everyday, or a danger?** 'Can't notice' isn't only people who've lost their sense of smell — it's also being asleep, away from home, or a kid."

| | **Everyday** (spoiled food, burnt pan, body odor) | **Danger** (gas, smoke, health) |
|---|---|---|
| **Can notice it myself** | A home cook checking if the wine's off — nice to have | Smelling gas while awake at home — alarms already cover it |
| **Can't notice it** (lost smell, asleep, away) | **Lost her sense of smell after an illness; can't tell if the milk's off or if her clothes smell ← START** | Gas leak at 3 a.m. · smoke while away · a diabetic's low blood sugar **← NEXT** (backup to alarms) · health signs **← LAST** |

"I'd start with **can't notice it, everyday**. It's where the problem is real — millions of people lose their sense of smell after illness or with age, and nothing helps them today — and a mistake is easy to recover from: a wrong call on milk costs a glass of milk, not a life. It also builds trust in the readings before anything serious depends on them.
**Next:** dangers for people who can't notice them — but only as a backup to smoke and gas alarms, never the only alarm, because a miss there could kill someone.
**Last:** health signs, which need medical proof before anyone relies on them.
I'm skipping the top row: people who can smell it themselves need this least."

**→** "Let me make that box real with one person."

## 5. Pains (≈3 min)

"Let me make it real. **Maria, 52, lost her sense of smell after an illness two years ago.** It's Sunday evening, and she's about to cook chicken for her family. It's been in the fridge four days. She's one example of anyone who can't notice everyday smells — lost smell, a cold that never cleared, or age."

**Her sentence:** *"I want to take care of my family and myself without second-guessing — but I can't tell if something's off until someone else tells me."*

**Pains in that moment:**
1. **She can't trust the food** — she throws out what's fine, or risks serving something bad.
2. **She has to ask someone — about embarrassing things.** "Does the milk smell off?" is one thing; "Do I smell?" or "Does the house smell?" is another. Each question chips at her independence.
3. **She's lost the joy of food** — smell is most of taste.
4. **She doesn't know when to check.** The bin, a damp towel, the dog's accident behind the sofa — her daughter walks in and says "what's that smell?" and Maria had no idea.
5. **She overcorrects, and it shows** — too much perfume, too much air freshener, washing after one wear, throwing food out by date.

"Pain 4 is the root of pain 2: she has to ask because nothing tells her when something's wrong. So I'll solve **4 and 2** — knowing when something's off, and finding out without asking anyone. Food (1) and overcorrecting (5) mostly go away once those are fixed. I'm not solving taste (3): the technology can't give it back, and promising that would be false."

**→** "So, a few ways to solve that, from simplest to boldest."

## 6. Solutions → MVP (≈6 min)

**S1 — the tech on its own: a pocket sniffer.** "Maria points it at the milk or the chicken: 'fresh' or 'off.' It helps her check privately, so she asks others less. But it doesn't fix knowing *when* to check — she still has to suspect something first."

**S2 — a home that tells her quietly.** "Two or three small plug-in sensors in the kitchen, bathroom and living room. They learn what her home normally smells like, and when something changes, they send a quiet message to ChatGPT on her phone — only to her: 'The kitchen bin is worth emptying.' 'A towel in the bathroom smells damp.' And she can ask privately any time: 'Do I smell okay?' 'Check the house before 6.' It solves both: she knows when something's off, and she never has to ask anyone."

**S3 — the home takes care of it, with her OK.** "The milk's turning — it adds milk to her grocery order. The bathroom smells damp — it suggests running the fan, and books a cleaner if it keeps coming back. Guests at 6 — at 4 it checks the house: 'All good. The bin's the only thing — want me to remind Ana to take it out?' One tap to approve; nothing is bought or booked without it. It needs S2 first: it has to learn her home and prove its readings are right before anyone lets it spend money."

**MVP: S2.** "It has three parts: sensors that learn her home's normal · private nudges only to her phone · ask anytime — about herself, the food, or 'check the house before guests.' For Maria, it means finding out before anyone else does, without asking. For OpenAI, it's a first step off the screen and into the home."

**When it's wrong or unsure:** "If it's unsure about food, it says so and leans safe: 'I can't tell — I'd throw it out.' It never gives an all-clear on gas or smoke — that's not its job yet. And it reads the **home**, not the **people**: it won't report on her family's health or habits. That keeps the 'without' in my mission."

**→** "So here's where I'd land."

## 7. Close (≈1 min)

**Change my mind:** "If people try it but turn it off within a few weeks, I'd fix how often it nudges first — too many messages and it becomes noise."

**Imagine:** "Imagine Maria on Sunday afternoon. Her phone buzzes softly: 'Kitchen bin — worth emptying before 6.' She checks the chicken — it's fine — and dinner goes in. Her daughter walks in, hugs her, and says nothing about any smell. Maria didn't have to ask anyone. She just cooked for her family."

---

## What the drills taught

| Part | First try | Model | Why |
|---|---|---|---|
| 2×2 axes | "Normal vs. impaired smell" × "low vs. high stakes" | "Can I notice it myself?" (lost smell, asleep, away, kids) × "everyday vs. danger" | A situation, not a trait — covers far more people. Say the "worst when" line first so the axes come from the problem |
| 2×2 boxes | Axes only | A real situation in each box + start · next · last | The picks and reasons are what show judgment |
| Pains | — | 5 pains; 4 is the root of 2 → solve 4 + 2 | Solve the root; say what you're not solving (taste) |
| S3 | Smell training (helps get smell back) | The home takes care of it, with her OK | Same person, same pains, builds on S2, uses OpenAI agents; smell training changed the problem and made a medical claim |
