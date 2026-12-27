# Skills

AI skills for day-to-day engineering work: committing, shipping merge requests, Jira upkeep, explaining, designing and verifying code. Each skill is one folder with a `SKILL.md` following the [Agent Skills standard](https://agentskills.io), so it works in Claude Code, Codex CLI and most other AI tools.

Nothing is tied to one company or repo. Skills that touch a tracker or a git host find the site, user and project live, or ask once.

## Install

Run these commands from the repo root. Replace `commit` with the skill you want.

```bash
# Claude Code
mkdir -p ~/.claude/skills
cp -r skills/commit ~/.claude/skills/

# Codex CLI
mkdir -p ~/.agents/skills
cp -r skills/commit ~/.agents/skills/
```

Or all of them at once:

```bash
# Claude Code
mkdir -p ~/.claude/skills
cp -r skills/* ~/.claude/skills/

# Codex CLI
mkdir -p ~/.agents/skills
cp -r skills/* ~/.agents/skills/
```

## Catalog

### Git, merge requests and Jira

| Skill | What it does |
|---|---|
| [commit](skills/commit/) | Groups the diff into logical Conventional Commits with a "why" body, `Refs:` trailer, no AI attribution, then pushes after one yes |
| [ship-mr](skills/ship-mr/) | One pipeline from idea to ready-to-merge: ticket, branch, code, commits, MR, app run with screenshots, artifact. Per-repo notes in `repos/` |
| [jira-task](skills/jira-task/) | Drafts and creates or updates Jira tickets in the team's title and description style, always confirming first |
| [jira-sync](skills/jira-sync/) | Comments on and moves the Jira card of every MR you merged since a date, plus released work found by tag |
| [today](skills/today/) | What you (or a teammate) did in one day, from GitLab and Jira |
| [reply](skills/reply/) | Drafts client replies, chat messages, teammate notes, Jira and MR notes in one plain voice |

### Design and architecture

| Skill | What it does |
|---|---|
| [codebase-design](skills/codebase-design/) | Shared vocabulary for deep modules, seams and interfaces |
| [improve-codebase-architecture](skills/improve-codebase-architecture/) | Finds deepening opportunities, shows them as an HTML report, grills through the one you pick |
| [domain-modeling](skills/domain-modeling/) | Builds the project's glossary and ADRs (used by `grill-with-docs` and `improve-codebase-architecture`) |
| [grilling](skills/grilling/) | Relentless interview to stress-test a plan or idea |
| [grill-with-docs](skills/grill-with-docs/) | Grilling that also writes the glossary and ADRs as it goes |
| [prototype](skills/prototype/) | Throwaway prototype to answer a logic or UI design question |
| [typescript-best-practices](skills/typescript-best-practices/) | TypeScript rules for any `.ts` / `.tsx` edit |
| [why](skills/why/) | Digs through code history, docs, chat and tickets to explain why something is the way it is |

### Verification

| Skill | What it does |
|---|---|
| [create-verification-skill](skills/create-verification-skill/) | Generates a project-local `verify-<app>` skill that drives the real app and captures evidence |
| [maintain-verification-skill](skills/maintain-verification-skill/) | Keeps that skill and its feature map honest as the app changes |

### Explaining and thinking

| Skill | What it does |
|---|---|
| [show-me](skills/show-me/) | Explains the current topic visually: call trees, Mermaid, shape diffs, an HTML page |
| [explain-bottoms-up](skills/explain-bottoms-up/) | Explains something hard from the ground up, in plain words |
| [bro](skills/bro/) | Restates the last message without jargon |
| [caveman](skills/caveman/) | Terse mode: answer first, no fluff, every fact kept |
| [teach](skills/teach/) | Teaches a new skill or concept with a mission, glossary and learning record |
| [aim-higher](skills/aim-higher/) | Playbook for ambitious work: products, studies, builds, hackathon entries |

### Workflow

| Skill | What it does |
|---|---|
| [handoff](skills/handoff/) | Compacts the conversation into a handoff doc for the next agent |
| [loop-me](skills/loop-me/) | Grills you into specs for the recurring workflows worth delegating |

## Requirements

- Jira skills: the Atlassian MCP.
- `jira-sync`: `glab` or `curl` with a `GITLAB_TOKEN`. The date example uses Python 3.
- `today`: `glab` logged in to GitLab, `jq`, bash 4+ and GNU `date` (`brew install bash coreutils` on macOS). Install `caveman` for the answer format.
- `typescript-best-practices` refers to `type-system-discipline` and `boundary-discipline`. The HTML option in `show-me` needs the Artifact tool, `artifact-design` and, for diagrams, `artifact-diagramming`. These are not included here.

## Credits

`caveman` is vendored from [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) (Apache 2.0, see its folder). `create-verification-skill` and `maintain-verification-skill` are adapted from the Cursor `pstack` plugin (MIT, see their folders).

## License

MIT
