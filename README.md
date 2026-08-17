# D71 Task Management

This repository is the operating hub for D71 team workflow in GitHub. It is set up to turn the current tracker-driven process into a consistent issue-and-project workflow with clear ownership, venture-level visibility, and a durable audit trail.

## What This Repo Covers

- GitHub issue forms for venture work, vendor requests, and blockers
- A shared pull request template for workflow changes
- Documentation for the operating model and GitHub project setup
- Seed data from the current TPRM wishlist tracker
- A normalization script that converts the raw CSV into backlog-friendly fields

## Suggested Workflow

1. Capture new work with the issue forms in `.github/ISSUE_TEMPLATE/`.
2. Route every issue into one GitHub project called `D71 Task Management`.
3. Track ownership with a single assignee plus project fields for venture, requestor, and workflow status.
4. Use labels for stable metadata such as `venture:*`, `type:*`, and `function:*`.
5. Keep vendor and TPRM work tied back to source IDs such as engagement IDs and CPR numbers.

## Repository Layout

- `.github/ISSUE_TEMPLATE/`: intake forms for the team
- `.github/pull_request_template.md`: workflow change checklist
- `docs/workflow-model.md`: operating model and conventions
- `docs/github-project-setup.md`: recommended GitHub project fields and views
- `data/raw/tprm-wishlist.csv`: source tracker copied from the current spreadsheet export
- `data/derived/`: normalized tracker output and summary report
- `scripts/normalize_tprm_csv.py`: converts the raw tracker into derived artifacts

## Local Refresh

When the source tracker changes, replace `data/raw/tprm-wishlist.csv` and rerun:

```bash
python3 scripts/normalize_tprm_csv.py
```

## Current Seed Scope

The imported tracker includes work across Axiom, Compute Markets, D71, D71 Studio, Edisyl, Mandate, and Maverick, with current assignments centered on Maithili, Marc, Sean, and Amanda.
