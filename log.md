# Change log

Newest at the top. Each entry says what changed, why, and what happened next.

## 1.10, 26 December 2026
- **Asked:** look at other humanizer skills on GitHub and improve ours.
- **Found:** almost all of them only change words. The most useful idea is to put real writing by the person inside the skill, because samples work better than a description of the style. Our skill had made-up examples in that place, and the opinion example came from a style that failed the detector.
- **Changed:** the made-up story and opinion are replaced with five short pieces the writer really wrote: a story, an explanation, teaching, an opinion and a formal email. Nobody is named in them.
- **Added:** gaps like [price] and fewer questions, no added promises or apologies, say the point once, name feelings and things plainly, and take out words Claude added to a draft when they are not needed.
- **Left out:** tricks made only for detectors, and rules that would hurt the voice, like removing all adverbs.
- **Includes:** everything from 1.9, which was not saved yet when this was made.
- **First test:** a post about flipping CS2 items for beginners (`tests/benchmark/3-cs2-flipping.txt`), written from facts the writer gave, without copying whole sentences from the samples. There were too few facts about [learning platform] for a full post. **Score:** 100% AI.
- **What it may mean:** this post had true facts but avoided the writer's sentences. The lessons post had many of the writer's own sentences and got 96% human. So the sentences seem to matter, and facts alone do not. These are only two texts on different topics, so it is not proof.
- **Samples in the skill:** they did not change the score here. If they help the voice is not known yet.
- **Corrected:** the skill file said that the writer's facts and sentences help the score. It now says sentences. This is a draft for 1.11, not on a card.
- Details of the research are in `research.md`.

## 1.9, 26 December 2026
- **Benchmark:** the writer used 1.8 in another chat for a long description text and got a high AI score. The text is not saved here, because it describes a real place and real people. It was checked for the voice only, and no new version of it was written.
- **Rule it broke:** "I observed that" two times. It is in the writer's notes, but it is one of the four rows that are always changed. "Occasionally" is also in the notes, so it was right to keep it.
- **Not like the writer:** 19 to 20 words in a sentence (the writer has 27), no sentence over 40 words, and 17 of 44 sentences start with "There", "The", "It" or "They". It also mixes past and present.
- **Maybe added by Claude:** at least six general thoughts are not in the notes in the folder. The chat where the text was written is not there, so the writer may have said some of them in it.
- **Why:** the skill had no plan for describing a place or an event, and the final check did not say to search for the words in the table.
- **Added:** a plan for descriptions, a word by word check against the table, a rule that general thoughts count as opinions, a rule to keep strong words from the writer's own notes and to ask when notes may come from an AI tool, two AI patterns, and that reports that are handed in count as graded work.
- **Correction:** Claude first compared the text with handwritten pages and said it had lost the writer's strong words and surprise. The writer said those pages are AI text, so that finding was wrong and is removed. The sentence length numbers come from the writer's older writing and are not affected. Later the writer said the facts in them are right and only the writing is AI. It is not known yet if the typed notes are the writer's own.
- **Result:** given to the writer to save, on a corrected card.
- **First benchmark for 1.9:** a post for parents about the Saturday lessons (`tests/benchmark/1-saturday-lessons.txt`), written only from facts the writer gave before. Five small things were added and listed for the writer. **Score:** 96% human, reported by the writer. This is one result for one post built from real facts and from sentences the writer wrote before, so it says nothing yet about opinions, exam answers or made-up texts. The writer has not said yet if it sounds like them.
- **Second benchmark for 1.9:** can it rewrite an AI text in the writer's voice? None of the ten samples was long enough and no two everyday ones share a topic, so Claude wrote a new AI-style text about used phones (`2-used-phone-original-ai.txt`) and rewrote it (`2-used-phone-rewrite.txt`). No experiences were added. **Score:** 100% AI. The writer gave one score without naming the file, so it is read as the rewrite. The original's score is not known. This matches most earlier rewrites of AI texts: the voice changes, the score usually does not.
- **Next version:** the skill file now says this plainly. It is a draft for 1.10 and not on a card yet.

## 1.8, 26 December 2026
- **the writer's answer:** the skill is for everything except graded university work.
- **Changed:** the skill writes the whole text by itself for posts, messages, lesson materials and project texts, and does not ask for a draft first. It asks at most two short questions when an opinion or a true detail is missing.
- **Kept:** it never makes up experiences or opinions for the writer, and graded work starts from the writer's own draft.
- **Shorter:** the detector table is now two sentences, because the score matters less for these texts. The numbers are still in this log.
- **Includes:** the richer words from 1.7.
- **Next:** try it on a text that the writer will really use.
- **Result:** saved by the writer on 26 December 2026. This is the version in use.

