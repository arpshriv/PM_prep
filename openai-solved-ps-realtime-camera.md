# Solved PS — "OpenAI's models can now see and hear the world in real time, through a camera and a microphone. How would you bring this capability to market?"
*Reported OpenAI PS question (multimodal capability to market) — full mock Dec 16, scored Borderline. Model answer built from the feedback (Sam, guitar), plus a second approach (Maya, blind and low vision) at the end. Follows the PS guide. Spoken.*

---

## 1. Clarify
"A few quick questions. Is this on the phone, through the camera and mic? And is it consumer or business? *(Phone, your call.)*

I'll make two assumptions:
- It responds in under a second, so it feels like a conversation.
- It's right about 80% of the time, so it can coach, but it can't be the final word on anything dangerous.

**Up front, two harms.** First, the camera and mic pick up people who never agreed to be seen or heard. Second, a confident wrong answer in a dangerous moment, like 'that snake isn't venomous,' could kill someone. So here's my rule from the start: **it only processes the person who's using it, never bystanders.** And it doesn't go into dangerous moments until it has earned trust."

## 2. Problem
**Dig out loud:** "Why would anyone want an AI that sees and hears? Not for the camera itself. Think about when people need help most: when their hands are busy and something's happening right now, like learning a chord, fixing a sink, or a car that won't start at night. Typing a question doesn't work in those moments. Today, the only real help is a person standing next to you. Heaven would be an expert beside you, whenever you need one. Is that really it? Yes. Underneath it is the freeze: when you're doing something you've never done and no one is there, you stall or you guess."

**Three beats:**
1. **Purpose:** "People don't really want an AI that sees. They want someone beside them in the moment."
2. **Core problem:** *"I'm in the middle of it, I can't tell what's going wrong, and there's no one here to show me."*
3. **Hurts most when:** I'm doing something with my hands that I've never done before **AND** no one is there to watch.

## 3. Why OpenAI + mission
"Seeing in real time is quickly becoming table stakes. Gemini Live has it, and Meta has it on glasses. So the question isn't 'can we,' it's 'where do we lead.'

OpenAI has the habit. Hundreds of millions of people already bring their lives to ChatGPT every week. If they have to switch apps to get help that can watch them, we lose that habit. I assume OpenAI also wants ChatGPT to be with you in the real world, and the io device acquisition points that way. A daily camera habit on the phone is how we get there before any device ships. The way to lead is to go deep on one experience, not ship a general 'point your camera at anything' feature.

The assumption I'm least sure of is that 80% is good enough to coach without making people worse. I'd test that first.

**Mission:** Help people learn and act in the moment, **without seeing or hearing anyone who didn't agree, or guessing when a mistake could hurt someone,** so that no one is stuck alone in a moment that matters."

## 4. Who (2×2)
"The two axes come straight from 'hurts most when': what's at stake if it's wrong, and why they come.

| | Learning something new | Something went wrong |
|---|---|---|
| **Safe if it's wrong** | **Learning a skill with your hands: an instrument, cooking, a gym squat** ← **START** | A sink leaking, a dishwasher error ← **NEXT** |
| **Dangerous if it's wrong** | A first aid course, learning to drive | A snakebite, a car breaking down at night ← **LAST** |

**I'll start with learning a physical skill.** A wrong correction costs a bad habit, not a life. People practice every day, so it builds a habit. And it needs seeing and hearing at once, which shows off exactly this capability. **Next** is fixing things at home: still safe, but higher stakes. **Dangerous moments come last.** There, the right first step is calling emergency services, not trusting an 80% model.

Within skills, I'll pick **music**. It's the hardest version: the model has to watch the fingers and hear the note in the same second. If it works there, cooking and fitness are easier."

## 5. Pains
"Meet **Sam, 27.** He's taught himself guitar from YouTube for three years and has been stuck at the same level for one. It's 10pm, and he's playing the same four bars of a song for the twentieth time. It still sounds muddy, and he can't tell why.

What we're trying to prevent: *'I've practiced for three years and I'm not getting better. Maybe I'm just not musical.'*

1. **'I copy the video exactly, and it sounds wrong.'** He can't see his own hand the way a teacher would.
2. **'I've been doing it wrong for months without knowing.'** Bad habits lock in when no one's watching.
3. **'Lessons are generic.'** A YouTube video can't see *his* hand.
4. **'A teacher is $60 an hour.'**
5. **'I freeze the moment someone's listening.'** He's never played for anyone.

**I'll solve 1 and 5.**
- **Pain 1** is the core problem exactly, and only real-time sight and sound can fix it. A video he uploads later comes after he's repeated the mistake twenty times.
- **Pain 5** is the freeze from my opening, in its safe form.
- **Pain 2** follows from pain 1, so fixing 1 fixes it. Pains 3 and 4 go away once the product exists."

