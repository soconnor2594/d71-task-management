# GitHub Project Setup

## Repository

Create a GitHub repository named `d71-task-management` and push this workspace to it as the initial commit.

## Project

Create one GitHub project named `D71 Task Management` and connect all new issues to it.

## Recommended Fields

- `Status`
- `Venture`
- `Owner`
- `Requestor`
- `Work Type`
- `External ID`
- `CPR`
- `Target date`

## Recommended Views

- `Team board`: grouped by `Status`
- `By venture`: grouped by `Venture`
- `Vendor pipeline`: filtered to `type:vendor-request`
- `Waiting external`: filtered to statuses that need procurement, legal, or vendor action
- `Completed`: filtered to `done`

## Initial Migration Sequence

1. Push the repository and enable issues.
2. Create the project fields listed above.
3. Open new issues using the templates in `.github/ISSUE_TEMPLATE/`.
4. Use `data/derived/tprm-normalized.csv` as the reconciliation source while migrating tracker rows into issues.
5. Retire spreadsheet-only tracking once every active item has a matching GitHub issue.
