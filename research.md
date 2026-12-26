# Research notes

Collected 26 December 2026. "Vendor claim" means the company selling the detector is the source of the number.

I could not open Wikipedia's own "Signs of AI writing" page from here, so that part comes from articles about it and from GitHub projects built on it. For the papers I worked from extracted summaries, so check the original before quoting a number somewhere important.

## 1. Signs of AI writing

No single sign proves anything. What gives text away is several of them close together.

### Words
- Words that jumped after ChatGPT arrived: *delve, underscore, showcase, crucial, potential, findings*. In 2024 biomedical abstracts, "delves" appeared 28 times more often than expected. [Kobak et al.](https://arxiv.org/html/2406.07016v5)
- Two thirds of those excess style words were verbs. So the giveaway is often the verb, not only fancy nouns.
- GPT-4o used *tapestry* about 155 times and *intricate* about 119 times as often as people do. [Reinhart et al.](https://arxiv.org/html/2410.16107v2)
- These lists age. Each model generation has its own favourites, so a fixed ban list goes stale.

### Grammar
All from [Reinhart et al.](https://arxiv.org/html/2410.16107v2):
- "-ing" clauses attached to a sentence ("..., highlighting the need for") appear about 5 times as often in GPT-4o as in human text.
- Verbs turned into nouns ("the implementation of" instead of "we built") appear about twice as often.
- Models before chat training write at rates close to people. The habits come from training them to be assistants.

### Structure and tone
From [TechCrunch](https://techcrunch.com/2025/11/20/the-best-guide-to-spotting-ai-writing-comes-from-wikipedia/) and [Beutler Ink](https://www.beutlerink.com/blog/how-to-spot-ai-writing) on the Wikipedia guide, and [blader/humanizer](https://github.com/blader/humanizer):
- "It's not X, it's Y"
- everything in threes
- calling ordinary things pivotal or groundbreaking
- a closing line that repeats the paragraph
- announcing the point before making it ("Here's the thing")
- vague sources ("experts say")
- bold labels, headings and bullets where a paragraph would do
- dashes joining everything
- "serves as" and "boasts" instead of "is" and "has"
- chatbot leftovers ("Great question!", "I hope this helps")

### What is not a reliable sign
- Good grammar, formal words, one dash or one list of three. [aihxp/humanizer](https://github.com/aihxp/humanizer) keeps a whole "do not flag" list for this.
- A study of 284 language features, 30 models and 10 kinds of text found many popular signs only work in some settings. Vocabulary richness was the main one that held up. [El Attar et al.](https://arxiv.org/abs/2606.04177)
- The GitHub projects disagree with each other. One says AI has less varied vocabulary than people, another says more. I treat their number ranges as rough guesses.

## 2. How detectors work

There are two families.

**Statistical detectors** ask a language model how predictable the text is. No training on examples is needed.
- *DetectGPT* changes small parts of the text and checks whether the original was suspiciously more likely than the changed versions.
- *Fast-DetectGPT* gets a similar signal quicker, by comparing the words used with what the model would have picked.
- *Binoculars* uses two related models. It divides how surprising the text is by how surprising one model finds the other. In the code, a score under about 0.854 is called AI in its strict mode.

**Trained classifiers** learn from millions of human and AI texts. GPTZero, Turnitin and Pangram are this kind today. Pangram describes writing an AI "mirror" of each human document, so the model learns style rather than topic, then retraining on human texts it wrongly flagged. [Pangram](https://www.pangram.com/research/how-it-works)

This is why swapping words works on the first family much better than on the second.

## 3. Turnitin

From its [guide](https://guides.turnitin.com/hc/en-us/articles/28477544839821-Turnitin-s-AI-writing-detection-capabilities) (updated December 2026) and [2024 white paper](https://wiki.srce.hr/download/attachments/200258656/TII_AI_HE_AIWritingDetectionModel_Whitepaper_US_0924.pdf?api=v2):

- Gives each sentence a score from 0 to 1 using the text around it. The white paper describes windows of about 5 to 10 sentences sliding along the document, with the window scores averaged.
- The final percentage is the share of sentences marked AI. It is not the chance that the text is AI.
- Needs at least 300 words of normal prose. Lists, headings, references, tables and code are left out.
- Under 20% it shows only an asterisk, because low scores had more false alarms.
- Works in English, Spanish, Japanese, Arabic, Dutch, German, Turkish, French and Greek. Detecting paraphrasers and "bypasser" tools is English only.
- Vendor claim: under 1% false alarms on documents above 20% AI. It accepts missing some AI text in exchange.
- The English model changed in October 2026, so the 2024 details may be partly out of date.

## 4. GPTZero

- Became known for **perplexity** (how predictable the words are) and **burstiness** (how much that varies through the text).
- Its [support page](https://support.gptzero.me/hc/en-us/articles/15130070230551-How-do-I-interpret-burstiness-or-perplexity) says it stopped using both for detection in autumn 2023 and moved to deep learning. Its [blog](https://gptzero.me/news/how-ai-detectors-work/) is vaguer and still describes them as part of the picture. Many humanizers are still built to beat the old method.
- Its [2026 technical report](https://arxiv.org/pdf/2602.13042.pdf) describes one model that judges the document and each sentence together.
- Labels: Human, AI or Mixed. AI is split into pure AI, AI-polished human text, and AI-paraphrased.
- Trained on about 5.5 million human texts, and also on the output of paraphrasers and humanizers.
- Vendor claims: 95.4% of text from bypass tools caught, false alarms well under 0.1%.
- Its own stated weak spots: short passages, mixed text, heavily edited text and unusual styles.

## 5. How well they work

| Finding | Source |
|---|---|
| GPTZero wrongly flagged up to about 2.4% of human text. After one humanizer, it missed about half or more of the AI text in most categories. Pangram stayed strong. | [University of Chicago, 2025](https://bfi.uchicago.edu/wp-content/uploads/2025/09/BFI_WP_2025-116.pdf) |
| On humanized academic text, GPTZero fell from 99.7% to 60% caught, and Binoculars from 94% to 28%. | [DAMAGE, 2025](https://arxiv.org/html/2501.03437v1), from a competing detector's team |
| Older detectors wrongly flagged 61% of essays by non-native English writers. One modern detector still flagged 23%, against 0% for native writers. | [2026 follow-up](https://arxiv.org/pdf/2602.05769) |

GPTZero's own newer numbers are much better than the 2025 tests. Nobody independent had confirmed them in what I read.

## 6. What the GitHub projects do

I downloaded and read these.

| Project | Approach | What we take |
|---|---|---|
| [blader/humanizer](https://github.com/blader/humanizer) | 26 patterns with before and after pairs. A writing sample overrides the patterns. | Voice beats rules. Protect facts and quotes. Leave good text alone. |
| [aihxp/humanizer](https://github.com/aihxp/humanizer) | 32 patterns, a voice file, then a check for over-editing and one for changed meaning. | The two checks at the end, and never adding fake mistakes. |
| [harshaneel/humanize](https://github.com/harshaneel/humanize) | Nine rules from detection papers plus a scoring skill. | Its honesty: good on Binoculars, still 99 to 100% AI on GPTZero, Grammarly and Pangram. |
| [brandonwise/humanizer](https://github.com/brandonwise/humanizer) | Code that scores text: 70% patterns, 30% how uniform it is. | A small script for the checks we can count. |
| [Aboudjem/humanizer-skill](https://github.com/Aboudjem/humanizer-skill) | Score, "fix first" list, and a check for lost numbers and dates. | The lost facts check. |
| [mrshibly](https://github.com/mrshibly/humanizer), [rbaddam](https://github.com/rbaddam/humanizer) | Pattern lists with modes for different kinds of writing. | Splitting the voice by situation. The first claims to bypass detectors, and its README shows no test that proves it. |
| [DIPPER](https://github.com/martiansideofthemoon/ai-detection-paraphrases) | A large model trained only to paraphrase. | Nothing directly. It hides the source but has no voice of its own. |
| [DetectGPT](https://github.com/eric-mitchell/detect-gpt), [Fast-DetectGPT](https://github.com/baoguangsheng/fast-detect-gpt), [Binoculars](https://github.com/ahans30/Binoculars) | The statistical detectors from section 2. | Background. Running them properly needs large models. |

Commercial humanizers often damage the text: wrong synonyms, broken grammar, invented citations and childish vocabulary. [DAMAGE](https://arxiv.org/html/2501.03437v1)

### More projects, read on 26 December 2026

22 repositories were downloaded. The main files of the most relevant ones were read, and none of their code was run. These are the ones that taught us something.

| Project | Approach | Test results shown | What we take |
|---|---|---|---|
| [awesome-humanizer-skills](https://github.com/zhuyansen/awesome-humanizer-skills) | A list of 344 projects. | Its author ran 41 on the same texts and 36 gave a result, rated by another AI. Nearly all changed only words. The stated lesson stayed in 43 of 43 texts and the tidy ending in 46 of 46. No commercial detector scores. | Say the point once, no lesson at the end. |
| [voicedna](https://github.com/serafinsanchez/voicedna-skill) | Puts real samples of the writer first, rules second. | Says samples reached about 69% on an authorship test and a style description about 26%. We did not check these numbers. It also says no prompt makes text fully like the author. | Real samples inside the skill. |
| [humanizer-stack](https://github.com/NulightJens/humanizer-stack) | A second pass for structure. | None of its own. It uses [StoryScope](https://arxiv.org/abs/2604.03136v1), a study of long fiction, so it may not fit short texts. | Name feelings plainly, name real things. |
| [ghostwriter](https://github.com/dcorquir/ghostwriter) | Messages in your voice for each channel. | None found. | Gaps like [price], and no added promises or apologies. |
| [sepia](https://github.com/Nanako0129/sepia) | Edits structure and has a long research folder. | Reports a study where AI editing waters a text down with filler words. | Take out every added word that is not needed. |
| [write-like-me](https://github.com/Hiro-Inagawa/write-like-me), [reword](https://github.com/starrybodies/reword) | Learn a voice from samples and corrections. | No detector scores in the parts we read. | Nothing new. We already work this way. |
| [stop-slop](https://github.com/hardikpandya/stop-slop), [sloptrim](https://github.com/seyedehsanhadi/sloptrim), [avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) | Pattern lists. | Sloptrim read best in the list author's test, 4.5 of 5. | Nothing new. Rules like "remove all adverbs" would hurt this voice. |
| [unslop](https://github.com/theclaymethod/unslop) | Finds and fixes problems, and tests itself. | Its own latest valid result says it is not ready. | Its honesty. |

New versions of blader (5.0.2) and aihxp (2.0.0): blader now protects the writer's voice before it checks patterns, aihxp only changed how it installs.

## 7. Copying one person's voice

[Catch Me If You Can? Not Yet](https://arxiv.org/html/2509.14543v1) tested models on copying everyday writers:
- Real samples beat a prompt with none on every measure.
- Going from 2 to 10 samples helped only a little.
- News and email were copied well, blogs and forum posts badly.
- Most results were still flagged as AI.

This is the main reason the plan is built around your samples, your interview answers and repeated testing.