## 6. Solutions
"**S1, the technology alone: Live Correction.** He props his phone up, plays, and it calls out mistakes as they happen: *'Ring finger is muting the B string.'* It fixes pain 1 in the moment, but it forgets him after every session, so it doesn't know what he's working on. It only fixes half the problem.

**S2, adding what ChatGPT brings: Practice Partner. This is my MVP.**
- **It remembers his whole journey,** his goal, his usual mistakes and what he's working on: *'Last week the F chord was the problem. Let's start there.'*
- **It only corrects when it's confident.** When it isn't sure, it says, *'Play that bar once more, slowly.'* A false correction is the costly mistake here, because it teaches someone who already doubts himself the wrong thing.
- **The sound is the proof.** Every correction plays what he played next to what it should sound like. If he can't hear the difference, he can ignore it. He's the judge.
- **One tap for 'that's not right,'** and it learns from it.
- **Privacy by design:** it only processes Sam's hands and his guitar. Nothing is saved from the video unless he chooses to save it.

**S3, bold: it comes on stage with him.** At his first open mic, Sam wears one earbud. The Practice Partner hears his guitar, and if he loses his place, it quietly cues him: *'Chorus, G.'* The help moves from his bedroom to the moment that actually scares him. It listens only to his instrument, not the crowd. Pain 5, the freeze, gets solved where it happens.

**Mission check:**
- **S1** passes the 'without,' but it fixes only half the problem.
- **S2** passes because it never guesses on a correction and only processes Sam.
- **S3** passes because it listens only to his instrument, never the room.

They work in different ways. S1 corrects, S2 teaches over time, and S3 is with him when it counts."

## 7. Close
"**To recap:** we're starting with people learning a skill with their hands, and the first one is Sam on guitar. The MVP is the Practice Partner: live correction plus memory, it corrects only when it's confident, the sound is the proof, and it never processes anyone who didn't agree. Then home repairs, and much later, dangerous moments, once it has earned trust.

**What would change my mind:** the risk is that 80% isn't good enough to coach. I'd watch **of corrections the tutor gives, the % the learner marks 'not right' or ignores and keeps playing the same way.** If that's high, it's teaching wrong things, and I'd raise the confidence bar before adding anything. I'd also check whether **of learners who practice with it in week 1, the % still practicing with it in week 4** holds up. If it doesn't, it's a party trick, not a habit.

**Imagine Sam, six months from now, on a Thursday night at an open mic.** His hands are shaking. He plays the first bar of the song he got stuck on for a year, and it rings clean. He hits the chorus without needing the cue. When he looks up, the room is clapping, and he's not frozen anymore."

---

## A second approach: pick by "who is this life-changing for?"
Instead of "where is a mistake cheapest," pick the group for whom real-time sight is independence: **people who are blind or have low vision.**
- **Purpose:** "People don't want an AI that sees. They want to do things on their own, without waiting for someone."
- **Core problem:** *"I have to wait for someone to be my eyes, even for small things, and I hate asking."* · **Hurts most when:** I need to see something right now **AND** no one I trust is around.
- **Why OpenAI:** Be My Eyes built "Be My AI" on OpenAI's vision models, and OpenAI's GPT-4o launch demo showed a blind user hailing a taxi.
- **2×2:** wrong answer is a hassle vs. dangerous × at home vs. out in the world. Start: at home, a hassle (mail, clothes, expiry dates). Last: crossing streets, medicine labels — it says what it sees and how sure it is, never "safe to cross."
- **Person:** Maya, 34, lost her sight at 25, lives alone, video-calls her sister to read her mail.
- **MVP: Ask what you need.** She asks her actual question; it answers only that, knows her home and things, always says how sure it is, guides her when unsure ("tilt the letter, there's glare"), reads the exact text for medicine and money, and never describes faces of people who didn't agree.
- **S3, bold:** it handles the whole errand: reads the bill, spots a $40 jump, and with her OK calls the utility.
- **Trade-off to say:** "I'm choosing a smaller group where the need is extreme over a bigger group where it's nice-to-have. If it works for someone who can't double-check it, the quality bar is set for everyone."

---

## Lessons from this mock
- **Keep the purpose and the segment connected.** The mock opened with "people freeze in unfamiliar situations" and landed on guitar practice; the interviewer had to build the bridge. Say it: learning a skill is the safe version of an unfamiliar moment.
- **Don't claim no competitor is close.** Gemini Live has camera sharing and Meta has camera glasses; Gemini also has memory. Lead with "where we can lead," not "only we."
- **Size the segment as a category** (skills learned with your hands), and say why the example is the hardest test (guitar needs sight and sound in the same second).
- **Name the costly mistake without being asked:** a false correction is worse than a missed one for a learner who already doubts himself.
- **Keep S3 on the prioritized pains,** and end the Imagine on the person, not the AI ("I'm proud of you").
