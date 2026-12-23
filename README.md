# Google Search docs knowledge pack

- `knowledge/`: upload everything in here to the project.
- `history/`: copies of docs Google removed, moved or rewrote. Upload these to the same project. Every file and section is marked as not current.
- `PROJECT-INSTRUCTIONS.md`: paste into the project's instructions. Don't upload it.
- `refresh.py`: rebuilds `knowledge/` from the live docs. Run `python3 refresh.py` (about 5 minutes, nothing to install). Before replacing anything it saves the old copy in `history/` and logs the exact lines removed in `history/CHANGES-<year>.md`.
- `backfill_wayback.py`: adds older versions from the Wayback Machine to `history/`. `--quick` covers known pages only. With no options it also hunts for removed pages it doesn't know about; that takes hours and can be stopped and restarted.
- `.github/workflows/refresh.yml`: runs the refresh on GitHub every Monday and saves the result to the repo.

Keep this folder. `history/` is only as complete as the runs you make: an edit made and reversed between two runs won't be seen.

Refreshing a project with uploaded files: remove the old files first, then upload the new ones, so old and new copies don't mix.

Not included: the Search Central blog, case studies, events, and Search Console help (support.google.com).

Content by Google, licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/); code samples Apache 2.0.
Changes made: duplicate code lines removed, link suffixes tidied, source labels added, changelog split by year.