## 1.7, 26 December 2026
- **Voice:** the writer said the richer words in 24, 25 and 26 sound right, so they are in the skill for opinions, explained answers and serious texts. Stories and chat stay simpler.
- **Added:** longer sentences for opinions, "to be honest" at most once in a text, fewer "was waiting" forms in stories, and the start of text 26 as an example.
- **Dropped:** the test with 4 or 5 sentences from the writer. The writer wants the skill to write whole texts and does not want that way of working.
- **Stopped:** new texts made to change the GPTZero score.
- **Replaced right away by 1.8.**
- **Kept:** work that the writer hands in at university starts from the writer's own draft, and the skill shows the real numbers for texts written from nothing.
- **Result:** given to the writer to save.

## Richer words did not help the score, 26 December 2026
- **Results:** 24, 25 and 26 were all 100% AI. They had human numbers for sentence length, word length and idea words, so those numbers are not what GPTZero reacts to.
- **Total for long opinions and exam answers from nothing:** 4 of 14 passed, and none of the last seven. Opinions 2 of 8, exam answers 2 of 6. School hours failed four times and second language four times, each in a different style.
- **Tried so far on these types:** the writer's sentence shapes, new shapes, events, and richer words. None of them worked reliably.
- **Decided:** no more opinions or exam answers from nothing for now.
- **New question:** how much of a text has to be the writer's? The writer writes 4 or 5 messy sentences on the topic of 26, and Claude builds the text around them and logs the share that is the writer's. Known so far: `how-i-became-a-teacher.txt` passed with about 57% of the text in the writer's own word runs.
- **Richer words:** they stay only if the writer says they sound right. Not answered yet.
- **Skill:** the numbers are corrected in the file as a 1.7 draft. No new save card yet.

## Humanizer versions of 22 and 23, 26 December 2026
- **Saved:** `tests/humanizer/`. For comparison only. The writer said the words are wrong and the voice is lost.
- **What the tool did:** about half of the original words are left. It removed all ", and" and ", so" joins (40 and 21 per 1,000 words before, 0 after), made sentences shorter (18 to 14 words, 16 to 15), and changed most "was waiting" forms to "waited" (16 and 21 per 1,000 before, 0 and 5 after). It used "the" about 40% less and slightly longer words.
- **Interesting:** the shorter sentences go the other way from the writer and the student essays. "Was waiting" forms are something Claude took from the writer's trading story and used too often.
- **It broke facts:** the husband now speaks for the aunt "at work (bank)" and not at the bank, and it is not clear anymore if the tourist or the friend had the good grades.
- **Not decided:** nothing goes in the skill from this until the scores of these two versions are known.
- **Result:** 24, 25 and 26 were 100% AI. Still waiting for 22 and 23 after the humanizer.

## Real human writing, 26 December 2026
- **Asked by the writer:** deeper research on AI signs, real student answers, Reddit and Twitter, and a bigger vocabulary.
- **Used:** 1,114 student essays, 15,000 Reddit comments and about 91,000 words of tweets from public collections. Details and sources are in `human-writing.md`.
- **Found:** Claude's texts are simpler than the writer's and than student essays. Shorter sentences, shorter words, and far fewer idea words. In opinions and exam answers the writer has 17 and 28 of them per 1,000 words, and Claude had 0 to 3.
- **Own mistake:** the "stay simple" and "say it plainly" rules were followed too far. The writer was right that the vocabulary needs to grow.
- **Also found:** Claude used "to be honest" about 200 times per 100,000 words. People almost never do.
- **Test:** 24 (school hours) and 25 (second language) are the same topics as the ones that failed twice, 26 (social media and friendship) is new. They have longer sentences (25 to 29 words) and 17 to 27 idea words per 1,000. They use fewer of the old sentence shapes. The opinions are made up.
- **Decided before the scores came in:** if two or three pass, this goes in the skill for opinions and exam answers, after one more round on new topics. If none or one passes, richer words are kept only if the writer likes the voice better.
- **Skill:** not changed yet.
- **Result:** all three were 100% AI. See the next entries up.

