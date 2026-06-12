wikipedia revision tracker

author:
james

Project Summary

this command line python application retrieves the 30 most recent edits made to a wikipedia article using the wediawiki api

for each revision, the application displays:
- timestamp of the edit
- username or IP address of the editor

the application also:
- handles redirects
- detects missing pages
- detects network errors
- returns appropriate exit codes

usage

```bash
python wikipedia_edits.py "Article Name"