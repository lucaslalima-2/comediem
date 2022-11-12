"""
The following connects to comediemnyc@gmail.com sheet with ID: '1Lg7YGPL62DHKNojYAGBx-687x-_0T7e2078M1dzuJZo'
The sheets file is titled "Comediem Data".
It at the sheet titeld "Form Responses 1"
https://www.youtube.com/watch?v=4ssigWmExak&ab_channel=LearnGoogleSheets%26ExcelSpreadsheets

Other helpful sites:
https://developers.google.com/sheets/api/quickstart/python
https://developers.google.com/identity/protocols/oauth2/service-account#python
https://developers.google.com/workspace/guides/create-credentials#desktop-app

Returns all information relative to the excel sheet in a dict
keys:
    range ...
    majorDimension ...
    values: [[column titles], [each row]]
"""

# Imported libraries
from googleapiclient.discovery import build
from google.oauth2 import service_account
from comediem.scraper.constants import *

# Retrieve function
def retrieve(form):
    print(f"Entering quickstart.py: {form}")
    # SERVICE_ACCOUNT_FILE = '/Users/luke/Desktop/Comediem/code/functions/python/keys.json'
    # If modifying these scopes, delete the file token.json.
    SCOPES = ['https://www.googleapis.com/auth/spreadsheets']
    creds = None
    creds = service_account.Credentials.from_service_account_file(
            SERVICE_ACCOUNT_FILE, scopes=SCOPES)


    # The ID and range of a sample spreadsheet.
    # SPREADSHEET_ID = '121ZJwNmZAxFMXhZWNBZ1WwsTL_Gt6vFMYnS4i9dIXtM'
    SAMPLE_RANGE_NAME = form
    # api_token = "AIzaSyBN0Wpuv9-UB13yw0sDjPaX0UIbn74nlnI"

    service = build('sheets', 'v4', credentials=creds)
    # Call the Sheets API
    sheet = service.spreadsheets()
    result = sheet.values().get(spreadsheetId=SPREADSHEET_ID, range=SAMPLE_RANGE_NAME).execute()
    return result