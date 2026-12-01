# Updating the changelog

Use this to add new entries to [changelog.md](changelog.md) after more work lands in the game repo.

## 1. Get the new commits

From a clone of `JWebster019/RPG-Minecraft`:

```bash
git fetch --all
# every non-merge commit on any branch since the last changelog date
git log --all --no-merges --since=2026-12-01 --date=short --format='%ad %h %s' | sort -u
# open/merged PRs, for PR numbers
gh api "repos/JWebster019/RPG-Minecraft/pulls?state=all&per_page=100" \
  --jq '.[] | "#\(.number) \(.state) \(.title) (\(.head.ref))"'
```

Change `--since` to the date of the newest section in the changelog.

## 2. Prompt

Paste the output from step 1 into an AI assistant along with this prompt:

> Here is the git log (date, short hash, subject) and PR list for the RPG-Minecraft repo since [DATE]. Draft a new dated section for our changelog in the same format as the existing one: **Added**, **Improved**, **Fixed**, then update **Known issues**.
> - One bullet per user-visible change. Bold the feature name, describe it in plain words for a player, then cite the commit hash(es) and PR number.
> - Merge commits that touch the same feature into one bullet. Skip "Update built jar", merge and doc-only commits unless they change what players see.
> - Only use what the log says. If a subject is ambiguous, write the bullet with "(check)" at the end instead of guessing.
> - Under Known issues, remove items that a commit clearly fixed and cite that commit.

## 3. Human check

- Open each commit marked "(check)" and fix or drop the bullet.
- Confirm that anything listed as Fixed was actually tested in game.
- Update the "Generated" date at the top of the changelog.
