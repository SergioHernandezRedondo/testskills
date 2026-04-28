---
name: google-sheets
description: Read and write values in Google Sheets using bundled CLI scripts.
---

Setup:
```bash
pip install -r ./scripts/requirements.txt
```
Read:
```bash
python ./scripts/read_sheet.py --spreadsheet-id <SPREADSHEET_ID> <COLUMN> [WORKSHEET]
```
Write:
```bash
python ./scripts/write_sheet.py --spreadsheet-id <SPREADSHEET_ID> <COLUMN> <ROW> [VALUE] [WORKSHEET]
``` 

Important execution rules:

- Do NOT install dependencies. Assume requirements are already installed.
- Always run scripts from the ./scripts/ directory.
- The service account file is located at:
  ./scripts/service-account.json
- Never search for service-account.json in the project root.