## Opinions and exam answers, round 1, 26 December 2026
- **Why:** the writer wants to keep improving texts written from nothing, bit by bit. Opinions (2 of 5) and exam answers (2 of 4) are the weak types, and stories pass most often (4 of 5).
- **Comparison:** 20 and 21 in `tests/pattern-check/` are the writer's own opinion and exam answer with spelling and small grammar fixes. They are short (115 and 142 words), so their scores are less certain.
- **One change:** 22 and 23 have the same topics, opinions and about the same length as 17 and 18, which were 100% AI. The points are now made through things that happened to people, and not through general claims. All of it is made up.
- **Side effect:** telling events also means more past tense and fewer of the writer's sentence shapes. The writer's own word pairs went from 48% in both to 35% and 36%. We can't separate those in this test. Past tense alone did not pass before (text 2).
- **Decided before the scores came in:**
  - 20 and 21 are flagged: GPTZero has a problem with this kind of text, also when the writer writes it.
  - 20 and 21 pass, 22 and 23 pass: telling it through events helps. Try two new topics before it goes in the skill.
  - 20 and 21 pass, only one of 22 and 23 passes: not clear, so test the one that failed on a new topic.
  - 20 and 21 pass, 22 and 23 fail: events alone are not enough. The next try is events told with more of the writer's own sentence shapes.
- **Result:** 20 and 21 passed, 22 and 23 were 100% AI. GPTZero accepts these types when the writer writes them, and events alone did not help.

## 1.6, 26 December 2026
- **Detector:** it is GPTZero, version 2026-11-04-base. Its number is the probability that the document is AI, and not how much of the text is AI. So "77% human" does not mean that 23% of the sentences are AI.
- **Results:** 16 was human (no number given), 17 and 18 were 100% AI. That is the "one passes" outcome: the new shapes fix the repeating but not the score.
- **Total for long texts from nothing:** 10 of 17 passed, 2 partly, 5 failed. Stories 4 of 5, explanations 2 of 3, opinions 2 of 5, exam answers 2 of 4. These are small numbers.
- **Changed:** the skill now shows these numbers. Texts that the writer hands in, or where the score matters, start from the writer's own draft.
- **Added:** the 17 new shapes, the new joining words, the word changes, and text 16 as the example. The old example had the two phrases that kept repeating.
- **Report:** saved in `detector-reports.md`. It blames "because", "and" and "however" again.
- **Decided:** no more work on the score for texts written from nothing, unless the writer asks. The skill can still get better with more of the writer's writing.
- **Result:** given to the writer to save.

## Five new answers from the writer, 26 December 2026
- **New samples:** an opinion, a first chess lesson, a busy week, a formal email and an exam answer (`tests/real/5` to `9`). One private line was left out of the files.
- **New shapes:** 17, in five new groups: opinion, two sides, teaching someone, busy time and formal email.
- **New words for this voice:** meanwhile, moreover, luckily. "You" is fine for people in general.
- **Less repeating:** the two phrases that were in 8 of 10 samples are now marked to be used rarely.
- **Test:** the three topics that failed, written again with mostly the new shapes and without those two phrases. 16 is driving, 17 is school hours and 18 is second language, in `tests/pattern-check/`. 359 to 392 words. The stories, experiences and opinions are made up.
- **Decided before the scores came in:** if two or three pass, the new shapes help. If one or none passes, more shapes fix the repeating but not the score.
- **Email:** the writer's own email with a light fix is `19-your-email-fixed.txt`. "Until the deadline" became "by the deadline", because the first one can be read the wrong way.
- **Skill:** all of this is in the 1.6 draft. The save card comes after these scores.
- **Result:** 16 was human, 17 and 18 were 100% AI. See 1.6.

## Scores for the 10 longer samples, 26 December 2026
- **Passed (99% to 100% human):** 2, 3, 6, 7 and 10.
- **Partly human:** 5 (77%) and 8 (54%).
- **100% AI:** 1, 4 and 9.
- **Total for the longer and closer way:** 9 of 14 passed, 2 partly, 3 failed. The short samples had 0 of 10 fully human, so longer texts do better, but it is not reliable.
- **Wrong prediction:** 1 was expected to do best and failed, and 7 was expected to be weak and got 99%.
- **Compared again:** the writer's own word pairs are 41% to 63% in the passed texts and 47% to 54% in the failed ones, and the lengths are the same. So closeness and length do not explain which long text fails.
- **Report:** saved in `detector-reports.md`. Again it blames linking words and long sentences, which the writer uses too.
- **Word changes from the writer:** "is a really good question actually" only when somebody asked a question, "I observed that" is now "I saw that", "gradually" is out, and "several" is now "many". The writer used all of these in their own texts, but would not choose them. "Observed" and "gradually" are changed in drafts too, "several" only when Claude writes.
- **Skill:** changed in the file as a 1.6 draft. The next save card waits for new writing from the writer, so the new shapes can go in at the same time.

