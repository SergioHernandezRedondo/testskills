#!/usr/bin/env python3

import argparse
import json
import sys
import gspread
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

def get_client():
    scopes = [
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive"
    ]
    creds = Credentials.from_service_account_file(
        "service-account.json",
        scopes=scopes
    )
    return gspread.authorize(creds)


def column_to_index(column_letter):
    """
    Convert Excel-style column (A, B, ..., Z, AA, AB...) to 1-indexed integer.
    """
    column_letter = column_letter.upper()
    col_idx = 0
    for char in column_letter:
        if not char.isalpha():
            raise ValueError(f"Invalid column: {column_letter}")
        col_idx = col_idx * 26 + (ord(char) - ord('A') + 1)
    return col_idx

def rgb_to_hex(color):
    if not color:
        return None

    r = color.get("red", 0)
    g = color.get("green", 0)
    b = color.get("blue", 0)

    # Google usa floats 0–1
    r = int(r * 255) if r <= 1 else int(r)
    g = int(g * 255) if g <= 1 else int(g)
    b = int(b * 255) if b <= 1 else int(b)

    return f"#{r:02x}{g:02x}{b:02x}"

def get_credentials():
    scopes = [
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive"
    ]

    return Credentials.from_service_account_file(
        "service-account.json",
        scopes=scopes
    )

def get_column_values(spreadsheet_id, column_letter, worksheet_name=None):
    creds = get_credentials()

    service = build("sheets", "v4", credentials=creds)

    sheet_metadata = service.spreadsheets().get(
        spreadsheetId=spreadsheet_id,
        includeGridData=True
    ).execute()

    sheet = sheet_metadata["sheets"][0]
    data = sheet["data"][0].get("rowData", [])

    col_idx = column_to_index(column_letter) - 1

    result = []

    for row_i, row in enumerate(data):
        values = row.get("values", [])

        cell = values[col_idx] if len(values) > col_idx else {}

        value = cell.get("formattedValue", "")

        bg = cell.get("effectiveFormat", {}).get("backgroundColor", None)

        def rgb_to_hex(c):
            if not c:
                return None
            r = int((c.get("red", 0) or 0) * 255)
            g = int((c.get("green", 0) or 0) * 255)
            b = int((c.get("blue", 0) or 0) * 255)
            return f"#{r:02x}{g:02x}{b:02x}"

        result.append({
            "row": row_i + 1,
            "value": value,
            "background_color": rgb_to_hex(bg)
        })

    return result


def main():
    parser = argparse.ArgumentParser(
        description="Read values from a Google Sheet column"
    )

    parser.add_argument(
        "--spreadsheet-id",
        required=True,
        help="Google Sheet ID"
    )
    parser.add_argument(
        "column",
        help="Column letter (e.g., A, I, AA)"
    )
    parser.add_argument(
        "worksheet",
        nargs="?",
        default=None,
        help="Worksheet/tab name (optional)"
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output as JSON"
    )

    args = parser.parse_args()

    try:
        data = get_column_values(
            args.spreadsheet_id,
            args.column,
            args.worksheet
        )
        
        if args.json:
            output = data
            print(json.dumps(output, indent=2))
        else:
            for row, value in data:
                print(f"{row}: {value}")

    except FileNotFoundError:
        print("Error: service-account.json not found", file=sys.stderr)
        sys.exit(1)

    except gspread.exceptions.SpreadsheetNotFound:
        print("Error: Spreadsheet not found or no access", file=sys.stderr)
        sys.exit(1)

    except gspread.exceptions.WorksheetNotFound:
        print("Error: Worksheet not found", file=sys.stderr)
        sys.exit(1)

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()