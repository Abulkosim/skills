# Skills

A small collection of AI skills that automate the repeated, time-eating parts of work and life. Each skill is a single folder with a `SKILL.md` following the [Agent Skills standard](https://agentskills.io), so it works in Claude Code, Codex CLI, Gemini CLI, Cursor and most other AI tools.

No frameworks, no ceremony. Copy a folder, get time back.

## Install

```bash
# Claude Code
cp -r skills/<name> ~/.claude/skills/

# Codex CLI
cp -r skills/<name> ~/.agents/skills/
```

Or copy all of them at once:

```bash
cp -r skills/* ~/.claude/skills/
```

## Catalog

### Dev workflow

| Skill | Saves you from |
|---|---|
| [mr-description](skills/mr-description/) | Writing merge request descriptions by hand from your diff |
| [standup-update](skills/standup-update/) | Reconstructing "what did I do" from memory for standups and weekly reports |
| [jira-ticket](skills/jira-ticket/) | Turning a vague bug report or idea into a well-formed ticket with acceptance criteria |
| [release-notes](skills/release-notes/) | Compiling changelogs and release notes from a pile of commits |

### Communication

| Skill | Saves you from |
|---|---|
| [email-reply](skills/email-reply/) | Staring at a hard email for 40 minutes before answering it |
| [thread-summary](skills/thread-summary/) | Reading a 60-message thread just to find out what you need to do |
| [meeting-notes](skills/meeting-notes/) | Turning messy meeting notes into decisions and action items |
| [business-translate](skills/business-translate/) | Rewriting messages in the right tone across Uzbek, Russian and English |

### Documents & admin

| Skill | Saves you from |
|---|---|
| [official-letter](skills/official-letter/) | Composing formal letters, applications and complaints to organizations |
| [cv-tailor](skills/cv-tailor/) | Rewriting your CV and cover letter for every single vacancy |
| [work-report](skills/work-report/) | Assembling weekly/monthly reports from scattered facts and numbers |
| [spreadsheet-help](skills/spreadsheet-help/) | Fighting Excel/Sheets formulas and messy data cleanup |

### Personal productivity

| Skill | Saves you from |
|---|---|
| [weekly-plan](skills/weekly-plan/) | Turning a chaotic brain dump into a realistic week plan |
| [decision-compare](skills/decision-compare/) | Spending days researching any big decision without structure |
| [learning-plan](skills/learning-plan/) | Collecting courses you never finish instead of a real learning path |
| [trip-plan](skills/trip-plan/) | Hours of tab-juggling to plan a trip |

## License

MIT
