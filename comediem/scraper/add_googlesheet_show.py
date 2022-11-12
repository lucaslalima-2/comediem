"""
Adds to Google Sheets found here:
https://docs.google.com/spreadsheets/d/1Lg7YGPL62DHKNojYAGBx-687x-_0T7e2078M1dzuJZo/edit#gid=1660980505
YT: https://www.youtube.com/watch?v=4ssigWmExak
YT: https://www.youtube.com/watch?v=OZDGVTmQ45Q&t=9s
Share link: https://docs.google.com/spreadsheets/d/e/2PACX-1vQY_pHJ14Ept-5lAwyxa2Cjto0HZXewXFqwv2gX8zpJB_rtWQvhCJ_6ZZPk4jtrH3jAJswAXMiJs6A-/pubhtml
"""

# Imported Libraries
import argparse
from datetime import datetime
from google.oauth2 import service_account
from googleapiclient.discovery import build
# from comediem.scraper import constants
from constants import *

# Main
def main(args):
	# SERVICE_ACCOUNT_FILE = '/Users/luke/Desktop/Comediem/code/bin/keys.json'
	# If modifying these scopes, delete the file keys.json.
	SCOPES = ['https://www.googleapis.com/auth/spreadsheets']
	creds = service_account.Credentials.from_service_account_file(
            SERVICE_ACCOUNT_FILE, scopes=SCOPES)

	# Sheet parameters
	SPREADSHEET_ID = '121ZJwNmZAxFMXhZWNBZ1WwsTL_Gt6vFMYnS4i9dIXtM'
	# SHEET_ID = '1403472043' # Form Response 1, dedicated to manual updates
	# SHEET_ID = '1093466715' # Form Response 4
	# api_token = "AIzaSyBN0Wpuv9-UB13yw0sDjPaX0UIbn74nlnI"

	# Build actions
	service = build('sheets', 'v4', credentials=creds)
	sheet = service.spreadsheets()

	# Get example
	# print(sheet.get(spreadsheetId=SPREADSHEET_ID).execute())
 
	# Append example
	now = datetime.now().strftime("%m/%d/%Y %H:%M:%S")
	
	# Proven approach
	# data = [[now, "Test", "08-30-2022", "8:30 PM", "HERE", "N/A", "N/A", "25.00", "No"]]
	# print(", ".join([x.lstrip() for x in " ".join(args.lineup).split(",")]))
	# exit()

	# Stores address
	# if args.address:
	# 	address = " ".join(args.address)
	# else:
	# 	address = None

	# Stores lineup
	if args.lineup: 
		lineup = " ".join(args.lineup) # Need to pass string in Google API
	else: 
		lineup = None

	# Stores comment
	if args.comment:
		comment = " ".join(args.comment)
	else:
		comment = "None"

	# Stores promo
	if args.promo:
		promo = "".join(args.promo)
	else:
		promo = "None"

	# Stores tickets_link
	tickets_link = "None" if args.tickets_link == None else "".join(args.tickets_link)

	# Inputs need to be strings/match the type of the google sheet column
	# Or else you'll get a HTTP 400 Error
	# Check to make sure that the field isn't a list. Lists backfire
	data = [[
		now,
		" ".join(args.name),
		args.date,
		" ".join(args.time),
		" ".join(args.venue),
		# address,
		lineup,
		args.price,
		args.two_drink_min,
		comment,
		promo,
		tickets_link
	]]	

	# Append request
	# Range needs to be updated if you add a column
	# raise HttpError(resp, content, uri=self.uri) googleapiclient.errors.HttpError: <HttpError 400 when  <- Type error
	# Probably passing in list, when it should be a string
	request = service.spreadsheets().values().append(
		spreadsheetId=SPREADSHEET_ID,
		range="Form Responses 1!A1:K1",
		valueInputOption="USER_ENTERED",
		insertDataOption="INSERT_ROWS",
		body={"values":data})
	request.execute()

# Anchor
if __name__ == "__main__":
	parser = argparse.ArgumentParser()
	parser.add_argument("-name", help="Name of show", required=True, nargs="+")
	parser.add_argument("-date", help="Target Date in form: {mm}-{dd}-{yyyy}", required=True)
	parser.add_argument("-time", help="Time of show", required=True, nargs=2)
	parser.add_argument("-venue", help="Name of venue", required=True, nargs="+")
	# parser.add_argument("-address", help="Address of show", default=None, required=False, nargs="+")
	parser.add_argument("-lineup", help="Lineup for show, separated by spaces", default=None, required=False, nargs="+")
	parser.add_argument("-price", help="Price for show", required=True)
	parser.add_argument("-two_drink_min", help="Two Drink Minimum", required=False, default=False, action="store_true")
	parser.add_argument("-comment", help="Comment", required=False, default=None, nargs="+")
	parser.add_argument("-promo", help="Promo code", required=False, default=None, nargs=1)
	parser.add_argument("-tickets_link", help="Link to tickets", required=True, default=None, nargs=1)
	args = parser.parse_args()
	main(args)
