# Solved PS — "How would you build an AI-only social network?"
*Arpit's Dec 6–7 run, section by section, stitched + finished. Ridhima-reported (OpenAI, Anthropic, DeepMind). Uses his own lines where they worked — including the "quality vs. connection" debate. Spoken, ≈25 min.*

---

## 1. Clarify + the possible readings (≈1–2 min)
"'AI-only social network' could mean three things: **people sharing AI-made content**, **AI accounts posting to each other**, or **people socializing with AI companions**. I'll take the first — that's what's already flooding social media, and it's where people are today.

I'll assume we're building this as OpenAI, inside a world where Facebook, Instagram and TikTok already have billions of people. Creators and viewers are still humans; the content is made with AI.

Plan: understand the problem, then what OpenAI needs and a mission, who to start with, their pains, what we'd build, and how I'd close."

## 2. Understand the problem (≈6 min)
**A. The tech**
- "In: a prompt, your photos, your friends. Out: images, memes, short videos in seconds. What changed: anyone can make something that used to need skill, time and tools."
- "Key word: **social** — this is about people, not just content."
- "Other end: **anyone who appears in the content.** If I can put my friend in a video, she's on the other end — and she may never have agreed."

**B. The people**
- "What's broken — **for me:** I scroll past AI content without a second thought. **For us:** my friends and I send the same memes and GIFs everyone else sends; nothing feels like *us*. **For the world:** feeds are filling with AI content about nobody, and real connection gets harder to find."
- "How we cope: we forward generic memes, or skip making anything because it takes skill and time."
- "Where it goes wrong: the obvious reason people scroll past AI content is **quality** — six fingers, fake animal-rescue videos. But models will fix that within a year. Picture it fixed: would people care about a perfect video of a lion saving a baby rhino? I don't think so — **because it isn't from or about anyone they know.**"

**C. Say it**
- **Principle:** "**Quality is the floor; connection is the crux.** We stop for things that come from — or are about — someone we care about. Most AI content is neither."
- **Crux:** "It lets people **make things for and about the people they care about** — things they could never make before — so AI content brings people closer instead of being scrolled past. Today they send the same GIF everyone sends. Without it: *'I wanted to make something special for my friends, but all I could send was a GIF.'*"
- **Best + worst:** "It lets me strengthen my connection with my gang over content that feels like *us*; the same thing lets anyone put a friend in a video **without their consent**."

## 3. OpenAI + mission (≈1 min)
"Meta and TikTok own the social graph and the feed. OpenAI doesn't, and won't win by building **one more feed** to pull people away. So I won't compete for where people scroll — I'd own **the moment of making something for your friends**, and let people share it wherever their friends already are: WhatsApp, Instagram, group chats.

Models are close — Meta has strong ones too — so the model isn't the edge. OpenAI's edge is that people **already come to ChatGPT every day to make things**. Its **gap** is that ChatGPT is something you use alone. This turns a solo tool into a habit with your friends. **The price:** video is expensive to generate, and one viral deepfake of a real person would badly hurt trust — so consent can't be an afterthought.

**Mission:** *Help people make things for the people they care about — and feel closer because of it.*"

## 4. Who — 2×2 (≈4 min)
"This becomes dangerous when **someone's face is used without their agreement.** So safety axis: **only me + friends who agreed** vs. **anyone's face**.
Some people want it for **everyday moments**; others for **special occasions**. Different products — everyday needs quick, playful, low-effort; special needs personal and polished.

I'll keep it to **close circles only** — strangers and public feeds are out of scope, because my mission is about people you care about.

| | **Everyday moments** | **Special occasions** |
|---|---|---|
| **Only me + friends who agreed** | Group-chat memes starring us · reliving 'remember our Goa trip' ← **START** | Maya's birthday video starring the whole gang · anniversary story ← **NEXT** |
| **Anyone's face** | Memes of a coworker who never agreed ← **NO-GO** | A 'tribute' video of an ex or a celebrity ← **NO-GO** |

**Start: everyday moments, friends who agreed.** It's **daily** — the habit OpenAI needs; it's **quick and low-stakes**, so today's models are good enough; and consent is easy inside a small group that knows each other. **Giving up:** special occasions — the most emotional moments — but they're rare, so they can't build a habit alone. They come next, once people make things here every week.
**Drift check:** 'make things for the people you care about, and feel closer' — everyday memes and shared memories, inside a group that agreed ✓."

## 5. Build (≈10 min)
**Person:** "Maya and her three best friends from college have a WhatsApp group that's been going for eight years — memes every day. **Maya is one example of anyone who wants to make the group laugh or keep a friendship going, without being a 'creator'** — a cousin sharing old family photos, coworkers trading jokes."

**Sentence to prevent:** *"I wanted to make the girls laugh with something about **us** — but all I could send was a meme everyone's already seen."*

