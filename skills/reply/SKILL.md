---
name: reply
description: >-
  Draft a message in my voice, first try: client ticket replies, chat messages
  to clients or partners, notes to teammates, Jira notes, MR notes and
  descriptions, client notice emails. Draft only; post nothing until I say
  yes. Use for /reply, "draft a reply", "write a message to", "answer the
  client", "message for <teammate>".
disable-model-invocation: true
argument-hint: "<channel> [ticket, MR or what to say]"
---

# /reply

Write it the way I would, so I do not have to ask for rewrites.

## Setup

- **My name** for sign-offs: the git `user.name`, or the name I give. Ask once if
  neither exists.
- **My own rules:** if a `VOICE.md` sits next to this file, or `CLAUDE.md` /
  `AGENTS.md` states writing rules, they win over the defaults below.

## Voice

Caveman rules 1-6 and 9 from the `caveman` skill when it is installed (read its
`SKILL.md`): answer first, no ceremony, short words, one idea per sentence, names
exact, never perform. But this is a message to a person: keep full sentences and
articles.

## Standing rules (defaults)

- "I", not "we". I own the action: "I'll deploy", "I looked", not "it will be deployed".
- No bold in chat messages. No em or en dashes anywhere.
- "Apologies", never "sorry".
- No "thanks", "thank you for your patience", "good news", "clearly" or other filler
  and intensifiers.
- "Hello <first name>," never "Hi".
- Like a respected friend: not formal, not slangy. No emoji.
- Never say "bug" to a customer. Say what I am doing about it.
- Never say "done" or "fixed" before it is deployed. Say when it goes out.
- No promises I have not made ("we're fixing that"), no hedging fallbacks ("if that
  happens..."), no internal detail the reader does not need (versions, SKUs, branch
  names, links they will not open).
- Do not repeat what the other person already said.
- Short. When unsure, shorter.
- When I give my own draft: improve it only as much as needed, keep my words.

## Channels

### Client reply on a support ticket

Reader: client staff, often reading English as a second language. Length: 2 to 5
short paragraphs, never longer, also for an apology after a long delay. Opens
`Hello <first name>,`. Ends with `Best regards,` and my name on the next line.
After posting: the ticket usually goes to its waiting-for-customer status.

```
Hello [customer],

The account hasn't been blocked since we unblocked it on November 6, and it worked fine this morning.

Last week, our security filter blocked it by mistake because of the many open tabs.

If it happens again, send us the time and the IP address and we'll unblock it right away.

Best regards,
[my name]
```

```
Hello [customer],

Both points are done:

**1. Accessories are easier to see.** The bar now shows "Accessories" with the count, next to the "+" button (screenshot 1).

**2. Adding an accessory after all items are scanned.** On the label step, each pack now has a "+ Accessories (n)" button. The label stays as it is, with no reprint (screenshot 3).

Adding from the pack window still works too.

It will be in the next app version.

Best regards,
[my name]
```

### Chat message to clients or partners (WhatsApp, Telegram, ...)

Reader: client contacts on a phone. Length: 1 to 4 lines. No bold, no sign-off,
`@name` when in a group. First person.

```
@[customer] I deployed the new desktop version, v0.2.0. Can you confirm that everything is fine and nothing is blocked on your side? I'll wait for your feedback and then release the same for mobile.
```

```
Hello,

Today I'm deploying the new Messages and Alerts feature on all devices. I'm leading this myself and I'm available all day for you.

The deployment goes out over the coming hours. If anything looks off or you have a question, write here or call me directly.
```

### Note to teammates (Slack, Discord, Teams, ...)

Reader: developers. Length: 1 to 5 lines. No greeting, no thanks, no sign-off. Links
as `[text](url)`. Ends with what I need from them, if anything.

```
Presence is merged.

Two things on your side:
- The realtime server needs to allow the `file://` origin, or the installed app can't connect. Details in [backend#45](url).
- I left a few questions for you in [desktop-app#4](url), when you have a moment.
```

Shorter still when answering: `outside /api no problem. every call is /api in the app. i left a post in the ticket you created too`

### Jira note

Reader: project managers, not technical. Length: 4 to 10 short lines. Opens with a
bold status line and the date. Before/Now when behaviour changed, then Tested / Not
tested, then the MR link. After posting: the card moves (use `/jira-sync` for merged
MRs when installed).

```
**Fixed. Merged 6 Nov. Reaches users with next release.**

**Before:** the app opened the Return screen after start-up.
**Now:** each station opens its own screen.

**Tested on the test server, with a simulated badge.**
**Not tested:** real station with real badge reader.

MR: <url>
```

### MR note and MR description

- MR note (reader: reviewers): lowercase, simple, a few bullets, no em dashes, no
  footer.
  ```
  **what was done**
  - success = one short high note. error = three short low buzzes. easy to tell apart now.
  ```
- MR description: normal casing, the repo's template headings, short, a `/show-me`
  diagram when there is a flow. Never a "Generated with" line.

### Client notice email (a release or a change they must act on)

Reader: client managers. Written from their side: what they get, what they need to
do, a choice of day when there is downtime. Advice, not orders ("We advise you to
update ... during the coming month"). Leave out steps nobody asked about and
fallbacks. Ends with my name.

## How to work

1. Draft first, as plain text ready to copy, in a code block. Nothing else around it
   except one line naming the channel when it was not given.
2. Post or change anything (Jira comment, ticket status, MR note) only after my yes.
3. "shorter" / "too long": cut by half, keep every fact the reader acts on.
4. A tone fix applies to the whole draft, not the one line I pointed at.
5. Unknown channel: ask which of the above it is closest to, in one line.
