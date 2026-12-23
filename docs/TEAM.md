# Sprint 1
Each row is a suggested owner and first pull request. Choose names together.

| Member | Folder | Branch | First deliverable |
|---|---|---|---|
| 1 | frontend/ | feat/queue | Queue of hires with date, progress, flagged issues and task details |
| 2 | backend/app/ | feat/api | Validate new hires and restrict approvals to authenticated HR users |
| 3 | agent/ | feat/planner | Add structured role suggestions, verify against policy, test unknown roles |
| 4 | database/ | feat/schema | PostgreSQL normalized tables, migrations and repeatable seed import |
| 5 | integrations/ | feat/providers | Separate IT, procurement and LMS adapters with stable operation keys |
| 6 | backend/tests/, .github/, docs/ | feat/recovery-tests | Test duplicate callbacks, failure, retry, HR rework and readiness metrics |

## Contracts
GET /api/employees returns synthetic HRIS rows. GET /api/cases/{key} returns
a case or null. POST /api/cases/{key} runs once or returns the saved result.
POST /api/cases/{key}/approve simulates HR sign-off for a verified case.
The key is the synthetic employee ID. Keep task_code, system, resource,
depends_on, state and reference stable. Coordinate API changes with the UI owner.
Use one PR for each small increment. Bring changes to shared files to the team first.

## Next milestone
Implement independent provider branches and durable checkpoints, reminders,
manual retry from a detail modal, role changes, cancellation and account activation.
Count only verified tasks. Final approval is a team enhancement. Recheck the
current plan after any change and require fresh sign-off before marking ready.
