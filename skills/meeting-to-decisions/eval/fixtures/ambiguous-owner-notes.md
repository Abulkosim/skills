# Notes - Infra retro, week 28

Present: Lena (infra lead), Kofi, Ines

- Pager load was brutal this rotation. Root cause: too many low-signal alerts
  plus no handoff context between rotations.
- Lena decided: we're adopting a weekly on-call handoff doc, starting next
  rotation. Rationale: half the pages this week were re-investigations of
  things the previous on-call had already diagnosed.
- Alert-noise audit: either Kofi or Ines will own it - we didn't settle who.
  Both have context; they'll sort it out between themselves.
- Kofi will archive the stale Grafana dashboards by Friday July 24 so the
  audit starts from a clean slate.
- Ines raised whether we should page on the synthetic checks at all. No
  conclusion - depends on the audit findings.