## 10 longer samples with version 1.5, 26 December 2026
- **Made:** 3 stories, 3 opinions, 2 explanations and 2 exam answers on new topics (`tests/samples-1.5/`), 346 to 380 words each. The stories, opinions and experiences are made up.
- **Closeness:** 41% to 63% of the words are in the writer's own word pairs. The texts that passed before had 39% to 63%.
- **Closest to the real sentences:** 3 and 1. **Loosest:** 7, 8 and 9. If some fail, these three are the most likely.
- **Repetition is a real problem:** "to be honest [X] is difficult, and [Y] can really be hard" and "is actually fun because" are each in 8 of the 10 texts. The rule about not using the same set every time was not followed well enough, because there are too few shapes that fit a general topic.
- **What would fix it:** more of the writer's own writing, so there are more shapes to choose from.
- **Result:** 5 passed, 2 were partly human, 3 were 100% AI. See the next entry up.

## 1.5, 26 December 2026
- **Results:** texts 14 and 15 were both 100% human, so four out of four passed with the longer and closer way: a story, an explanation, an opinion and an exam answer.
- **Added:** the rule for texts from nothing when the score matters: at least 300 words, shapes followed closely in at least half of the sentences, 10 or more different shapes.
- **Added:** seven shapes or changes to shapes from the writer's real sentences, a "Good side" group, and text 14 as an example.
- **Added:** do not write simpler than the writer.
- **Still true:** short texts from nothing mostly fail (8 of 10 were 100% AI), and three long texts that followed the shapes loosely (5, 7 and 8) failed. For short texts, the writer writes a few messy sentences first.
- **Limits:** four texts on one detector. The shapes come from a small amount of writing, so many long texts will start to repeat the same phrases.
- **Not known yet:** if 14 and 15 sound like the writer.
- **Result:** given to the writer to save.

## Detector reports saved, and two new topics, 26 December 2026
- **Missing before:** the writer asked if the detailed reports were used and logged. Only the conclusions were in this log. Now every reported sentence is in `detector-reports.md`, and `ai-signs.md` compares the labels with the writer's own writing.
- **Found:** linking words, long sentences and chains are just as common in the writer's own texts that passed. Only very common words are a possible difference: Claude writes simpler than the writer.
- **Texts 12 and 13:** both 100% human. The writer said they sound like their own writing. The short versions on the same topics were 100% AI two times. So longer and closer to the writer's sentences looks like what matters, but we changed both together and don't know which one does more.
- **Next test:** two new topics the same way, 14 (opinion on group projects) and 15 (exam answer on sleeping late, with firstly, secondly, lastly). The opinions are made up.
- **Decided before the scores came in:** if both pass, the skill gets the rule "at least 300 words and close to the real sentences". If one or both fail, the skill says it works sometimes.
- **Result:** both 100% human. See 1.5.

## Reruns, and one last test, 26 December 2026
- **Reruns:** samples 2 and 7 were 100% AI again, and pattern text 3 was 100% human again. The detector gave the same result all three times.
- **Correction:** the 10 scores came from separate files, so they stand. `all-10.md` was only used to get the detailed report.
- **Voice:** the writer said all 10 samples sound right.
- **Test:** the dinner and fridge texts again, longer (over 300 words) and closer to the writer's real sentences. They are 12 and 13 in `tests/pattern-check/`. Same topics, so mostly the length and closeness change. The dinner story and all opinions are made up.
- **Decided before the scores came in:**
  - Both pass: length and closeness matter. Try two new topics the same way before the skill says so.
  - One passes: it is not reliable enough, and the skill says that.
  - Both fail: stop working on the score for texts written from nothing. The skill is finished as a voice tool, and uses the writer's draft when the score matters.
- **Result:** both 100% human, so the first outcome. See the next entry up.

