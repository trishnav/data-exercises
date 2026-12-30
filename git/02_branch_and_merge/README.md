# 02 Branch and merge

A manager at Luit Finance wants to visit some branches in November. You will fill in the plan in `visit_plan.txt`, using small extra branches, and solve one merge conflict on purpose. (Luit's offices are called branches too. Here, "Git branch" always means the Git kind.)

Start on your exercise's Git branch, `git-02-branch-and-merge`. Save and commit after every step.

1. **Commit on your exercise branch.** Change the `Week 2` line to `Week 2: Jorhat`. Commit.
2. **Make a branch and merge it.**
   - Create a Git branch: `git switch -c plan-week-3`
   - Change the `Week 3` line to `Week 3: Silchar`. Commit.
   - Go back: `git switch git-02-branch-and-merge`. Look at the file. Week 3 is empty again, because that change lives on the other branch.
   - Bring it over: `git merge plan-week-3`. Look at the file again.
3. **Make a conflict and solve it.**
   - Create another Git branch: `git switch -c plan-week-4`. Change the `Week 4` line to `Week 4: Tezpur`. Commit.
   - Go back: `git switch git-02-branch-and-merge`. Change the same line to `Week 4: Shillong`. Commit.
   - Run `git merge plan-week-4`. Git reports a conflict in `visit_plan.txt`.
   - The manager wants both cities. Edit the file so the line reads `Week 4: Tezpur and Shillong`.
4. **Clean up the conflict.** Make sure the three marker lines Git added (`<<<<<<<`, `=======`, `>>>>>>>`) are gone and each week appears once. Then `git add` the file and run `git commit -m "Merge the week 4 plans"`.
5. **Answer the manager's question.** Which Luit branches are not in the plan? Compare the plan with `data/luit/branches.csv`. Write the names on the `Not in the plan:` line, with a comma between them. Any order is fine.

When you finish, delete the two extra branches: `git branch -d plan-week-3 plan-week-4`.

## Test it

```bash
pytest git/02_branch_and_merge
```

Only the first test runs at the start. When it passes, open `test_visit_plan.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. The test file is part of your work, so commit it together with the plan. You're done when all 5 pass and nothing is skipped.

The tests read only the text file. They can't see whether you made the Git branches. That part is between you and your habit.

## Hints

- Lost? `git status` says which branch you are on and what is waiting.
- If Git says there is no conflict in step 3, one of the two commits is missing. Run `git log --oneline --all --graph` to see both sides.
- To cancel a merge that is still in conflict and try again: `git merge --abort`.
- The plan names five Luit branches when it is full.
