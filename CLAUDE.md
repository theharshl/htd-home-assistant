# htd-home-assistant: notes for Claude

This repo is public. Keep server names, addresses and credentials out of this file.

## Releasing

Gitea is the source of truth and push-mirrors to GitHub. Any push of a new manifest version to
`main` makes GitHub's `create_release.yaml` publish `v<version>`.

1. Add the version's entry to `custom_components/htd/CHANGELOG.md` in the same commit that bumps
   `manifest.json`. The entry becomes the release notes, and the release fails without one. Start
   it with who the release is for and whether existing users need to do anything.
2. Run `pytest` from the repo root.
3. Tag the bump commit and push both to Gitea together:
   `git tag v<version> && git push origin main v<version>`
4. Verify, and check again after the next push of any branch:
   `gh release view v<version> -R theharshl/htd-home-assistant --json isDraft,body`
   must show `isDraft: false` and a body. `gh api repos/theharshl/htd-home-assistant/releases/latest`
   must return the new version.

### Mistakes to avoid

- **Never let a tag exist only on GitHub.** The mirror deletes GitHub refs that Gitea doesn't have,
  and GitHub turns a release back into a draft when its tag disappears. v0.0.41 was published, then
  unpublished about a minute later by a push of an unrelated branch. Step 3 prevents it. To repair:
  push the tag to Gitea, wait for it to reach GitHub, then
  `gh release edit v<version> -R theharshl/htd-home-assistant --draft=false --latest`.
- **Don't push `main` without a version bump unless the head commit says `[skip ci]`.** The release
  workflow fails when the manifest version is already published. `[skip ci]` skips every workflow,
  including the tests, so run them locally first.
- **Push a merge and its version bump together**, for the same reason.
- **A green release run isn't proof of a good release.** Releases up to v0.0.41 went out with blank
  notes, and v0.0.41 passed CI before it was unpublished. Do step 4.
- **Merge PRs locally with a normal merge commit** and push to Gitea; GitHub then marks the PR
  merged. Don't merge on GitHub (the mirror would overwrite it) and don't squash.
