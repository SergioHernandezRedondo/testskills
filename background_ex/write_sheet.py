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

def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip("#")
    return {
        "red": int(hex_color[0:2], 16) / 255,
        "green": int(hex_color[2:4], 16) / 255,
        "blue": int(hex_color[4:6], 16) / 255
    }

def write_cell_value(spreadsheet_id, column_letter, row_number, value, worksheet_name=None, bg_color="#d9ead3"):
    client = get_client()

    spreadsheet = client.open_by_key(spreadsheet_id)

    worksheet = (
        spreadsheet.worksheet(worksheet_name)
        if worksheet_name
        else spreadsheet.get_worksheet(0)
    )

    cell_address = f"{column_letter.upper()}{row_number}"

    # write value only if provided
    if value is not None:
        worksheet.update(range_name=cell_address, values=[[value]])

    # always apply background
    rgb = hex_to_rgb(bg_color)

    worksheet.format(cell_address, {
        "backgroundColor": rgb
    })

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
    parser.add_argument(
    "--bg-color",
    default="#d9ead3",
    help="Background color hex (default: #d9ead3)"
    )

    args = parser.parse_args()

    write_cell_value(
    spreadsheet_id=args.spreadsheet_id,
    column_letter=args.column,
    row_number=args.row,
    value=args.value,
    worksheet_name=args.worksheet,
    bg_color=args.bg_color
    )
    


if __name__ == "__main__":
    main()