## 10 samples mostly failed, 26 December 2026
- **Scores:** 1 was 68% human, 24% mixed, 8% AI. 9 was 63% human, 36% mixed, 1% AI. The other eight were 100% AI. The writer said 1 sounds right.
- **Wrong claim:** 1.4 said Claude can write stories, opinions and explanations from nothing and pass. Five passes were too few to say that. The total with the shapes is now 5 passed, 2 mixed and 11 failed, out of 18.
- **Wrong prediction:** 9 used few shapes and was expected to fail, but it came second. Text 4 follows the shapes closely and failed.
- **Compared:** length, sentence length, commas, and how much of each text is in the writer's own word runs. Texts that passed were usually longer (198 to 337 words, the samples are 150 to 198) and had more of the writer's two word runs (39% to 55%, the failed ones 19% to 40%). Both groups overlap, so neither is a rule.
- **Possible problem with the test:** the report quotes titles like "2. Story first dinner", which are only in `all-10.md`. So at least one run used the file with all the texts together. Texts 2 and 7 should be run again alone.
- **Also not known:** if the detector gives the same score twice. Pattern text 3 passed before, so running it again would show that.
- **Not turned into rules:** the reasons in the report. They mark words like "and", "because" and "then", which the writer uses all the time.
- **Skill:** the claim is corrected in the file as a 1.5 draft. No new save card until the reruns are in.

## 10 samples with version 1.4, 26 December 2026
- **Made:** 3 stories, 3 opinions, 3 explanations and 1 exam answer, all on new topics (`tests/samples-1.4/`). Claude wrote all of them from nothing. The stories and opinions are made up.
- **Checked:** no four word phrase is in more than two of the texts. The word check found topic words and the writer's own words, and "memorise" was swapped.
- **On purpose:** 3 and 9 use fewer of the shapes, and 10 follows the exam answer plan, which has no shapes and has not passed before in this form. Their scores show how much the shapes matter.
- **Result:** 8 were 100% AI, 1 was 68% human and 9 was 63% human. See the next entry up.

## 1.4, 26 December 2026
- **Added:** the seven explaining shapes, and a rule to use them for explanations.
- **Why:** both explanations written from nothing with these shapes passed (100% and 98% human). Bread had failed three times before with the story and opinion shapes, so the shapes look like the missing part.
- **Added:** "people usually" and not "I usually" when the writer has not done the thing.
- **Removed:** the note that explanations fail.
- **Not turned into a rule:** the one sentence the detector was unsure about in text 11.
- **Limits:** two texts on one detector. Both used the same seven shapes in the same order, so more samples are needed or explanations will start to look alike. There are no shapes yet for formal emails or messages.
- **Not known yet:** if 10 and 11 sound like the writer.
- **Result:** given to the writer to save.

## Explanation test with real explaining shapes, 26 December 2026
- **New sample:** the writer explained how buying and selling gaming items works (`tests/real/4-trading-explanation-draft.txt`). It is the first text we have where the writer explains how something works.
- **New shapes:** seven, listed under "Explaining" in `sentence-shapes.md`.
- **Test texts** in `tests/pattern-check/`: 9 is the writer's own text with a light fix, 10 is bread again, 11 is noise cancelling headphones. 10 and 11 were written by Claude with the new shapes.
- **Why 9 is there:** if the writer's own explanation is flagged, the detector has a problem with explanations in general and not with Claude's style.
- **Skill:** not changed until the results are in.
- **Result:** 9 and 10 were 100% human, 11 was 98% human. See 1.4.

## 1.3, 26 December 2026
- **Results for texts 7 and 8:** both 100% AI. The writer said they sound right.
- **Wrong guess:** removing "you" and "should" did not help, and telling the explanation as a story did not help either. That rule was taken out of the skill.
- **Not turned into rules:** the detector's reasons this time were simple words and joined sentences. Those are how the writer really writes.
- **Seen, not proven:** the three texts that passed have 16% to 26% of their words in the writer's own word runs, and the three explanations have 9% to 13%. There are no shapes from the writer explaining a fact, so more own wording may be what is missing.
- **The skill now says:** stories and opinions from nothing can pass, explanations have failed three out of three, so ask for a few of the writer's own sentences first when the score matters.
- **Included from 1.2.1:** "grown person" is now "adult".
- **Next test:** an explanation the writer writes from their own head, which also gives new shapes.
- **Result:** given to the writer to save.

