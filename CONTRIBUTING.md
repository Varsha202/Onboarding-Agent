# Team workflow
Only one owner publishes the repository. Invite the other five via GitHub repository
Settings > Collaborators. Each accepts the invitation and clones the same repository.
This repository is public. Use only synthetic data, and keep private configuration local.

~~~powershell
git clone https://github.com/Varsha202/Onboarding-Agent.git
cd Onboarding-Agent
git switch -c feat/queue
~~~

Use your own branch from docs/TEAM.md. Run the README setup and tests.
Stage only the files you changed, then review the staged diff.

~~~powershell
git add frontend/src
git diff --cached
git commit -m "Add the new hire queue"
git push -u origin HEAD
~~~

Open a pull request into main. Request one teammate review and wait for CI.
After a squash merge, run git switch main then git pull --ff-only origin main.
Create a fresh branch for the next task. Never force push to main.
