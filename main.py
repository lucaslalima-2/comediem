"""
Main.py for parsing target websites and sending email list all events for the input dates.
"""
# Imported libraries
import argparse, operator
from datetime import *
from comediem.scraper import (
	quickstart,
	pick_shows,
	send_stmp,
	output_list_to_json,
	output_list_to_txt,
	load_json,
	get_googlesheet_shows,
	parse_websites,
	update_weekly_shows
)
from comediem.classes.show import *
from comediem.scraper.constants import *

# Main function
def main(args):
	# If no json available
	if not args.load_json:
		shows = list()

		##### Not worth it
		# Add weekley_shows to list
		# weekly_shows = load_json.load(path=WEEKLY_SHOWS_PATH)
		# shows += update_weekly_shows.update(args.date, weekly_shows)

		# Filter for today's shows
		if not args.flush:
			# Parse all websites
			shows += parse_websites.parse(args.date)
			shows = [show for show in shows if show.date == args.date]
		else: pass
	
		# Gathers Google Sheets by date
		form_results = quickstart.retrieve(form="Form Responses 4") # Form response
		manual_results = quickstart.retrieve(form="Form Responses 1") # Manual input
		# combo_results = {**form_results, **manual_results} # Approach doesn't work; doing separately instead
		form_shows = get_googlesheet_shows.get(args.date, form_results, args.flush)
		manual_shows = get_googlesheet_shows.get(args.date, manual_results, args.flush)
		sheet_shows = form_shows + manual_shows

		# Combine parsed and sheet shows
		shows += sheet_shows

		# Sort by datetime_
		sorted_shows = sorted(shows, key=operator.attrgetter('datetime_'))

		# Export all parsed to .*/Daily Outputs/All/*.json
		if args.json:
			j_all_path = JSON_DIR_PATH + "all/" + args.date + ".json"
			output_list_to_json.write(list_=sorted_shows, path=j_all_path)

	else:	# If json available
		path = JSON_DIR_PATH + "all/" + args.date + ".json"
		sorted_shows = load_json.load(path=path)
		sorted_shows = sorted(sorted_shows, key=operator.attrgetter('datetime_'))

	if args.txt: # Export parsed sorted_shows to txt
		txt_output_path = TXT_DIR_PATH + args.date + ".txt"
		output_list_to_txt.write(list_=sorted_shows, path=txt_output_path)
		if args.email: # Sends Email with target date's shows as attachment
			send_stmp.send(txt_output_path)

	if args.json or args.load_json: # Export picks to json
		picks = pick_shows.pick_enumerated(sorted_shows, args.override)
		json_output_path = JSON_DIR_PATH + "picks/" + args.date + ".json"
		output_list_to_json.write(list_ = picks, path = json_output_path)

# Anchor
if __name__ == "__main__":
	parser = argparse.ArgumentParser()
	parser.add_argument("-date", help="Target Date in form: {mm}-{dd}-{yyyy}", required=True)
	parser.add_argument("-email", help="Sends email with all parsed shows.", action="store_true")
	parser.add_argument("-txt", help="Generates <date>.txt with all parsed shows.", action="store_true")
	parser.add_argument("-json", help="Generates <date>.json & begins pick process.", action="store_true")
	parser.add_argument("-load_json", help="Skips parsing & loads json file for input_date.json", action="store_true")
	parser.add_argument("-override", help="Allows you to pick more than 10 shows", action="store_true")
	parser.add_argument("-flush", help="Returns all shows from either google sheet greater than this date: {mm}-{dd}-{yyyy}", default=False)
	args = parser.parse_args()
	main(args)