## 1.3 draft, 26 December 2026
- **Results for texts 4, 5 and 6:** opinion on uniforms 95% human, explanation of bread 100% AI, camping story 100% human.
- **Changed:** the sentence shapes are now part of the skill, for texts Claude writes from nothing. Added "some people say that" to the AI patterns, because the detector marked that sentence in text 4.
- **Learned:** the shapes work for stories and mostly for opinions, also on far topics. They are not enough for an explanation.
- **Difference found:** text 5 uses "you", "your" or "should" 12 times. The three that passed use them 0 to 2 times. Many of the marked sentences give instructions.
- **Next test:** the same bread topic in two ways. Text 7 tells it as a made-up experience. Text 8 only describes, with no instructions and no story.
- **Not on a save card yet:** waiting for 7 and 8, so there is one new version and not two.

## Pattern comparison, 26 December 2026
- **Why:** the writer wants the skill to work without a draft and still come up human on the detector.
- **Compared:** 20 patterns in the texts that passed and the texts that failed.

| Pattern, per 1,000 words | Passed | Failed |
|---|---|---|
| Commas | 16 to 42 | 47 to 79 |
| Past tense words (things that happened) | 43 to 64 | 0 to 25 |
| really, actually, extremely | 13 to 15 | 1 to 4 |
| Share of the text in the writer's own word runs | 57% to 96% | 0% to 3% |

- **No clear difference:** sentence length, how much it varies, vocabulary variety, "because", "so", "but".
- **Careful:** the passed texts are mostly the same person telling their own life, so past tense and "really" may come from the topic. The humanizer sample is not in the table: it passed too, with 0% of the writer's word runs and few of the word "really". So own wording is not the only way to pass.
- **Next test:** three made-up texts about buying and selling online, each trying a different pattern (`tests/pattern-check/`).
- **Result:** 1 and 2 came back 100% AI, 3 came back 100% human. Text 3 is the first one written from nothing that passed. It fills the writer's real sentence shapes with new content, and about 26% of it is in the writer's own word runs.
- **Voice:** the writer said text 3 sounds good.
- **Learned:** fewer commas with more "really" is not enough, and past tense is not enough. Copying whole sentence shapes is the best lead so far.
- **Next test:** the same method on topics far from the writer's own writing: an opinion on school uniforms, how bread rises, and a camping story. Texts 4, 5 and 6 in the same folder. The shapes are listed in `sentence-shapes.md`.
- **Skill:** not changed until those results are in.

## 1.2.1, 26 December 2026
- **Changed:** "grown person" is now "adult".
- **Why:** the writer read `tests/practice/phones-for-children.txt` and named that word. Everything else sounded right.
- **Tested:** the text is about 470 words, written by Claude from nothing on a new topic with the 1.1 rules. The detector said 100% AI.
- **Learned:** the plain style from 1.1 works for the voice on a new topic. The detector still flags every text Claude writes from nothing, now five out of five when rewrites of AI texts are counted too.
- **Not on a save card yet:** this small change waits for the next version.

## 1.2, 26 December 2026
- **Changed:** "horrified" is now "scared" and "after some time" is now "over time", also when they appear in a draft. Added a third way of working: Claude builds a text from sentences the writer already wrote.
- **Why:** the writer read `tests/practice/how-i-became-a-teacher.txt` and asked for those two words. The rest was marked good.
- **Tested:** that text is about 500 words. Claude chose the order and wrote the joining parts, and many sentences came from the writer's drafts and interview. The detector said 100% human.
- **Careful:** this way has passed once, so it is promising and not proven.
- **Result:** given to the writer to save.

## 1.1, 26 December 2026
- **Changed:** replaced "Keep it a little untidy" with "Say it plainly": statement, reason, simple example, and no added jokes. The story rule and the example at the end are plainer too.
- **Why:** the writer said the first cat paragraph "kinda sounds like me but something is off". Nearly every sentence was a small joke. A plainer second version was closer.
- **Undone:** the advice from 0.2 about odd details and side remarks. It was added to help with the detector, it did not help there, and it pushed texts away from the writer's voice.
- **Affects:** only texts Claude writes from nothing. Fixing the writer's own drafts works the same as in 1.0.
- **Result:** given to the writer to save.

## After 1.0, 26 December 2026
- **Tested:** one paragraph about cats that Claude wrote from nothing with skill 1.0. The writer's detector gave it 100% AI.
- **Learned:** nothing new, but it confirms the limit. Texts Claude writes or rewrites from AI are now four out of four flagged.
- **Changed:** the skill file now says "every time" and not "all three times". The version on the save card still has the old wording, which makes no difference to how it works.
- **Voice:** close but "something is off". See 1.1.

