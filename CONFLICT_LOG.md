# Merge Conflict Log

Repo: https://github.com/Abhikansh3/git-conflict-demo

## Steps
1. `git init -b main`, `git add .`, `git commit` - initial Celsius->Fahrenheit converter.
2. `gh repo create git-conflict-demo --public --source=. --push` - created the remote and pushed `main`.
3. `git switch -c feature/kelvin` - added `K` branch in `convert()` and edited the "Supported units" line in README. Committed, pushed.
4. `git switch main && git switch -c feature/rankine` - branched from the same base commit; added `R` in the same spot in `convert()` and edited the same README line. Committed, pushed.
5. `git switch main && git merge --no-ff feature/kelvin` - clean merge; `git push`.
6. `git merge feature/rankine` - **CONFLICT** in `README.md` and `converter.py`.
7. `git status` showed both files as "both modified"; `git diff` showed `<<<<<<< HEAD / ======= / >>>>>>> feature/rankine` markers.
8. Edited both files by hand to keep both K and R, removed markers.
9. `git add README.md converter.py`, `git commit` to complete the merge, `git push`.
10. A scripting mistake committed the merge with markers still present, so a follow-up commit
    ("Fix merge resolution") removed them. Verified with `python converter.py 100 F|K|R`.

## Cause
Both branches started from the same commit and changed the same lines (the line after the `F` branch
in `convert()` and the README "Supported units" line). Git cannot know how to combine two edits to
one region, so it stops and asks the human.
