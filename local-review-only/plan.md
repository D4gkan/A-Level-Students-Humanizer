# Original development plan

> Archived for context. For current instructions, see [the README](README.md). Private drafts and interview answers are excluded.

**Status: version 1.0 reached on 26 December 2026.** Later improvements go in `log.md`.

Started 26 December 2026. Research behind it is in `research.md`. Every change goes in `log.md`.

## Goal

Build a skill called `human` that makes Claude write the way the writer writes, first for work inside this project and later anywhere else it is useful.

It works when two things are true:

1. The writer reads a new text and would send it with few or no edits.
2. The text keeps all the facts. Sounding better never excuses changing what was said.

AI detector scores are a side measurement. They are useful for spotting problems, but they are not the target, for the reasons below.

## What the research changes about the plan

- **Removing AI words is only the start.** Every humanizer skill I read works from a list of bad patterns. That gets you clean, neutral text, which is still nobody's voice. The part worth building is the voice profile.
- **Samples matter more than rules, and rules matter too.** In one study, models given an author's real samples beat models given none on every measure. Going from 2 to 10 samples added little. So a few good samples per type of writing is the right amount, and we don't need hundreds.
- **Casual writing is the hard part.** The same study found models copy news and email style well and blog or forum style badly. We should test casual writing the most.
- **A skill alone will probably not pass GPTZero or Turnitin.** One of the open source humanizers tested itself honestly and still scored 99 to 100% AI on the trained detectors, GPTZero included. I won't promise a pass.
- **Your own edits can keep an AI skeleton.** When you edit an AI text, its structure tends to survive. Your interview answers, written from nothing, will be the cleanest evidence of how you write.

## Steps

### 1. Research (done)
How AI writing gets spotted, how Turnitin and GPTZero work, what the GitHub projects do.

### 2. Ten sample texts (written, in `samples.md`)
Ten texts in deliberately typical AI style. Each one is a different kind of writing, so we can see what stays the same in your voice and what changes with the situation.

### 3. Your first pass: make them human (the writer, done)
Rewrite each one so it sounds like a person wrote it. This shows which words you throw out and what you replace them with.

### 4. Your second pass: make them yours (the writer, done)
Edit your first pass until it sounds like you in particular. Keep both versions, because the difference between them is what separates "human" from "you".

For both passes, please don't use another AI tool or a grammar corrector, and don't fix typos on purpose. Those would hide the patterns we are looking for.

### 5. I compare the versions (Claude, done, in `voice.md`)
For each sample I look at original, pass 1 and pass 2, and record:

| What | Examples |
|---|---|
| Words | what you cut, what you swap in, words you repeat, fillers, slang |
| Sentences | length, how much it varies, run-ons, fragments, how you start them |
| Punctuation | commas, capitals, apostrophes, dashes, emoji |
| Structure | what comes first, what you delete whole, lists or paragraphs, how you end |
| Attitude | how sure you sound, jokes, politeness, how you disagree |

A habit becomes a rule only if it shows up in at least 3 samples. Anything less gets written down as a guess to check in the interview.

### 6. Interview (round 1 done, in `interview.md`)
Questions come in small rounds of about five. Some are about your habits, and some ask you to just write something, such as telling a friend about your week. The questions depend on what step 5 leaves unclear, but they will cover:

- who you write to, and how you change between a friend, a teacher or boss, and a stranger
- words you love, and words you would never use
- how you explain something, argue, complain, apologise and say thanks
- which of your habits you want kept and which are just typos to fix

That last one is a real decision. Your messages here use lowercase and skip apostrophes, and I need to know whether the skill should do that too.

### 7. Voice profile (draft 0.1 is in `voice.md`)
I write `voice.md` with your tone, your words, your banned words and your sentence habits, each with a real example from your writing. You correct it until you agree with it.

### 8. Skill version 0.1 (Claude, done, in `a-level-students-humanizer/SKILL.md`)
Planned contents:

- `SKILL.md`: when to use it, the order of work, the hard rules (keep facts, quotes and numbers)
- the voice profile, split by situation
- a short list of AI patterns to remove, with your habits overriding it wherever they conflict
- before and after pairs from your own edits

### 9. Test and fix until it works (round 2 is in `tests/round-2.md`)
Each round:

1. I write 5 new texts with the skill, on topics we haven't used, at least 2 of them casual.
2. You mark each one: **me**, **close** or **not me**, and change whatever is wrong.
3. I run a check for banned words, sentence length spread and lost facts.
4. Optional: we run them through a detector, next to something you wrote alone. If your own writing gets flagged too, the score tells us nothing about the skill. Rounds 1 and 2 both scored 100% AI, so we are now testing how much Claude can change in your own draft before the score moves (`tests/detector-check/`).
5. I change one or two rules, record why, and we go again.

The tests use new topics, because all ten samples have now been used for the voice profile.

**Update after the detector check:** the tests now start from rough drafts the writer writes, because that is what worked. Claude fixes them lightly and the writer marks the result.

**We call it version 1.0 when** three new drafts in a row are marked "me" after the edit, with no lost facts.

## Logging

`log.md` gets an entry for every change: date, version, what changed, what evidence caused it, and whether the next test got better or worse. If a change makes things worse, we undo it and the entry stays, so we don't try it twice.

## Open questions

1. Which language or languages should the skill cover? The samples are in English for now. A second language needs its own samples, because habits don't carry over.
2. What will you mostly use it for: chat replies, project documents, posts, school or work writing? If there is one main use, I will weight the tests towards it. If it includes graded work, check that your school allows AI help, since a skill that sounds like you doesn't change that rule.
