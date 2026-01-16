import gspread
from datetime import date, datetime

from google.oauth2.service_account import Credentials

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]
creds = Credentials.from_service_account_file(
    "tiktok.json",
    scopes=SCOPES
)

GOOGLE_SHEET_NAME = 'TikTokExample'
COLUMN = 2
def update_google_sheets(new_entry):

    client = gspread.authorize(creds)
    sheet = client.open(GOOGLE_SHEET_NAME).sheet1

    column_val = sheet.col_values(COLUMN)
    new_row = len(column_val) + 1

    now = datetime.now()

    formatted_date_mdy = now.strftime("%m-%d-%Y") 

    sheet.update(f"B{new_row}",[[new_entry]])


if __name__ == "__main__":
    update_google_sheets("I want chicken")
