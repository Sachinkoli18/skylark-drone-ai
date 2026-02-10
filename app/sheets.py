import gspread
from google.oauth2.service_account import Credentials
import pandas as pd

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
SPREADSHEET_ID = "1F0Q7OFPfqpWdL96aqZgY8yopA7WgWHDBLb3LIavS-1M"

def get_client():
    creds = Credentials.from_service_account_file(
        "credentials.json",
        scopes=SCOPES
    )
    return gspread.authorize(creds)

def read_sheet(sheet_name):
    client = get_client()
    sheet = client.open_by_key(SPREADSHEET_ID).worksheet(sheet_name)
    data = sheet.get_all_records()
    return pd.DataFrame(data)

def update_pilot_status(pilot_name, new_status):
    client = get_client()
    sheet = client.open_by_key(SPREADSHEET_ID).worksheet("pilot_roster")

    records = sheet.get_all_records()
    for idx, row in enumerate(records):
        if row["name"].lower() == pilot_name.lower():
            sheet.update_cell(idx + 2, 8, new_status)  # status column
            return True
    return False
