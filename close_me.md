# This repository can be closed

`toto_libs` was migrated into `technolog-spectrumai/pergamon_project` on 24 December 2026. Its code now lives in the folder `toto_libs/` of that repository, with its history, on the branch `migrate_toto_libs`.

## Where the code is now

- Repository: `technolog-spectrumai/pergamon_project`
- Branch: `migrate_toto_libs`, at commit `64989d0e448f53b7adb35ee8704c9dd84720f6ee42d588b704b8085704c393bb`
- Pull request into `main`: https://github.com/technolog-spectrumai/pergamon_project/pull/25 (open; the folder is on `main` once it is merged)
- Folder: `toto_libs/`

## What was taken

- The line `claude/wotan-zenobia-toto-libs-j42113` at commit `fb5f605d253724b2add2c2a5f8565278adcc0221`: 3274 commits, 2935 files.
- Left out, in the commits that held them: five submodule pointers (`git_repos/Test_Website`, `git_repos/t1`, `git_repos/test`, `template_repos/w1`, `template_repos/website`). Each was added once and deleted again, and none is in the newest state. They point at commits of other repositories by an old-style id, which a repository with SHA-256 ids cannot store. No file content is lost.
- Every commit has a new id there. The table `docs/history/toto_libs.ids.tsv` in `pergamon_project` lists the old and the new id of every commit.
- Checked after the move: the folder holds the same files, byte for byte, as the line that was taken without the files left out.

## What was not taken

Only one line was taken. These 2 branches hold commits that are not in `pergamon_project`. They stay here.

| Branch | Commits not taken | Last commit |
|---|---|---|
| `malakai/vigilant-ptolemy-g7k34a` | 1 | 2026-12-05 |
| `malakai/jolly-knuth-s2rhw6` | 1444 | 2026-10-01 |

There are no open pull requests here.

## Why it can be closed

- All new work on this code belongs in `pergamon_project/toto_libs/`.
- Close means archive, read-only. Do not delete: this repository keeps the original commit ids, the signatures, and the branches listed above.

## Before closing

- Merge the pull request pergamon_project#25 first. Use a merge commit to keep the history.
- Check that nothing was pushed to `claude/wotan-zenobia-toto-libs-j42113` after commit `fb5f605d2537`.
- Decide on the branches listed above.
- Other repositories that pin this one keep working while it is archived. Point them at `pergamon_project` when they are next updated.
