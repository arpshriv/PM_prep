# Solved PS — "Design ChatGPT for a family that shares one account."
*Practice question (not a reported OpenAI question) — breadth drill, Dec 15. Five lines, 2×2, pains and solutions worked through together; Why OpenAI and Close filled in to match. Follows the PS guide. Spoken.*

---

## 1. Clarify
"Just to confirm: one login, shared by the whole family, with kids from about 10 to college age, and everyone uses it for their own things. I'll assume what's true today: one history and one memory for everyone.

Up front, two risks: one person can read another's private questions, and a child is using a version of ChatGPT built for adults."

## 2. Problem
**The five lines:**
1. **Today:** families share one login, so one history and one memory serve everyone, from a 10-year-old to the parents.
2. **What's new:** ChatGPT remembers you, which only works if it knows who 'you' is.
3. **The feeling:** *"I can't ask what I actually need to ask, because someone in my family might see it."*
4. **Hurts most when:** the question is personal **AND** someone else in the family could see it, or the person typing is a child **AND** ChatGPT treats them like an adult.
5. **Best use + biggest risk:** one subscription that knows each person in the family, or a private question exposed to someone else, or a child getting adult answers.

"The surface problem is messy context: mom's diet plan shows up in the son's homework answers. The real cost is the questions nobody asks: a teen won't ask about anxiety, a parent won't ask about a lump or a divorce lawyer."

## 3. Why OpenAI
"Families already share accounts, and memory makes sharing break in a way it didn't before. A family plan also brings ChatGPT into the home as a daily habit for everyone in it, which no single account does. The assumption I'm least sure of is whether teens will trust that their space is really private. I'd test that first.

Mission: **help every person in a family get help that knows them, without anyone seeing a question they weren't meant to, or a child getting answers built for adults, so that no one stops asking.**"

## 4. Who (2×3)
"I'll split on who's typing and what they're asking.

| | Everyday | Personal |
|---|---|---|
| **Kid (under 13)** | Homework help, 'why is the sky blue' | 'Kids at school are being mean to me' |
| **Teen** | Essays, college lists | **'Am I depressed?', relationships, their body** ← **START** |
| **Parent** | Recipes, trip planning | A lump, money trouble, a marriage ← **NEXT** |

I'd start with **teens asking personal questions**: both problems meet there. They hold back because mom might see the history, and they get answers built for adults. **Next** are parents' personal questions: same privacy pain, no safety issue. **Kids come last**, because they need a fully separate, protected experience.

'Family sees it vs. not' isn't an axis; it's the outcome I'm designing for, so it lives in the mission's 'without'. And the hardest tension here is a teen's privacy vs. a parent's need to keep them safe."

## 5. Pains
"Zoe is 15. It's 1am on a school night, and she has felt this tight, panicky feeling every night for two weeks. She opens ChatGPT to ask, 'Is it normal to feel like this every night?' Then she stops. Her mom uses the same account and checks the history to see if Zoe's doing her homework. She closes the app.

What we're trying to prevent: *'I needed help and didn't ask anyone. Not my mom, not ChatGPT.'*

1. **Zoe:** *'If I ask, Mom will see it in the history.'*
2. **Zoe:** *'When I do ask, it answers like I'm an adult, and some answers scare me more.'*
3. **Her mom:** *'I don't want to read her chats. But if something is really wrong, I need to know.'*
4. **Zoe:** *'My answers are full of Mom's work stuff.'*

I'm solving **1 and 3** together, because they're the real tension. Pain 2 isn't optional: teen-safe answers are on by default, by design. Pain 4 goes away once each person has their own space."

## 6. Solutions
"**S1, the technology alone: separate private chats per person.** Each person has their own space with a PIN. That fixes pain 1, but Mom now sees nothing at all (pain 3 gets worse), and Zoe still gets adult answers.

**S2, adding what ChatGPT brings, where the pain happens: a family plan with a teen space. This is my MVP.**
- **Each person gets their own space and memory, under one subscription.** Zoe's chats are hers, and Mom can't read them.
- **ChatGPT knows Zoe is a teen.** Mom sets her age at setup, and age estimation backs it up, with an easy way to fix a wrong guess. **Teen-safe answers are on by default:** age-appropriate health answers, no medication doses, crisis resources. None of it depends on a parent turning anything on.
- **What Mom sees:** how much Zoe uses it and when (she can set quiet hours), **never what she asked**.
- **The one exception, said up front:** Zoe is told the rule on day one. If she's in serious danger, ChatGPT first helps her reach a helpline or a trusted adult *she* picks, and encourages her to tell a parent. It only tells a parent itself if her life is at risk right now. 'Always tell the parent' is the wrong default, because sometimes the danger is at home.
- **The parts:** separate spaces and memory · teen-safe defaults · a parent view with usage but no content · a clear crisis rule.

**When it's unsure:** if it isn't sure whether something is a crisis, it asks Zoe gently and gives her the helpline anyway. It never guesses quietly.

**S3, the bold version: from hiding it to saying it.** When Zoe is ready, ChatGPT helps her tell her mom. It helps her find the words, pick a good moment, and, with her OK, sends Mom a short note: *'Zoe wants to talk to you about something important tonight. Here's how to just listen first.'* It flips the product's job from keeping Zoe's secret to helping her share it, on her terms. Mom finds out because Zoe told her, not because she read a chat.

**Mission check:** S2 keeps chats private, keeps teen answers safe, and states the crisis rule openly; S3 only shares when Zoe says yes. Both pass the 'without'. They also work in different ways: S1 *separates*, S2 *protects* Zoe while keeping Mom reassured, and S3 *connects* them."

## 7. Close
"**What would change my mind:** if parents feel locked out and start turning the teen space off, I'd revisit what Mom can see, like topics without details, rather than lose the teens entirely.

**Imagine** Zoe at 1am, typing the question she's been afraid to ask, and getting a calm, honest answer meant for a 15-year-old. A week later, she's on the couch with her mom, saying it out loud for the first time."

---

### Lessons from the drill
- Profiles are a solution, not an assumption. Assume what's true today: one login, one history, one memory.
- Dig past the surface (messy context) to the real cost: the questions nobody asks.
- With a youth-safety interviewer, child safety goes in the first minute.
- "Family sees it vs. not" is an outcome, not a situation, so it's not an axis. Use who's typing × what they're asking.
- Name the hardest tension: a teen's privacy vs. a parent's need to keep them safe. Crisis routing: "always tell the parent" is wrong when the danger may be at home.
