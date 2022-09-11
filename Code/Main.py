"""
Main.py for parsing target websites and sending email list
all events for the input dates.

: Lucas LaLima
Last modified: 08/09/2022
"""
import argparse, operator
from datetime import *
from Parsers import theStandNYC, theNewYorkComedyClub, Carolines, theTinyCupboard, theComedyCellar
from Parsers import	theComedyShop, dontTellComedy, brooklynComedyClub, broadwayComedyClub
from Parsers import eastvilleComedyClub, gothamComedyClub, standUpNYC, westsideComedyClub
from Functions import sendSTMP, quickstart, getGoogleSheetShows

# Main Function
def main(args):
	# Gathers shows
	shows = list()
	shows += theStandNYC.parse()
	print("1")
	shows += theNewYorkComedyClub.parse()
	print("2")
	shows += Carolines.parse()	
	print("3")
	shows += theTinyCupboard.parse()
	print("4")
	shows += theComedyCellar.parse(args.date)
	print("5")
	shows += theComedyShop.parse()
	print("6")
	shows += dontTellComedy.parse()
	print("7")
	shows += brooklynComedyClub.parse()
	print("8")
	shows += broadwayComedyClub.parse()
	print("9")
	shows += eastvilleComedyClub.parse()
	print("10")
	shows += gothamComedyClub.parse()
	print("11")
	shows += standUpNYC.parse()
	print("12")
	# shows += westsideComedyClub.parse() # in progress
	# print("13")

	### Candidates for more scraping
	# St. Marks Comedy Club - https://www.stmarkscomedyclub.com/upcoming-shows/ --- Not posted
	# Grisly Pear --- https://www.grislypearstandup.com/calendar --- next
	# Drule Comedy --- Instagram,  https://www.instagram.com/drulecomedy/?hl=en
	###

	# Filters shows
	today_shows = list()
	for show in shows:
		if show.date == args.date:
			today_shows.append(show)

	# Gathers Google Sheets
	result = quickstart.retrieve()
	sheet_shows  = getGoogleSheetShows.add(args.date, result)

	# Combine & sort by datetime_
	today_shows += sheet_shows
	sorted_shows = sorted(today_shows, key=operator.attrgetter('datetime_'))

	# Filters for target date
	f, path = None, "./Daily Outputs/Txt/"+args.date+".txt"
	if args.email or args.txt: f = open(path, "w+")
	if args.email or args.txt or args.v:
		for show in sorted_shows:
			if args.email or args.txt:
				f.write(str(show)) # Output .txt file
			if args.v:
				print(show) # Verbose Output
	if args.email or args.txt: 
		f.close() # Imperative after opening file
		print("Success. Daily output txt file created.")

	# Sends Email with target date's shows as attachment
	if args.email:
		sendSTMP.send(path)
		print("Success. Email sent.")

# Anchor
if __name__ == "__main__":
	parser = argparse.ArgumentParser()
	parser.add_argument("-date", help="Target Date in form: {mm}-{dd}-{yyyy}", required=True)
	parser.add_argument("-email", help="Sends email", action="store_true")
	parser.add_argument("-txt", help="Generates <date>.txt", action="store_true")
	parser.add_argument("-v", help="Verbose output to console", action="store_true")
	args = parser.parse_args()
	main(args)