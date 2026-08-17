# Workflow Model

## Objective

Use GitHub as the durable system of record for D71 operational work, without losing the team context already captured in the tracker export.

## Work Item Types

- `type:task`: general delivery or operating work
- `type:vendor-request`: vendor, tool, procurement, or TPRM work
- `type:blocker`: escalation items that need explicit intervention

## Stable Labels

- `venture:<name>` for the venture or shared ops lane
- `type:<name>` for the kind of work item
- `function:<name>` for the requested capability when relevant

## Suggested Project Fields

- `Status`: intake, submitted, in progress, waiting external, done
- `Venture`: Axiom, Compute Markets, D71, D71 Studio, Edisyl, Mandate, Maverick, Shared operations
- `Owner`: person driving the work
- `Requestor`: person who asked for the work
- `Work Type`: delivery, operations, procurement, TPRM, legal, recruiting, product tooling
- `External ID`: engagement ID or other source system key
- `CPR`: procurement request number when applicable

## Status Conventions

- `intake`: captured but not yet entered into the formal process
- `submitted`: entered into Gateway or otherwise handed into an external workflow
- `in progress`: actively being moved by the D71 team
- `waiting external`: blocked on procurement, legal, vendor, or another outside owner
- `done`: approved, closed, or delivered

## Recommended Working Rules

- Open one issue per vendor request or discrete task.
- Keep the assignee to the person driving the next action, not the broad stakeholder group.
- Put source IDs into the project fields and issue body so spreadsheet reconciliation stays possible.
- Create blocker issues only when a normal task can no longer move without escalation.
