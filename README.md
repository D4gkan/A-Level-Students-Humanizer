# A-Level Student's Humanizer

An AI writing skill for students who want help with a rough draft and still want to recognise their own writing when they get it back.

The skill gives your assistant two ways to work. For a draft, it fixes spelling, grammar and confusing sentences while keeping your wording and examples. For everyday writing from notes, it uses the details you supply and leaves gaps for anything missing.

## Try it in a minute

Open [SKILL.md](a-level-students-humanizer/SKILL.md) and copy its contents into a new chat. Paste your draft underneath and tell the assistant what you want to keep.

> Lightly edit this draft. Keep my opinion and the order of my examples. Tell me if you change anything that affects the meaning.

If your assistant supports folder-based skills, download the repository and copy the **a-level-students-humanizer** folder into your assistant’s skills directory. Keep the filename **SKILL.md** unchanged. Ask the assistant to use the skill by name.

This repository contains Markdown instructions. There is no app to run, package to install or API key to configure.

## What a light edit looks like

**Draft**

> i normally take the bus because its cheaper but on fridays the last one leave before my lesson ends so i have to walk home

**Edited**

> I normally take the bus because it’s cheaper, but on Fridays the last one leaves before my lesson ends so I have to walk home.

The reason for taking the bus stays in the same sentence as the problem on Fridays. The edit fixes spelling, agreement and punctuation without adding an opinion about public transport.

## Make it sound like you

Give the assistant a short sample you wrote yourself, ideally in the same format as the piece you’re working on. A message to a friend and an explanation for a teacher can sound quite different.

> Use the first paragraph as a sample of my voice. Edit only the second one. Keep the technical terms and flag anything you’re unsure about.

The default style uses everyday English, direct opinions and explanations that give a reason or an example. Your own writing takes priority over those defaults. The word swaps and sentence patterns are there to help when you get stuck.

## Coursework and privacy

For graded work, start with your own draft. The skill supports planning, feedback and light editing. Follow your school’s rules on AI assistance and check the final wording against your notes. No prompt can guarantee a particular AI detector result.

Remove names, student numbers, school details and private experiences before sharing a sample. The examples included here are illustrative. This repository contains no private drafts, class records or detector reports.

## Supporting materials

- [Development log](log.md) covers the main changes from the first experiments through the 1.11 draft, including aggregate results and limitations.
- [Research notes](research.md) collect background reading and links to public sources. These are archived notes and have not been independently verified.
- [Interview prompts](interview.md) help you adapt the skill to your own writing. Keep your answers private.
- [Editing exercises](tests/README.md) let you check whether an edit preserves facts, uncertainty and tone.

The current skill takes priority over earlier experiments. This public edition omits raw logs, personal examples, voice profiles and individual test records.

## Optional word checker


With Python 3 installed, run this from the repository root.

```sh
python3 tools/check_words.py tests/README.md
```

Replace the example path with a plain text or Markdown file. The script runs locally and uses the included 20,000-word SUBTLEX-US subtitle frequency list. By default it flags words outside the first 5,000. Pass a different cutoff as a second argument to adjust it. Keep technical terms and words that fit your voice.
