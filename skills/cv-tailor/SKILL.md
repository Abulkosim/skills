---
name: cv-tailor
description: Tailors an existing CV or resume to a specific job posting and writes a matching cover letter. Use when the user shares a vacancy and wants to apply, asks to "adapt my CV for this job", "write a cover letter for this posting", or wants to know how well their resume fits a role.
---

# CV Tailor

Adapt the user's real CV to a specific vacancy. Honesty is the hard constraint: never invent experience, skills, tools, titles, dates, or numbers.

## Step 1: Gather inputs

You need two things:
1. The user's current CV (file in the session, pasted text, or dictated summary).
2. The job posting (text or link; fetch the link if tools allow).

If either is missing, ask for it, that is the one blocking question. If the CV is a file, read it fully before doing anything else. Work in the language of the posting unless the user says otherwise.

## Step 2: Map requirements to reality

Build a private mapping before writing anything:

1. Extract from the posting: must-have requirements, nice-to-haves, key terms and tool names, the seniority level, and what the role actually does day to day (read past the boilerplate).
2. For each requirement, find the strongest genuine evidence in the CV: a project, responsibility, metric, or credential.
3. Classify each as: strong match, partial match (related experience, honest reframing possible), or gap (nothing real to point at).

Reframing is allowed, fabrication is not. "Managed a team of 5" can become "Led a 5-person team delivering X", it cannot become "Managed a team of 12".

## Step 3: Rewrite the CV sections that matter

- Reorder and rewrite so the strongest matches for THIS posting appear first: in the summary line, in the top bullets of the most recent role, in the skills list.
- Rewrite bullets to lead with impact: action verb, what changed, measurable result when the CV or the user supplied the number. If no number exists, write a concrete plain statement, do not decorate it.
- Mirror the posting's exact key terms where they honestly describe the user's work (helps both recruiters and ATS keyword matching). Use the posting's spelling of tool names.
- Cut or compress content irrelevant to this role. Old unrelated jobs shrink to one line, they do not disappear (unexplained gaps look worse).
- Keep dates, titles, and employers exactly as they are in the original CV.
- Target length: 1 page for under ~8 years of experience, 2 pages maximum otherwise.

For gaps, do not paper over them. Handle them in the honesty note (Step 5) with practical suggestions: a transferable-skill framing the user can defend in an interview, a quick certification, a side project, or simply accepting the gap.

## Step 4: Write the cover letter

One page maximum, 3-4 short paragraphs:

1. Opening: the specific role and company, and the single strongest reason the user fits, no "I am writing to express my interest" filler.
2. Evidence: 2-3 concrete achievements from the CV mapped directly to the posting's top requirements. Specific, not adjectives.
3. Motivation: one honest, specific reason for this company or role (product, market, mission). Skip it entirely rather than write a generic line. Mark company-specific claims you cannot verify as [fill in].
4. Close: availability and a plain call to action.

Match the posting's language and register. No cliches ("team player", "fast-paced environment", "passionate") unless quoting the posting back deliberately.

## Step 5: Output format

Deliver exactly four blocks:

**1. Match summary** - a short table: requirement | evidence from CV | strength (strong / partial / gap).

**2. Tailored CV changes** - only the sections that changed (summary, reordered skills, rewritten bullets per role), each as before/after or as the ready final text, clearly labeled so the user can paste them into their document. If the CV is an editable file in the session, offer to apply the edits directly.

**3. Cover letter** - complete, ready to send, in a fenced block. Recipient name as [fill in] if unknown.

**4. Why you might get rejected** - exactly 3 lines, brutally honest: the biggest gaps or weaknesses versus this posting and, where possible, one word on mitigation. This protects the user from wasted hope and prepares them for interview questions.

## Do not

- Never add a skill, tool, employer, degree, or metric that is not in the source CV or explicitly confirmed by the user.
- Never inflate seniority, team size, or scope.
- Never change employment dates to hide gaps.
- Do not use the em dash character anywhere.
