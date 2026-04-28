# Google Sheets CLI Demo

*2026-04-28T14:50:38Z by Showboat 0.6.1*
<!-- showboat-id: 7d049310-b21e-4054-b311-20394c2c13d4 -->

This demo showcases two CLI tools: read_sheet.py and write_sheet.py. Both use a Google service account to interact with Google Sheets.

First, install dependencies.

```bash
pip install -r requirements.txt
```

```output
Requirement already satisfied: gspread>=6.0.0 in ./.venv/lib/python3.14/site-packages (from -r requirements.txt (line 1)) (6.2.1)
Requirement already satisfied: google-auth>=2.0.0 in ./.venv/lib/python3.14/site-packages (from -r requirements.txt (line 2)) (2.49.2)
Requirement already satisfied: google-auth-oauthlib>=0.4.1 in ./.venv/lib/python3.14/site-packages (from gspread>=6.0.0->-r requirements.txt (line 1)) (1.3.1)
Requirement already satisfied: pyasn1-modules>=0.2.1 in ./.venv/lib/python3.14/site-packages (from google-auth>=2.0.0->-r requirements.txt (line 2)) (0.4.2)
Requirement already satisfied: cryptography>=38.0.3 in ./.venv/lib/python3.14/site-packages (from google-auth>=2.0.0->-r requirements.txt (line 2)) (47.0.0)
Requirement already satisfied: cffi>=2.0.0 in ./.venv/lib/python3.14/site-packages (from cryptography>=38.0.3->google-auth>=2.0.0->-r requirements.txt (line 2)) (2.0.0)
Requirement already satisfied: pycparser in ./.venv/lib/python3.14/site-packages (from cffi>=2.0.0->cryptography>=38.0.3->google-auth>=2.0.0->-r requirements.txt (line 2)) (3.0)
Requirement already satisfied: requests-oauthlib>=0.7.0 in ./.venv/lib/python3.14/site-packages (from google-auth-oauthlib>=0.4.1->gspread>=6.0.0->-r requirements.txt (line 1)) (2.0.0)
Requirement already satisfied: pyasn1<0.7.0,>=0.6.1 in ./.venv/lib/python3.14/site-packages (from pyasn1-modules>=0.2.1->google-auth>=2.0.0->-r requirements.txt (line 2)) (0.6.3)
Requirement already satisfied: oauthlib>=3.0.0 in ./.venv/lib/python3.14/site-packages (from requests-oauthlib>=0.7.0->google-auth-oauthlib>=0.4.1->gspread>=6.0.0->-r requirements.txt (line 1)) (3.3.1)
Requirement already satisfied: requests>=2.0.0 in ./.venv/lib/python3.14/site-packages (from requests-oauthlib>=0.7.0->google-auth-oauthlib>=0.4.1->gspread>=6.0.0->-r requirements.txt (line 1)) (2.33.1)
Requirement already satisfied: charset_normalizer<4,>=2 in ./.venv/lib/python3.14/site-packages (from requests>=2.0.0->requests-oauthlib>=0.7.0->google-auth-oauthlib>=0.4.1->gspread>=6.0.0->-r requirements.txt (line 1)) (3.4.7)
Requirement already satisfied: idna<4,>=2.5 in ./.venv/lib/python3.14/site-packages (from requests>=2.0.0->requests-oauthlib>=0.7.0->google-auth-oauthlib>=0.4.1->gspread>=6.0.0->-r requirements.txt (line 1)) (3.13)
Requirement already satisfied: urllib3<3,>=1.26 in ./.venv/lib/python3.14/site-packages (from requests>=2.0.0->requests-oauthlib>=0.7.0->google-auth-oauthlib>=0.4.1->gspread>=6.0.0->-r requirements.txt (line 1)) (2.6.3)
Requirement already satisfied: certifi>=2023.5.7 in ./.venv/lib/python3.14/site-packages (from requests>=2.0.0->requests-oauthlib>=0.7.0->google-auth-oauthlib>=0.4.1->gspread>=6.0.0->-r requirements.txt (line 1)) (2026.4.22)
```

Let's inspect the read_sheet.py CLI interface.

```bash
python read_sheet.py --help
```

```output
usage: read_sheet.py [-h] --spreadsheet-id SPREADSHEET_ID [--json]
                     column [worksheet]

Read values from a Google Sheet column

positional arguments:
  column                Column letter (e.g., A, I, AA)
  worksheet             Worksheet/tab name (optional)

options:
  -h, --help            show this help message and exit
  --spreadsheet-id SPREADSHEET_ID
                        Google Sheet ID
  --json                Output as JSON
```

Now inspect write_sheet.py.

```bash
python write_sheet.py --help
```

```output
usage: write_sheet.py [-h] --spreadsheet-id SPREADSHEET_ID
                      column row [value] [worksheet]

Write a value to a Google Sheet cell

positional arguments:
  column                Column letter (e.g., A, I)
  row                   Row number (1-indexed)
  value                 Value to write (optional)
  worksheet             Worksheet/tab name (optional)

options:
  -h, --help            show this help message and exit
  --spreadsheet-id SPREADSHEET_ID
                        Google Spreadsheet ID
```

Write a value into cell A1.

```bash
python write_sheet.py --spreadsheet-id 1SDbk4TKu9mOwOSaGYfb4-3Ic3gvgq5yK4RdyV0ufdHE A 1 'Hello from showboat'
```

```output
Written to cell A1
```

Read values from column A.

```bash
python read_sheet.py --spreadsheet-id 1SDbk4TKu9mOwOSaGYfb4-3Ic3gvgq5yK4RdyV0ufdHE A
```

```output
1: Hello from showboat
2: dlaguillo002@ikasle.ehu.eus
3: shernandez053@ikasle.ehu.eus
4: juanan.pereira@ehu.eus
```

Read the same column in JSON format.

```bash
python read_sheet.py --spreadsheet-id 1SDbk4TKu9mOwOSaGYfb4-3Ic3gvgq5yK4RdyV0ufdHE A --json
```

```output
[
  {
    "row": 1,
    "value": "Hello from showboat"
  },
  {
    "row": 2,
    "value": "dlaguillo002@ikasle.ehu.eus"
  },
  {
    "row": 3,
    "value": "shernandez053@ikasle.ehu.eus"
  },
  {
    "row": 4,
    "value": "juanan.pereira@ehu.eus"
  }
]
```
