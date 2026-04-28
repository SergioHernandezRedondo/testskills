#!/usr/bin/env python3

import argparse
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


def write_cell_value(spreadsheet_id, column_letter, row_number, value, worksheet_name=None):
    client = get_client()

    # Open spreadsheet
    spreadsheet = client.open_by_key(spreadsheet_id)

    # Select worksheet
    if worksheet_name:
        worksheet = spreadsheet.worksheet(worksheet_name)
    else:
        worksheet = spreadsheet.get_worksheet(0)

    # Build A1 notation (e.g., I5)
    cell_address = f"{column_letter.upper()}{row_number}"

    # Write value only if provided
    if value is not None:
        worksheet.update(range_name=cell_address, values=[[value]])

    print(f"Written to cell {cell_address}")


def main():
    parser = argparse.ArgumentParser(description="Write a value to a Google Sheet cell")

    parser.add_argument(
        "--spreadsheet-id",
        required=True,
        help="Google Spreadsheet ID"
    )
    parser.add_argument(
        "column",
        help="Column letter (e.g., A, I)"
    )
    parser.add_argument(
        "row",
        type=int,
        help="Row number (1-indexed)"
    )
    parser.add_argument(
        "value",
        nargs="?",
        default=None,
        help="Value to write (optional)"
    )
    parser.add_argument(
        "worksheet",
        nargs="?",
        default=None,
        help="Worksheet/tab name (optional)"
    )

    args = parser.parse_args()

    write_cell_value(
        spreadsheet_id=args.spreadsheet_id,
        column_letter=args.column,
        row_number=args.row,
        value=args.value,
        worksheet_name=args.worksheet
    )


if __name__ == "__main__":
    main()