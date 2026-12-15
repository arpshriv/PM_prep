# Solved PS — "How would you use AI to improve the grocery shopping experience?"
*Reported OpenAI PS question — drilled Dec 15. Clarify, core problem, 2×2, pains, solutions and close worked through together. S3 is the candidate's own (checkout from the cart), framed honestly as "later", not bold. Follows the PS guide (three-beat problem). Spoken.*

---

## 1. Clarify
"Grocery shopping can mean two very different things: ordering online, or going to the store. Online already has strong players and a clear flow. Going to the store has more friction, so I'll focus there. I'm answering as an OpenAI PM, so the product lives in ChatGPT.

Two assumptions: ChatGPT can see through the phone camera and talk hands-free in real time, and it can't take payments inside a store unless a store partners with us.

Up front, the risk: if this helps with food choices, the costliest mistake is telling a family something is safe to eat when it isn't, like an allergen it missed. That shapes who I start with and what the product never says."

## 2. Problem
**Dig (out loud, short):** "Why do people go to the store? To get food for the week. Why does that matter? Because feeding your family well is one of the most basic jobs a parent has. In a perfect world, the right food is just there, and you never think about it. Today, it takes a trip, a list, a hunt through the aisles and a line, every single week. Is this really it? Yes: the store trip is where the time and the worry both pile up."

**Three beats:**
1. **Purpose:** "People don't really want to shop for groceries. They want to feed their family well."
2. **Core problem:** *"Feeding my family well every week takes more time and headspace than I have."*
3. **Hurts most when:** I'm short on time **AND** shopping for the whole family.

## 3. Why OpenAI
"People already ask ChatGPT for meal plans, recipes and swaps [assumption]. It stops at the store door. ChatGPT already has memory, so it knows your family, plus voice and camera, so it works with your hands full. That's exactly what an in-store helper needs. The assumption I'm least sure of is store data, like where things are. Without a store partner, it has to learn from her own trips.

Mission: **help busy parents feed their family well, without ever calling something safe that isn't, so that dinner isn't a source of fear.**"

## 4. Who (2×2)
**Axes:** short on time vs. more time × shopping for me vs. for family.

| | Shopping for me | Shopping for family |
|---|---|---|
| **Short on time** | Dev, 28, long hours, grabs whatever's quick ← **NEXT** | **Priya, 38, works full time, two kids, the younger one has a nut allergy** ← **START** |
| **More time** | Retiree living alone, enjoys the trip ← **LAST** | Stay-at-home parent: has time, still carries the whole plan |

"I'll **start with Priya**. Both halves of the problem meet there: she has the least time and the most to keep track of, including an allergy where a mistake hurts a child. **Next is Dev**: same time pain, no family load. **The retiree is last**: for them the trip is part of the day, and taking it away could make them lonelier."

## 5. Pains
"Planning meals and making the list happen at home, so I'll leave them out of scope. Priya still shops in person because she wants to pick the produce and check labels herself. Here's what goes wrong once she walks in.

It's Tuesday at 6:05. Her four-year-old is falling apart in the cart, the sitter leaves at 6:30, and she's holding a sauce she's never bought, reading the label for the third time.

What we're trying to prevent: *'I buy the same 15 things every week, because trying anything new feels like a risk to my son.'*

1. **Checking every new item for nuts.** *'I read the whole label: "may contain," "made in a facility with." It's slow, and if I miss one, my son ends up in the ER.'*
2. **The clock is the kids, not the store.** *'Every minute hunting for coconut milk, or stuck in the one open line, risks a meltdown or being late for the sitter. I can't leave the line, and I can't calm her down in it.'*
3. **Hunting for things the store keeps moving.** *'Three aisles for one item. It moved, it's out of stock, and no one's around to ask.'*
4. **Home over budget, and without the one thing I needed.** *'$40 more than I meant to, and I still forgot the milk.'*

