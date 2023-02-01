"""
Converts Google Sheets found here:
https://docs.google.com/spreadsheets/d/1Lg7YGPL62DHKNojYAGBx-687x-_0T7e2078M1dzuJZo/edit#gid=1660980505

- Puts the results into a pandas dataframe
- Quicklook up based on input_date
- Returns list of Show() objects
"""

# Imported Libraries
import pandas as pd
from datetime import datetime
import re
from comediem.classes.show import Show

# Global variables
month_map = {
	"1":"Jan.",
	"2":"Feb.",
	"3":"Mar.",
	"4":"Apr.",
	"5":"May",
	"6":"Jun.",
	"7":"Jul.",
	"8":"Aug.",
	"9":"Sept.",
	"10":"Oct.",
	"11":"Nov.",
	"12":"Dec."
}

def get(input_date, result, flush):
	# Rearrange date as column header
	# target_date = input_date.replace("-","/")
	# if target_date[0]=="0": target_date=target_date[1:]
	
	# Create Pandas DF
	cols = [
	"Timestamp",
	"Show Name",
	"Date",
	"Time",
	"Venue",
	"Lineup",
	"Price",
	"Two Drink Minimum",
	"Comment",
	"Promo",
	"Tickets Link"]

	df = pd.DataFrame(columns = cols)

	# Append sheet to df
	rows = result["values"][1:]
	for r in rows:
		df.loc[len(df)] = r

	# Parse df for input_date
	if not flush:
		sheet_date_format = "/".join([x.lstrip("0") for x in input_date.split("-")])
		df0 = df.loc[df["Date"] == input_date]
		df1 = df.loc[df["Date"] == sheet_date_format]
		filtered_df = pd.concat([df0, df1])
	else:
		sheet_date_format = "/".join([x.lstrip("0") for x in flush.split("-")]) # puts into m/d/y form
		df['Date'] = pd.to_datetime(df['Date'],  errors='coerce', format='%m/%d/%Y') # Make datetime to filter
		filtered_df = df.loc[(df['Date'] >= sheet_date_format)]
		filtered_df['Date'] = filtered_df['Date'].astype(str)

	# Make Show Objects from filtered_df rows
	shows = list()
	for i, r in filtered_df.iterrows():
		# Get date & time
		d = r["Date"]
		if not flush:
			month, day, year = re.split("/|-", d)[0], re.split("/|-", d)[1], re.split("/|-",d)[2]
		else:
			year, month, day = re.split("/|-", d)[0], re.split("/|-", d)[1], re.split("/|-",d)[2]
		date = f"{month.zfill(2)}-{day.zfill(2)}-{year}"
		time = r["Time"]

		# Build datetime
		format_date = '%m-%d-%Y-%I:%M:%S %p'
		datetime_ = datetime.strptime(f"{date}-{time}", format_date)
		time = datetime_.strftime("%-I:%M %p")

		# Build Day Of Week
		dow = datetime_.strftime('%A') # Monday, Tuesday, etc.

		# Build Month_Day
		month_abr = month_map[month.lstrip("0")]
		tag = day[-1]
		if tag == "1" and day != "11": tag = "st"
		elif tag == "2" and day != "12": tag = "nd"
		elif tag == "3" and day != "13": tag = "rd"
		else: tag = "th"
		month_day = f"{month_abr} {day}{tag}"

		# Build lineups
		lineup = [x.strip() for x in re.split(r'[,]', r["Lineup"])]

		# Format two_drink_minium
		two_drink_min = r["Two Drink Minimum"]
		if two_drink_min == "FALSE":
			two_drink_min = False
		elif two_drink_min == "NO":
			two_drink_min = False
		elif two_drink_min == "TRUE":
			two_drink_min = True
		else:
			two_drink_min = False

		# Format price
		price = r["Price"].lstrip("$")

		# Format promo
		promo = r["Promo"].strip()

		# Format comment
		if r["Comment"]:
			if "NONE" in r["Comment"].upper(): comment = None
			else: comment = r["Comment"]

		# Build show object
		show = Show(
		comment = comment,
		date = date,
		datetime_ = datetime_,
		day_of_week=dow,
		lineup = lineup,
		month_day = month_day,
		name = r["Show Name"].strip(),
		price = price,
		promo = promo,
		time = time,
		two_drink_min = two_drink_min,
		venue = r["Venue"],
		tickets_link=r["Tickets Link"]
		)
		shows.append(show)
	return(shows)