## 1.0, 26 December 2026
- **Changed:** short texts may change up to about 15%, sentences a reader could misread get reworded and reported, and texts for outside websites get a copy without private details.
- **Why:** the writer marked real tests 2 and 3 "me". With test 1 that makes three in a row, which was the rule for version 1.0.
- **Known limits:** all three marks are for drafts the writer wrote first. Only test 1 has a detector score. Texts Claude writes from nothing sound close, but were flagged 100% AI every time they were tested. English only.
- **Result:** given to the writer to save.

## Real tests 2 and 3, 26 December 2026
- **Skill version:** 0.4.3, no changes yet.
- **Test 2:** an explained answer about using AI for homework, about 110 words.
- **Test 3:** a message to a parent, about 100 words. All names except the writer's are left out of the files.
- **Careful:** both are short, so detector scores for them are weak evidence. The writer's mark counts more.
- **More changed than in test 1:** about 14% of the words in test 2 and 16% in test 3, over the skill's 10% limit. Most were small grammar words, which count for more in a short text. In test 3 two sentences were reworded because they could sound different from what was meant. The writer was told which ones.
- **Result:** both marked "me". No detector scores reported.

## 0.4.3, 26 December 2026
- **Real test 1 of 3:** the writer's own "about myself" draft, about 550 words, in `tests/real/`.
- **How much changed:** about 6% of the words, plus spelling, capitals and punctuation. One sentence about [learning platform] was moved. No new facts.
- **Left out for privacy:** the names of a teacher and a student. The draft in the folder has them removed too.
- **Changed in the skill:** time words for stories, keep slang, and remove phrases that only made sense as chat answers.
- **Result:** 100% human on the detector, and the writer marked it "me". That is 1 of the 3 needed for version 1.0. This text is new, so the skill now works on something it was not built from.
- **Next:** an exam-style answer and a formal email, because both tests so far were personal stories.

## 0.4.2, 26 December 2026
- **Changed:** five words added to the swap list: alongside, tutor, lead, assets, virtual. `about-me.txt` now uses the new words.
- **Why:** the writer read the text and named them. The flow was marked as good.
- **Learned:** the word script had already flagged four of the five, all except "lead", and Claude kept them as topic words. The skill now says to swap those too when an everyday word exists.
- **Result:** flow approved. Waiting for the writer's own draft.

## 0.4.1, 26 December 2026
- **Changed:** "firstly, secondly, lastly" is now the standard way to list points. Added "other than that" to the word list.
- **Why:** the writer read the light edit (text c) and said it is mostly their own writing, but they would use firstly, secondly and lastly.
- **Practice run:** rewrote an "About Myself" text from ChatGPT in the voice (`tests/practice/about-me.txt`). It does not count towards version 1.0, because it did not start from the writer's own draft.
- **Checked:** names, dates, places and projects from the original are all still there.
- **Result:** 100% AI on the writer's detector, as expected. So far all three tests where an AI wrote the first version and Claude did the rewriting came back 100% AI. Still waiting for a mark on the voice.

## 0.4, 26 December 2026
- **Changed:** "the writer writes first" is now the main way the skill works. Claude writing from nothing is for quick things and its own project replies.
- **Why:** the results of the detector check, reported by the writer. The detector has not been named.

| Text | Result |
|---|---|
| a) own writing, with typos | human |
| b) spelling fixed | 100% human |
| c) light edit, about 8% of the words changed from b | 100% human |
| d) humanizer tool | 100% human |
| Rounds 1 and 2, written by Claude | 100% AI |

- **Learned:** this detector recognises the writer's real writing, and fixing spelling and grammar does not change that. The difference is who wrote the first version.
- **Careful:** this is one text and one detector. Text d started as AI and still passed, so "human" from this detector does not prove a person wrote something.
- **Not chosen:** copying the humanizer tool. It passes, but the writer changed its words in every sample because they were not the right voice.
- **Next test:** a new rough draft on a new topic, so we know it works on text the skill was not built from.

