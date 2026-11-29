---
name: create-verification-skill
description: "Generate a project-local verify-<app> skill that drives the real app the way a user does (launch, doctor, drive, evidence, cleanup) plus a feature map. Use for /create-verification-skill, \"make a verify skill for this repo\", or when a project has no scripted way to prove UI/CLI/service behavior."
disable-model-invocation: true
---

# Create a verification skill

Every serious project needs a scripted way to drive the real app and prove behavior: launch it, exercise a feature the way a user would, and capture evidence. This skill generates that as a project-local skill, `verify-<app>`, tailored to the repo. You write the output for the next agent, not for a human: it will be read cold, mid-task, by an agent that has never seen the app.

Adapted from the Cursor `pstack` plugin (`cursor/plugins` @ eb4db2b, MIT, see `LICENSE`) for Claude Code and Codex.

## Where the generated skill lives

- Write it to `.claude/skills/verify-<app>/`. If the repo also keeps an `.agents/skills/` mirror (Codex), copy it there byte for byte; both copies always match and every later edit touches both.
- Add `agents/openai.yaml` with `policy: { allow_implicit_invocation: true }`, and leave `disable-model-invocation` out of the frontmatter: unlike this generator, the verify skill is meant to be picked up by an agent that needs proof mid-task.
- Work in your own git worktree when other sessions or the developer share this checkout.

## 1. Interview the repo, not the user

Answer these from the codebase and only ask the user what you cannot observe (Claude Code: `AskUserQuestion`; Codex: one plain question in chat):

- **Surface:** what does a user actually touch? A web UI, a CLI/TUI, a desktop app, an API, a mobile app, a library? A repo can have several; pick the primary one and note the rest.
- **Run:** how does the app start locally? Prefer the repo's own documented command (`make help`, `bin/`, README, `AGENTS.md`, `docs/`). Note ports, env vars, seed data, auth, and which database it talks to.
- **Drive:** how can an agent interact with it programmatically? Existing harnesses first: Playwright specs, curl-able endpoints, a console command, in-app debug hooks. Only then pick a generic recipe: Playwright for web, a tmux/PTY harness for a CLI, plain HTTP for services.
- **Observe:** what evidence can be captured? Screenshots, ARIA snapshots, terminal transcripts, response bodies, logs, exit codes, DB state.
- **Isolate:** can two instances run side by side (ports, data dirs, profiles)? If not, say so in the generated skill: refusing to double-drive a shared instance beats corrupting the user's session.

If the checkout does not build or start as-is, fix that first (or report it precisely) before generating; a skill written against a broken base teaches wrong steps. When an irrelevant missing asset blocks startup (a static dir the API never serves, a sample config), the generated skill may create it, clearly marked as verification scaffolding, and remove it in cleanup.

### Repo hints

If the repo documents house rules for running or testing it (read-only harnesses, shared databases, suites that must not run locally, test personas, where evidence with real data may live), carry each one into the generated skill and check it against the code first. Evidence that holds real customer data stays outside the repo and is never committed.

## 2. Generate the skill

Write `.claude/skills/verify-<app>/SKILL.md` with YAML frontmatter (`name: verify-<app>` and a `description` that names the app, the surface, and when to reach for it; without frontmatter the skill never registers) and these sections, each grounded in what the interview actually found (no placeholders left):

- **Launch:** the exact command that starts the app for verification, and how to tell it is ready (a log line, a prompt, a selector). Launch must reach a usable state from an empty data dir, including any migrations and seed data. Ready means usable, not only that a process answers: a database health check can pass while its init scripts are still running. Include teardown. For a short-lived CLI or TUI there is no server to keep alive: launch means build the binary (or install deps) once, then start each drive in its own isolated PTY or tmux session.
- **Doctor:** one read-only check that answers "is this instance worth driving?": process up, right version/build, port owned by us, auth valid. An agent runs this first whenever anything looks off.
- **Drive:** the harness recipe with real selectors/commands from this repo, not examples. Prefer stable handles (ARIA roles and names, `data-*` attributes, route paths, prompt strings) over coordinates and tab order.
- **Evidence:** what to capture for a proof and where it goes. Default location: outside the repo, `${TMPDIR:-/tmp}/verify-<app>/<run-id>/` (Claude Code: the session scratchpad is fine), never a tracked path. State the proof standards: exercise the real user path, not internal setters or test-only endpoints; capture the action and the resulting state, not only the final screen; verify side effects (files written, rows inserted, messages sent) alongside what is visible; mocks only where a production boundary already isolates the external system. When the safe path is a dry-run or test mode, verify what it actually skips by observing (files, network, git refs) rather than trusting its name: some dry-runs still touch the network or open a browser.
- **Cleanup:** how to tear down instances the run created. Never kill by process name; kill the PIDs and ports you started. Put back what the run changed in shared state (shared logins, selected accounts or sites). Cleanup removes instances and scratch state, never the evidence: proof artifacts survive the teardown, in the location the skill names.
- **Helpers:** any script the skill ships is executable, lives in the skill dir (every copy), and its invocation is shown in the skill body. A helper the reader has to reverse-engineer is not a helper.

## 3. Seed the feature map

Create `verify-<app>/features/README.md` plus one file per user-facing feature you can identify (aim for the top 3-5 to start, from routes, menus, or docs). Follow the shape in [`references/feature-map-example/`](references/feature-map-example/): a README index and one file per feature. Each file answers, from the user's point of view: what the feature is, how to reach it, how to drive it with the harness, and what observable end state proves it works. The four H2s are `Sub-features`, `How to get to it (user POV)`, `Driving it with <harness>`, and `Gotchas`. If the seed data lacks a precondition that a journey needs, the journey reports a failure and the reason goes in that feature's `Gotchas`. Never weaken the journey to make it pass. The map is the repo's maintained verification source; a proof that drives one convenient entry point is incomplete when the map lists others.

## 4. Prove the generated skill before handing it over

Run its own instructions end to end once: launch, doctor, drive ONE mapped feature (one is enough; the map exists so later runs can cover the rest), capture evidence, clean up. After cleanup, confirm the evidence still exists at the named location; a cleanup that eats the proof fails this step. Fix what fails, and run the generated cleanup after every failed iteration too, so broken attempts do not strand processes and ports. A generated skill that was never executed is a draft, not a deliverable. If you proved it in a stand-in for the real target (a throwaway database in place of a production copy, a local container in place of a deployed site), list every setup step the stand-in did that the target will not. Those steps stay unverified until a run on the real target covers them.

## 5. Hand over

- With a mirror, diff the two copies (`diff -r .claude/skills/verify-<app> .agents/skills/verify-<app>`); they must be identical.
- Do not commit unless the user asks; then use `/commit`, and open the merge request the way the repo does.
- Point the user at `/maintain-verification-skill` for keeping the map honest as the app changes. Suggest a cadence only if they ask.
