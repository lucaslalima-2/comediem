"""
Converts Google Sheets found here:
https://docs.google.com/spreadsheets/d/1Lg7YGPL62DHKNojYAGBx-687x-_0T7e2078M1dzuJZo/edit#gid=1660980505

- Puts the results into a pandas dataframe
- Quicklook up based on input_date
- Returns list of Show() objects
"""

import pandas as pd
from Classes.Show import Show
from datetime import datetime

def add(input_date, result):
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
	"Address",
	"Lineup",
	"Price",
	"Two Drink Minimum"]

	df = pd.DataFrame(columns = cols)
	# print(df)

	# Append sheet to df
	rows = result["values"][1:]
	for r in rows:
		df.loc[len(df)] = r

	# Parse df for input_date
	target_date = input_date.replace("-", "/")
	df0 = df.loc[df["Date"] == input_date]
	df1 = df.loc[df["Date"] == target_date.lstrip("0")]
	df2 = df.loc[df["Date"] == target_date]
	filtered_df = pd.concat([df0, df1, df2])

	# Make Show Objects from filtered_df rows
	shows = list()
	for i, r in filtered_df.iterrows():
		# Get date & time
		date = r["Date"]
		time = r["Time"]

		# Build datetime
		format_date = '%m/%d/%Y-%I:%M:%S %p'
		datetime_ = datetime.strptime(f"{date}-{time}", format_date)

		show = Show(
		name = r["Show Name"],
		date = date,
		time = time,
		datetime_ = datetime_,
		venue = r["Venue"],
		lineup = r["Lineup"],
		price = r["Price"],
		twodrinkmin = r["Two Drink Minimum"]
		)

		shows.append(show)
	return(shows)