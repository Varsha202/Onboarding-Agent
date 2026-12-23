# Working together
Use the team assignments in docs/TEAM.md. Clone your branch explicitly because main starts empty.

~~~sh
git clone -b frontend https://github.com/Varsha202/Onboarding-Agent.git
cd Onboarding-Agent
git add frontend/src
git diff --cached
git commit -m "Build the new hire queue"
git push
~~~

Change the branch, file paths and commit message to match your work. Edit before staging. Open a PR with integration as the base. Keep secrets and real HR data out of this public repository. Use a merge commit and keep your branch. Only the tested release PR goes from integration to main.