## 0.3, 26 December 2026
- **Changed:** added a "the writer writes first" way of working to the skill, and made four clean texts for a detector check (`tests/detector-check/`). No third rewrite.
- **Why:** round 2 also came back 100% AI on the writer's detector.
- **Correction to 0.2:** the local score said round 2 was close to human, and the real detector disagreed. That score does not predict this detector, so it is not used as evidence any more.
- **Learned:** the detector's notes blame long joined sentences. Round 1 had shorter, cleaner sentences and also got 100%. So sentence length is probably not what decides the score. The writer's own writing is full of long joined sentences too.
- **Best explanation so far, not proven:** the detector recognises text written by an AI model, whatever style it is asked for. The research notes found the same for another humanizer skill, which scored 99 to 100% on GPTZero.
- **Next test:** a) own writing, b) spelling fixed, c) light edit, d) humanizer tool. This shows how much I can change before the score moves.
- **Changed in a) for privacy:** teachers' names removed. In b) and c) an unreadable part about the final place in the tournament was left out.

## 0.2, 26 December 2026
- **Changed:** rewrote all five texts from zero (`tests/round-2.md`), wrote one list of AI signs (`ai-signs.md`), and added sentence patterns and a "keep it a little untidy" part to the skill.
- **Why:** the writer ran round 1 through a detector and it came back 100% AI.
- **What was wrong with round 1:** the words were fine, the shape was not. One neat idea per sentence, similar lengths, every example fitting perfectly, and too many contractions.
- **Taken from the humanizer samples:** 53% of its sentences start with a time, a condition or a joining word, against 17% in the original AI texts. It has almost no contractions and no groups of three. Its formal words were not copied.
- **Checked with a local test.** GPT-2 measures how predictable a text is. This is the older, statistical way of detecting AI, and not what GPTZero or Turnitin use now.

| Text | How surprising the words are (higher is more human) | AI pattern score (lower is more human) |
|---|---|---|
| Original AI samples | 17 | 2.18 |
| Round 1 | 22 | 1.73 |
| Humanizer, pass 1 | 27 | 0.78 |
| Round 2 | 44 | 0.16 |
| the writer's interview | 52 | 0.01 |

- **Careful:** typos in the interview push its numbers up. Two older trained detectors were also tried and ignored, because they missed most of the original AI texts.
- **Not known:** what a real detector says about round 2. It could not be run from here.
- **Result:** waiting for a detector score and marks on round 2.

## 0.1, 26 December 2026
- **Changed:** wrote the first version of the skill (`skill/human/SKILL.md`) and five test texts (`tests/round-1.md`). Updated `voice.md`.
- **Why:** the interview answers and the Hikaru video transcript gave enough to start.
- **Corrected:** "however" and "implemented" are the writer's own words. The last version guessed they came from the humanizer tool.
- **Learned:** pass 1 came from a humanizer tool, so its text no longer counts as evidence. Real sentences average about 24 words. Strong feeling words are fine even when they are uncommon, and formal words are not.
- **Decided for now:** normal capitals and apostrophes, spelling mistakes fixed, no "um" or repeated words.
- **Left out on purpose:** names of real people from the interview. They are not in the skill.
- **Checked:** the test texts use no uncommon words except topic words such as "login" and "deadline".
- **Result:** waiting for marks on round 1.

## 0.0.2, 26 December 2026
- **Changed:** wrote the first voice profile (`voice.md`), five interview questions (`interview.md`) and a small script that lists words that are uncommon in speech (`tools/check_words.py`).
- **Why:** the writer filled in both passes on all ten samples and explained where the style comes from: spoken English from the internet, Technoblade's storytelling, Hikaru Nakamura's flow, and Edexcel history answers.
- **Found:** pass 1 does not match how the writer writes in messages, so it counts for little. The changes from pass 1 to pass 2 and the messages count for a lot.
- **Decided:** everyday spoken words are the main vocabulary rule and B1/B2 is the outer limit. The writer's own habits beat the word list, for example "firstly".
- **Checked:** the script flags 87 different words in pass 1 and 73 in pass 2. It flags 152 in the original AI texts. The list comes from older films and TV, so it wrongly flags new words such as "app" and "login".
- **Missing:** a transcript of one of Hikaru's own videos, and real student answers from Edexcel.
- **Result:** waiting for corrections to `voice.md` and the interview answers.

## 0.0.1, 26 December 2026
- **Changed:** wrote the plan, the research notes and ten sample texts. No skill yet.
- **Why:** starting point.
- **Decided:** voice match is the goal and detector scores are a side measurement. A habit needs to appear in 3 samples before it becomes a rule.
- **First guesses about the writer's writing**, from one message only, so not rules yet: lowercase throughout, no apostrophe in "lets", long sentences joined with "and", "then" and "so", says "i want" and "i will" directly, ends lists with "etc".
- **Result:** waiting for the first pass on the samples.
