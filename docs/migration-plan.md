# Migration Plan

## Objective

Move the current tracker-driven vendor and operations work into a GitHub-managed workflow with minimal disruption.

## Current Seed Snapshot

- 30 tracker rows in the imported TPRM wishlist
- 15 items still in intake
- 13 items already submitted into Gateway or another formal process
- 2 items already marked approved

## Recommended Sequence

1. Push this repository to GitHub and enable issues.
2. Create the `D71 Task Management` project with the fields in `docs/github-project-setup.md`.
3. Seed active items from `data/derived/tprm-normalized.csv` as GitHub issues.
4. Start with the 15 intake items and the 13 submitted items.
5. Optionally create and immediately close issues for the 2 approved items if you want a full audit trail.

## Seeding Priority

- Compute Markets: highest tracker volume
- Maverick: second-largest queue
- Edisyl: active queue with multiple entered items
- Mandate: smaller but multi-requestor queue

## Ownership Notes

- Maithili currently holds the largest visible assignment load.
- Marc and Sean are the next most active assigned owners in the source tracker.
- Several intake items are unassigned and should get explicit owners during migration.

## Definition of Done for Migration

- Every active tracker row has a matching GitHub issue.
- Every issue is attached to the GitHub project.
- Ownership and status can be managed in GitHub without returning to spreadsheet-only tracking.
