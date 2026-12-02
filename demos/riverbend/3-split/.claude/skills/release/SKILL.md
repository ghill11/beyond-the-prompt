---
name: release
description: Release a new version of Riverbend Reports, and deploy it to the reports server. Use when asked to release, tag, ship or deploy.
---

# Release

1. Pick the new version number, MAJOR.MINOR.PATCH:
   - PATCH: bug fixes that don't change the report's output.
   - MINOR: new reports, or new information that doesn't change existing lines.
   - MAJOR: any change to existing output. Finance's spreadsheet reads it, so tell finance first.
2. Update `__version__` in `riverbend/__init__.py`.
3. Add an entry at the top of `CHANGELOG.md`: the version, the date, and a short list of changes.
4. Commit with the message `Release x.y.z`, tag it `vx.y.z`, then run `git push && git push --tags`.
5. To deploy, follow `deploy.md` in this folder.
