# What real human writing looks like, compared with Claude's texts

Made on 26 December 2026. Only counts and patterns were taken. No usernames or full posts are saved here.

## Where the human writing comes from
- **Student essays:** 952 TOEFL practice style essays and 162 texts from an English class, all by learners of English, from the public [Ghostbuster data](https://github.com/vivek3141/ghostbuster-data). It includes part of the [PELIC](https://github.com/ELI-Data-Mining-Group/PELIC-dataset) collection. PELIC is from before ChatGPT.
- **Reddit:** 15,000 comments from Google's [GoEmotions](https://github.com/google-research/google-research/tree/master/goemotions) collection, from before ChatGPT.
- **Twitter:** about 91,000 words of tweets from the [NLTK samples](https://www.nltk.org/nltk_data/), also from before ChatGPT.
- **the writer:** eight of the writer's own texts, about 1,800 words. This is a small sample.

Reddit, Edexcel and official IELTS pages could not be opened from here, so those are not included.

## The numbers

| | the writer | TOEFL essays | Claude's texts that failed |
|---|---|---|---|
| Words in a sentence | 27 | 27 | 19 |
| Letters in a word | 4.4 | 4.5 | 4.0 |
| Idea words like "decision", "education", "authenticity" (per 1,000) | 16 | 24 | 5 |
| "the" (per 1,000) | 39 | 51 | 60 |
| "really" (per 1,000) | 3 | 2 | 6 |
| was, were (per 1,000) | 5 | 3 | 15 |
| Different words in the first 150 | 66% | 59% | 61% |

Claude's texts that passed have almost the same numbers as the failed ones for most of these. So this shows what is not like a human or like the writer. It does not explain the score by itself.

## The clearest difference
The writer's own opinion (text 20) and exam answer (text 21) have 17 and 28 idea words per 1,000. Claude's versions of the same two types (17, 18, 22, 23) have 0 to 3. Claude wrote with objects and small scenes like a bus, a table or a towel. The writer writes with ideas like authenticity, responsibility and a social network. The rule to stay simple pushed Claude too far.

## Phrases Claude repeats too much (per 100,000 words)

| Phrase | Student essays | Reddit | Claude's texts |
|---|---|---|---|
| to be honest | 0 | 3 | 208 |
| while there are many (reasons) | 0 | 0 | 94 |

## Human phrases Claude never used
"in my opinion", "first of all", "on the other hand", "more and more", "not only", "in general", and "honestly", "at least" and "I feel like" from Reddit. These are candidates. The writer decides which ones stay.

## Did not fit
Reddit comments and tweets are too short to help with long texts, and tweets have a lot of slang and short forms that the writer does not use in essays. Mistakes were not copied.

## What the research says
- [GPTZero's own paper](https://arxiv.org/pdf/2602.13042.pdf): it is a trained model that learns from millions of human and AI texts, and also from humanizer output. It does not use a list of signs, so removing signs one by one is not enough. It says it wrongly flags almost no essays by learners of English, and that very short texts are harder. These are its own numbers.
- [ArguGPT](https://arxiv.org/pdf/2304.07666): AI essays use "I believe that", "can lead to" and "it is important" far more. Learners use "more and more", "we have to" and "and so on" more. "I believe that" is also the writer's phrase, so it stays, but not in every paragraph.
- [Student essays and ChatGPT](https://www.frontiersin.org/articles/10.3389/feduc.2025.1616935/full): students write longer units, joined with "and", "but" and "so".
- [Social media study](https://arxiv.org/pdf/2511.04195): after other things are fixed, word length and emotional tone still separate AI from people. AI is too neutral.
- [Do LLMs write like humans?](https://arxiv.org/html/2410.16107v2): AI uses "-ing" endings 2 to 5 times as much, and idea words 1.5 to 2 times as much. So too many idea words is also a sign. The goal is the writer's level, not the maximum.
