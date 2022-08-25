"""
Main.py for parsing target websites and sending email list
all events for the input dates.

: Lucas LaLima
Last modified: 08/09/2022
"""
import argparse
from datetime import *
from Parsers import theStandNYC, theNewYorkComedyClub, Carolines, theTinyCupboard, theComedyCellar
from Parsers import	theComedyShop, dontTellComedy, brooklynComedyClub, broadwayComedyClub
from Parsers import eastvilleComedyClub
from Functions import sendSTMP, quickstart, addSheetShows

###
# Main Function
###
def main(args):
	###
	# Gathers shows
	###
	shows = list()
	# shows += theStandNYC.parse()
	# shows += theNewYorkComedyClub.parse()
	# shows += Carolines.parse()	
	# shows += theTinyCupboard.parse()
	# shows += theComedyCellar.parse(args.date)
	shows += theComedyShop.parse()

	print(shows)
	exit()

	#
	shows += dontTellComedy.parse() # Complete
	shows += brooklynComedyClub.parse() # Complete
	shows += broadwayComedyClub.parse() # Complete
	shows += eastvilleComedyClub.parse() # Complete

	### Candidates for more scraping
	# St. Marks Comedy Club - https://www.stmarkscomedyclub.com/upcoming-shows/ --- Not posted
	# West Side Comedy Club - https://www.westsidecomedyclub.com/calendar --- Calendar View, not much detail ostensibly
	# Drule Comedy --- Instagram,  https://www.instagram.com/drulecomedy/?hl=en
	# Stand UP UWS --- Calendar View, not much detail ostensibly
	# Gothem Comedy Club --- Calendar View
	###

	###
	# Filters shows
	###
	today_shows = list()
	for show in shows:
		if show.date == args.date:
			today_shows.append(show)

	###
	# Gathers Google Sheets
	###
	result = quickstart.retrieve()
	sheet_shows  = addSheetShows.add(args.date, result)

	###
	# Combine
	###
	today_shows += sheet_shows

	###
	# Sort show by time
	###
	# Want to achieve this
	# Need to add new field to Show() class; time_ , something to compare times

	###
	# Filters for target date
	###
	f, path = None, "./Daily_Outputs/"+args.date+".txt"
	if args.email or args.txt: f = open(path, "w+")
	if args.email or args.txt or args.v:
		for show in today_shows:
			if args.email or args.text:
				f.write(str(show)) # Output .txt file
			if args.v:
				print(show) # Verbose Output
	if args.email or args.txt: f.close() # Imperative after opening file

	# ###
	# # Sends Email with target date's shows as attachment
	# ###
	if args.email:
		sendSTMP.send(path)

###
# Anchor
###
if __name__ == "__main__":
	parser = argparse.ArgumentParser()
	parser.add_argument("-date", help="Target Date in form: {mm}-{dd}-{yyyy}", required=True)
	parser.add_argument("-email", help="Sends email", action="store_true")
	parser.add_argument("-txt", help="Generates <date>.txt", action="store_true")
	parser.add_argument("-v", help="Verbose output to console", action="store_true")
	args = parser.parse_args()
	main(args)