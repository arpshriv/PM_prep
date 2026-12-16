# Solved PS — "About 1 in 5 adults in the US struggles to read. Design ChatGPT for them."
*Practice question (not a reported OpenAI question) — full mock Dec 16, scored Borderline; this is the model answer built from the feedback. Follows the PS guide (three-beat problem). Spoken.*

---

## 1. Clarify
"Adults only, US first. I'll make two assumptions:
- ChatGPT can see through the phone camera and talk in real time.
- It reads clear printed text well, but not perfectly. Handwriting, blurry photos and small print will cause mistakes.

**Up front, two harms.** First, **misreading something that matters,** like an allergen, a medicine dose, a bill amount or a deadline. Second, **exposure:** if anyone can tell she can't read, from her chat history, a shared screen or a record somewhere, the product has hurt her. It must never become a scorecard of who can't read."

## 2. Problem
**Dig out loud:** "Why does reading matter to an adult? Not for its own sake. To handle life: the mail, bills, school forms, medicine labels. How do people cope today? They memorize packaging by color, ask their kids, or sign things without knowing what they say.

The obvious answer is 'they need reading lessons.' But adult literacy classes exist, and most people never go. So, is this really it? No. The barrier isn't a lack of lessons. It's that every time they need help, they have to admit they can't read, and they don't have time.

Heaven: text never stands between you and your own life, and nobody has to know."

**Three beats:**
1. **Purpose:** "People don't really want to read. They want to handle their own life without having to ask."
2. **Core problem:** *"Every letter, form or label means asking someone, and admitting I can't read."*
3. **Hurts most when:** it matters (money, health, my kids) **AND** the only person to ask is someone I'm ashamed in front of.

## 3. Why OpenAI + mission
"Here's the uncomfortable part: **to use ChatGPT today, you have to read.** The menus, the buttons, the answers. Hundreds of millions of people use it every week, but the 1 in 5 who struggle to read are mostly locked out of the product that could help them most. Voice and camera are now good enough to change that. It fits OpenAI's mission, since a lot of the benefit of AI goes to people who can already read and write. And it's a big group of new users no one is serving well.

The assumption I'm least sure of is whether people will trust a phone with something they've hidden for years. I'd test that first, with adult-literacy nonprofits as partners.

**Mission:** Help adults who struggle to read handle their own lives, **without ever misreading what matters, or anyone knowing unless they choose to tell,** so that no one has to ask permission to run their own life."

## 4. Who (2×2)
"Blind and low-vision users already have screen readers and tools like Be My Eyes, and their need is different. My focus is people who can see but can't read well.

| | Just get it done | Want to learn |
|---|---|---|
| **Everyday** (mail, signs, school notes) | **Nora: read it for me, privately** ← **START** | Same moments, learning a word at a time ← **NEXT** (built into the start) |
| **High stakes** (bills, medicine, leases) | Read it exactly, with extra checks ← **THEN** | Learning the words that protect her: 'due,' 'allergy,' 'sign' ← **LAST** |

**I'll start with everyday tasks, getting them done,** because that's what she needs today, and a mistake is low-cost. **Learning comes next, but inside the same moments,** not as separate homework. **High-stakes reading comes after** we've shown the reading is reliable, with stricter rules. And I'm leaving out schools and employers on purpose. A reading tool for them would turn into a record of who can't read."

## 5. Pains
"Meet **Nora, 42,** a single mom of two who cleans homes 12 hours a day. It's 9pm. There's a form from her son's school in his backpack, due tomorrow. She can make out 'Friday' and a dollar sign. Last time she asked him, he laughed: *'Mom, you're so big and you can't read?'*

What we're trying to prevent: *'I signed it without knowing what it said, because I couldn't bring myself to ask.'*

1. **'Asking means admitting it.'** Her kids laugh, and she'd never ask her clients.
2. **'Even the apps need reading.'** She's tried photo-reading apps, but she can't find her way through the menus.
3. **'I can't tell what matters.'** She picks products by color and can't check for her daughter's allergy.
4. **'I don't have time for classes.'**
5. **'Forms need writing back, too.'**

