# Deploying the weekly report job

The report runs every Monday at 6:00 a.m. on the reports server, reports.riverbend.example, as the reports user. Never deploy, or run the report by hand on the server, between 5:45 and 6:15 a.m. on a Monday.

1. Make sure you're on main and up to date: `git checkout main && git pull`
2. Run the tests: `python -m unittest`. Don't deploy if anything fails.
3. Check that `__version__` in `riverbend/__init__.py` matches the release you're deploying.
4. Back up the current version on the server:
   `ssh reports@reports.riverbend.example "rm -rf /opt/riverbend-previous && cp -r /opt/riverbend /opt/riverbend-previous"`
5. Copy the package and the SQL to the server:
   `scp -r riverbend sql reports@reports.riverbend.example:/opt/riverbend/`
6. Log in: `ssh reports@reports.riverbend.example`
7. Run the report once by hand against last week's export:
   `cd /opt/riverbend && python3 -m riverbend /srv/exports/latest.csv`
8. Check that the output has a line for every store in every week. If a store is missing, stop and check the export.
9. Check that the cron entry is still there. `crontab -l` should show:
   `0 6 * * 1 cd /opt/riverbend && python3 -m riverbend /srv/exports/latest.csv > /srv/reports/weekly.txt`
10. Log out, and post in #finance-reports that the new version is live, with its version number.

## If a deploy goes wrong

- Copy /opt/riverbend-previous/ back over /opt/riverbend/.
- Run step 7 again to confirm the old version works.
- Tell finance the Monday report may be late.
