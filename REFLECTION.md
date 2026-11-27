# Reflection: Merge Conflict in a Temperature Converter

**Repository:** https://github.com/Abhikansh3/git-conflict-demo

## What I built
A small Python command-line tool (`converter.py`) that converts Celsius to other units, with a
README listing the supported units. It started with Fahrenheit only. I used it to practise the
full Git/GitHub workflow: `init`, `add`, `commit`, `push`, branching, merging and conflict resolution.

## What caused the conflict
I created two feature branches from the same commit on `main`:

- `feature/kelvin` added a `K` case to `convert()` and changed the README line
  `Supported units: F (Fahrenheit)` to include Kelvin.
- `feature/rankine` added an `R` case in the same place in `convert()` and changed the same README
  line to include Rankine.

I merged `feature/kelvin` into `main` first; this was clean because `main` had not changed since the
branch point. When I then ran `git merge feature/rankine`, Git reported `CONFLICT (content)` in both
`README.md` and `converter.py`. Both branches had edited the same lines relative to their common
ancestor, and Git cannot decide automatically which edit should win or how to combine them. It is
a content conflict, not an error: Git deliberately stops and hands the decision to a person.

## How I resolved it
1. `git status` listed both files under "Unmerged paths: both modified".
2. `git diff` showed the competing hunks between `<<<<<<< HEAD`, `=======` and
   `>>>>>>> feature/rankine`. Above `=======` is the version on `main` (Kelvin); below is the
   incoming branch (Rankine).
3. Both changes were wanted, so I kept both: the `K` and `R` branches in `convert()`, and a README line
   reading `Supported units: F (Fahrenheit), K (Kelvin), R (Rankine)`. I deleted all marker lines.
4. I ran `python converter.py 100 F`, `K` and `R` to confirm the code still worked
   (212.0, 373.15, 671.67).
5. `git add README.md converter.py` marked the files resolved, `git commit` created the merge commit
   (two parents), and `git push` published it.

(`git merge --abort` would have undone the attempt, and `git restore --merge <file>` re-creates the
markers if a resolution goes wrong.)

## A mistake, and what it taught me
My first resolution was done with a script that had a bug. I chained the commands, so after the script failed
I still ran `git add`, `git commit` and `git push`, and a merge commit with conflict markers still in
`converter.py` reached `main` (commit `9b672f0`). I corrected it with a follow-up commit (`f0ca3eb`)
rather than rewriting shared history with a force-push. Lessons: check that no `<<<<<<<` markers remain
(`grep -rn '<<<<<<<'`) and run the code *before* committing; don't chain commit and push after an
unverified step; and prefer a new fix commit over rewriting history that has already been pushed.

## What I learned about distributed version control
- Every clone has the full history, so branches are cheap and work happens independently; conflicts only
  appear when independent histories are brought together.
- Merging is a three-way operation (common ancestor + both tips). Non-overlapping edits merge
  automatically; overlapping edits need human judgement.
- The order of merges matters: the first merge is clean, and the second absorbs the conflict.
- Small, focused branches and frequent syncing with `main` (`git pull`) keep conflicts small. Good
  commit history (here a visible merge commit with two parents) makes it clear how the divergence
  was reconciled.
- Resolving a conflict is a normal part of collaboration, not a failure.
