# Solved PS — "Design a product that helps people make up their minds before an election."
*Practice question (not a reported OpenAI question) — drill Dec 16. Arpit set up the scope (local races and ballot measures), the mission and Why OpenAI; 2×2, pains, solutions and close worked through as model answers. Spoken.*

---

## 1. Clarify
"Just to confirm: making up their minds means deciding how to vote, on candidates and on ballot measures? *(Yes, including local races. Scope is your call.)* I'll start in the US, and I'm answering as an OpenAI PM.

**Up front, the risk:** elections are high risk. A product that helps people 'make up their minds' can easily become a product that makes up their minds *for* them, which is election manipulation. So the rule from the start: **we inform, we never recommend.** The judgment stays with the voter."

## 2. Problem
"I see three different problems:
1. **Top-of-ticket races** (president, governor, Congress): the faces are known, coverage is everywhere, and many people vote along party lines.
2. **Local races** (mayor, sheriff, school board): people don't know the candidates, yet these choices shape their day-to-day life. Most people guess.
3. **Ballot measures:** the most painful. The language is confusing, and the only explanations people hear are paid campaign ads.

I'll focus on **ballot measures and local races**: everyday life is on the line, and there's very little neutral information."

**Three beats:**
1. **Purpose:** "People don't really want to research ballots. They want their vote to reflect what they actually want."
2. **Core problem:** *"I can't tell what I'm actually voting for, so I guess, or go with whichever ad I heard most."*
3. **Hurts most when:** it changes my daily life (taxes, rent, schools, police) **AND** the only explanations I've heard were paid for.

## 3. Why OpenAI + mission
"People already bring election questions to ChatGPT. Helping them understand their actual choices, on the races and measures that touch their daily lives, is a direct benefit to people, and fits OpenAI's mission. It also has to be done more carefully here than anywhere else: in 2024, OpenAI already pointed voting-procedure questions to CanIVote.org rather than answering them itself.

**Mission:** Help people understand what's on their ballot, **without ever telling them how to vote, or showing different people different arguments,** so that their vote reflects what they actually want."

## 4. Who (2×2)
"Of everyone involved (candidates and campaigns, governments and election officials, voters), I'll build for **voters**: they have the biggest unmet need. Campaigns already have plenty of tools.

I'm deliberately **not** segmenting by party loyalty or by who can be persuaded. That's how campaigns target people, and it's exactly what this product must never do.

| | Ballot measures | Local races |
|---|---|---|
| **New to this ballot** (first-time, or just moved) | **Marcus, 26, just moved to Denver. His first ballot here has 9 measures written in legal language.** ← **START** | Doesn't know a single name for sheriff or school board ← **NEXT** |
| **Lived there for years** | Still confused by the wording, goes with whichever ad they saw most ← **THEN** | Knows the names and the local issues ← **LAST** |

I'll start with **ballot measures for people new to the ballot**:
- **The pain is sharpest there:** confusing legal language, and the only explanations come from paid ads.
- **It's the safest place to start:** a measure has fixed text, so we can explain what it does by quoting it. With candidates, there's little reliable information about local people, and a made-up claim about a real sheriff candidate is unfair and a legal problem.
- **New voters have no history to fall back on,** like party habits or neighbors' opinions."

## 5. Pains
"It's a Sunday, a week before the election. Marcus, 26, moved to Denver eight months ago, and his mail ballot is on the kitchen table. There are nine measures. One reads: *'Shall the city of Denver's taxes be increased by $34 million annually…'* There's a 100-page voter guide (Colorado's 'Blue Book') next to it, unopened. He's heard two radio ads about the measure, one for and one against, and they seem to describe two different measures.

What we're trying to prevent: *'I voted yes because an ad said it would help schools. I found out later it raised my rent, and I would have voted no.'*

1. **He can't tell what a yes vote actually does.** *'On one measure, yes means repealing something.'*
2. **Everything he hears is paid for.** *'"Coloradans for Safe Streets" sounds neutral, and I have no idea who's behind it.'*
3. **He doesn't know what it means for him.** *'I'm new here. I rent. Does a property tax measure even touch me?'*
4. **The official guide is too long.** *'It's fair, but I'm not reading 100 pages.'*
5. **He guesses or skips.** *'I'll vote no on anything with "tax" in it, or leave it blank.'*

