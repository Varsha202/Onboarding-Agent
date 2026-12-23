NEXORA | Synthetic onboarding fixtures | No real HR records
Use 4 January 2027 as the demo clock (India time). Start dates run from 6 to 15 January.
To use a different demo date, run python generate.py 2027-02-01 from a fresh extracted folder. This rewrites the CSVs.

Import roles, managers, courses, inventory, employees, provisioning_matrix into matching tables. Use text for IDs, date for joining_date, integers for specifications and quantities. Empty depends_on means no prerequisite. Join employees.role_code to provisioning_matrix.role_code. Each (role_code,task_code) is unique in policy v1. LMS resources reference course_id and Procurement resources reference sku. IT resources use names.
Generate five tasks per new hire. Store task results, order IDs, enrollments and approvals in your app. Confirm results using mock APIs. Readiness requires all five confirmations plus current HR sign-off in this example. Activate accounts only after joining confirmation.
test_scenarios.csv is a manual test guide. Run each on a fresh copy, injecting the stated condition into your mock service. The generator does not execute the agent.
Roles, approvals and catalog choices are examples for team review. No external datasets were copied. Use a test mailbox.
