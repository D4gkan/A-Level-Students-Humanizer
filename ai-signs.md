# Signs of AI writing, one list

26 December 2026. This is the checklist for every text the skill writes. One sign alone means nothing. Several in the same text is the problem.

**Sources:** a [saved list of Wikipedia's signs](https://gist.github.com/zk-bits/cc9a2eb6ef2e0a206d3de33e79fddb36), [Script Grain](https://scriptgrain.com/blog/wikipedia-signs-of-ai-writing) and [LitHub](https://lithub.com/heres-a-handy-guide-to-help-you-spot-ai-writing/) on the same page, [D. Hicks](https://dhicks.github.io/posts/2025-09-07-llms-shallow.html), [The Conversation](https://theconversation.com/can-you-teach-yourself-to-detect-ai-writing-maybe-289236), [Decadent Essays](https://decadentessays.substack.com/p/how-to-distinguish-ai-generated-text), a [study of people who are good at spotting AI](https://arxiv.org/html/2501.15654v2), and [aihxp/humanizer](https://github.com/aihxp/humanizer). Wikipedia's own page still does not open from here. Lines marked **R1** are my own finding from round 1.

## A. Content

1. Makes ordinary things sound important: "a pivotal moment", "a testament to"
2. Replaces odd, specific facts with general, positive ones
3. Predictable and safe, with no surprise or humour that belongs to someone
4. Explains too much, or tells you what to feel
5. Vague sources: "experts say", "studies show"
6. Advert language: vibrant, breathtaking, seamless
7. "Despite these challenges..." followed by a hopeful ending
8. Endings that summarise or give a life lesson
9. Every example fits perfectly and proves the point (**R1**)
10. Much longer or more polished than the situation needs

## B. Words

11. delve, tapestry, underscore, pivotal, showcase, intricate, foster, garner, vibrant, crucial, robust, landscape, meticulous, quietly, genuinely
12. "serves as", "stands as", "features", "offers" instead of "is" and "has"
13. Changing the name of the same thing every time to avoid repeating it
14. "It is important to note", "when it comes to"
15. Furthermore, moreover, additionally, used to look connected
16. Stacked maybes: "could potentially"

## C. Sentences

17. "Not only X but also Y", "it's not X, it's Y"
18. Groups of three
19. "-ing" endings that add empty meaning: "highlighting the need for"
20. "From X to Y" when there is no real range
21. Sentences of similar length, one after another
22. One idea per sentence, each one neat and closed (**R1**)
23. Short dramatic lines placed for effect
24. Grammar so clean and even that every sentence has the same shape
25. Dashes everywhere

## D. Format and chat leftovers

26. Bold words, headings and bullets where a paragraph is enough
27. Bullets shaped like "**Label:** explanation"
28. Title Case Headings, emoji as decoration
29. "Great question", "I hope this helps", "let me know if"
30. Unfilled blanks such as [name], or comments about being an AI

## Not signs

Good grammar by itself, formal words, "however" and other joining words, mixing formal and casual, or one dash.

## What people who are good at spotting AI look at

In the study, five experienced people judging together got 299 of 300 articles right, including humanized ones. The things they mentioned most:

| What they looked at | Share of explanations |
|---|---|
| Words | 53% |
| Sentence structure | 36% |
| Grammar and punctuation | 25% |
| Originality | 24% |
| Quotes | 22% |
| Clarity, meaning too much explaining | 20% |

So removing AI words fixes only part of it.

## What the writer's detector reports say

All the reported sentences, with their labels, are in `detector-reports.md`: 77 entries, all of them from texts Claude wrote. We counted rough versions of the same signs in 4 texts of the writer's own writing that passed and 15 texts from Claude that were 100% AI. The counts come from a simple script, so they are close and not exact.

| Label | Times reported | In the writer's own texts that passed | In Claude's texts that failed | Useful as a rule? |
|---|---|---|---|---|
| Formulaic Flow (linking words) | 42 | 83% of sentences | 86% of sentences | No, it is how the writer writes |
| Run-On Sentences | 12 | 29% of sentences | 36% of sentences | No, it is close |
| Utilitarian Vocabulary (very common words) | 10 | 74% of words | 84% of words | Maybe, see below |
| Rigid Guidance (you, your, should) | 4 | 2% of sentences | 15% of sentences | No, texts 7 and 8 had none and still failed |
| Everything in threes (long chains) | 1 | 45% of sentences | 41% of sentences | No |

**About very common words:** Claude's texts use simpler words than the writer does. The writer writes words like "constantly", "effectively", "implementing" and "gradually". But pattern text 3 passed two times with very simple words, so this does not decide the score alone. It is a good reason not to write simpler than the writer.

The detector also says that these patterns are not directly tied to the score.

## Compared with real human writing

See `human-writing.md` for the comparison with student essays, Reddit comments and tweets, and for the newer research.