**I'll solve 1 and 2.** Pain 1 is the core problem. Pain 2 is why existing tools haven't reached her. **Pain 3 becomes a safety rule,** not an afterthought. **Pain 4 shapes the design:** no lessons to schedule. **Pain 5 is next.**"

## 6. Solutions
"**S1, the technology alone: Read Aloud.** Take a photo, and it reads it out loud. That technology exists, but Nora has to get through a text app to find it, it only reads without explaining what to do, and she learns nothing. It fixes half of pain 1 and none of pain 2.

**S2, adding what ChatGPT brings: Read With Me. This is my MVP.**
- **A ChatGPT you can use without reading:** it opens straight to voice, uses one big button and pictures instead of menus, and reads every answer out loud, quietly, through an earbud if she wants.
- **It reads and explains:** she points her camera at the form. *'This is from Jake's school. Field trip on Friday. Sign at the bottom and send $10 by Thursday.'* It can also help her fill in the form by voice.
- **Learning inside the moment, not as homework:** after it helps, it points to one word: *'This word is Friday. You'll see it again.'* Ten words a week, all from her own life. No lessons to schedule.
- **Safety rule for what matters:** for allergens, doses, money and dates, it reads the exact words and highlights where they are on the page. If the photo is blurry, it says *'I can't read this part. Take another photo.'* It never guesses.
- **Privacy:** her history is hidden and locked to her face, nothing about her reading ability is shared or used for ads, and she doesn't have to create an account with a lot of text.

**S3, bold: Nora reads to her kids.** Once she knows enough words, it helps her read a bedtime story to her daughter, quietly whispering a hard word in her earbud only when she pauses. The kid who laughed at her now hears her read. Her role at home flips, from the one who has to ask to the one who reads.

**Mission check:**
- **S1 passes** the 'without,' but doesn't solve the problem.
- **S2 passes:** it reads exactly on what matters, never guesses, and keeps her private.
- **S3 passes:** only she hears the help, and no one has to know.

They work in different ways. S1 reads for her, S2 helps her get things done and learn along the way, and S3 lets her read on her own in front of her kids."

## 7. Close
"**How I'd know it's working:**
- **North Star:** weekly users who complete a reading task on their own, like reading the mail, filling a form or checking a label, without asking anyone.
- **Learning:** of users who started 8 weeks ago, the % who can read [20] everyday words from their own life without help, checked by a short optional quiz.
- **Safety gate before launch:** on [1,000] real photos of labels, letters and forms, the number of wrong readings stated with no doubt about allergens, doses, money or dates must be **zero.**

**What would change my mind:** if the learning number stays flat because people only use it as a reader, that's still independence, and I'd keep it. But if people stop using it outside their home, that tells me the embarrassment is still there, and I'd rethink how private it feels in public.

**Imagine Nora, a year from now, at bedtime.** Her daughter hands her a book. Nora opens it and reads the first page herself, slowly, with one quiet word in her ear. Her son is standing in the doorway, and he isn't laughing. He sits down to listen."

---

## Lessons from this mock
- **Use your own best insight.** "ChatGPT needs reading to use" was said in the mock and then dropped; it's the reason only OpenAI has to act, and the MVP should be built on it.
- **Choose between "do it for me" and "teach me"**, then sequence: help first, learning built into the same moments. A daily-lessons MVP clashed with a 12–15 hour workday.
- **Don't label the safety pain "downstream."** The allergen label became a rule: exact words, highlighted, never a guess.
- **Measure what she can do, not how often she opens the app.** Sessions per week can come from confusion as easily as from value.
- **Raise the misreading risk before the interviewer does,** and make the bar testable (zero confident misreads on allergens, doses, money, dates on a fixed photo set).
- **A prioritized pain must show up in a solution.** The kids' mockery came back as S3, flipping her role.
- **Check the math:** 1 in 5 is 20%, not 25%.