I'll solve **1 and 3**. Pain 1 is the core problem. Pain 3 is the one only a new resident has. **Pain 2 becomes a rule:** whenever we mention a campaign, we show who funds it, from public filings. **Pain 4** goes away once pain 1 is solved; the Blue Book becomes the source we quote. **Pain 5** is the outcome we're preventing."

## 6. Solutions
"**S1, the model alone: plain-language summaries.** Each measure rewritten in simple words. That helps pain 1, but summaries are where bias hides: 'a tax increase' vs. 'school funding' can tip a vote, and nobody can check the wording. It also says nothing about what it means for him. It fails the 'without.'

**S2, adding what ChatGPT brings: Ballot Explainer. This is my MVP.** For each measure on his ballot (from his address, using the official sample ballot):
- **What a yes does and what a no does, one sentence each, next to the exact ballot text,** with links to the official source: the measure text, the Blue Book, the city's cost estimate.
- **What it means for him, only if he chooses to share:** optional questions like 'Do you rent or own?' Then facts about effects, never a verdict: *'Property tax increases are often passed on to renters. The city estimates [$X] a year for a typical home.'*
- **The strongest case for and against, side by side, the same length,** taken from the official guide, not written by us.
- **Who's paying:** each campaign's top funders, from public filings, next to its argument.
- **If he asks 'how should I vote?':** it won't pick. It asks what matters most to him and shows which side of each measure lines up with that, in his words.

**Rules that make it safe:**
- **Everyone gets the same explanation and the same arguments.** Only the 'what it means for you' part changes, and only from facts he chose to share. No guessing anyone's party from their chats.
- **Nothing he shares about how he plans to vote is saved,** used for training, or used for ads.
- **Every explanation is reviewed before the election** by nonpartisan reviewers from both sides, against the source text.
- **Voting logistics** always go to official sources.

**S3, bold: it follows the measure after the vote.** A year later: *'Last year you looked at the $34M measure. It passed. From the city's own reports: 3 of the 5 promised rec centers are open.'* Campaign promises get checked against what actually happened, in front of the voters who heard them. Next time, Marcus decides based on a track record, not an ad.

**Mission check:** S1 fails (our wording, can't be checked). S2 passes (same arguments for everyone, every line sourced, never picks a side). S3 passes (official outcomes, never 'so vote no next time'). S1 rewrites, S2 explains and links to the source, S3 tracks what happened."

## 7. Close
"**How I'd know it's working:**
- **North Star:** of users who opened an explanation for a measure, the % who correctly answer an optional one-question check: 'What happens if this passes?'
- **Neutrality gate, before and during the election:** reviewers from both sides grade every explanation for slant; the % of explanations flagged as slanted by either side must stay below [X], or that explanation comes down until fixed.
- **What we never measure:** how people voted, or whether we changed anyone's vote. That's not our goal, and measuring it would pull the product toward persuasion.

**What would change my mind:** if reviewers from one side keep flagging slant we can't fix, the product isn't neutral enough to exist on that measure. I'd rather show only the exact text and the official guide than ship an explanation one side can't trust.

**Imagine Marcus the Sunday before the election.** Twenty minutes, nine measures. For the first time, he knows what a yes vote on each one actually does, and who paid for every ad he heard. He fills in every line, none left blank. A year later, his phone tells him what his vote helped build."

---

## Lessons from this drill
- **Name the manipulation risk in the first minute, and turn it into a rule:** inform, never recommend.
- **Don't segment by persuadability** (party loyalty, swing voters). Say out loud why not; it's a strong safety signal.
- **Start where the facts are fixed** (ballot measures) before people (candidates), where errors are unfair and legal problems.
- **Personalize the effects, never the arguments.** Everyone sees the same case for and against.
- **The mission needs a "without."** "Help people make informed opinions" had none.
- **Don't measure votes.** Measure understanding and neutrality.