**Walk her day:** something funny happens → she wants to make something → no tools, no script → she forwards a generic meme → it lands like any other.
**Pains:** (1) **can't make it** — doesn't know the tools, learning takes forever · (2) no script on the spot · (3) can't tell if it's good enough · (4) afraid friends will tease her if it falls flat · (5) **it doesn't feel like us** — templates aren't about our trips, our jokes, our faces.
**Pick 1+2 (can't make it) and 5 (doesn't feel like us)** — the two halves of the sentence. Embarrassment (4) isn't solved directly, but the design mustn't make it worse: preview it, try it privately, post only when she likes it.

**Rules I'd hold no matter what:**
- **Consent is feature zero.** Only friends who agreed when they joined the circle can appear in anything.
- **Anyone can remove themselves from anything, anytime — and nothing leaves the circle without everyone in it agreeing.**

**Solutions — tested against the sentence:**
- **S1 — Make it from my photos.** Helps Maya make something from her own pictures. Fixes half one — but with no sense of the group's jokes or memories, it isn't about *us*. And asking for consent by email every time kills an everyday habit.
- **S2 — Circles.** Small groups of 5–10, consent given once at joining. The circle remembers the group — shared photos, trips, running jokes — and the AI finds the funny moments and memories to build something that's **about us**. Maya shares it straight to the group's WhatsApp. Joining is free; making more and longer videos drives upgrades. **Both halves. MVP — with S1's 'make it from my photos' built in.**
- **S3 — The group's story over the years.** Every year the circle gets a 'best of us' made from everything it shared and laughed at. Needs a year of memories first — later.

"It only works because ChatGPT already holds memory and makes things — the circle gives it the one thing a generic model doesn't have: *us*."

**Key moment:** Thursday night. Priya posts 'dinner was a disaster 😭'. Maya opens ChatGPT and taps *Make something for the girls*. The circle remembers Priya's legendary burnt-pasta night from Goa and makes a 10-second 'Chef Priya returns' clip with all four of them in it. Maya previews it, laughs, sends it to WhatsApp. Twenty laughing emojis in a minute.

**Design craft:**
- **First time:** setting up the circle — each friend joins and agrees once, sees exactly what it can use, and can leave anytime.
- **When it misses:** 'too much' or 'not funny' in plain words, and it tries again; the person in it can take it down.
- **How it feels:** like the friend in the group who always has the perfect callback — not a content tool.

## 6. Close (≈2 min)
**Risks traced:** "Earlier I named a few dangers — here's where each is handled.
- **Someone's face used without consent** (other end) → only friends who agreed at joining; anyone can remove themselves; nothing leaves the circle without everyone agreeing → watch removal requests and reports per circle.
- **A joke that goes too far** (user) → preview first; the person in it can pull it down → watch take-downs after posting.
- **A flood of generic AI junk** (scale) → built from the group's own memories and faces, small circles, no public feed → watch the share of content using the group's own photos and memories.
- **Fake or humiliating videos of real people** (bad actor) → no public figures, no faces from outside the circle, everything labeled as AI-made.
- **Minors** → not in V1; teen circles later, with stricter defaults."

**Bet:** "ChatGPT becomes where friends make things about each other — not another feed to scroll, but the place your group's inside jokes come to life."

**One metric:** "**Weekly circles where something made with ChatGPT gets a reaction from at least half the group** — not posts made, not views: a group actually responding to something about *them*."

**What would change my mind:** "If people make things but the group doesn't react — or circles go quiet after the first few weeks — it's novelty, not a habit. I'd look at whether the content really feels like *us*, and fix that before growing."

**Imagine:** "Imagine Maya, five years from now, getting the circle's 'best of us' video on New Year's Eve — the burnt-pasta night, Priya's wedding, the Goa trip. Four friends who now live in three cities. And for two minutes, it feels like they're back in the same room."

---

## What you did on your own vs. what needed coaching
| On your own | Needed coaching |
|---|---|
| Assumptions + "building as OpenAI" · novice creators over influencers (reasoned contrast) | Naming the other readings of "AI-only" |
| **The quality debate** — pushed back with real examples (six fingers, fake rescues) | Quality as the floor, connection as the crux |
| Tension sentence with consent at the other end | Turning competitors into a decision (build the maker, not a destination) |
| Two full 2×2s with a call in every box · animals/nature as a consent workaround | Picking one grid · same wording in every box · start reason vs. engagement |
| Four pains that differ by type, incl. embarrassment | The missing pain: "it doesn't feel like us" · writing the sentence |
| Consent as feature zero · **S2 Circles** (consent at joining, 5–10 people, AI finds the funny moments) | S2 as MVP over S1 · sharing to WhatsApp, not a new app · free to join |
