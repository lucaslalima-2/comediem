"""
Main.py for parsing target websites and sending email list
all events for the input dates.
Last modified: 09/15/2022
"""

import argparse, operator
from datetime import *
from Functions import quickstart
from Functions import pick_shows
from Functions import send_stmp
from Functions import output_list_to_txt
from Functions import output_list_to_json
from Functions import load_json
from Functions import get_googlesheet_shows
from Functions import parse_websites
from Classes.Show import *

# Constants
JSON_DIR_PATH = "/Users/luke/Desktop/Comediem/Code/Daily Outputs/Json/"
TXT_DIR_PATH = "/Users/luke/Desktop/Comediem/Code/Daily Outputs/Txt/"

# Main function
def main(args):
	# If no json available
	if not args.load_json:
		# Parse all websites
		shows = parse_websites.parse(args.date)
		shows = [show for show in shows if show.date == args.date]

		# Gathers Google Sheets
		result = quickstart.retrieve()
		sheet_shows  = get_googlesheet_shows.get(args.date, result)

		# Combine & sort by datetime_
		shows += sheet_shows
		sorted_shows = sorted(shows, key=operator.attrgetter('datetime_'))

		# Export all parsed to .*/Daily Outputs/All/*.json
		if args.json:
			j_all_path = JSON_DIR_PATH + "All/" + args.date + ".json"
			output_list_to_json.write(list_=sorted_shows, path=j_all_path)

	# If json available
	if args.load_json:
		path = JSON_DIR_PATH + "All/" + args.date + ".json"
		sorted_shows = load_json.load(path=path)
		sorted_shows = sorted(sorted_shows, key=operator.attrgetter('datetime_'))

	# Export parsed sorted_shows to txt
	if args.txt:
		txt_output_path = TXT_DIR_PATH + args.date + ".txt"
		output_list_to_txt.write(list_=sorted_shows, path=txt_output_path)
		if args.email: # Sends Email with target date's shows as attachment
			send_stmp.send(txt_output_path)

	# Export picks to json
	if args.json or args.load_json:
		picks = pick_shows.pick(sorted_shows) # Picks shows to promote with user input
		json_output_path = JSON_DIR_PATH + "Picks/" + args.date + ".json"
		output_list_to_json.write(list_ = picks, path = json_output_path)

# Anchor
if __name__ == "__main__":
	parser = argparse.ArgumentParser()
	parser.add_argument("-date", help="Target Date in form: {mm}-{dd}-{yyyy}", required=True)
	parser.add_argument("-email", help="Sends email with all parsed shows.", action="store_true")
	parser.add_argument("-txt", help="Generates <date>.txt with all parsed shows.", action="store_true")
	parser.add_argument("-json", help="Generates <date>.json & begins pick process.", action="store_true")
	parser.add_argument("-load_json", help="Skips parsing & loads json file for input_date.json", action="store_true")
	args = parser.parse_args()
	main(args)