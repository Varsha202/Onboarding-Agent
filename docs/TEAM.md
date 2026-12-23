# NEXORA team workspaces
Use the branch assigned to your module. Each development branch initially contains its own work area. The shared app lives on integration.

| Contributor | Branch | Folders | First task |
|---|---|---|---|
| 1 | frontend | frontend/src | New hires queue, task timeline and retry modal |
| 2 | backend | backend/app, database | HRIS events, approval permissions and schema |
| 3 | ai-it | agent/nodes/it, integrations/it | Account preparation and permission checks |
| 4 | ai-equipment | agent/nodes/equipment, integrations/procurement | Stock reservation and alternative equipment |
| 5 | ai-training | agent/nodes/training, integrations/lms | Course enrollment and verification |
| 6 | integration | agent/workflow.py, integrations/mock.py, backend/tests, docs, .github | Coordinate dependencies, review and run end-to-end tests |

Open pull requests into integration. Merge using merge commits to retain branch ancestry. Keep these long-lived branches. Only promote tested integration changes to main.

## Local integration test
Clone integration separately. In that clean local checkout, create a temporary test branch and merge your pushed work into it.
Replace ai-it with your branch.

~~~sh
git clone -b integration https://github.com/Varsha202/Onboarding-Agent.git nexora-test
cd nexora-test
git switch -c local-check
git merge --no-edit origin/ai-it
~~~

Run the README steps there. Keep this test branch local. Each specialist node receives a task and returns a boolean in the demo. The provider router translates it into state and reference fields. Coordinate changes to those interfaces before merging.
