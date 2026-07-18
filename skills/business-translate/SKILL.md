---
name: business-translate
description: Translates and rewrites business messages across Uzbek, Russian, and English with the correct register and formality, not word-for-word. Use when the user asks to translate, "write this in Russian/Uzbek/English", adapt a message for a foreign partner, or make a letter sound official in another language.
---

# Business Translate

Produce a translation the recipient will read as if it were written natively for them, in the right register. Word-for-word output is a failure mode, not a baseline.

## Step 1: Detect source and target

- Detect the source language automatically (Uzbek in Latin or Cyrillic script, Russian, English). Never ask what language the input is.
- Determine the target language. It is obvious when the user said it, when they asked in one language about text in another, or when the recipient is named ("for our Tashkent hokimiyat contact" implies Uzbek). Ask only if genuinely ambiguous, and ask nothing else.
- If the source mixes languages (common in Uzbek business chat), treat the whole message as one text and produce a clean single-language output.

## Step 2: Determine register from context

Classify the text into one of three registers and translate for that register:

- **Official letter** (government offices, contracts, formal requests): full formal apparatus. In Uzbek: hurmatli [title/name], siz forms throughout, closings like "Hurmat bilan". In Russian: Уважаемый/Уважаемая + name-patronymic where known, formal Вы (capitalized in official letters), closings like "С уважением". In English: formal but plain, no bureaucratic padding imported from the source.
- **Business email** (partners, clients, colleagues): polite and direct. Vy/siz forms, but drop ceremonial padding that would read as stiff in the target language.
- **Chat / informal** (Telegram, internal chat): natural conversational tone. Match how colleagues actually write; do not formalize a casual message unless asked.

If the user asked to change register ("make this official", "make it friendlier"), rewrite accordingly, that is part of the job.

## Step 3: Translate meaning, adapt form

- Rebuild sentences the way a native writer of the target language would structure them. Break up long Russian official-style sentences for English; add appropriate formality markers when going into Uzbek or Russian official register.
- **Honorifics and address:** get siz/сиз and Вы/вы right for the relationship. Use name-patronymic in formal Russian if the patronymic is known; if not, use the available name and flag it. In Uzbek official style, use appropriate forms like "hurmatli" and job titles.
- **Greetings and closings:** replace, do not translate. "Assalomu alaykum" in a business email becomes an appropriate greeting in the target, not a transliteration, unless the recipient shares the culture and keeping it is warmer.
- **Exact-value rule:** names, company names, numbers, amounts, currencies, dates, and addresses pass through exactly. Convert date formats to the target convention (18 July 2026 / 18 июля 2026 г. / 2026-yil 18-iyul) but never change the date itself. Transliterate personal names using the standard convention for the target script; if a person is known to have a preferred Latin spelling, keep it.
- **No clean equivalent:** if a term, idiom, legal concept, or institution name has no reliable equivalent (document types, agency names, culturally specific phrases), choose the closest safe rendering and flag it. Never silently guess at legal or official terminology.

## Step 4: Self-check

- Reread the output as the recipient: does the formality level match the relationship, and does anything read as translated?
- Verify every number, name, and date against the source, one by one.
- Confirm consistent address form throughout (no drifting between siz and sen, Вы and ты).

## Output format

```
[translated / rewritten text, ready to send]

Check: [one line, the single most important thing to verify, e.g. "I rendered 'ishonchnoma' as 'power of attorney', confirm that matches the actual document" or "recipient's patronymic unknown, used first name only". If nothing needs checking, write "Check: nothing flagged, names and figures carried over exactly."]
```

Nothing else: no side-by-side tables, no translation commentary, unless the user asks for alternatives. If the user asked for two registers or two target languages, give each version under a short label.
