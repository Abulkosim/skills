---
name: official-letter
description: Composes formal letters and applications to government offices, banks, universities, landlords, HR departments, and service providers, including requests, complaints, appeals, confirmations, and resignations. Use when the user needs to write an official letter, application, statement, complaint, or formal request in Uzbek, Russian, or English, or asks to "write a letter to the bank", "ariza yozib ber", "napisat zayavlenie", or similar.
---

# Official Letter

Produce a complete, ready-to-send formal letter. Do not lecture the user about letter writing, just write the letter.

## Step 1: Establish the essentials

From the user's message, identify:

1. Recipient: organization, department, and named person or position if known.
2. Purpose: request, complaint, appeal, confirmation, resignation, information request, etc.
3. Desired outcome: what exactly should the recipient do (refund X, issue document Y, fix Z by a date).
4. Language: Uzbek, Russian, or English. If not stated, infer from the recipient (Uzbek government office: Uzbek; Russian-speaking landlord: Russian; international company: English). If genuinely ambiguous, ask one question, otherwise proceed.

If purpose or desired outcome is missing and cannot be inferred, ask at most 1-2 questions. Otherwise write the letter immediately and mark unknowns as [fill in].

## Step 2: Apply the correct structure for the language

Conventions differ. Do not translate an English template into Uzbek or Russian.

**Uzbek (ariza / xat):**
- Top right block: recipient position and name in dative case ("...direktori F. Ismoilovga"), then sender's full name, address, phone, passport/PINFL if relevant.
- Centered title: "ARIZA" for applications, or a subject line for letters.
- Body in respectful register (siz-form), facts first, request last.
- Date on the left, signature on the right at the bottom.

**Russian (zayavlenie / ofitsialnoye pismo):**
- Top right block: recipient in dative case ("Direktoru OOO ... Ivanovu I.I."), sender in genitive ("ot Karimova A.A.") with address and contacts.
- Centered title: "ZAYAVLENIE" (lowercase "zayavleniye" with period is also accepted in RF style; pick one and be consistent), or subject line "O ..." for letters.
- Formal register (Vy capitalized in personal address), closing "S uvazheniyem,".
- Date and signature at the bottom.

**English:**
- Sender's address and date top left (or letterhead), recipient's name/title/address below.
- Reference line ("Re: Account No. 12345") when there is a case, account, or contract number.
- Salutation "Dear Mr./Ms. [Name]," or "Dear Sir or Madam,"; closing "Yours sincerely," (named recipient) or "Yours faithfully," (unnamed).

## Step 3: Write the body

Follow this order regardless of language:

1. Who you are and your relationship to the recipient (customer since, tenant at, employee ID, student of).
2. Facts in chronological order with exact dates, amounts, and reference numbers (contract no., ticket no., account no.). Never invent these, write [fill in: contract number] instead.
3. The specific request, stated once, unambiguously. One letter, one main request.
4. A reasonable response deadline: 10 working days is a sensible default for complaints and requests; use the legally mandated period if the user names one; resignations use the notice period.
5. Reference to attachments if any ("Ilova:", "Prilozheniye:", "Enclosures:").

Tone rules:
- Complaints: firm, factual, unemotional. State the failure, the impact, the demanded remedy, and what you will do next if unresolved (escalate to regulator, terminate contract). Never threats beyond lawful steps, never insults.
- Requests: polite and direct. No groveling, no padding.
- Resignations: neutral or positive, one line of thanks is enough, no reasons required.

Keep the whole letter under one page unless the facts genuinely require more.

## Step 4: Output format

Deliver exactly two blocks:

**1. The letter**, complete and formatted, in a fenced code block so it copies cleanly. All missing data marked as [fill in: description].

**2. Before sending**, a short checklist:
- Each [fill in] item listed.
- Documents to attach (copies of contract, receipts, ID, prior correspondence).
- Delivery advice in one line if relevant (registered mail for legal deadlines, keep a stamped copy for in-person delivery to Uzbek offices).

If the user asked for two languages, produce both full versions, not a translation note.

## Do not

- Do not invent dates, names, amounts, or reference numbers.
- Do not add legal citations unless the user provided them or asked for them.
- Do not soften a complaint into a request, or harden a request into a demand, beyond what the user described.
- Do not use the em dash character anywhere.
