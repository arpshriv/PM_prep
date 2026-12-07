# PS Mental Exercises — "Go Broad Before You Go Deep"

> Built from the 2026-12-06 coaching session with Nancy Chu. Companion to `frameworks-canonical.md`,
> `segmentation-cheatsheet.md` and `model-answers.md`. Purpose: train the top of the Product Sense
> answer (breadth → crux → why OpenAI → 2x2) until it's automatic. If the top is right, the rest follows.

---

## 1. What Nancy diagnosed (Dec 6)

### The pattern: you lock onto your first reading and go deep on it
Nancy's words: *"Before you go too deep, hold your thought for a second and ask: is this really it?"*

| Prompt | Where you went | What you missed |
|---|---|---|
| AI-only social network | Content creation and quality (a **content** platform) | Social media's purpose is **connection**. It started 1:1 / 1:few (early WhatsApp); 1:many is only the last 5–10 years. AI's real unlock: knowing what to say when you reach out, so there's no second-guessing (cold outreach, reviving a 5-year-old friendship). |
| Humanoid robot (PE) | Housekeeper only: repetitive chores | A **companion** track (emotional value for lonely people, higher hallucination risk), and **gadget consolidation** (it could replace remotes, chargers, iPads). |
| Text-to-music | Lowering the barrier to making music | **Benefits of music first**: it connects people, creates feelings, changes behavior (study, workout, sleep), heals. Only then: what does removing the barrier unlock? (Personal music for *my* moment, like vibe-coding software just for you instead of buying B2B software.) |
| 2035 learning | Pain points of learning today | The **purpose of learning** today: to get a job. If labor costs fall toward zero, that purpose changes, and so do schooling and what's worth learning. |

### Nancy's techniques (her method, in order)
1. **Purpose first.** "What is the purpose of X today? Why do people do it?" Do this *before* pain points. Nancy interrupted you the moment you started listing 2035 learning pain points.
2. **Benefits before barriers.** List what X gives people, broadly, before naming what blocks them.
3. **Pause check.** After your first direction: "Is this really it?" Name at least two other directions before committing.
4. **Future prompts need future assumptions.** Your 2035 assumptions (persistent memory, multimodality, agents) were "next year" assumptions. Hers: AI adoption goes from ~1% to ~80%, physical labor cost goes toward zero, and then the knock-on effects (housing gets cheaper, fewer jobs, schooling compressed, learning for fun).
   - Mental model: AGI frees humans to *be human*. "What would heaven feel like without today's constraints?"
   - Copy her **chain of reasoning**, not her destination (Mars, aliens). In an interview, still land on a buildable V1 for OpenAI.
5. **Reason by analogy.** Vibe-coding vs B2B software → personal music vs Spotify. Google Home vs google.com → cannibalization. iRobot → depth before breadth. Kindle → Amazon → ecosystem lift.
6. **Trade-offs: call them out; fix them only if you own the side that loses.** "It's bad for Spotify, good for me." Fix it only if the prompt says you work at Spotify.

### The 2x2 (benefit axis × safety axis): how to unstick the benefit axis
You said the safety axis comes easily and the benefit axis is where you get stuck. Here's the fix:

**Your benefit axis comes from your purpose list.** Take the two most *different* purposes from step 1 and make them the two poles. Every 2x2 from the session followed this rule:

| Prompt | Benefit axis (two purposes) | Safety axis |
|---|---|---|
| AI social network | Build a **new** connection ↔ **revive** an old one | Welcome ↔ intrusive (spam, privacy, "freaky") · alt: 1:1 ↔ 1:many |
| Text-to-music | Express a **feeling** ↔ meet a **functional** need (study, sleep) | **Private** ↔ **published** |
| 2035 learning | **Brain** skills ↔ **physical/labor** skills (Nancy) · *learn by doing* ↔ *AI does, I judge* (yours) | Records **personal** ↔ **shared** with employer/school |

**Bank of safety axes** (pick whichever fits the harm):
- Audience: private ↔ published
- Other party: consenting ↔ unsolicited (they didn't ask to be contacted, analyzed or simulated)
- Stakes if the AI is wrong: low ↔ high (playlist vs brakes vs medication)
- Reversibility: undoable ↔ permanent
- Who holds the data: me only ↔ an institution (employer, school, insurer)
- Who is vulnerable: capable adult ↔ minor, elderly or someone in distress
- Real vs synthetic: clearly AI ↔ indistinguishable from a real person or event

**Fallback when no 2x2 comes quickly** (Nancy: "fall back to the traditional approach"): list 3–4 traditional cuts (behavior, use case/job, context, lifecycle, access/constraint, willingness to pay; see `segmentation-cheatsheet.md`). Promote the **two that each change what you'd build** to axes.

**Picking a quadrant:** for V1, pick high benefit × manageable risk. Name the quadrant you're deferring and the condition for unlocking it ("once trust is earned").

---

## 2. "Why OpenAI" in 3 hooks (say it in under 30 seconds)
1. **Mission:** OpenAI's mission is to ensure AGI benefits all of humanity. Does this make something scarce (expertise, attention, care, skill) available to everyone?
2. **Ecosystem:** Does it make ChatGPT more central (more context and memory, more daily habits, a new surface like a device or agent)? The Kindle → Amazon test.
3. **Strength + Feature Zero:** Which OpenAI capability makes this possible (frontier multimodal models, personalization, ChatGPT distribution)? What's the safety risk you build in from sentence one, and how does iterative deployment let you roll out responsibly?

---

## 3. Drill protocol (about 5 min per exercise, bullets only, don't polish)

```
1. BREAK + GO BROAD — key terms; ≥4 purposes or interpretations (purpose today, benefits before barriers)
   → "Is this really it?" check
2. PICK + CRUX — one direction + why; the fundamental tension in ONE sentence
3. WHY OPENAI — mission / ecosystem / strength + the Feature-Zero risk
4. 2x2 — benefit axis (from your purposes) × safety axis → name the 4 quadrants → pick 1, defer 1
   stuck? → 3 traditional cuts → promote the 2 that change what you'd build
```

Feedback per exercise: what the prompt was designed to trap you into, ✅/⚠️/❌ on each of the four steps, what a broader answer would have included, and a reference 2x2.

---

## 4. PE takeaways from the same session (for the PE drill set)
- **Define the product before measuring it.** Does the humanoid have eyes, ears, a mouth, hands? Can it talk?
- **Build the mental model first; define metrics at the end.** Otherwise the metrics come out random.
- **T-shape maturity:** depth before breadth, then difficulty. Start with one simple task done reliably and repeatedly (the iRobot standard). Then more simple tasks. Then harder tasks.
- **North-star contamination:** counting completed tasks rewards households that only assign easy tasks. Value = *I no longer have to supervise it* (trust).
- **Ecosystem metric:** the device should lift overall ChatGPT usage (Kindle → Amazon, Google Home → Google).
- **Counter-metric:** cannibalization. Talking to Google Home means not visiting google.com; the robot may pull engagement away from chatgpt.com.
- **Two tracks:** utility (iRobot) vs companion (emotional value, higher risk). Umbrella metric: usage or engagement covers both.

---

## 5. Exercise log
<!-- Appended as exercises are completed -->
