---
name: jira-task
description: >-
  Create or update Jira tickets following the team's title and description
  conventions. Use whenever the user wants to file a new Jira ticket, "create
  a task", "open a ticket", or wants to rename, redescribe, reassign,
  re-component, re-sprint, comment on, or transition an existing ticket.
  Drafts the summary and description, resolves assignee/reporter to account
  IDs, and always shows the full draft for confirmation before writing
  anything to Jira.
---

# /jira-task: create & update Jira tickets

Jira writes are visible to the whole team (the assignee gets notified, the
ticket shows up on the sprint board) and are annoying to clean up if wrong.
This skill always drafts first and only writes after an explicit yes.

```
gather inputs → research (dedupe + live conventions) → draft → CONFIRM → write → report
```

Works with the Atlassian MCP (`createJiraIssue`, `editJiraIssue`,
`searchJiraIssuesUsingJql`, ...). Tool names can differ slightly between MCP
versions: use the closest match the session offers.

---

## Hard rules (do not break)

1. **Always confirm before writing.** Never create, edit, transition or
   comment until the user has seen the full draft (title, description,
   project, component, assignee, reporter, sprint) and said yes. Apply
   requested changes and re-show rather than guessing what "close enough"
   means.
2. **Ground the ticket in something real.** Read the relevant repo code,
   prior tickets, or the user's own explanation before writing Context. No
   generic filler. Then write it non-technical: project managers read these
   tickets, so no file paths, function names, endpoints or parameter names.
   Say what the app does in plain words; prior ticket keys are fine.
3. **No em-dashes anywhere in ticket text.** Use plain, simple words:
   "repeatable" not "reproducible", "from start to finish" not
   "end-to-end". Avoid jargon.
4. **Never invent a component, project or account id.** If a named
   component or person doesn't match a known value, look it up live or ask.
5. **In update mode, touch only what was asked.** Preserve every other field
   on the issue exactly as it was.

---

## Setup: learn the site once per session

Nothing about the site is hardcoded here. Find it live:

| Thing | How to get it |
| --- | --- |
| Site / cloudId | `getAccessibleAtlassianResources`. Several sites: ask which one. |
| Current user | `atlassianUserInfo`. Default assignee **and** reporter when the user names no one. |
| Projects | The project key from the user, the branch name (`feature/KEY-123-...`) or recent tickets. Unsure: ask. |
| Components | `getJiraIssueTypeMetaWithFields` for that project and issue type. |
| Sprint field | Usually `customfield_10020`, but check: read it off a ticket in an open sprint (`project = KEY AND sprint in openSprints()`). Set it as a bare number, not an array. Never reuse an old id: sprints roll over. |
| Issue type | Default `Task` unless the user asks for Bug/Story/Epic, or recent tickets in that project clearly use other types. |
| Description format | Markdown, with `contentFormat: "markdown"` when the tool supports it. |

Projects keep **independent component lists with different ids**, even for
identically named components. Always set components by **name**
(`{"components": [{"name": "Backend - API"}]}`), never by an id copied from
another project.

If the user or the repo (`CLAUDE.md`, `AGENTS.md`) states team conventions,
those win over the defaults below.

---

## Title convention (default)

```
[AREA][TYPE] Verb - Rest of the title
```

- **TYPE** is one of `BUG`, `FEAT`, `CHORE`, `I18N`, `DOC`. Pick the verb to
  match: FEAT → Add/Allow/Enable, BUG → Fix, CHORE → Update/Configure,
  I18N → Add, DOC → Document.
- **AREA** is the product or app area, not always the literal component
  name. It drifts between reporters, so **before finalizing a new title,
  pull the last 5-10 tickets in that exact component**
  (`searchJiraIssuesUsingJql`) and match the tag most recently used.
- No bracket convention in recent tickets: follow what they do instead.

Example: `[Mobile][FEAT] Add - Permission for barcode printing`.

## Description convention

```
**User Story**
As a <role>, I want <capability>, so that <benefit>.

**Context**
<grounded in the actual process and prior tickets, in plain words>

**What needs to be done**
1. ...
2. ...

**Acceptance Criteria**
* ...
* ...

**Note** (optional, only for scope limits / explicitly out-of-scope items)
```

No em-dashes. Plain words. Don't pad: every line should say something a
reader couldn't already infer from the title.

---

## Workflow: Create

**Step 1: Gather inputs**

- What it's about (required, from the user's own words).
- Project. Ask if not stated and not obvious from context. If you have to
  guess, state the assumption plainly in the draft.
- Component (required when the project uses components). Map a shorthand to
  the live catalog; if it doesn't match, ask.
- Assignee and reporter: default to the current user.
- Type tag: infer from what it's about; confirm if genuinely ambiguous.

**Step 2: Research before drafting**

- Pull the last 5-10 tickets in the target project + component to confirm
  the current area tag and to check for a near-duplicate already open. Flag
  any duplicate; don't silently create a second ticket for the same thing.
- If the project uses sprints and none was specified, fetch the live active
  sprint id.
- If run from inside a repo, read the relevant files so Context names real
  behavior, not boilerplate.
- Resolve any non-default assignee/reporter name to an account id
  (`lookupJiraAccountId` or the user search the MCP offers). Several matches:
  show the candidates and ask.

**Step 3: Draft**

Show the user, before writing anything:
- project, issue type
- summary
- component(s)
- assignee, reporter
- sprint (when the project has one)
- full description body

**Step 4: Confirm**

Wait for an explicit yes. Apply any requested changes and re-show.

**Step 5: Create**

```
createJiraIssue(
  cloudId, projectKey, issueTypeName="Task",
  summary, description, contentFormat="markdown",
  assignee_account_id,
  additional_fields={
    components: [{name: "..."}],
    <sprintField>: <sprintId>,        // only when the project has sprints
    reporter: {id: "<accountId>"}     // only if reporter != the creating user
  }
)
```

Read the created issue back. If the reporter wasn't accepted at create time,
fix it with `editJiraIssue` (`fields: {reporter: {id: "..."}}`).

**Step 6: Report**

Ticket key + URL, and a one-line recap of what was set.

---

## Workflow: Update (rename / redescribe / reassign / re-sprint / comment / transition)

**Step 1**: Resolve the ticket key. Ask for it if not given, or find it by
keyword search if the user describes it loosely.

**Step 2**: `getJiraIssue` for the current state: summary, description,
components, assignee, reporter, status, sprint, labels.

**Step 3**: Apply only what was asked:
- **Rename**: keep the existing `[AREA][TYPE]` tags unless told to change
  them.
- **Redescribe**: keep the User Story / Context / What needs to be done /
  Acceptance Criteria structure; don't rewrite sections the user didn't ask
  about.
- **Reassign / re-report**: resolve the new person's account id.
- **Status change**: list the issue's transitions to find the valid id,
  then `transitionJiraIssue`.
- **Add info without touching the description**: add a comment instead.

**Step 4**: Show a before/after summary, confirm, then apply.

**Step 5**: Report what changed.

---

## Edge cases

- **Ambiguous project.** State the assumption in the draft.
- **Component not found.** It may be new: fetch the catalog live before
  asking the user to pick from a stale list.
- **Sprint.** Never hardcode an id. Always fetch the currently active one.
- **Project without sprints** (for example a service desk): don't try to set
  one.
- **Multiple name matches** on a person lookup: show the candidates, ask
  which one, don't pick the first result.
- **Ticket already exists for this ask** (found during research): say so and
  ask whether to update the existing one instead of creating a duplicate.
