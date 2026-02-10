# import gspread
# from google.oauth2.service_account import Credentials

# SCOPES = [
#     "https://www.googleapis.com/auth/spreadsheets",
#     "https://www.googleapis.com/auth/drive"
# ]

# creds = Credentials.from_service_account_file(
#     "credentials.json", scopes=SCOPES
# )

# client = gspread.authorize(creds)

# sheet = client.open("pilot_roster").sheet1

# # Read
# data = sheet.get_all_records()
# print("READ SUCCESS:", data[:1])

# # Write test
# sheet.update_cell(2, 7, "Available")
# print("WRITE SUCCESS")

from app.sheets import get_client, SPREADSHEET_ID

client = get_client()
sheet = client.open_by_key(SPREADSHEET_ID)
print("SUCCESS:", sheet.title)