I'm solving **1 and 2**. Pain 1 is the one only Priya has, and a mistake there means a hospital visit. Pain 2 is the core problem felt right in the aisle: it's not the minutes, it's what they put at risk at home. Pain 3 is why pain 2 runs long, so fixing 2 mostly fixes 3. Pain 4 costs money, not safety."

## 6. Solutions
"**S1, the technology alone: Label Scan.** She points her phone at a label and it checks the ingredients against her son's allergy in a second. It helps pain 1, but one item at a time, only for what's printed, and it does nothing for her clock.

**S2, adding what ChatGPT brings: Aisle Companion. This is my MVP.**
- **It already knows her family.** Memory holds her son's nut allergy and the 15 products she trusts, so she never sets it up again.
- **Voice-first, because her hands are full.** She's pushing a cart with a four-year-old in it, so she just asks: *'What can I use instead of this pesto?'* It suggests a nut-free swap in this store.
- **It works on her clock.** It sorts her list by aisle and keeps time: *'You've got 25 minutes. Get these four first. The coconut milk moved to aisle 9.'* Aisle data comes from a store partner; without one, it learns from her past trips.
- **The safety rule: it never says 'safe.'** It says what it found and how sure it is: *'No nuts in the ingredients. This brand doesn't print "may contain," so I can't rule out a shared line.'* If it can't read the label: *'I can't tell, check this one yourself.'* The mistake I'm designing against is calling a nut product safe, not skipping a good one.

**S3, later: check out from the cart.** As Priya puts items in the cart, ChatGPT scans them and charges her saved card, so she walks out without the line. Stores already have scan-and-go, but each needs its own app. What's new is one assistant that works in every store and already knows her list and her son's allergy. So before she pays, it checks the whole cart: *'You've got everything except the milk. And the crackers your husband grabbed say "may contain tree nuts." Want the swap in aisle 6?'* The line goes away, and so does the last chance for a nut product to slip in.

**Mission check:** S1 passes the 'without' but fixes only half the problem. S2 passes because it never says 'safe' and shows how sure it is. S3 passes because the cart check flags, it never clears. They work in different ways: S1 reads, S2 guides her through the store, S3 removes the line and catches what someone else put in the cart."

## 7. Close
"**To recap:** I'm starting with busy parents shopping for a family, and the first one is Priya, because she's short on time and has an allergy to manage. The MVP is the Aisle Companion: it knows her son's allergy, she talks to it hands-free, it keeps her on track for 6:30, and it never says 'safe.' Later, she checks out from the cart, with a final allergy check before she pays.

**What would change my mind:** the risk is that being honest makes it less useful. If it says 'I can't tell' too often, Priya goes back to her 15 safe products, and we've changed nothing. So I'd watch one number: **of weekly users with an allergy saved, the % who scan a product they've never bought before and then buy it.** If that doesn't grow in the first month, the hedging is costing trust. I'd fix how sure it can be, for example with verified allergen data from store partners. I would not loosen the 'never says safe' rule.

**Imagine Priya on a Tuesday at 6:05.** Her four-year-old is in the cart, and she's holding a sauce she's never bought, the kind she'd usually put back. She asks, 'Can Arjun have this?' and gets an answer she believes. She's out by 6:25, home before the sitter leaves, and that night her son asks for seconds of something new. That's what ChatGPT can become for every parent who's been afraid of the grocery store."

---

## Lessons from this drill
- **Pains must be the segment's, not everyone's.** "Checkout lines are horrible" is true for Dev and the retiree too. Priya's version is what the wait puts at risk: the sitter, a toddler's meltdown.
- **Don't drop what made you pick the segment.** The allergy was why Priya was the start box; it has to show up in the pains, in her in-store moment.
- **Give a scope reason for cutting pains**, not "an agent already solves it" (that invites "then why not build it?").
- **Design for the costly mistake.** Calling a nut product safe ≫ skipping a safe one, so it never says "safe."
- **Check a bold S3 against what already exists.** Curbside pickup, scan-and-go and manufacturer allergen lists (Spokin, SnackSafely) all exist. If your S3 exists, say so and call it "later", then name what's new.
