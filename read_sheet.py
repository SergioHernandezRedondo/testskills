#!/usr/bin/env python3

import argparse
import json
import sys
import gspread
from google.oauth2.service_account import Credentials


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


def get_column_values(spreadsheet_id, column_letter, worksheet_name=None):
    client = get_client()

    spreadsheet = client.open_by_key(spreadsheet_id)

    if worksheet_name:
        worksheet = spreadsheet.worksheet(worksheet_name)
    else:
        worksheet = spreadsheet.get_worksheet(0)

    col_idx = column_to_index(column_letter)

    values = worksheet.col_values(col_idx)

    result = []
    for row_num, value in enumerate(values, start=1):
        if value and value.strip():
            result.append((row_num, value))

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
            output = [{"row": r, "value": v} for r, v in data]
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